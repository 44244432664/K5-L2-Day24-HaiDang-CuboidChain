"""Save/export real CVAT AI-assisted round-2 stages, preserving source snapshots.

Only confirmed missing Bus is added at K1. Other flags remain pending. Human
responsibility follows schedule; ghi_chu explicitly attributes execution to AI.
"""
import argparse
import csv
import json
from pathlib import Path
import subprocess
import sys
from cvat_sdk import make_client,models

ROOT=Path(__file__).resolve().parents[1]
FIELDS='frame,id,class,x,y,z,l,w,h,yaw,occluded'.split(',')
def read(p):
    with p.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def write(p,data,fields):
    with p.open('x',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,fields,lineterminator='\n');w.writeheader();w.writerows(data)
def export(task,path):
    frames=[Path(f.name).stem.removesuffix('_pcd') for f in task.get_meta().frames]
    labels={l.id:l.name for l in task.get_labels()};rows=[]
    for s in task.get_annotations().shapes:
        p=s.points
        rows.append(dict(frame=frames[s.frame],id=s.id,**{'class':labels[s.label_id]},
            x=p[0],y=p[1],z=p[2],l=p[6],w=p[7],h=p[8],yaw=p[5],occluded=int(s.occluded)))
    write(path,sorted(rows,key=lambda r:(r['frame'],r['id'])),FIELDS)

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--user',required=True);ap.add_argument('--data-vf',type=Path,required=True);args=ap.parse_args()
    password=sys.stdin.readline().strip()
    if not password:raise ValueError('Missing login input')
    receipts=json.loads((ROOT/'local/automation/restore/tasks.json').read_text(encoding='utf-8'))
    schedule={r['lat']:r for r in read(ROOT/'ket-qua/schedule_r2.csv')}
    audits=[];gates=[]
    with make_client('http://localhost:8080',credentials=(args.user,password)) as client:
        # Each part must start from a real restored task; never manufacture stages by file copies.
        for r in receipts:
            part=r['lat'];task=client.tasks.retrieve(r['task_id'])
            for stage in ['T','K1','K2']:
                existing=ROOT/f'ket-qua/snapshots/r2_{part}_{stage}.csv'
                if existing.exists():
                    values=read(ROOT/f'ket-qua/flags_r2_{part}_{stage}.csv')
                    gates.append(dict(lat=part,stage=stage,task_id=task.id,snapshot=existing.name,flags=len(values),
                        status='AI_gate_complete_pending_visual_adjudication',reason='Previously saved stage preserved on resume; flags pending visual adjudication.'))
                    continue
                if stage=='K1' and part=='L4':
                    source=next(x for x in read(ROOT/'local/automation/candidates/draft_L4.csv') if x['id'].startswith('draft_day13'))
                    frames={Path(f.name).stem.removesuffix('_pcd'):i for i,f in enumerate(task.get_meta().frames)}
                    labels={l.name:l.id for l in task.get_labels()}
                    points=[float(source[k]) for k in ['x','y','z']]+[0.,0.,float(source['yaw'])]+[float(source[k]) for k in ['l','w','h']]+[0.]*7
                    # Bus is partly occluded by a sedan in cam09 and SUV in cam05.
                    shape=models.LabeledShapeRequest(type='cuboid',frame=frames[source['frame']],label_id=labels['Bus'],points=points,occluded=True)
                    client.api_client.tasks_api.partial_update_annotations(action='create',id=task.id,patched_labeled_data_request=models.PatchedLabeledDataRequest(shapes=[shape]))
                    audits.append(dict(round=2,lat=part,frame=source['frame'],box_id='',**{'class':'Bus'},
                        tac_gia=schedule[part]['T'],nguoi_kiem=schedule[part]['K1'],luot=2,ma_loi='E5',muc='nang',da_sua='co',nguon_loi='PL',
                        ghi_chu='AI K1: Bus omitted since r0 (no BEV overlap >0.15); Day13 cuboid + calibrated cam05/cam09 + YOLO26s bus confidence 0.750. Added at 20.77m; occluded by sedan/SUV. Geometry inherited from learner reference, human recheck pending. Reviewer field denotes assigned role, not human execution.',co_bi_script_co='khong'))
                path=ROOT/f'ket-qua/snapshots/r2_{part}_{stage}.csv';export(task,path)
                flags=ROOT/f'ket-qua/flags_r2_{part}_{stage}.csv'
                subprocess.run([sys.executable,'-X','utf8',str(ROOT/'ket-qua/checks.py'),str(path),'--data-vf',str(args.data_vf),'--out',str(flags)],check=True)
                values=read(flags)
                gates.append(dict(lat=part,stage=stage,task_id=task.id,snapshot=path.name,flags=len(values),
                    status='AI_gate_complete_pending_visual_adjudication',reason='Flags retained for review; no blanket geometric/class/occlusion correction. Same rule audit at T/K1/K2 is self-check, not independent human inspection.'))
                print(f'{part}/{stage}: exported {path.name}; flags={len(values)}',flush=True)
            receipt=ROOT/'local/automation/restore'/f'round2_{part}_receipt.csv'
            if not receipt.exists():write(receipt,[g for g in gates if g['lat']==part],list(gates[0]))
    header='round,lat,frame,box_id,class,tac_gia,nguoi_kiem,luot,ma_loi,muc,da_sua,nguon_loi,ghi_chu,co_bi_script_co'.split(',')
    write(ROOT/'ket-qua/audit_log_r2.csv',audits,header)
    write(ROOT/'ket-qua/qc_gate_r2.csv',gates,list(gates[0]))

if __name__=='__main__':main()
