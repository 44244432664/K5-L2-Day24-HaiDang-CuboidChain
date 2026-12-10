"""Restore r1 K2 onto new Day24 CVAT tasks; preserve source IDs in a mapping.

Password is read from stdin, never written to a file or report. Existing named
tasks are read and mapped, never overwritten. Run using Day14's SDK environment.
"""
import argparse
import csv
import json
from pathlib import Path
import sys

ROOT=Path(__file__).resolve().parents[1]
DAY14=ROOT.parent/'K5-L23-Day14-NguyenHaiDang-2A202603190-PointPillars-Prelabel'
sys.path.insert(0,str(DAY14))
from scripts import vf_cvat, vf_d14
from cvat_sdk import make_client, models
from cvat_sdk.core.proxies.tasks import ResourceType

def read(p):
    with p.open(encoding='utf-8-sig',newline='') as f: return list(csv.DictReader(f))

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--data-vf',required=True,type=Path)
    ap.add_argument('--user',required=True);args=ap.parse_args()
    print('Waiting for CVAT password on stdin',flush=True)
    password=sys.stdin.readline().strip()
    if not password: raise ValueError('No password supplied')
    local=ROOT/'local/automation/restore';local.mkdir(parents=True,exist_ok=True)
    receipts=[];mapping=[]
    with make_client('http://localhost:8080',credentials=(args.user,password)) as client:
        for s in read(ROOT/'ket-qua/schedule.csv'):
            part=s['lat'];name=f'DAY24-NHOM42-{part}-RESTORED-R1'
            source=read(ROOT/'ket-qua/snapshots'/f'r1_{part}_K2.csv')
            matches=vf_cvat.find_tasks(client,name)
            if len(matches)>1: raise ValueError('Duplicate restored task name')
            created=False
            if matches:
                task=matches[0]
            else:
                bundle=local/f'{part}.zip'
                frame_rows=vf_d14.frame_rows(args.data_vf,s['frames'].split())
                vf_cvat.build_bundle(frame_rows,bundle)
                spec={'name':name,'segment_size':6,'labels':[{'name':c,'type':'cuboid'} for c in ['Car','Truck','Bus','Pedestrian','Cyclist']]}
                task=client.tasks.create_from_data(spec=spec,resource_type=ResourceType.LOCAL,resources=[str(bundle)],
                    data_params={'image_quality':90,'sorting_method':'lexicographical'})
                labels={l.name:l.id for l in task.get_labels()}
                frames={Path(f.name).stem.removesuffix('_pcd'):i for i,f in enumerate(task.get_meta().frames)}
                shapes=[]
                for r in source:
                    vals=[float(r[k]) for k in ['x','y','z']]+[0.,0.,float(r['yaw'])]+[float(r[k]) for k in ['l','w','h']]+[0.]*7
                    shapes.append(models.LabeledShapeRequest(type='cuboid',frame=frames[r['frame']],label_id=labels[r['class']],points=vals,occluded=r['occluded']=='1'))
                task.update_annotations(models.PatchedLabeledDataRequest(shapes=shapes))
                created=True
            annotation=task.get_annotations()
            if len(annotation.shapes)!=len(source): raise ValueError(f'{part}: server annotations have changed; stopping')
            frames=[Path(f.name).stem.removesuffix('_pcd') for f in task.get_meta().frames]
            for r in source:
                candidates=[b for b in annotation.shapes if frames[b.frame]==r['frame'] and all(abs(b.points[i]-float(r[k]))<1e-5 for i,k in [(0,'x'),(1,'y'),(2,'z'),(5,'yaw'),(6,'l'),(7,'w'),(8,'h')])]
                if len(candidates)!=1: raise ValueError(f'{part}: ambiguous mapping {r["id"]}')
                mapping.append(dict(lat=part,frame=r['frame'],source_id=r['id'],task_id=task.id,server_id=candidates[0].id))
            receipts.append(dict(lat=part,task_id=task.id,source_task=int(part[1:])+56,boxes=len(source),created=created))
            (local/'tasks.json').write_text(json.dumps(receipts,indent=2),encoding='utf-8')
            with (local/'id_mapping.csv').open('w',encoding='utf-8',newline='') as f:
                w=csv.DictWriter(f,list(mapping[0]));w.writeheader();w.writerows(mapping)
            print(f'{part}: task {task.id}, {len(source)} boxes mapped',flush=True)

if __name__=='__main__': main()
