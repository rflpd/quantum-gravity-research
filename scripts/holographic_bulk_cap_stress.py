"""Actual cap-source local Lorentzian null stress, leading scalar order."""
import argparse
import json

import numpy as np
from numpy.polynomial.hermite import hermgauss

from holographic_bulk_heat_preparation import GAP,cap_filter
import holographic_bulk_metric as prepared
from entropy_remainder_bounds import ROOT,sha
from holographic_report_replay import verify

OUT = ROOT/'data/derived/holographic-bulk-cap-stress-v1/report.json'


def leg(t,z,x,bx,by):
    D = z*z+(x-bx)**2+(1j*t-by)**2
    K = (z/D)**1.5/np.sqrt(2*np.pi)
    return 3*K*(t+1j*by-x+bx)/D


def smeared(t,z,x,bx,by,ell,order):
    if ell==0:
        return leg(t,z,x,bx,by)
    nodes,weights = hermgauss(order)
    ux,uy = np.meshgrid(nodes,nodes,indexing='ij')
    weight = np.outer(weights,weights).ravel()/np.pi
    ux,uy = np.sqrt(2)*ell*ux.ravel(),np.sqrt(2)*ell*uy.ravel()
    result = np.empty(len(bx),dtype=complex)
    for start in range(0,len(bx),128):
        stop = min(start+128,len(bx))
        sx = bx[start:stop,None]+ux
        sy = by[start:stop,None]+uy
        chi = cap_filter(sy)
        # Zero-cap nodes have no insertion; avoid evaluating a possible null cut there.
        safe_y = np.where(chi>0,sy,-GAP)
        values = leg(t,z,x,sx,safe_y)*chi
        result[start:stop] = values@weight
    return result


def stress(point,ell,source=48,order=40):
    bx,eta,w = prepared.source_grid(source,2*source)
    values = smeared(*point,bx,-np.abs(eta),ell,order)
    return float(-2*np.sqrt(2)*np.dot(w,np.real(values**2)))


def finite_difference_control():
    t,z,x,bx,by = .13,.27,.11,-.2,-.4
    def F(time,space):
        return (z/(z*z+(space-bx)**2+(1j*time-by)**2))**3
    step = 1e-5
    derivative = (F(t+step,x+step)-2*F(t,x)+F(t-step,x-step))/step**2
    metric = -(3/np.sqrt(2))*derivative/(16*np.pi)
    scalar = -np.sqrt(2)*leg(t,z,x,bx,by)**2
    return float(abs(metric-scalar)/abs(scalar))


def make_report():
    rows = []
    for point in ((0.,.2,.1),(.15,.2,.1),(.4,.3,-.2)):
        target = stress(point,0.)
        scale = max(abs(target),1e-8)
        samples = []
        for ell in (.04,.02,.01):
            value = stress(point,ell)
            source = stress(point,ell,source=32)
            hermite = stress(point,ell,order=24)
            samples.append(dict(ell=ell,value=value,relative_error=abs(value-target)/scale,
                                source_refinement=abs(value-source)/scale,
                                heat_refinement=abs(value-hermite)/scale,
                                error_over_ell2=abs(value-target)/ell**2))
        rows.append(dict(point=list(point),target=target,samples=samples))
    fd = finite_difference_control()
    gates = dict(metric_source_normalization=fd<1e-5,
                 source_refinement=max(s['source_refinement'] for r in rows for s in r['samples'])<1e-4,
                 heat_refinement=max(s['heat_refinement'] for r in rows for s in r['samples'])<1e-4,
                 local_limit=all(r['samples'][-1]['relative_error']<.03 and
                                 r['samples'][-1]['relative_error']<r['samples'][0]['relative_error'] for r in rows))
    paths = ['scripts/holographic_bulk_cap_stress.py','tests/test_holographic_bulk_cap_stress.py',
             'docs/holographic_bulk_cap_stress_protocol_20261013.md',
             'scripts/holographic_bulk_heat_preparation.py','scripts/holographic_bulk_metric.py']
    return dict(rows=rows,finite_difference_error=fd,gates={k:bool(v) for k,v in gates.items()},
                all_gates_pass=bool(all(gates.values())),provenance={p:sha(ROOT/p) for p in paths},
                scope='Local leading canonical stress from cap preparation, not physical metric inverse or QES.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    report = make_report()
    if args.verify:
        verify(json.loads(OUT.read_text()),report)
        print('Full cap stress replay matches')
    else:
        payload = json.dumps(report,indent=2,sort_keys=True)+'\n'
        OUT.parent.mkdir(parents=True,exist_ok=True)
        with OUT.open('x') as handle:
            handle.write(payload)
    print(json.dumps(report['gates'],indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Failed gates retained')


if __name__ == '__main__':
    main()
