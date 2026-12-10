"""Select 400 provisional QC candidates, including the unmatched reference bus.

Ranking is risk-based, not a claim that excluded objects are correct. The separate
QC5 random sample must still be drawn from the frozen final r2 K2 population.
"""
import csv
import hashlib
import math
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'ket-qua'

def read(name):
    with (OUT / name).open(encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))

def write(name, data, fields):
    with (OUT / name).open('w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, fieldnames=fields, lineterminator='\n')
        w.writeheader(); w.writerows(data)

def main():
    rows = read('review_queue.csv')
    schedule = {x['lat']: x for x in read('schedule_r2.csv')}
    refs = {(r['frame'], r['current_id']) for r in read('reference_day13_comparison.csv')
            if r['status'] == 'class_conflict_review'}
    forced = {('s04f38','6933'), *refs}
    hard = {r['frame'] for r in read('frame_difficulty.csv') if r['selected_for_review']=='1'}
    selected, held = [], []
    for part in sorted(schedule):
        group = [r for r in rows if r['lat'] == part]
        def rank(r):
            codes=set(r['codes'].split(';'))
            points=int(r['evidence'].split('points=')[1].split(';')[0])
            dist=float(r['evidence'].split('range_xy=')[1].rstrip('m'))
            critical = (r['frame'],r['box_id']) in forced
            # Preserve P0 and reference disagreements, then multi-signal/occlusion
            # and rare-class/hard-frame coverage; CENTER alone is a weak flag.
            score = (20000*(codes != {'E7'}) + 10000*critical + 5000*(r['priority']=='P0') +
                     1000*('E8_risk' in codes) + 4000*('E2' in codes) +
                     4000*('E1' in codes) + 400*(r['cls']!='Car') +
                     200*(r['frame'] in hard) + 100*(dist<=30) + min(points,99))
            tie=hashlib.sha256(('day24-qc-seed42:'+r['review_id']).encode()).hexdigest()
            return (-score,tie)
        ordered=sorted(group,key=rank)
        # L2 has 81 candidates with signals beyond CENTER alone. Allocate one
        # extra to L2, taking a low-signal E7 slot from L1; reserve L4's bus slot.
        cap = {'L1': 79, 'L2': 81, 'L4': 79}.get(part, 80)
        for index,r in enumerate(ordered):
            d=dict(r)
            d.update(qc_reviewer=schedule[part]['K1'], second_reviewer=schedule[part]['K2'],
                     filter_reason=('reference_disagreement' if (r['frame'],r['box_id']) in refs else
                                    'critical_case' if (r['frame'],r['box_id']) in forced else
                                    'P0_risk' if r['priority']=='P0' else
                                    'ranked_risk_coverage'),
                     selection_state='selected' if index<cap else 'deferred_not_cleared')
            (selected if index<cap else held).append(d)
    # An object missing a box cannot appear in the original box queue.
    s=schedule['L4']
    bus={k:'' for k in rows[0]}
    bus.update(review_id='RV-REF-BUS',priority='P0',lat='L4',frame='s05f42',
               box_id='draft_day13_s05f42_3',cls='Bus',codes='E5_candidate',rules='Day13_reference',
               T=s['T'],K1=s['K1'],K2=s['K2'],status='pending_review',action='verify_add_bus',
               evidence='20.77m; 931 points in reference cuboid; projected onto bus cam05/cam09',
               qc_reviewer=s['K1'],second_reviewer=s['K2'],filter_reason='unmatched_reference_bus',
               selection_state='selected')
    selected.append(bus)
    fields=list(rows[0])+['qc_reviewer','second_reviewer','filter_reason','selection_state']
    selected.sort(key=lambda r:(r['qc_reviewer'],r['lat'],r['frame'],r['review_id']))
    held.sort(key=lambda r:(r['lat'],r['frame'],r['review_id']))
    write('qc_candidates_400.csv',selected,fields)
    write('qc_candidates_deferred.csv',held,fields)
    assert len(selected)<=400 and len(selected)+len(held)==len(rows)+1
    assert len({r['review_id'] for r in selected+held})==len(rows)+1
    assert all(r['qc_reviewer'] != r['T'] and r['second_reviewer'] != r['T'] for r in selected)
    assert all((r['frame'],r['box_id']) in {(x['frame'],x['box_id']) for x in selected} for r in rows if r['priority']=='P0')
    print('selected',len(selected),'deferred',len(held),'by reviewer',dict(Counter(r['qc_reviewer'] for r in selected)))
    print('selected risk',dict(Counter(r['priority'] for r in selected)))

if __name__=='__main__':
    main()
