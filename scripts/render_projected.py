"""Render existing snapshot cuboids on the seven calibrated local cameras."""
import argparse
import csv
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
DAY14 = ROOT.parent / 'K5-L23-Day14-NguyenHaiDang-2A202603190-PointPillars-Prelabel'
sys.path.insert(0, str(DAY14))
from scripts import vf_qa

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--data-vf', type=Path, required=True)
    ap.add_argument('--draft', action='store_true', help='Render local candidates; temporary ids are shown as 999999')
    args = ap.parse_args()
    dest = ROOT / 'local' / 'automation' / ('projected_draft' if args.draft else 'projected')
    dest.mkdir(parents=True, exist_ok=True)
    with (ROOT / 'ket-qua' / 'schedule.csv').open(encoding='utf-8-sig', newline='') as f:
        schedule = list(csv.DictReader(f))
    calibs = {}
    for part in schedule:
        source = (ROOT / 'local' / 'automation' / 'candidates' / f"draft_{part['lat']}.csv") if args.draft else (ROOT / 'ket-qua' / 'snapshots' / f"r1_{part['lat']}_K2.csv")
        with source.open(encoding='utf-8-sig', newline='') as f:
            labels = list(csv.DictReader(f))
        for name in part['frames'].split():
            seq, idx = name[1:3], int(name[-2:])
            directory = args.data_vf / f'sequence_{seq}'
            if seq not in calibs:
                calibs[seq] = vf_qa.load_calib(directory)
            lidar = sorted((directory / 'lidar').glob('*.bin'))[idx]
            cameras = [(p.name, p / f'{lidar.stem}.jpg') for p in sorted((directory / 'cameras').iterdir()) if p.is_dir()]
            boxes = [dict(idx=int(r['id']) if r['id'].isdigit() else 999999, label=r['class'], x=float(r['x']), y=float(r['y']),
                          z=float(r['z']), length=float(r['l']), width=float(r['w']),
                          height=float(r['h']), yaw=float(r['yaw'])) for r in labels if r['frame']==name]
            sheet, seen = vf_qa.render_frame(dict(name=name, lidar=lidar, cameras=cameras), boxes, calibs[seq])
            sheet.save(dest / f'{part["lat"]}_{name}.jpg', quality=92)
            print(f'{name}: {len(boxes)} boxes, {len(seen)} project to a camera')

if __name__ == '__main__':
    main()
