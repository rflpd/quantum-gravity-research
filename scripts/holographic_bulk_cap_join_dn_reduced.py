"""Harmonic reduction and derivative-free high-momentum bound."""
import argparse
import json
import numpy as np

from entropy_remainder_bounds import ROOT,sha
import holographic_bulk_cap_join_dn_plane as plane
import holographic_bulk_cap_join_dn_plane_control as control
from holographic_report_replay import verify

OUT=ROOT/'data/derived/holographic-bulk-cap-join-dn-reduced-v1/report.json'


def reduced_kernel(k,q,prepared):
    A,z,w=prepared
    energy=np.hypot(k,q)
    p,_=plane.decay(energy,z)
    i2=(p*(w*z*z*np.exp(-z*z)))@p.T
    i4=(p*(w*z**4*np.exp(-z*z)))@p.T
    difference=q[:,None]-q[None,:]
    return A*(i4-(2+k*k+difference*difference/4)*i2)


def endpoint(k,q,A,radius):
    energy=np.hypot(k,q)
    total=energy[:,None]+energy[None,:]
    g=radius**2*np.exp(-radius**2)
    gp=2*radius*(1-radius**2)*np.exp(-radius**2)
    return -A*(g*total+gp)*np.exp(-total*radius)/4


def eta_second_bound():
    return float(np.e/.6**2*(2*(2/np.e)**2+8*(3/np.e)**3+4*(4/np.e)**4))


def cutoff_bound(cutoff,mass=261.):
    if cutoff<=0 or mass<0:
        raise ValueError('Require positive cutoff and nonnegative mass')
    ell=plane.dn.ELL
    return float(mass/ell**2*(24/cutoff**5+2*(2+1/(2*ell**2)+eta_second_bound()/4)/cutoff**3))


def calculate(case):
    original=plane.kernel
    try:
        plane.kernel=reduced_kernel
        return control.calculate(case)
    finally:
        plane.kernel=original


def make_report():
    previous='data/derived/holographic-bulk-cap-join-dn-plane-control-v1/report.json'
    old=json.loads((ROOT/previous).read_text())
    runs=[]
    for case,index in ((control.CASES[0],0),(control.CASES[-1],5)):
        run=calculate(case)
        run['original_response']=old['runs'][index]['response']
        run['relative_identity_error']=abs(run['response']/run['original_response']-1)
        runs.append(run)
        print(json.dumps(run),flush=True)
    bound=cutoff_bound(48.)
    gates={run['config'][0]+'_identity':run['relative_identity_error']<1e-8 for run in runs}
    gates['reduced_tail_certificate']=bound<1e-3*abs(runs[-1]['response'])
    paths=list(old['provenance'])+[previous,
        'scripts/holographic_bulk_cap_join_dn_reduced.py',
        'tests/test_holographic_bulk_cap_join_dn_reduced.py',
        'docs/holographic_bulk_cap_join_dn_reduced_protocol_20261014.md']
    return dict(runs=runs,gates=gates,all_gates_pass=all(gates.values()),
                eta_second_derivative_bound=eta_second_bound(),
                reduced_absolute_tail_bound=bound,
                improvement_over_first_derivative_bound=old['first_derivative_absolute_tail_bound']/bound,
                provenance={p:sha(ROOT/p) for p in paths},
                scope='Exact weighted-form reduction and sufficiency test of a tail bound, not entropy.')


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
    print(json.dumps({k:report[k] for k in ('gates','reduced_absolute_tail_bound','improvement_over_first_derivative_bound')},indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Failed reduced certificate retained')
