#!/usr/bin/env python3
"""Support-locality and projective normalization reference controls."""

import argparse
import json
import numpy as np
from scipy.linalg import expm

from entropy_remainder_bounds import ROOT,sha
from holographic_report_replay import verify

OUT = ROOT/'data/derived/holographic-bulk-reference-support-v1/report.json'
PROTOCOL = 'docs/holographic_bulk_reference_support_protocol_20261012.md'
PAPER = 'data/raw/holographic-model-audit-v1/2512.11754v2'
TEXT = 'data/derived/holographic-model-audit-v1/2512.11754v2.txt'
K = np.array([[3.,-.8,0.],[-.8,2.5,-.7],[0.,-.7,2.]])
A = np.diag([.9,0.,0.])
V = np.diag([0.,0.,1.])


def log_partition(t,coupling,moving):
    kernel = K+t*V
    reference = np.trace(A@np.linalg.inv(kernel if moving else K))
    sign,value = np.linalg.slogdet(kernel+np.sqrt(2)*coupling*A)
    base_sign,base = np.linalg.slogdet(kernel)
    if min(sign,base_sign)<=0:
        raise ValueError('Positive precision required')
    return float((base-value)/2+coupling*reference/np.sqrt(2))


def source_controls():
    c = np.linalg.inv(K)
    tangent = -np.sqrt(2)*c@A@c
    target = float(np.trace(V@c@A@c)/np.sqrt(2))
    reference_derivative = float(-np.trace(A@c@V@c))
    rows = []
    for step in (.001,.0005):
        row = dict(step=step)
        for moving,label in ((False,'fixed'),(True,'moving')):
            values = [log_partition(s*step,t*step,moving) for s,t in ((1,1),(1,-1),(-1,1),(-1,-1))]
            finite = (values[0]-values[1]-values[2]+values[3])/(4*step**2)
            row[label] = dict(values=values,mixed_derivative=finite,
                relative_error=abs((finite-(0 if moving else target))/target))
        numerical = (np.linalg.inv(K+np.sqrt(2)*step*A)-np.linalg.inv(K-np.sqrt(2)*step*A))/(2*step)
        row['covariance_error'] = float(np.linalg.norm(numerical-tangent)/np.linalg.norm(tangent))
        rows.append(row)
    return dict(target=target,reference_derivative=reference_derivative,
        force_from_covariance=float(-np.trace(V@tangent)/2),
        source_probe_overlap=float(np.linalg.norm(A@V)),rows=rows)


def projector_control():
    omega = np.array([1.,1j,.5],complex)
    omega /= np.linalg.norm(omega)
    m = np.array([[.2,.3j,.1],[.4,-.1,.2j],[.1j,.2,.3]],complex)
    scalar = .3+.2j
    def projector(coupling,shift):
        state = expm(-coupling*m)@omega*np.exp(coupling*scalar*shift)
        return np.outer(state,state.conj())/np.vdot(state,state).real
    errors = [float(np.linalg.norm(projector(lam,0)-projector(lam,1))) for lam in (0.,.1,-.1)]
    velocity = -m@omega
    velocity -= np.vdot(omega,velocity).real*omega
    analytic = np.outer(velocity,omega.conj())+np.outer(omega,velocity.conj())
    numerical = (projector(1e-5,1)-projector(-1e-5,1))/(2e-5)
    return dict(projector_errors=errors,tangent_error=float(np.linalg.norm(analytic-numerical)/np.linalg.norm(analytic)))


def joint_control():
    t = np.array([-.2,.2])
    coefficients = np.array([-np.trace(A@(np.linalg.inv(K+s*V)-np.linalg.inv(K)))/np.sqrt(2) for s in t])
    target = float(np.dot(t,coefficients)/2)
    step = .0005
    rows = []
    for moving,label in ((False,'fixed'),(True,'moving')):
        means = []
        for lam in (-step,step):
            logs = np.array([log_partition(s,lam,moving) for s in t])
            weights = np.exp(logs-np.max(logs))
            means.append(float(np.dot(t,weights)/np.sum(weights)))
        finite = (means[1]-means[0])/(2*step)
        rows.append(dict(reference=label,means=means,derivative=finite,
            relative_error=abs((finite-(0 if moving else target))/target)))
    return dict(target=target,step=step,rows=rows)


def make_report():
    receipt = json.loads((ROOT/(PAPER+'.receipt.json')).read_text())
    pdf = ROOT/(PAPER+'.pdf')
    source_integrity = sha(pdf)==receipt['sha256'] and sha(ROOT/TEXT)==receipt['text_sha256'] and pdf.stat().st_size==receipt['bytes']
    source,projector,joint = source_controls(),projector_control(),joint_control()
    gates = dict(primary_integrity=source_integrity,
        disjoint_nonlocal_reference=source['source_probe_overlap']==0 and source['target']>1e-6 and abs(source['reference_derivative'])>1e-6,
        canonical_force=abs(source['force_from_covariance']/source['target']-1)<1e-12,
        mixed_derivatives=all(source['rows'][-1][key]['relative_error']<1e-4 for key in ('fixed','moving')),
        covariance=source['rows'][-1]['covariance_error']<1e-6,
        projective_invariance=max(projector['projector_errors'])<1e-13 and projector['tangent_error']<1e-8,
        joint_weights=abs(joint['target'])>1e-6 and all(r['relative_error']<1e-5 for r in joint['rows']))
    paths = [PROTOCOL,'scripts/holographic_bulk_reference_support.py','tests/test_holographic_bulk_reference_support.py',
             'scripts/entropy_remainder_bounds.py','scripts/holographic_report_replay.py',PAPER+'.receipt.json',PAPER+'.pdf',TEXT,
             'docs/holographic_bulk_state_argument_20261001.md']
    return dict(source=source,projector=projector,joint=joint,gates=gates,all_gates_pass=all(gates.values()),
        provenance={p:sha(ROOT/p) for p in paths},
        scope='Primary-source interpretation and finite support/normalization controls; not a full boundary renormalization or physical mixed correlator.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    report = json.loads(json.dumps(make_report()))
    if args.verify:
        verify(json.loads(OUT.read_text()),report)
        print('Full reference-support replay matches')
    else:
        OUT.parent.mkdir(parents=True,exist_ok=True)
        with OUT.open('x') as handle:
            json.dump(report,handle,indent=2,sort_keys=True)
            handle.write('\n')
    print(json.dumps(report['gates'],indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Scientific gates failed; report preserved')


if __name__ == '__main__':
    main()
