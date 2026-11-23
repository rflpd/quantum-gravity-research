#!/usr/bin/env python3
"""Restricted occupation change with unfiltered causal radial partners."""

import json
from pathlib import Path
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.special import sph_harm
from scalar_stress_wick_control import load_input,INPUT_HASH
from massive_horizon_channel_gate import ROOT,sha

DERIVATIVE_PATH = ROOT/'data/derived/massive-causal-derivative-v1/report.json'
DERIVATIVE_HASH = '77c246a2c6cb5906fa0b4e8afc1f400fb1bbc12df0a59204338e30b7502b4d38'


def angular(polar):
    x,w = leggauss(polar)
    theta = np.repeat(np.arccos(x),12)
    phi = np.tile(np.arange(12)*2*np.pi/12,polar)
    weights = np.repeat(w*np.sqrt(15/(8*np.pi))*x,12)*2*np.pi/12
    return theta,phi,weights


def state_jets(data,n,variant,polar):
    theta,phi,aw = angular(polar)
    _,weights = leggauss(n)
    weights *= .1
    tx,ty,px,py,occupations,measure = [],[],[],[],[],[]
    for row in data['samples']:
        if row['n']!=n or row['variant']!=variant:
            continue
        w,ell = row['omega'],row['ell']
        rx,ry = [complex(*z) for z in row['R']]
        for m in range(-ell,ell+1):
            Y = sph_harm(m,ell,phi,theta)
            a,b = rx*np.exp(-3j*w)*Y,ry*Y
            tx.append(-1j*w*a); ty.append(-1j*w*b)
            px.append(1j*m*a); py.append(1j*m*b)
            occupations.append(1/np.expm1(8*np.pi*w))
            measure.append(weights[row['index']])
    occupation,measure = np.array(occupations),np.array(measure)
    delta,band = [],[]
    for a,b in ((tx,ty),(px,py),(tx,py),(px,ty)):
        a,b = np.array(a),np.array(b)
        delta.append(2*np.real((a.T*(measure*occupation))@b.conj()))
        band.append(2*np.imag((a.T*measure)@b.conj()))
    return delta,band,aw


def causal_jets(row,polar):
    theta,phi,_ = angular(polar)
    ell = int(row['parameter'])
    Y = np.array([sph_harm(m,ell,phi,theta) for m in range(-ell,ell+1)])
    ms = np.arange(-ell,ell+1)
    base = np.real(Y.T@Y.conj())
    first = np.real((Y.T*(1j*ms))@Y.conj())
    both = np.real((Y.T*(ms*ms))@Y.conj())
    g = row['values'][2]
    gt,gtt = row['derivatives']
    # E=-G/(r*r') times the harmonic sum; r*r'=12.
    return [gtt*base/12,-g*both/12,gt*first/12,gt*first/12]


def project(delta,e,weights):
    integrand = delta[0]*e[1]+e[0]*delta[1]+delta[2]*e[3]+e[2]*delta[3]
    return float(weights@integrand@weights)


def calculate():
    data = load_input()
    raw = DERIVATIVE_PATH.read_bytes()
    if sha(raw)!=DERIVATIVE_HASH:
        raise ValueError('Derivative input changed')
    derivative = json.loads(raw)
    if not derivative['all_checks_pass']:
        raise ValueError('Derivative controls failed')
    rows,closure = [],[]
    for polar in (6,10):
        cache = {(r['parameter'],r['n'],r['h']):causal_jets(r,polar)
                 for r in derivative['rows'] if r['kind']=='blackhole'}
        for n in (8,12):
            for variant in (0,1):
                delta,band,weights = state_jets(data,n,variant,polar)
                check = project(delta,band,weights)
                refs = {r['state']:r['commutator'][1] for r in data['rows'] if r['n']==n and r['variant']==variant}
                ref = refs['unruh_horizon']-refs['vacuum']
                closure.append(dict(n=n,variant=variant,polar=polar,value=check,reference=ref,error=abs(check-ref)))
                for grid in (256,512):
                    for h in (.02,.01):
                        terms = [project(delta,cache[ell,grid,h],weights) for ell in (1,2,3)]
                        rows.append(dict(n=n,variant=variant,polar=polar,grid=grid,h=h,
                                         partner_imaginary_commutators=terms,
                                         imaginary_commutator=sum(terms),susceptibility=-sum(terms)))
    reference = rows[-1]['imaginary_commutator']
    tolerance = 1e-14+2e-4*abs(reference)
    spread = max(abs(r['imaginary_commutator']-reference) for r in rows)
    passed = spread<tolerance and all(c['error']<1e-22+1e-8*abs(c['reference']) for c in closure)
    return dict(status='RESTRICTED_STATE_CHANGE_CAUSAL_PARTNERS_NOT_FULL_UNRUH_RESPONSE',
                inputs=dict(radial=INPUT_HASH,derivatives=DERIVATIVE_HASH),
                script_sha256=sha(Path(__file__).read_bytes()),rows=rows,filtered_closure=closure,
                spread=spread,tolerance=tolerance,all_checks_pass=bool(passed),
                conventions=['Rows report Im delta<[T_tA(x),T_tA(y)]>; susceptibility=-Im for H_int=-JQ.',
                             'Restricted occupation change only: ell1/2, horizon modes, omegaM=.12-.32.',
                             'Causal partners ell1/2/3 with no frequency filter; fixed r=4,rprime=3 in radial G.',
                             'Radial occupation endpoints r=3,4; G uses spatial reciprocity, already checked.'],
                limitations=['No full Unruh-minus-Boulware comparison or horizon regularity claim.',
                             'Interior separated observable only; contacts/metric response remain absent.',
                             'Convergence diagnostics are not certified errors; causal angular selection relies on prior exact projection.',
                             'No gravitational frequency shift or new-physics claim.'])


if __name__=='__main__':
    report = calculate()
    out = ROOT/'data/derived/scalar-state-difference-causal-v1/report.json'
    out.parent.mkdir(parents=True,exist_ok=True)
    out.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({'all_checks_pass':report['all_checks_pass'],'spread':report['spread'],
                      'tolerance':report['tolerance'],'reference':report['rows'][-1],
                      'max_filtered_closure_error':max(c['error'] for c in report['filtered_closure'])},indent=2))
    if not report['all_checks_pass']:
        raise AssertionError('Causal state-difference comparison failed; report retained')
