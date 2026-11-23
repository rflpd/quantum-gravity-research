"""Consolidate conditional numerical status without deleting historical failures."""
from collections import Counter
import hashlib
import json
from pathlib import Path


def main():
    root=Path(__file__).resolve().parents[1]
    derived=root/'data/derived'
    references={}

    def read(relative):
        path=derived/relative
        payload=path.read_bytes()
        references[str(path.relative_to(root))]=hashlib.sha256(payload).hexdigest()
        return json.loads(payload)

    sample=read('sparc-local-sample-v1/sample.json')
    read('sparc-angle-crossaudit-v1/summary.json')
    angle_repairs=read('sparc-angle-repair-v1/results.json')['galaxies']
    stellar_repairs=read('sparc-stellar-crosscheck-v1/results.json')['galaxies']
    repairs={r['galaxy']:'physical_angle_repair' for r in angle_repairs if r['refined_gate']}
    repairs.update({r['galaxy']:'adaptive_stellar_crosscheck' for r in stellar_repairs if r['passed']})
    rows=[]
    for member in sample['membership']:
        name=member['galaxy']
        original=read('sparc-full-baseline-v1/'+name+'.json')
        row=dict(galaxy=name,points=member['retained_rows'],original_status=original['status'])
        if row['points']==0:
            row['current_status']='no_selected_points'
        elif original['numerical_qualified']:
            cross=read('sparc-angle-crossaudit-v1/'+name+'.json')
            row.update(current_status='cross_confirmed' if cross['status']=='pass' else 'cross_unresolved',
                       cross_difference=cross.get('cross_difference'))
        elif name in repairs:
            row.update(current_status='later_repair_passed',repair=repairs[name])
        else:
            diagnostic=read('sparc-failure-axes-v1/'+name+'.json')
            row['current_status']='refined_policy_pending' if diagnostic['refinement_gate'] else 'unresolved_stellar'
        rows.append(row)
    result=dict(scope='Conditional numerical checks only; not physical validation or independent confirmation',
                total=len(rows),points=sum(r['points'] for r in rows),
                counts=dict(Counter(r['current_status'] for r in rows)),
                point_counts={s:sum(r['points'] for r in rows if r['current_status']==s)
                              for s in sorted({r['current_status'] for r in rows})},
                source_hashes=references,membership=rows)
    assert len({r['galaxy'] for r in rows})==len(sample['membership'])
    out=derived/'sparc-status-ledger-v1'
    out.mkdir(exist_ok=False)
    (out/'ledger.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k not in ('source_hashes','membership')},indent=2))


if __name__=='__main__':
    main()
