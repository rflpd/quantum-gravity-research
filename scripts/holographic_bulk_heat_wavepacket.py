#!/usr/bin/env python3
"""Normalizable continuum witness of cross-cap heat-source contamination."""

import argparse
import json
import numpy as np

import holographic_bulk_heat_preparation as preparation
from entropy_remainder_bounds import ROOT,sha
from holographic_report_replay import verify

OUT = ROOT/'data/derived/holographic-bulk-heat-wavepacket-v1/report.json'


def witness(ell,ns,nphi,order):
    x,y,weights = preparation.prepared.source_grid(ns,nphi)
    nodes,w = np.polynomial.legendre.leggauss(order)
    energies,ew = 1+(nodes+1)/2,w/2
    momenta,kw = .1*nodes,.1*w
    cosine = np.cos(momenta[:,None]*x[None,:])
    left,right = np.zeros_like(x),np.zeros_like(x)
    for energy,weight in zip(energies,ew):
        amplitude = (kw*(energy**2-momenta**2)**.25/np.sqrt(np.pi)*
                     np.exp(-ell**2*momenta**2/2))@cosine*np.sqrt(5)
        l,r = preparation.log_half_legs(y,ell,energy)
        left += weight*amplitude*np.exp(l)
        right += weight*amplitude*np.exp(r)
    cross = float(2*np.dot(weights,left*right))
    return dict(cross=cross,projected_tangent=float(-np.sqrt(2)*cross))


def spectral_check(tau,order):
    nodes,w = np.polynomial.legendre.leggauss(order)
    t = (nodes+1)/2
    energy = t/(1-t)
    ew = w/(2*(1-t)**2)
    theta,tw = nodes*np.pi/2,w*np.pi/2
    inner = energy**2*np.dot(tw,np.cos(theta)**2)/np.pi
    return float(np.dot(ew,np.exp(-tau*energy)*inner))


def make_report():
    rows = []
    for ell in (.16,.08,.04):
        fine = witness(ell,128,256,24)
        source = witness(ell,96,192,24)
        mode = witness(ell,128,256,16)
        rows.append(dict(ell=ell,fine=fine,source_coarse=source,mode_coarse=mode,
            source_refinement=abs(source['cross']/fine['cross']-1),
            mode_refinement=abs(mode['cross']/fine['cross']-1)))
    spectral = [dict(tau=tau,expected=tau**-3,values=[spectral_check(tau,n) for n in (64,96)]) for tau in (.7,1.3)]
    cosine_lower = float(np.cos(.1/np.tanh(.25)))
    gates = dict(positive_wavepacket_bound=cosine_lower>0 and abs(5*.2*1-1)<1e-14,
        spectral_normalization=all(max(abs(v/r['expected']-1) for v in r['values'])<1e-8 for r in spectral),
        source_refinement=max(r['source_refinement'] for r in rows)<1e-6,
        mode_refinement=max(r['mode_refinement'] for r in rows)<1e-6,
        negative_density_tangent=all(r['fine']['cross']>0 and r['fine']['projected_tangent']<0 for r in rows))
    paths = ['docs/holographic_bulk_heat_wavepacket_protocol_20261012.md','scripts/holographic_bulk_heat_wavepacket.py',
             'scripts/holographic_bulk_heat_preparation.py','scripts/holographic_bulk_metric.py',
             'scripts/entropy_remainder_bounds.py','scripts/holographic_report_replay.py',
             'data/derived/holographic-bulk-heat-preparation-v1/report.json']
    return dict(rows=rows,spectral=spectral,cosine_lower_bound=cosine_lower,wavepacket_norm=1.,
        gates=gates,all_gates_pass=all(gates.values()),provenance={p:sha(ROOT/p) for p in paths},
        scope='Leading free continuum normalizable witness, not an interacting gravity result or a defect in the original gapped preparation.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    report = json.loads(json.dumps(make_report()))
    if args.verify:
        verify(json.loads(OUT.read_text()),report)
        print('Full continuum wavepacket replay matches')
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
