#!/usr/bin/env python3
"""Test heat cross-cap leakage and a support-preserving source regulator."""

import argparse
import json
import numpy as np
from scipy.special import expit,log_ndtr,logsumexp,ndtr

import holographic_bulk_metric as prepared
from entropy_remainder_bounds import ROOT,sha
from holographic_report_replay import verify

OUT = ROOT/'data/derived/holographic-bulk-heat-preparation-v1/report.json'
PROTOCOL = 'docs/holographic_bulk_heat_preparation_protocol_20261012.md'
GAP = float(np.tanh(.25))


def log_half_legs(b,ell,energy):
    if not np.all(np.isfinite([ell,energy])) or ell<=0 or energy<=0:
        raise ValueError('Require positive finite heat length and mode energy')
    b = np.asarray(b)
    common = energy**2*ell**2/2
    return (energy*b+common+log_ndtr(-(b+energy*ell**2)/ell),
            -energy*b+common+log_ndtr((b-energy*ell**2)/ell))


def cap_filter(u,sign=-1):
    if sign not in (-1,1):
        raise ValueError('Cap sign must be -1 or +1')
    t = (sign*np.asarray(u)-GAP/2)/(GAP/2)
    inside = (t>0)&(t<1)
    safe = np.where(inside,t,.5)
    return np.where(t>=1,1.,np.where(inside,expit(1/(1-safe)-1/safe),0.))


def cap_leg(b,ell,energy,order):
    b = np.asarray(b)
    if np.any(b> -GAP) or not np.all(np.isfinite(b)):
        raise ValueError('Ket source center must lie at or below -GAP')
    log_half_legs(b,ell,energy)
    nodes,weights = np.polynomial.legendre.leggauss(order)
    u = -GAP+(nodes+1)*GAP/4
    weights = weights*GAP/4
    full_region = np.exp(energy*b+energy**2*ell**2/2)*ndtr((-GAP-b-energy*ell**2)/ell)
    integrand = np.exp(-(u[:,None]-b.ravel()[None,:])**2/(2*ell**2)+energy*u[:,None])/(np.sqrt(2*np.pi)*ell)
    transition = (weights*cap_filter(u))@integrand
    return full_region+transition.reshape(b.shape)


def actual_channel(ell,energy,ns,nphi,order):
    _,eta,w = prepared.source_grid(ns,nphi)
    b = -np.abs(eta)
    left,right = log_half_legs(b,ell,energy)
    positive = w>0
    # The product is reflection invariant; both source supports have equal weight.
    log_cross = float(np.log(2)+logsumexp(np.log(w[positive])+left[positive]+right[positive]))
    cap = cap_leg(b,ell,energy,order)
    return dict(log_cross=log_cross,projected_tangent=float(-np.sqrt(2)*np.exp(log_cross)),
        cap_coefficient=float(np.dot(w,cap*cap)),
        original_coefficient=float(np.dot(w,np.exp(2*energy*b))))


def projected_tangent(cross,same_cap=0.):
    result = np.diag([np.sqrt(2)*cross,-np.sqrt(2)*cross,0.])
    result[0,2] = result[2,0] = -same_cap
    return result


def make_report():
    rows = []
    for energy in (.5,1.,2.):
        for ell in (.16,.08,.04):
            coarse = actual_channel(ell,energy,96,192,96)
            fine = actual_channel(ell,energy,128,256,96)
            transition = actual_channel(ell,energy,128,256,64)
            rows.append(dict(energy=energy,ell=ell,coarse=coarse,fine=fine,transition_coarse=transition,
                cross_log_refinement=abs(coarse['log_cross']-fine['log_cross']),
                source_refinement=abs(coarse['cap_coefficient']/fine['cap_coefficient']-1),
                transition_refinement=abs(transition['cap_coefficient']/fine['cap_coefficient']-1),
                cutoff_error=abs(fine['cap_coefficient']/fine['original_coefficient']-1)))
    grid = np.linspace(-2*GAP,2*GAP,1001)
    supports_disjoint = bool(np.all(cap_filter(grid,-1)*cap_filter(grid,1)==0))
    strict_gap = bool(np.all(cap_filter(grid[np.abs(grid)<=GAP/2],-1)==0) and
                      np.all(cap_filter(grid[np.abs(grid)<=GAP/2],1)==0))
    gates = dict(cross_quadrature=max(r['cross_log_refinement'] for r in rows)<1e-6,
        unrestricted_heat_rejected=all(np.isfinite(r['fine']['log_cross']) and r['fine']['projected_tangent']<0 for r in rows),
        cap_source_refinement=max(r['source_refinement'] for r in rows)<1e-7,
        cap_transition_refinement=max(r['transition_refinement'] for r in rows)<1e-7,
        cap_support=supports_disjoint and strict_gap,
        sampled_cap_limit=all(rows[i+2]['cutoff_error']<.01 and rows[i+2]['cutoff_error']<rows[i+1]['cutoff_error'] for i in (0,3,6)))
    paths = [PROTOCOL,'scripts/holographic_bulk_heat_preparation.py','tests/test_holographic_bulk_heat_preparation.py',
             'scripts/holographic_bulk_metric.py','scripts/entropy_remainder_bounds.py','scripts/holographic_report_replay.py',
             'data/derived/holographic-bulk-heat-wall-v1/report.json']
    gates = {key:bool(value) for key,value in gates.items()}
    return dict(gap=GAP,rows=rows,gates=gates,all_gates_pass=all(gates.values()),
        provenance={p:sha(ROOT/p) for p in paths},
        scope='Cross-cap obstruction to identifying unrestricted heat with pure preparation; one-mode positivity diagnostic and cap-filter candidate, not a full continuum state/metric reconstruction.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    report = json.loads(json.dumps(make_report()))
    if args.verify:
        verify(json.loads(OUT.read_text()),report)
        print('Full preparation-fidelity replay matches')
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
