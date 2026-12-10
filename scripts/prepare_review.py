"""Recheck existing Day 24 snapshots. Never write official round-2 snapshots or CVAT.

Run with -X utf8. Raw renders and draft corrected labels stay in ignored local/.
Generated reports/queue in ket-qua/ contain only numeric annotation metadata.
"""
import argparse
from collections import Counter, defaultdict
import csv
import hashlib
import importlib.util
import json
import math
from pathlib import Path
import random
import sys

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "ket-qua"
LOCAL = ROOT / "local" / "automation"
sys.path.insert(0, str(ROOT / "scripts"))
from prelabel import read_snapshot, match, is_edited


def rows(path):
    with path.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def write_csv(path, fields, records):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fields, lineterminator="\n")
        w.writeheader()
        w.writerows(records)


def write_json(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def load_checks():
    spec = importlib.util.spec_from_file_location("team_checks", OUT / "checks.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def provisional_sample(boxes, hard, seed=42):
    """12/part, >=2 hard/part, far and heavy-class coverage when available.

    This is a preview from r1. Repeat on the frozen r2 K2 population for QC5.
    """
    rng = random.Random(seed)
    sample = []
    for part, population in sorted(boxes.items()):
        population = sorted(population, key=lambda b: (b["frame"], b["id"]))
        chosen = []

        def take(pool, n):
            pool = [b for b in pool if b not in chosen]
            chosen.extend(rng.sample(pool, min(n, len(pool))))

        take([b for b in population if b["frame"] in hard], 2)
        take([b for b in population if b["cls"] in {"Truck", "Bus"}], 1)
        take([b for b in population if math.hypot(b["x"], b["y"]) > 30], 1)
        take(population, 12 - len(chosen))
        if len(chosen) != 12:
            raise ValueError(f"{part}: không đủ 12 hộp để tạo mẫu thử")
        sample.extend((part, b) for b in chosen)
    if sum(b["frame"] in hard for _, b in sample) < 6:
        raise ValueError("Không đủ hộp frame khó; cần chốt lại kế hoạch lấy mẫu")
    return sample


def draft_bottom(box, ctx):
    """Conservative draft on a flat, well-supported nearby ground patch.

    Still a PROPOSAL: curbs/objects/partial surfaces can fool this numeric gate.
    Does not clamp dimensions, flip heading, change class, or delete sparse boxes.
    """
    u, v = ctx.footprint(box)
    near = ctx.points[(u <= box["l"] / 2 + 1.5) & (v <= box["w"] / 2 + 1.5)
                      & ((u > box["l"] / 2 + .2) | (v > box["w"] / 2 + .2))]
    if len(near) < 80 or len(ctx.points_in_box(box)) < 30:
        return None
    ground = float(np.percentile(near[:, 2], 10))
    patch = near[abs(near[:, 2] - ground) < .08]
    if len(patch) < 50 or len(patch) / len(near) < .55:
        return None
    ground = float(np.median(patch[:, 2]))
    if np.ptp(patch[:, 0]) < 1 or np.ptp(patch[:, 1]) < 1:
        return None
    # Require flat support on both sides along the box width, not just one curb.
    c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
    signed_v = -s * (patch[:, 0] - box["x"]) + c * (patch[:, 1] - box["y"])
    left, right = patch[signed_v < -box["w"] / 2], patch[signed_v > box["w"] / 2]
    if min(len(left), len(right)) < 15:
        return None
    if abs(np.median(left[:, 2]) - np.median(right[:, 2])) > .05:
        return None
    dz = ground - (box["z"] - box["h"] / 2)
    if not .3 < abs(dz) <= .6:
        return None
    return dict(z=box["z"] + dz, dz=float(dz), ground=ground,
                support=len(patch), support_ratio=round(len(patch) / len(near), 3))


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--data-vf", required=True, type=Path)
    ap.add_argument("--reference-day13", type=Path,
                    help="Completed learner Bảng A CSV, never coach Gold")
    args = ap.parse_args()
    LOCAL.mkdir(parents=True, exist_ok=True)
    checks = load_checks()
    schedule = rows(OUT / "schedule.csv")
    second = {r["lat"]: r for r in rows(OUT / "schedule_r2.csv")}
    audit = rows(OUT / "audit_log_r1.csv")
    difficulty = rows(OUT / "frame_difficulty.csv")
    hard = {r["frame"] for r in difficulty if r["selected_for_review"] == "1"}
    all_files = sorted((OUT / "snapshots").glob("r[01]_*.csv"))
    hashes = {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in all_files}
    guard = LOCAL / "baseline_hashes.json"
    if guard.exists() and json.loads(guard.read_text(encoding="utf-8")) != hashes:
        raise ValueError("Snapshot r0/r1 đã đổi so với mốc tự động hóa; dừng để kiểm tra")
    write_json(guard, hashes)
    points = {}
    for r in difficulty:
        pts = checks.load_points(args.data_vf, r["frame"])
        distance = np.linalg.norm(pts[:, :3], axis=1)
        actual = (len(pts), int((distance <= 30).sum()),
                  int(((distance > 30) & (distance <= 50)).sum()), int((distance <= 50).sum()))
        expected = tuple(int(r[k]) for k in ("points_total", "points_0_30m", "points_30_50m", "points_0_50m"))
        if not np.isfinite(pts).all() or actual != expected:
            raise ValueError(f"{r['frame']}: Data-VF không khớp manifest Day24: {actual} != {expected}")
        points[r["frame"]] = pts

    # Recheck audit references and recorded before/after changes, not historical identity.
    issues, audit_changes = [], Counter()
    codes = Counter(r["ma_loi"] for r in audit)
    audit_indexes = {}
    for r in schedule:
        part = r["lat"]
        for stage in ("T", "K1", "K2"):
            path = OUT / "snapshots" / f"r1_{part}_{stage}.csv"
            audit_indexes[part, stage] = {(b["frame"], b["id"]): b for b in read_snapshot(path)}
    for i, r in enumerate(audit, 2):
        part, turn = r["lat"], r["luot"]
        sched = next(x for x in schedule if x["lat"] == part)
        if r["nguoi_kiem"] != sched["K1" if turn == "2" else "K2"] or r["tac_gia"] != sched["T"]:
            issues.append(f"audit line {i}: vai không khớp lịch")
        key = r["frame"], r["box_id"]
        before = audit_indexes[part, "T" if turn == "2" else "K1"].get(key)
        after = audit_indexes[part, "K1" if turn == "2" else "K2"].get(key)
        if before is None:
            issues.append(f"audit line {i}: ID không có trong snapshot trước kiểm")
            continue
        fields = {"E1": ("yaw",), "E3": ("l", "w", "h"), "E4": ("cls",),
                  "E7": ("x", "y", "z"), "E8": ("occluded",)}.get(r["ma_loi"])
        changed = after is None or (fields and any(before[k] != after[k] for k in fields))
        if r["da_sua"] == "co" and fields and not changed:
            issues.append(f"audit line {i}: da_sua=co nhưng trường {r['ma_loi']} không đổi")
        audit_changes[r["ma_loi"], "changed" if changed else "unchanged"] += 1

    rules = [("R_" + name[5:].upper(), f) for name, f in vars(checks).items()
             if name.startswith("rule_") and callable(f)]
    flags, queue, proposals, costs, populations = [], [], [], {}, {}
    queue_id = 0
    for r in schedule:
        part = r["lat"]
        current = checks.load_snapshot(OUT / "snapshots" / f"r1_{part}_K2.csv")
        populations[part] = [b for frame in current.values() for b in frame]
        drafts = rows(OUT / "snapshots" / f"r1_{part}_K2.csv")
        draft_index = {(b["frame"], b["id"]): b for b in drafts}
        for frame, boxes in sorted(current.items()):
            ctx = checks.Context(points[frame], boxes)
            for b in boxes:
                labels = [(label, code) for label, rule in rules for code in rule(b, ctx)]
                for label, code in labels:
                    flags.append(dict(snapshot=f"r1_{part}_K2.csv", lat=part, frame=frame,
                                      box_id=b["id"], ma_loi=code, luat=label))
                # Audit-derived E8 is a review risk, not an automatically confirmed error.
                e8_risk = any(x["lat"] == part and x["frame"] == frame and x["box_id"] == b["id"]
                              and x["ma_loi"] == "E8" for x in audit)
                semantic = any(x["lat"] == part and x["frame"] == frame and x["box_id"] == b["id"]
                               and x["ma_loi"] in {"E1", "E4"} for x in audit)
                draft = draft_bottom(b, ctx) if any(code == "E2" for _, code in labels) else None
                if draft:
                    draft_index[frame, b["id"]]["z"] = f"{draft['z']:.6f}"
                    proposals.append(dict(lat=part, frame=frame, box_id=b["id"], field="z",
                        before=b["z"], after=draft["z"], status="draft_applied_local_only",
                        evidence=json.dumps(draft, ensure_ascii=False)))
                if not (labels or e8_risk or semantic):
                    continue
                queue_id += 1
                active_codes = sorted({code for _, code in labels} | ({"E8_risk"} if e8_risk else set())
                                      | ({"E1_E4_history"} if semantic else set()))
                priority = "P0" if semantic or any(code == "E6" for _, code in labels) else "P1" if draft or e8_risk else "P2"
                queue.append(dict(review_id=f"RV-{queue_id:04}", priority=priority, lat=part, frame=frame,
                    box_id=b["id"], cls=b["cls"], codes=";".join(active_codes),
                    rules=";".join(label for label, _ in labels), T=r["T"], K1=second[part]["K1"],
                    K2=second[part]["K2"], status="pending_review", action="draft_z" if draft else "inspect_keep_or_edit",
                    evidence=f"points={len(ctx.points_in_box(b))}; range_xy={math.hypot(b['x'], b['y']):.2f}m"))
        draft_path = LOCAL / "candidates" / f"draft_{part}.csv"
        if not draft_path.exists():
            write_csv(draft_path, checks.FIELDS, drafts)
        pre = read_snapshot(OUT / "snapshots" / f"r0_{part}.csv")
        final = read_snapshot(OUT / "snapshots" / f"r1_{part}_K2.csv")
        matched = [m for frame in r["frames"].split() for m in match(
            [b for b in pre if b["frame"] == frame], [b for b in final if b["frame"] == frame])]
        edited = sum(is_edited(iou, p, f) for iou, p, f in matched)
        deleted, added = len(pre) - len(matched), len(final) - len(matched)
        costs[part] = dict(r0=len(pre), r1=len(final), kept=len(matched)-edited, edited=edited,
                           deleted=deleted, added=added, cost=round(.3*deleted+added+.5*edited, 1),
                           in50=len(populations[part]))

    queue.sort(key=lambda r: (r["priority"], r["lat"], r["frame"], r["box_id"]))
    write_csv(OUT / "review_queue.csv", list(queue[0]), queue)
    write_csv(OUT / "flags_current.csv", ("snapshot", "lat", "frame", "box_id", "ma_loi", "luat"), flags)
    write_csv(OUT / "draft_changes.csv", ("lat", "frame", "box_id", "field", "before", "after", "status", "evidence"), proposals)
    sample = provisional_sample(populations, hard)
    write_csv(LOCAL / "qc_sample_preview.csv", ("lat", "frame", "box_id", "class", "dist_m", "hard", "status"),
              [dict(lat=p, frame=b["frame"], box_id=b["id"], **{"class": b["cls"]},
                    dist_m=round(math.hypot(b["x"], b["y"]),2), hard=int(b["frame"] in hard),
                    status="preview_not_checked_not_final_v1") for p, b in sample])
    frame_plan = []
    for r in schedule:
        part = r["lat"]
        # All 30 frames can be pre-screened by AI; five required scan frames are preselected.
        for frame in r["frames"].split():
            frame_plan.append(dict(lat=part, frame=frame, required=int(frame in hard),
                K1=second[part]["K1"], K2=second[part]["K2"], status="not_scanned",
                action="scan_unboxed_regions_E5_camera_and_lidar"))
    write_csv(OUT / "frame_scan_plan.csv", list(frame_plan[0]), frame_plan)
    ref_report = []
    if args.reference_day13:
        ref = rows(args.reference_day13)
        shared = set(b["frame"] for pop in populations.values() for b in pop) & {r["frame"] for r in ref}
        for frame in sorted(shared):
            part = next(p for p, pop in populations.items() if any(b["frame"] == frame for b in pop))
            old = [dict(frame=r["frame"], id=r["idx"], cls=r["label"], x=float(r["x"]),
                    y=float(r["y"]), z=float(r["z"]), l=float(r["length"]), w=float(r["width"]),
                    h=float(r["height"]), yaw=float(r["yaw_rad"])) for r in ref if r["frame"] == frame]
            matched = match(old, [b for b in populations[part] if b["frame"] == frame])
            used = {p["id"] for _, p, _ in matched}
            for iou, p, b in matched:
                ref_report.append(dict(lat=part, frame=frame, old_id=p["id"], current_id=b["id"],
                    old_class=p["cls"], current_class=b["cls"], iou=round(iou, 3),
                    status="class_conflict_review" if p["cls"] != b["cls"] else "matched_reference_only"))
            for p in old:
                if p["id"] not in used:
                    ref_report.append(dict(lat=part, frame=frame, old_id=p["id"], current_id="",
                        old_class=p["cls"], current_class="", iou="", status="missing_candidate_not_confirmed_E5"))
        write_csv(OUT / "reference_day13_comparison.csv",
                  ("lat", "frame", "old_id", "current_id", "old_class", "current_class", "iou", "status"), ref_report)
    write_json(OUT / "automation_manifest.json", dict(source_hashes=hashes, data_manifest_matched_frames=len(points),
        audit_rows=len(audit), audit_issues=issues, audit_changes={f"{a}/{b}": n for (a,b),n in audit_changes.items()},
        costs=costs, current_flags=len(flags), review_cases=len(queue), priorities=dict(Counter(q["priority"] for q in queue)),
        draft_z_changes=len(proposals), qc_preview_boxes=len(sample), qc_preview_hard=sum(b["frame"] in hard for _,b in sample),
        day13_reference_comparisons=len(ref_report),
        day13_reference_status=dict(Counter(r["status"] for r in ref_report)),
        official_round2_completed=False, gold_available=False))
    # Minimal human response file is persistent and never overwritten on re-run.
    response = LOCAL / "human_feedback.csv"
    if not response.exists():
        write_csv(response, ("review_id", "decision", "evidence", "requested_change", "reviewer"), [])
    print(json.dumps(dict(matched_frames=len(points), audit_issues=len(issues), flags=len(flags),
                         queue=len(queue), draft_z=len(proposals), costs=costs), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
