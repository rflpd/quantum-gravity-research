"""Compare exact-root residuals before/after a local nullness correction."""
import argparse
import hashlib
import json
from pathlib import Path

import mpmath as mp
from sgb_rotating_clustered import compare

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/'data/derived/sgb-ingoing-nullness-subtraction-v1/attribution.json'


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    paths,sets = [],{}
    precision = {}
    with mp.workdps(80):
        for name in ('exact-root','nullness-subtraction'):
            pair = []
            for d in (90,110):
                p = ROOT/f'data/derived/sgb-ingoing-{name}-v1/report-{d}.json'
                paths.append(p)
                pair.append(json.loads(p.read_text()))
            assert pair[0]['hashes']==pair[1]['hashes']
            assert len(pair[0]['rows'])==len(pair[1]['rows'])
            errors = []
            for a,b in zip(pair[0]['rows'],pair[1]['rows']):
                assert (a['u'],a['offset'])==(b['u'],b['offset'])
                for key in ('signed_rr','metric_rr','source_rr'):
                    x,y = mp.mpf(a[key]),mp.mpf(b[key])
                    errors.append(abs(x-y)/max(abs(y),mp.mpf('1e-40')))
            assert max(errors)<mp.mpf('1e-25')
            precision[name] = float(max(errors))
            sets[name] = {(r['u'],r['offset']):r for r in pair[1]['rows']}
        rows = []
        for key,corrected in sets['nullness-subtraction'].items():
            baseline = sets['exact-root'][key]
            assert baseline['source_rr']==corrected['source_rr']
            before,after = mp.mpf(baseline['signed_rr']),mp.mpf(corrected['signed_rr'])
            eps = mp.mpf(str(key[1]))
            rows.append(dict(u=key[0],offset=key[1],baseline_rr=float(before),corrected_rr=float(after),
                             epsilon2_baseline=float(eps**2*before),epsilon2_corrected=float(eps**2*after),
                             epsilon_corrected=float(eps*after),remaining_fraction=float(abs(after/before)),
                             removed_epsilon2_coefficient=float(eps**2*(before-after))))
    paths += [Path(__file__),ROOT/'scripts/sgb_ingoing_exact_root.py',
              ROOT/'scripts/sgb_ingoing_nullness_subtraction.py',ROOT/'scripts/sgb_rotating_clustered.py']
    report = dict(rows=rows,max_relative_precision_step_differences=precision,
                  scope='Local radially constant H1 correction cancels horizon nullness. Diagnostic attribution only; does not preserve asymptotics or solve interior field equations. Shared tensor implementation, not external independent validation.',
                  hashes={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths})
    if args.verify:
        compare(json.loads(OUT.read_text()),report)
        print('Attribution replay passed')
    else:
        OUT.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2))


if __name__=='__main__':
    main()
