"""Unchanged MP solver-input gates applied to the full split-product design."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import hashlib
import json
from pathlib import Path
import multiprocessing
from unittest.mock import patch
import sgb_extended_design_check as prior
from sgb_rotating_clustered import compare

ROOT = prior.ROOT
OUT = ROOT/'data/derived/sgb-split-design-v1'


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    metadata = json.loads((OUT/'report.json').read_text())
    assert hashlib.sha256((OUT/'design.npz').read_bytes()).hexdigest()==metadata['array_sha256']
    reference = json.loads(prior.REFERENCE.read_text())
    with patch.object(prior,'OUT',OUT):
        with ProcessPoolExecutor(max_workers=16,initializer=prior.initialize,mp_context=multiprocessing.get_context('fork')) as pool:
            rows = list(pool.map(prior.check,reference['rows']))
    paths = [Path(__file__),Path(prior.__file__),OUT/'report.json',OUT/'design.npz',prior.CAPTURE,prior.REFERENCE,ROOT/'scripts/sgb_rotating_clustered.py']
    report = dict(rows=rows,passed=all(r['passed'] for r in rows),gates=dict(relative_entry=1e-12,scaled_action=1e-9),
                  max_relative_entry_error=max(r['relative_product_entry_error'] for r in rows),
                  max_product_action_error=max(r['product_action_error'] for r in rows),max_final_solver_action_error=max(r['final_solver_action_error'] for r in rows),
                  hashes={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},
                  scope='Unchanged16row MP gates for split design; final normalized solver input checked with frozen old alpha. Not full-matrix MP certification or a solve.')
    target = OUT/'mp-check.json'
    if args.verify:
        compare(json.loads(target.read_text()),report)
        print('Split-design MP validation replay passed')
    else:
        with target.open('x') as stream:
            stream.write(json.dumps(report,indent=2)+'\n')
    print(json.dumps({k:v for k,v in report.items() if k not in ('rows','hashes')},indent=2))
    if not report['passed']:
        raise SystemExit(1)


if __name__=='__main__':
    main()
