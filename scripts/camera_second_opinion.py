"""Local Docker YOLO camera evidence for selected QC candidates, never Ground Truth."""
import argparse
import base64
import concurrent.futures
import csv
import json
from pathlib import Path
import sys
import urllib.request

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT.parent/'K5-L23-Day14-NguyenHaiDang-2A202603190-PointPillars-Prelabel'))
from scripts import vf_qa

def read(p):
    with p.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--data-vf',required=True,type=Path)
    ap.add_argument('--url',default='http://localhost:50871');args=ap.parse_args()
    out=ROOT/'local/automation/camera_models';out.mkdir(parents=True,exist_ok=True)
    tasks=[];calibs={}
    for s in read(ROOT/'ket-qua/schedule.csv'):
        for frame in s['frames'].split():
            seq,idx=frame[1:3],int(frame[-2:]);directory=args.data_vf/f'sequence_{seq}'
            calibs[seq]=vf_qa.load_calib(directory)
            stamp=sorted((directory/'lidar').glob('*.bin'))[idx].stem
            for camera in sorted((directory/'cameras').iterdir()):
                if camera.is_dir():tasks.append((frame,camera.name,camera/f'{stamp}.jpg'))
    def detect(t):
        frame,cam,p=t;cache=out/f'{frame}_{cam}.json'
        if cache.exists():return json.loads(cache.read_text(encoding='utf-8'))
        req=urllib.request.Request(args.url,data=json.dumps({'image':base64.b64encode(p.read_bytes()).decode(),'threshold':.25}).encode(),headers={'Content-Type':'application/json'})
        with urllib.request.urlopen(req,timeout=120) as r:data=json.loads(r.read())
        if not isinstance(data,list):raise ValueError('Unexpected model result')
        cache.write_text(json.dumps(data),encoding='utf-8');return data
    detections={}
    with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:
        for i,(t,result) in enumerate(zip(tasks,pool.map(detect,tasks)),1):
            detections[t[0],t[1]]=result
            if i%14==0:print(f'camera inference {i}/{len(tasks)}',flush=True)
    boxes={}
    for i in range(1,6):
        for r in read(ROOT/f'local/automation/candidates/draft_L{i}.csv'):
            boxes[r['frame'],r['id']]=r
    result=[]
    label_map={'car':'Car','truck':'Truck','bus':'Bus','person':'Pedestrian','motorcycle':'Cyclist','bicycle':'Cyclist'}
    for q in read(ROOT/'ket-qua/qc_candidates_400.csv'):
        b=boxes[q['frame'],q['box_id']]
        box=dict(x=float(b['x']),y=float(b['y']),z=float(b['z']),length=float(b['l']),width=float(b['w']),height=float(b['h']),yaw=float(b['yaw']))
        supporting=[];conflicting=[]
        for cam,calib in calibs[q['frame'][1:3]].items():
            pieces=vf_qa.project_box(box,calib)
            if not pieces:continue
            uv=[p for piece in pieces for p in piece]
            width,height=calib['size'];a=[max(0,min(p[0] for p in uv)),max(0,min(p[1] for p in uv)),min(width,max(p[0] for p in uv)),min(height,max(p[1] for p in uv))]
            if a[2]<=a[0] or a[3]<=a[1]:continue
            for det in detections.get((q['frame'],cam),[]):
                if det['label'] not in label_map:continue
                d=det['points'];inter=max(0,min(a[2],d[2])-max(a[0],d[0]))*max(0,min(a[3],d[3])-max(a[1],d[1]))
                da=(d[2]-d[0])*(d[3]-d[1]);aa=(a[2]-a[0])*(a[3]-a[1]);iou=inter/(aa+da-inter) if aa+da>inter else 0
                if iou<.25:continue
                entry={'cam':cam,'label':det['label'],'confidence':float(det['confidence']),'iou':round(iou,3)}
                (supporting if label_map[det['label']]==q['cls'] else conflicting).append(entry)
        # A class conflict, partial view or no match never triggers automatic deletion/relabel.
        status='model_supports_existing_class' if supporting and not conflicting else 'mixed_class_evidence' if supporting else 'class_conflict_candidate' if conflicting else 'no_matching_2d_detection'
        result.append(dict(review_id=q['review_id'],lat=q['lat'],frame=q['frame'],box_id=q['box_id'],cls=q['cls'],
            qc_reviewer=q['qc_reviewer'],model='Docker YOLO26s',status=status,
            support=json.dumps(supporting),conflicts=json.dumps(conflicting),geometry_verified='no',occlusion_verified='no'))
    with (ROOT/'ket-qua/camera_second_opinion.csv').open('w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,list(result[0]));w.writeheader();w.writerows(result)
    from collections import Counter
    print(dict(Counter(r['status'] for r in result)),flush=True)

if __name__=='__main__':main()
