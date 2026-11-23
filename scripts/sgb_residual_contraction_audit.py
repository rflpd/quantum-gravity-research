"""Fixed-input residual arithmetic audit; no refitting or source recomputation."""
import argparse
import hashlib
import json
from pathlib import Path

import mpmath as mp
import numpy as np
from sgb_rotating_pilot import basis_jets
from sgb_rotating_fit_diagnostics import COMPONENTS
from sgb_rotating_decay_weights import frame_scale
from sgb_rotating_clustered import compare

ROOT = Path(__file__).resolve().parents[1]
FITS = ROOT/'data/derived/sgb-coefficient-angular-sequence-v1/report.json'
CACHE = ROOT/'data/derived/sgb-angular-density-cache-v1'
OUT = ROOT/'data/derived/sgb-residual-contraction-audit-v1/report.json'


def fingerprint(a):
    a = np.ascontiguousarray(a)
    return dict(shape=list(a.shape),dtype=str(a.dtype),sha256=hashlib.sha256(a.tobytes()).hexdigest())


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    metadata = json.loads((CACHE/'report.json').read_text())
    cache_path = CACHE/'operators.npz'
    assert hashlib.sha256(cache_path.read_bytes()).hexdigest()==metadata['hashes'][str(cache_path.relative_to(ROOT))]
    cache = np.load(cache_path)
    fits = json.loads(FITS.read_text())
    nt,ne = len(metadata['train']),len(metadata['test'])
    points = cache['points'][nt:]
    operators = np.array([[m[b,c] for b,c in COMPONENTS] for m in cache['operators'][nt:]])
    targets = np.array([[m[b,c] for b,c in COMPONENTS] for m in cache['targets'][nt:]])
    rp = 1+np.sqrt(1-.85**2)
    scale = frame_scale(points,4,rp)
    assert np.finfo(np.longdouble).nmant>=63
    rows = []
    for fit in fits['rows']:
        n,lmax = fit['n'],fit['lmax']
        coefficients = np.array(fit['coefficients'])
        basis = np.array([basis_jets(x,u,n,lmax,rp) for x,u in points])
        expanded = np.array([op@b for op,b in zip(operators,basis)])
        routes = dict(expanded_double=expanded@coefficients-targets,
                      jets_double=np.array([op@(b@coefficients) for op,b in zip(operators,basis)])-targets)
        cl = coefficients.astype(np.longdouble)
        routes['jets_extended'] = np.array([op.astype(np.longdouble)@(b.astype(np.longdouble)@cl)
                                            for op,b in zip(operators,basis)])-targets.astype(np.longdouble)
        routes['expanded_extended_sum'] = expanded.astype(np.longdouble)@cl-targets.astype(np.longdouble)
        ref = routes['jets_extended']
        metrics,selected = [],set()
        for label,sl in (('test',slice(0,ne)),('corner',slice(ne,None))):
            indices = np.arange(len(points))[sl]
            disagreement = abs((routes['expanded_double'][sl]-ref[sl])*scale[sl])
            i,j = np.unravel_index(np.argmax(disagreement),disagreement.shape)
            point = int(indices[i])
            selected.add(point)
            metrics.append(dict(region=label,saved_scaled_max=fit[label+'_frame_r4_max'],
                                route_scaled_max={name:float(np.max(abs(r[sl]*scale[sl]))) for name,r in routes.items()},
                                route_max_scaled_difference_from_extended={name:float(np.max(abs((r[sl]-ref[sl])*scale[sl]))) for name,r in routes.items()},
                                worst_expanded_difference=dict(point=point,x=float(points[point,0]),u=float(points[point,1]),component=list(COMPONENTS[j]),value=float(disagreement[i,j]))))
        references = []
        with mp.workdps(90):
            cm = [mp.mpf(float(v)) for v in coefficients]
            for index in sorted(selected):
                b = basis[index]
                jets = [mp.fsum(mp.mpf(float(row[k]))*cm[k] for k in np.flatnonzero(row)) for row in b]
                actual = [mp.fsum(mp.mpf(float(w))*v for w,v in zip(row,jets))-mp.mpf(float(t))
                          for row,t in zip(operators[index],targets[index])]
                differences = {}
                for name,r in routes.items():
                    # Decimal roundtrip preserves the extended accumulator, not a float64 cast.
                    differences[name] = float(max(abs(mp.mpf(str(v))-a)*mp.mpf(float(s)) for v,a,s in zip(r[index],actual,scale[index])))
                references.append(dict(point=index,x=float(points[index,0]),u=float(points[index,1]),
                                       mp90_scaled_max=float(max(abs(a)*mp.mpf(float(s)) for a,s in zip(actual,scale[index]))),
                                       max_scaled_difference_from_mp90=differences))
        rows.append(dict(n=n,lmax=lmax,metrics=metrics,mp90_references=references,
                         input_fingerprints=dict(coefficients=fingerprint(coefficients),basis=fingerprint(basis))))
    paths = [Path(__file__),FITS,CACHE/'report.json',cache_path]+[ROOT/'scripts'/p for p in
        ('sgb_rotating_pilot.py','sgb_rotating_fit_diagnostics.py','sgb_rotating_decay_weights.py','sgb_rotating_clustered.py')]
    report = dict(rows=rows,longdouble_mantissa_bits=int(np.finfo(np.longdouble).nmant),
                  input_fingerprints=dict(points=fingerprint(points),operators=fingerprint(operators),targets=fingerprint(targets)),
                  scope='All inputs fixed binary64; different contraction order/accumulation only. Excludes basis-generation, cache-assembly, source, coefficient-fit and truncation errors. Uncorrected cached-fit residual metrics, not horizon-corrected physical diagnostics.',
                  hashes={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths})
    if args.verify:
        compare(json.loads(OUT.read_text()),report)
        print('Contraction audit replay passed')
    else:
        OUT.parent.mkdir(parents=True,exist_ok=True)
        OUT.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(rows,indent=2))


if __name__=='__main__':
    main()
