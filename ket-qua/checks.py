"""Flag cuboids for review using a local VF point cloud and a snapshot CSV (Nhom42 · Day 24)."""

import argparse
import csv
import json
import math
from pathlib import Path
import re
import sys

import numpy as np

FIELDS = "frame,id,class,x,y,z,l,w,h,yaw,occluded".split(",")
SIZES = {
    "Car": ((3.8, 5.3), (1.7, 2.1), (1.4, 2.1)),
    "Truck": ((2.0, 16.0), (1.5, 2.6), (0.8, 4.1)),
    "Bus": ((10.0, 18.5), (2.5, 3.1), (3.0, 3.5)),
    "Cyclist": ((1.6, 3.5), (0.5, 1.5), (1.4, 2.0)),
    "Pedestrian": ((0.3, 0.9), (0.3, 0.9), (0.9, 1.95)),
}

# Tighter plausible bounds per class aligned with Day 24 Bảng 4.3 / guideline_v0.md
BANG43_BOUNDS = {
    "Car": ((3.4, 5.3), (1.6, 2.15), (1.35, 2.1)),
    "Truck": ((4.8, 12.0), (1.85, 2.65), (1.80, 3.8)),
    "Bus": ((9.5, 18.0), (2.40, 2.95), (2.90, 3.55)),
    "Cyclist": ((1.5, 2.5), (0.50, 1.10), (1.35, 1.95)),
    "Pedestrian": ((0.35, 0.90), (0.35, 0.90), (1.35, 1.95)),
}


def _box_corners(b):
    """Return 4 BEV corners in counter-clockwise local frame order."""
    c, s = math.cos(b["yaw"]), math.sin(b["yaw"])
    return [(b["x"] + c * u - s * v, b["y"] + s * u + c * v)
            for u, v in ((b["l"] / 2, b["w"] / 2), (-b["l"] / 2, b["w"] / 2),
                         (-b["l"] / 2, -b["w"] / 2), (b["l"] / 2, -b["w"] / 2))]


def _poly_area(poly):
    return abs(sum(x1 * y2 - x2 * y1 for (x1, y1), (x2, y2) in zip(poly, poly[1:] + poly[:1]))) / 2


def _line_cross(p, q, a, b):
    dx, dy, ex, ey = q[0] - p[0], q[1] - p[1], b[0] - a[0], b[1] - a[1]
    det = dx * ey - dy * ex
    if abs(det) < 1e-12:
        return p[0], p[1]
    t = ((a[0] - p[0]) * ey - (a[1] - p[1]) * ex) / det
    return p[0] + t * dx, p[1] + t * dy


def _bev_iou(a, b):
    """Exact 2D rotated-rectangle BEV IoU."""
    if math.hypot(a["x"] - b["x"], a["y"] - b["y"]) > (a["l"] + b["l"]) / 2 + 1:
        return 0.0
    out = _box_corners(a)
    clipper = _box_corners(b)
    for (ax, ay), (bx, by) in zip(clipper, clipper[1:] + clipper[:1]):
        src, out = out, []
        for p, q in zip(src, src[1:] + src[:1]):
            in_q = (bx - ax) * (q[1] - ay) - (by - ay) * (q[0] - ax) >= 0
            in_p = (bx - ax) * (p[1] - ay) - (by - ay) * (p[0] - ax) >= 0
            if in_q:
                if not in_p:
                    out.append(_line_cross(p, q, (ax, ay), (bx, by)))
                out.append(q)
            elif in_p:
                out.append(_line_cross(p, q, (ax, ay), (bx, by)))
        if not out:
            return 0.0
    inter = _poly_area(out)
    union = a["l"] * a["w"] + b["l"] * b["w"] - inter
    return inter / union if union > 0 else 0.0


class Context:
    def __init__(self, points, boxes):
        self.points = points
        self.boxes = boxes

    def signed_footprint(self, box):
        """Return signed longitudinal (u) and lateral (v) coordinates in the box frame."""
        dx = self.points[:, 0] - box["x"]
        dy = self.points[:, 1] - box["y"]
        c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
        return c * dx + s * dy, -s * dx + c * dy

    def footprint(self, box):
        u, v = self.signed_footprint(box)
        return np.abs(u), np.abs(v)

    def points_in_box(self, box):
        u, v = self.footprint(box)
        z = self.points[:, 2]
        return self.points[(u <= box["l"] / 2) & (v <= box["w"] / 2)
                           & (np.abs(z - box["z"]) <= box["h"] / 2)]

    def ground_z(self, box):
        u, v = self.footprint(box)
        l, w = box["l"] / 2, box["w"] / 2
        z = self.points[(u <= l + 4) & (v <= w + 4) & ((u > l) | (v > w)), 2]
        if len(z) < 12:
            return None
        ground = float(np.percentile(z, 5))
        if np.count_nonzero((z >= ground - 0.1) & (z <= ground + 0.15)) < 12:
            return None
        return ground

    def size_range(self, cls):
        return tuple((low * 0.85, high * 1.15) for low, high in SIZES[cls])

    def neighbors(self, box, radius):
        return [other for other in self.boxes if other["id"] != box["id"]
                and math.hypot(other["x"] - box["x"], other["y"] - box["y"]) <= radius]


def rule_day(box, ctx):
    """Starter rule (E2): flag box bottom deviating > 0.30 m from local ground."""
    ground = ctx.ground_z(box)
    bottom = box["z"] - box["h"] / 2
    return ["E2"] if ground is not None and abs(bottom - ground) > 0.3 else []


def rule_size(box, ctx):
    """Starter rule (E3): flag box dimensions outside relaxed SIZES * [0.85, 1.15]."""
    bounds = ctx.size_range(box["cls"])
    return ["E3"] if any(not low <= box[axis] <= high
                          for axis, (low, high) in zip(("l", "w", "h"), bounds)) else []


def rule_pts(box, ctx):
    """Starter rule (E6): flag cuboids containing fewer than 5 LiDAR points."""
    return ["E6"] if len(ctx.points_in_box(box)) < 5 else []


def rule_khuat(box, ctx):
    """Rule E8 (R-NHOM42-01): flag un-marked boxes occluded >= 30% in azimuth by a closer box."""
    if box["occluded"]:
        return []
    d_b = math.hypot(box["x"], box["y"])
    if d_b < 1.0:
        return []
    angs = [math.atan2(cy, cx) for cx, cy in _box_corners(box)]
    ref = math.atan2(box["y"], box["x"])
    rels = [((a - ref + math.pi) % math.tau) - math.pi for a in angs]
    blo, bhi = ref + min(rels), ref + max(rels)
    bw = max(1e-4, bhi - blo)
    bmid_z = box["z"] - box["h"] / 4.0
    covered = []
    for other in ctx.boxes:
        if other["id"] == box["id"]:
            continue
        d_a = math.hypot(other["x"], other["y"])
        if d_a < 1.0 or d_a >= d_b - 0.8 or (other["z"] + other["h"] / 2) < bmid_z:
            continue
        oangs = [math.atan2(cy, cx) for cx, cy in _box_corners(other)]
        oref = math.atan2(other["y"], other["x"])
        orels = [((a - oref + math.pi) % math.tau) - math.pi for a in oangs]
        alo, ahi = oref + min(orels), oref + max(orels)
        for shift in (-math.tau, 0.0, math.tau):
            lo, hi = max(blo, alo + shift), min(bhi, ahi + shift)
            if hi > lo:
                covered.append((lo, hi))
    if not covered:
        return []
    covered.sort()
    merged = [list(covered[0])]
    for start, end in covered[1:]:
        if start <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], end)
        else:
            merged.append([start, end])
    return ["E8"] if sum(e - s for s, e in merged) / bw >= 0.30 else []


def rule_huong(box, ctx):
    """Rule E1 (R-NHOM42-03): flag vehicle heading flipped >= 150 deg against >= 2 same-lane peers."""
    if box["cls"] not in {"Car", "Truck", "Bus"}:
        return []
    c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
    opposite, aligned = 0, 0
    for other in ctx.boxes:
        if other["id"] == box["id"] or other["cls"] not in {"Car", "Truck", "Bus"}:
            continue
        du = abs(c * (other["x"] - box["x"]) + s * (other["y"] - box["y"]))
        dv = abs(-s * (other["x"] - box["x"]) + c * (other["y"] - box["y"]))
        if du <= 28.0 and dv <= 1.8:
            ang = abs(((other["yaw"] - box["yaw"] + math.pi) % math.tau) - math.pi)
            if ang >= math.radians(150):
                opposite += 1
            elif ang <= math.radians(35):
                aligned += 1
    return ["E1"] if opposite >= 2 and aligned == 0 else []


def rule_tam(box, ctx):
    """Rule E7 (R-NHOM42-06): flag BEV overlap (>0.12) or LiDAR lateral/full-span off-center."""
    if any(_bev_iou(box, other) > 0.12 for other in ctx.neighbors(box, box["l"] + 12.0)):
        return ["E7"]
    us, vs = ctx.signed_footprint(box)
    gz = ctx.ground_z(box)
    floor_z = (gz + 0.25) if gz is not None else (box["z"] - box["h"] / 2 + 0.20)
    mask = ((np.abs(us) <= box["l"] / 2) & (np.abs(vs) <= box["w"] / 2)
            & (ctx.points[:, 2] >= floor_z) & (ctx.points[:, 2] <= box["z"] + box["h"] / 2 + 0.2))
    if np.count_nonzero(mask) < 12:
        return []
    uo, vo = us[mask], vs[mask]
    mid_u = (float(np.percentile(uo, 2)) + float(np.percentile(uo, 98))) / 2.0
    mid_v = (float(np.percentile(vo, 2)) + float(np.percentile(vo, 98))) / 2.0
    span_u = float(np.percentile(uo, 98)) - float(np.percentile(uo, 2))
    if abs(mid_v) > max(0.45, box["w"] * 0.30) or (span_u >= box["l"] * 0.65 and abs(mid_u) > 0.45):
        return ["E7"]
    return []


def rule_kichthuoc_b43(box, ctx):
    """Rule E3 (R-NHOM42-06): flag dimensions outside tighter Bảng 4.3 limits."""
    bounds = BANG43_BOUNDS[box["cls"]]
    return ["E3"] if any(not (low - 1e-4) <= box[axis] <= (high + 1e-4)
                          for axis, (low, high) in zip(("l", "w", "h"), bounds)) else []


def rule_ma_canh_quan(box, ctx):
    """Rule E6 (R-NHOM42-08): flag non-empty ghosts (ego chassis, high sky float, overhead canopy, continuous hedge)."""
    d = math.hypot(box["x"], box["y"])
    if d < 3.6 and abs(box["x"]) < 1.5:
        return ["E6"]
    gz = ctx.ground_z(box)
    bot = box["z"] - box["h"] / 2
    top = box["z"] + box["h"] / 2
    if box["z"] > 0.45 or (gz is not None and (bot - gz) > 0.78):
        return ["E6"]
    u, v = ctx.footprint(box)
    z = ctx.points[:, 2]
    above = int(np.count_nonzero((u <= box["l"] * 0.35) & (v <= box["w"] * 0.35)
                                 & (z > top + 0.45) & (z <= top + 4.0)))
    if above >= 24:
        return ["E6"]
    neigh_close = any(math.hypot(o["x"] - box["x"], o["y"] - box["y"]) < (box["l"] / 2 + o["l"] / 2 + 3.5)
                      for o in ctx.boxes if o["id"] != box["id"])
    floor_h = (gz + 0.35) if gz is not None else (bot + 0.30)
    non_ego = (ctx.points[:, 0] ** 2 + ctx.points[:, 1] ** 2) >= (3.5 ** 2)
    ext_u = int(np.count_nonzero(non_ego & (u > box["l"] / 2 + 0.4) & (u <= box["l"] / 2 + 3.2)
                                 & (v <= box["w"] * 0.32) & (z >= floor_h) & (z <= top)))
    if ext_u >= 40 and not neigh_close and box["cls"] != "Bus":
        return ["E6"]
    return []


def load_snapshot(path):
    boxes = {}
    seen = set()
    with path.open(newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        if not set(FIELDS) <= set(reader.fieldnames or ()):
            raise ValueError(f"{path}: thiếu cột snapshot")
        for row in reader:
            f, ident = row["frame"], row["id"]
            key = f, ident
            box = {k: float(row[k]) for k in ("x", "y", "z", "l", "w", "h", "yaw")}
            if (key in seen or not ident or row["class"] not in SIZES
                    or not all(map(math.isfinite, box.values()))
                    or min(box["l"], box["w"], box["h"]) <= 0
                    or row["occluded"] not in {"0", "1"}):
                raise ValueError(f"{path}:{reader.line_num}: hộp không hợp lệ hoặc trùng ID")
            seen.add(key)
            if math.hypot(box["x"], box["y"]) <= 50:
                boxes.setdefault(f, []).append(dict(box, frame=f, id=ident, cls=row["class"],
                                                    occluded=row["occluded"] == "1"))
    return boxes


def load_points(data_dir, frame):
    match = re.fullmatch(r"s(\d{2})f(\d{2})", frame)
    if match is None:
        raise ValueError(f"Frame không hợp lệ: {frame}")
    seq, idx = match.groups()
    files = sorted((data_dir / f"sequence_{seq}" / "lidar").glob("*.bin"))
    if int(idx) >= len(files):
        raise ValueError(f"Không tìm thấy BIN VF cho {frame}")
    path = files[int(idx)]
    if not path.stat().st_size or path.stat().st_size % 16:
        raise ValueError(f"{path}: kích thước BIN không hợp lệ")
    return np.fromfile(path, dtype="<f4").reshape(-1, 4)


def compare_flags(flags, boxes, audit):
    comparable = {(f, row["id"]) for f, rows in boxes.items() for row in rows}
    with audit.open(newline="", encoding="utf-8-sig") as handle:
        rows = csv.DictReader(handle)
        if not {"frame", "box_id", "ma_loi"} <= set(rows.fieldnames or ()):
            raise ValueError("Nhật ký thiếu frame, box_id hoặc ma_loi")
        keys = {(r["frame"], r["box_id"], r["ma_loi"]) for r in rows if r["ma_loi"]}
    observed = {key for key in keys if key[:2] in comparable}
    raised = {(f, ident, code) for f, ident, code, _ in flags}
    hits = len(observed & raised)
    return {"khop": hits, "audit_so_duoc": len(observed), "audit_ngoai_mau": len(keys - observed),
            "co_duy_nhat": len(raised), "recall": hits / len(observed) if observed else None,
            "precision": hits / len(raised) if raised else None}


def write_flags(handle, flags):
    writer = csv.writer(handle, lineterminator="\n")
    writer.writerow(("frame", "box_id", "ma_loi", "luat"))
    writer.writerows(flags)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("snapshot", type=Path)
    parser.add_argument("--data-vf", type=Path, required=True)
    parser.add_argument("--audit", type=Path,
                        help="Chỉ để thử nhanh trên MỘT snapshot chưa sửa. Recall/precision cho báo cáo: "
                             "dùng scripts/script_eval.py (chạy trên snapshot T và K1, không phải K2)")
    parser.add_argument("--out", type=Path, help="Ghi cờ CSV UTF-8 trực tiếp vào tệp")
    args = parser.parse_args()
    rules = [(f"R_{name[5:].upper()}", rule) for name, rule in globals().items()
             if name.startswith("rule_") and callable(rule)]
    try:
        boxes = load_snapshot(args.snapshot)
        flags = []
        for frame, rows in boxes.items():
            ctx = Context(load_points(args.data_vf, frame), rows)
            for box in rows:
                for label, rule in rules:
                    flags.extend((frame, box["id"], code, label) for code in rule(box, ctx))
        summary = {"cuboid": sum(map(len, boxes.values())), "co": len(flags)}
        if args.audit:
            summary.update(compare_flags(flags, boxes, args.audit))
    except (OSError, ValueError) as exc:
        parser.exit(2, f"{exc}\n")
    if args.out:
        with args.out.open("w", encoding="utf-8", newline="") as handle:
            write_flags(handle, flags)
    else:
        write_flags(sys.stdout, flags)
    print(json.dumps(summary, ensure_ascii=False), file=sys.stderr)


if __name__ == "__main__":
    main()
