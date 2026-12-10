"""Build local-only camera contact sheets and BEV maps from existing labels."""
import argparse
import csv
import html
from pathlib import Path
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parent))
from prepare_review import ROOT, OUT, LOCAL, rows, load_checks
from prelabel import corners


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data-vf", required=True, type=Path)
    args = parser.parse_args()
    dest = LOCAL / "views"
    dest.mkdir(parents=True, exist_ok=True)
    checks = load_checks()
    queue = rows(OUT / "review_queue.csv")
    cards = []
    for part in rows(OUT / "schedule.csv"):
        boxes = checks.load_snapshot(OUT / "snapshots" / f"r1_{part['lat']}_K2.csv")
        for frame in part["frames"].split():
            seq, idx = frame[1:3], int(frame[-2:])
            sequence = args.data_vf / f"sequence_{seq}"
            bins = sorted((sequence / "lidar").glob("*.bin"))
            camera_files = []
            for camera in sorted((sequence / "cameras").iterdir()):
                if camera.is_dir():
                    # Exact timestamp matching, not an unverified camera index.
                    camera_files.append((camera.name, camera / f"{bins[idx].stem}.jpg"))
            sheet = Image.new("RGB", (1280, 4 * 366), "#202532")
            draw = ImageDraw.Draw(sheet)
            for i, (name, path) in enumerate(camera_files):
                with Image.open(path) as im:
                    thumb = im.convert("RGB")
                    thumb.thumbnail((640, 340))
                    x, y = (i % 2) * 640, (i // 2) * 366
                    sheet.paste(thumb, (x, y + 24))
                    draw.text((x + 8, y + 5), f"{frame} {name} (no projected overlay)", fill="white")
            sheet.save(dest / f"{frame}_cameras.jpg", quality=88)
            pts = checks.load_points(args.data_vf, frame)
            pts = pts[(abs(pts[:, 0]) < 52) & (abs(pts[:, 1]) < 52)]
            fig, ax = plt.subplots(figsize=(11, 11))
            ax.scatter(pts[::2, 0], pts[::2, 1], s=.4, c=pts[::2, 2], cmap="gray", vmin=-2, vmax=2)
            urgent = {r["box_id"] for r in queue if r["frame"] == frame and r["priority"] == "P0"}
            for box in boxes.get(frame, []):
                poly = corners(box)
                xs, ys = zip(*poly, poly[0])
                color = "red" if box["id"] in urgent else "royalblue"
                ax.plot(xs, ys, color=color, lw=.8)
                ax.text(box["x"], box["y"], box["id"], fontsize=5, color=color)
            ax.set(xlim=(-52, 52), ylim=(-52, 52), xlabel="LiDAR x (m)", ylabel="LiDAR y (m)",
                   title=f"{part['lat']} {frame} r1 K2 | red=P0 review, blue=other | not certified")
            ax.set_aspect("equal")
            fig.savefig(dest / f"{frame}_bev.png", dpi=130)
            plt.close(fig)
            cases = [r for r in queue if r["frame"] == frame]
            table = "".join(f"<tr><td>{r['review_id']}</td><td>{r['priority']}</td><td>{r['box_id']}</td>"
                            f"<td>{html.escape(r['codes'])}</td><td>{html.escape(r['evidence'])}</td></tr>" for r in cases)
            cards.append(f'<details><summary>{part["lat"]} {frame}: {len(cases)} candidates</summary>'
                         f'<a href="views/{frame}_bev.png"><img loading="lazy" src="views/{frame}_bev.png"></a>'
                         f'<a href="views/{frame}_cameras.jpg"><img loading="lazy" src="views/{frame}_cameras.jpg"></a>'
                         f'<table><tr><th>Review ID</th><th>Priority</th><th>Box</th><th>Risk</th><th>Evidence</th></tr>{table}</table></details>')
    (LOCAL / "review.html").write_text('<!doctype html><meta charset="utf-8"><title>Day24 local review</title>'
        '<style>body{font:16px system-ui;margin:24px;max-width:1600px}summary{padding:12px;cursor:pointer}'
        'img{max-width:49%;vertical-align:top}td,th{padding:6px;border:1px solid #ccc}table{border-collapse:collapse}</style>'
        '<h1>Day24 local review</h1><p>Existing r1 K2 labels. Flags are candidates, not verified errors. '
        'Camera sheets have no projection overlay. Compare exact frame/object in CVAT before geometry/class approval. '
        'Reply with review ID + keep/edit/pending + view/evidence. All VF imagery stays local.</p>' + ''.join(cards), encoding="utf-8")
    print(f"Rendered {len(cards)} frames to local/automation/review.html")


if __name__ == "__main__":
    main()
