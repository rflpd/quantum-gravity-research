"""Independent Fourier finite parts for the boundary metric completion."""
import argparse
from functools import lru_cache
import json

import mpmath as mp

from entropy_remainder_bounds import ROOT, sha
from holographic_report_replay import verify

OUT = ROOT/'data/derived/holographic-bulk-boundary-bessel-v1/report.json'


@lru_cache(maxsize=None)
def coefficients(p_text, z_text):
    with mp.workdps(35):
        p, z = mp.mpf(p_text), mp.mpf(z_text)
        v = p*z
        A = mp.pi*p/4*mp.quad(lambda u: mp.besselk(2,u), [v,1,mp.inf])
        B = mp.pi/(4*p)*mp.quad(lambda u: (u*u-v*v)*mp.besselk(2,u), [v,1,mp.inf])
        identity = mp.pi*p/4*(2*mp.besselk(1,v)-mp.quad(lambda u: mp.besselk(0,u),[v,1,mp.inf]))
        F = mp.pi*p*p*z*mp.besselk(2,v)/4
        afp, b0, C = -mp.pi**2*p/8, 3*mp.pi**2/(8*p), 3/mp.sqrt(2)
        yy = C*(F-A+afp)
        xx = yy-C*p*p/2*(B-b0+z*z*afp)
        linear = C*mp.pi*p*p*z/4
        residual = mp.sqrt((xx-linear)**2+(yy+linear)**2)/z**2
        q0 = [C*(-afp-p*p*b0/2), -C*afp]
        return dict(p=float(p),z=float(z),A=float(A),B=float(B),
            A_identity_error=float(abs(A-identity)/abs(A)),
            A_rate_error=float(abs((A-mp.pi/(2*z)-afp)/z/(mp.pi*p*p/8)-1)),
            B_rate_error=float(abs((B-b0)/z/(-mp.pi)-1)),
            quadratic_residual=float(residual),
            uncompleted_boundary=[float(x) for x in q0])


def make_report():
    rows = []
    for p in ['.5','2']:
        rows.append(dict(p=float(p),samples=[coefficients(p,z) for z in ['.08','.04','.02','.01']]))
    samples = [s for r in rows for s in r['samples']]
    def decreases(key):
        return all(b[key]<a[key] for r in rows for a,b in zip(r['samples'],r['samples'][1:]))
    gates = dict(A_identity=max(s['A_identity_error'] for s in samples)<1e-25,
        A_rate=decreases('A_rate_error') and max(r['samples'][-1]['A_rate_error'] for r in rows)<.02,
        B_rate=decreases('B_rate_error') and max(r['samples'][-1]['B_rate_error'] for r in rows)<.02,
        quadratic_absent=decreases('quadratic_residual') and all(
            r['samples'][-1]['quadratic_residual']<.4*r['samples'][0]['quadratic_residual'] for r in rows),
        boundary_negative_control=all(sum(x*x for x in s['uncompleted_boundary'])>1e-8 for s in samples))
    paths=['scripts/holographic_bulk_boundary_bessel.py',
           'docs/holographic_bulk_boundary_bessel_protocol_20261013.md',
           'tests/test_holographic_bulk_boundary_bessel.py']
    return dict(rows=rows,gates=gates,all_gates_pass=all(gates.values()),
        provenance={p:sha(ROOT/p) for p in paths},
        scope='Regulator-removed Fourier completion; not finite-heat physical inverse or QES charge.')


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify',action='store_true')
    args=parser.parse_args()
    report=make_report()
    if args.verify:
        verify(json.loads(OUT.read_text()),report)
        print('Full boundary Bessel replay matches')
    else:
        payload=json.dumps(report,indent=2,sort_keys=True)+'\n'
        OUT.parent.mkdir(parents=True,exist_ok=True)
        with OUT.open('x') as f:
            f.write(payload)
    print(json.dumps(report['gates'],indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Failed gates retained')


if __name__=='__main__':
    main()
