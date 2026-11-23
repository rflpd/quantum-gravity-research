"""Quantify the retained coverage solve mismatch without choosing a retry."""
import argparse
import json
from pathlib import Path

import mpmath as mp
import numpy as np
from sgb_multiscale_fit import OUT, ROOT
from sgb_split_radial_design import digest


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    original = json.loads((OUT/'report.json').read_text())
    replay = json.loads((OUT/'replay.json').read_text())
    assert not replay['passed']
    arrays = {}
    with np.load(OUT/'solve.npz') as first, np.load(OUT/'replay-solve.npz') as second:
        for key in first.files:
            a,b = first[key],second[key]
            arrays[key] = dict(equal=bool(np.array_equal(a,b)),different_entries=int(np.count_nonzero(a!=b)),
                               max_absolute_difference=float(np.max(abs(a-b))))
    a,b = original['rows'][0],replay['observed']['rows'][0]
    with mp.workdps(120):
        x,y = [list(map(mp.mpf,r['parameters'])) for r in (a,b)]
        deltas = [abs(v-w) for v,w in zip(x,y)]
        parameter_delta = mp.nstr(max(deltas),50)
        parameter_scaled = mp.nstr(max(d/(1+abs(v)) for d,v in zip(deltas,x)),50)
    recovery = [json.loads((OUT/name).read_text()) for name in ('recovery.json','replay-recovery.json')]
    paths = [Path(__file__)]+[OUT/name for name in ('report.json','replay.json','solve.npz','replay-solve.npz','recovery.json','replay-recovery.json')]
    report = dict(arrays=arrays,parameter_string_mismatches=sum(v!=w for v,w in zip(a['parameters'],b['parameters'])),
                  max_parameter_absolute_difference=parameter_delta,max_parameter_difference_over_one_plus_abs=parameter_scaled,
                  recovery_passed=[r['passed'] for r in recovery],
                  eighty_digit_mismatches=[len(r['eighty_mismatches']) for r in recovery],
                  training_maxima=[a['normalized_training_max'],b['normalized_training_max']],
                  hashes={str(p.relative_to(ROOT)):digest(p) for p in paths},
                  scope='Comparison of two retained runs only. Exact solve reproducibility failed; mechanism undetermined. No retry selected, no tolerance substituted, no physical validation or qualification.')
    path = OUT/'replay-audit.json'
    if args.verify:
        assert json.loads(path.read_text())==report
        print('Retained mismatch audit replay matches',flush=True)
    else:
        with path.open('x') as stream:
            stream.write(json.dumps(report,indent=2)+'\n')
    print(json.dumps({k:v for k,v in report.items() if k!='hashes'},indent=2),flush=True)


if __name__=='__main__':
    main()
