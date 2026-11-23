"""Hybrid radial moments avoiding unresolved high-energy boundary layers."""
import argparse
import json
import math
import numpy as np
from scipy.integrate import quad

from entropy_remainder_bounds import ROOT,sha
import holographic_bulk_cap_join_dn_plane as plane
import holographic_bulk_cap_join_dn_plane_control as control
from holographic_report_replay import verify

OUT=ROOT/'data/derived/holographic-bulk-cap-radial-moments-v1/report.json'
SWITCH=32.


def asymptotic(s,n):
    s=np.asarray(s,dtype=float)
    if n not in (2,4) or np.any(s<SWITCH) or not np.all(np.isfinite(s)):
        raise ValueError('Require n=2 or4 and finite S>=32')
    term=math.factorial(n)/s**(n+1)
    total=term.copy()
    for j in range(8):
        term=-term*(n+2*j+1)*(n+2*j+2)/((j+1)*s*s)
        total+=term
    return total


def truncation_bound(s,n):
    return math.factorial(n+18)/math.factorial(9)/np.asarray(s,dtype=float)**(n+19)


def moment(s,n,order=192):
    values=np.asarray(s,dtype=float)
    if n not in (2,4) or np.any(values<0) or not np.all(np.isfinite(values)):
        raise ValueError('Require nonnegative finite S and n=2 or4')
    flat=values.ravel()
    result=np.empty_like(flat)
    high=flat>=SWITCH
    result[high]=asymptotic(flat[high],n)
    z,w=plane.dn.quadrature(0.,10.,order)
    low_indices=np.flatnonzero(~high)
    for start in range(0,len(low_indices),1024):
        indices=low_indices[start:start+1024]
        result[indices]=np.exp(-flat[indices,None]*z)@(w*z**n*np.exp(-z*z))
    return result.reshape(values.shape)


def moment_kernel(k,q,prepared):
    A,z,w=prepared
    energy=np.hypot(k,q)
    total=energy[:,None]+energy[None,:]
    high=total>=SWITCH
    i2,i4=np.zeros_like(total),np.zeros_like(total)
    i2[high],i4[high]=asymptotic(total[high],2),asymptotic(total[high],4)
    indices=np.flatnonzero(energy<SWITCH)
    if len(indices):
        p,_=plane.decay(energy[indices],z)
        for n,matrix in ((2,i2),(4,i4)):
            block=(p*(w*z**n*np.exp(-z*z)))@p.T
            sub=np.ix_(indices,indices)
            matrix[sub]=np.where(total[sub]<SWITCH,block,matrix[sub])
    difference=q[:,None]-q[None,:]
    return A*(i4-(2+k*k+difference*difference/4)*i2)


def reference(s,n):
    if s>=1:
        return quad(lambda u:u**n*np.exp(-u-(u/s)**2),0,np.inf,
                    epsabs=1e-12,epsrel=1e-12)[0]/s**(n+1)
    return quad(lambda z:z**n*np.exp(-z*z-s*z),0,np.inf,
                epsabs=1e-13,epsrel=1e-12)[0]


def response(case):
    original=plane.kernel
    try:
        plane.kernel=moment_kernel
        return control.calculate(case)
    finally:
        plane.kernel=original


def make_report():
    samples=[]
    z,w=plane.dn.quadrature(0.,10.,192)
    for n in (2,4):
        for s in (0.,1.,8.,16.,31.999999,32.,32.000001,64.,128.,512.,2048.,4096.):
            value=float(moment(s,n))
            ref=reference(s,n)
            old=float(w@(z**n*np.exp(-z*z-s*z)))
            samples.append(dict(n=n,s=s,value=value,reference=ref,
                                relative_error=abs(value/ref-1),old_relative_error=abs(old/ref-1),
                                series_truncation_bound=float(truncation_bound(s,n)) if s>=SWITCH else None))
    previous='data/derived/holographic-bulk-cap-join-dn-plane-control-v1/report.json'
    old=json.loads((ROOT/previous).read_text())
    runs=[]
    for index in (0,5):
        run=response(control.CASES[index])
        run['relative_identity_error']=abs(run['response']/old['runs'][index]['response']-1)
        runs.append(run)
        print(json.dumps(run),flush=True)
    gates=dict(sample_accuracy=max(s['relative_error'] for s in samples)<1e-10,
               response_agreement=max(r['relative_identity_error'] for r in runs)<1e-8,
               old_high_energy_failure=any(s['s']==2048 and s['n']==2 and s['old_relative_error']>.01 for s in samples))
    paths=list(old['provenance'])+[previous,
        'scripts/holographic_bulk_cap_radial_moments.py',
        'tests/test_holographic_bulk_cap_radial_moments.py',
        'docs/holographic_bulk_cap_radial_moments_protocol_20261014.md']
    return dict(samples=samples,runs=runs,gates=gates,all_gates_pass=all(gates.values()),
                provenance={p:sha(ROOT/p) for p in paths},
                scope='Radial moment evaluation and low-cutoff agreement, not Q1024 response or entropy.')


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
        raise SystemExit('Failed moment gates retained')
