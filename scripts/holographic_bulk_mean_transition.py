#!/usr/bin/env python3
from concurrent.futures import ProcessPoolExecutor
import multiprocessing
import time
from pathlib import Path
import numpy as np
from holographic_bulk_mean_resolution import case,sha
from holographic_bulk_mean_window import inputs
from holographic_bulk_regulated_coincidence_refined import RefinedPreparation
from holographic_json_records import write

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'data/derived/holographic-bulk-mean-transition-v1'


def main():
    start=time.monotonic(); before=inputs()
    for n in ('scripts/holographic_bulk_mean_transition.py','scripts/holographic_bulk_mean_resolution.py',
              'docs/holographic_bulk_mean_transition_protocol_20261024.md'):
        before[n]=sha(ROOT/n)
    OUT.mkdir(parents=True,exist_ok=False)
    point=(.015,0.,-.1875)
    calc=RefinedPreparation(source=8,order=24,radial_order=36,transition=64)
    calc.weights[len(calc.weights)//2:]=0
    tensor=calc.stress(*point)[0]
    reference=[float(tensor[1,1]),float(tensor[1,2]),float(tensor[2,2])]
    tasks=[(L,hy,point,reference) for L in (32,48) for hy in (1/32,1/64,1/128)]
    with ProcessPoolExecutor(max_workers=6,mp_context=multiprocessing.get_context('fork')) as pool:
        rows=list(pool.map(case,tasks))
    qualifies=[hy for hy in (1/32,1/64,1/128) if max(r['error'] for r in rows if r['mesh_y']==hy)<1e-3]
    gates={'qualifying_grid_exists':len(qualifies)>0,'inputs_unchanged':all(sha(ROOT/n)==v for n,v in before.items())}
    report={'inputs':before,'rows':rows,'qualifying_meshes':qualifies,'gates':gates,'all_pass':all(gates.values()),
            'seconds':time.monotonic()-start,'scope':'Extra cap-transition point only; not global accuracy'}
    write(OUT/'report.json',report);print(report,flush=True)
    if not report['all_pass']: raise SystemExit(1)


if __name__=='__main__': main()
