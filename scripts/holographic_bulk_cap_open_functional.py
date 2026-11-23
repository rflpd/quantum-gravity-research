"""Source-linear open cap functional at a fixed finite regulator."""
import argparse
import json
import numpy as np

from entropy_remainder_bounds import ROOT,sha
from holographic_report_replay import verify

OUT=ROOT/'data/derived/holographic-bulk-cap-open-functional-v1/report.json'


def conditional(H,S,ni):
    A,B,E=H[:ni,:ni],H[:ni,ni:],H[ni:,ni:]
    D=np.linalg.inv(A)
    K=-D@B
    N=E-B.T@D@B
    return D,K,N,float(np.trace(S@D)),K.T@S@K


def tangent(H,dH,S,dS,ni):
    D,K,N,c,Q=conditional(H,S,ni)
    dA,dB=dH[:ni,:ni],dH[:ni,ni:]
    dD=-D@dA@D
    dK=-D@(dA@K+dB)
    dc=float(np.trace(dS@D+S@dD))
    dQ=dK.T@S@K+K.T@dS@K+K.T@S@dK
    return dc,dQ,Q


def log_cap(H,S,r,phi,lam):
    ni=len(S)
    A=H[:ni,:ni]+np.sqrt(2)*lam*S
    B,E=H[:ni,ni:],H[ni:,ni:]
    sign,logdet=np.linalg.slogdet(A)
    if sign<=0:
        raise ValueError('Positive interior operator required')
    N=E-B.T@np.linalg.solve(A,B)
    return float(-.5*logdet-.5*phi@N@phi+lam*r/np.sqrt(2))


def mixed_difference(function,he=1e-3,hl=1e-3):
    return (function(he,hl)-function(he,-hl)-function(-he,hl)+function(-he,-hl))/(4*he*hl)


def scaled_error(a,b):
    return float(abs(a-b)/max(1.,abs(a),abs(b)))


def case(seed):
    rng=np.random.default_rng(seed)
    ni,nj=5,3
    M=rng.normal(size=(ni+nj,ni+nj))
    H=M.T@M+2*np.eye(ni+nj)
    U=rng.normal(size=H.shape);dH=(U+U.T)/5
    V=rng.normal(size=(ni,ni));S=V.T@V/5
    V=rng.normal(size=S.shape);dS=(V+V.T)/7
    phi=rng.normal(size=nj)
    chart=rng.normal(size=(nj,nj))/5
    r,dr=.7,.23
    dc,dQ,Q=tangent(H,dH,S,dS,ni)
    predicted=-(dc-dr+phi@dQ@phi)/np.sqrt(2)
    measured=mixed_difference(lambda e,l:log_cap(H+e*dH,S+e*dS,r+e*dr,phi,l))
    chart_term=-float(phi@(chart.T@Q+Q@chart)@phi)/np.sqrt(2)
    def moved(e,l):
        R=np.eye(nj)+e*chart
        return log_cap(H+e*dH,S+e*dS,r+e*dr,R@phi,l)+.5*np.linalg.slogdet(R)[1]
    measured_chart=mixed_difference(moved)
    scalar_expected=np.sqrt(2)*Q@phi
    scalar_measured=[]
    for j in range(nj):
        unit=np.eye(nj)[j]
        scalar_measured.append(-mixed_difference(lambda e,l:log_cap(H,S,r,phi+e*unit,l)))
    return dict(seed=seed,geometry_predicted=float(predicted),geometry_measured=measured,
                geometry_error=scaled_error(predicted,measured),chart_term=chart_term,
                chart_measured=measured_chart,chart_error=scaled_error(predicted+chart_term,measured_chart),
                omitted_chart_error=scaled_error(predicted,measured_chart),
                scalar_momentum_error=max(scaled_error(a,b) for a,b in zip(scalar_expected,scalar_measured)))


def make_report():
    runs=[case(seed) for seed in (17,29,41,53,67)]
    gates=dict(geometry=max(r['geometry_error'] for r in runs)<1e-5,
               chart=max(r['chart_error'] for r in runs)<1e-5,
               scalar_momentum=max(r['scalar_momentum_error'] for r in runs)<1e-5,
               omitted_chart_detected=max(r['omitted_chart_error'] for r in runs)>.01)
    paths=['scripts/holographic_bulk_cap_open_functional.py',
           'tests/test_holographic_bulk_cap_open_functional.py',
           'docs/holographic_bulk_cap_open_functional_protocol_20261014.md',
           'docs/holographic_bulk_cap_join_variation_results_20261014.md',
           'docs/holographic_bulk_cap_continuum_sewing_argument_20261014.md']
    return dict(runs=runs,gates=gates,all_gates_pass=all(gates.values()),
                provenance={p:sha(ROOT/p) for p in paths},
                scope='Finite-regulator open functional identity, not physical gravitational state/momentum.')


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify',action='store_true')
    args=parser.parse_args()
    report=make_report()
    if args.verify:
        verify(json.loads(OUT.read_text()),report)
    else:
        payload=json.dumps(report,indent=2,sort_keys=True)+'\n'
        OUT.parent.mkdir(parents=True,exist_ok=True)
        with OUT.open('x') as handle:
            handle.write(payload)
    print(json.dumps(report['gates'],indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Failed open-functional gates retained')
