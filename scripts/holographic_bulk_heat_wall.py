#!/usr/bin/env python3
"""Heat-smoothed scalar source: finite wall stress and compatibility moments."""

import argparse
import json

import numpy as np
from scipy.linalg import expm, expm_frechet
from scipy.special import hyp1f1

import holographic_bulk_metric as prepared
from entropy_remainder_bounds import ROOT, sha
from holographic_report_replay import verify

OUT = ROOT/'data/derived/holographic-bulk-heat-wall-v1/report.json'
PROTOCOL = 'docs/holographic_bulk_heat_wall_protocol_20261012.md'


def wall_jet(dx,dy,wall,ell):
    if not np.isfinite(wall) or not np.isfinite(ell) or wall<=0 or ell<=0:
        raise ValueError('Positive finite wall and heat length required')
    r2 = dx*dx+dy*dy
    h = np.exp(-r2/(2*ell*ell))/(2*np.pi*ell*ell)
    dh = hyp1f1(1.5,1.,-r2/(2*ell*ell))/(2*np.sqrt(2*np.pi)*ell**3)
    c = np.sqrt(2*np.pi*wall)
    return c*h,c*np.array([h/(2*wall)-dh,-dx*h/ell**2,-dy*h/ell**2])


def stress_components(dx,dy,wall,ell):
    k,g = wall_jet(np.asarray(dx),np.asarray(dy),wall,ell)
    contraction = np.sum(g*g,axis=0)-.75*k*k/wall**2
    return -(2*np.einsum('i...,j...->ij...',g,g)
             -np.einsum('ij,...->ij...',np.eye(3),contraction))/np.sqrt(2)


def closed_moments(wall,ell):
    normal = -(1/(2*ell**2*wall)-np.sqrt(np.pi)/(4*ell**3))/np.sqrt(2)
    flux = 1/(4*np.sqrt(2)*ell**2)-np.sqrt(np.pi)*wall/(8*np.sqrt(2)*ell**3)
    return np.array([normal,flux])


def radial_moments(wall,ell,order):
    nodes,weights = np.polynomial.legendre.leggauss(order)
    t,weights = (nodes+1)/2,weights/2
    r = ell*t/(1-t)
    jac = ell/(1-t)**2
    tensor = stress_components(r,np.zeros_like(r),wall,ell)
    return np.array([2*np.pi*np.dot(weights*jac*r,tensor[0,0]),
                     np.pi*np.dot(weights*jac*r*r,tensor[0,1])])


def actual_stress(point,wall,ell,ns,nphi):
    b,eta,w = prepared.source_grid(ns,nphi)
    value = np.zeros((3,3))
    for sign in (-1,1):
        value += np.einsum('ijn,n->ij',stress_components(point[0]-b,point[1]-sign*eta,wall,ell),w)
    return value


def periodic_data():
    n = 7
    x = 2*np.pi*np.arange(n)/n
    modes = np.fft.fftfreq(n,d=1/n)
    derivative = np.fft.ifft(1j*modes[:,None]*np.fft.fft(np.eye(n),axis=0),axis=0).real
    derivatives = [np.kron(derivative,np.eye(n)),np.kron(np.eye(n),derivative)]
    x,y = np.meshgrid(x,x,indexing='ij')
    x,y = x.ravel(),y.ravel()
    perturbation = np.empty((n*n,2,2))
    perturbation[:,0,0] = .3*np.cos(x)+.1*np.sin(y)
    perturbation[:,1,1] = -.2*np.cos(y)+.07*np.sin(x)
    perturbation[:,0,1] = perturbation[:,1,0] = .08*np.sin(x+y)
    field = np.cos(x)+.4*np.sin(2*y)+.2*np.cos(x-y)
    source = 1+.3*np.cos(x+y)
    return derivatives,perturbation,field,source


def laplacian(amplitude,derivatives,perturbation):
    metric = np.eye(2)+amplitude*perturbation
    measure = np.sqrt(np.linalg.det(metric))
    inverse = np.linalg.inv(metric)
    density = sum(derivatives[i]@np.diag(measure*inverse[:,i,j])@derivatives[j]
                  for i in range(2) for j in range(2))
    root_inverse = np.diag(measure**-.5)
    return root_inverse@density@root_inverse,measure


def metric_variation():
    derivatives,h,field,source = periodic_data()
    lap,_ = laplacian(0.,derivatives,h)
    trace = np.trace(h,axis1=1,axis2=2)
    weight = np.diag(trace/4)
    variation = -weight@lap-lap@weight+sum(derivatives[i]@
        np.diag(trace*int(i==j)/2-h[:,i,j])@derivatives[j] for i in range(2) for j in range(2))
    a = .3**2/2
    heat,dheat = expm_frechet(a*lap,a*variation)
    smoothed = heat@field
    # The half-density field changes with the metric even at fixed scalar O.
    measure_term = 2*np.dot(source*smoothed,heat@(trace*field/4))/np.sqrt(2)
    heat_term = 2*np.dot(source*smoothed,dheat@field)/np.sqrt(2)
    predicted = measure_term+heat_term
    controls = []
    for step in (1e-4,5e-5):
        matrices,values = [],[]
        for amplitude in (-step,step):
            operator,measure = laplacian(amplitude,derivatives,h)
            matrix = expm(a*operator)
            q = matrix@(np.sqrt(measure)*field)
            matrices.append(matrix)
            values.append(float(np.dot(source,q*q)/np.sqrt(2)))
        finite = (matrices[1]-matrices[0])/(2*step)
        energy_finite = (values[1]-values[0])/(2*step)
        controls.append(dict(step=step,heat_error=float(np.linalg.norm(finite-dheat)/np.linalg.norm(dheat)),
            source_values=values,source_derivative=energy_finite,
            source_error=float(abs(energy_finite/predicted-1))))
    return dict(controls=controls,source_predicted=float(predicted),measure_term=float(measure_term),
        heat_term=float(heat_term),omit_heat_error=float(abs(heat_term/predicted)),
        commutator_norm=float(np.linalg.norm(lap@variation-variation@lap)),
        symmetry_error=float(np.linalg.norm(variation-variation.T)))


def make_report():
    wall = .04
    rows = []
    mass = [float(2*np.sum(prepared.source_grid(ns,nphi)[2])) for ns,nphi in ((192,384),(256,512))]
    for ell in (.16,.08,.04):
        expected = closed_moments(wall,ell)
        coarse,fine = [radial_moments(wall,ell,n) for n in (128,256)]
        actual = []
        for point in ((.2,0.),(-.30361186526521566,-.7464844613185884)):
            low,high = [actual_stress(point,wall,ell,ns,nphi) for ns,nphi in ((192,384),(256,512))]
            actual.append(dict(point=point,coarse=low.tolist(),fine=high.tolist(),
                source_refinement=float(np.linalg.norm(low-high)/np.linalg.norm(high))))
        tau = -16*np.pi*wall*fine[0]
        rows.append(dict(wall=wall,ell=ell,closed=expected.tolist(),coarse=coarse.tolist(),fine=fine.tolist(),
            relative_error=float(np.max(np.abs(fine/expected-1))),
            radial_refinement=float(np.max(np.abs((fine-coarse)/expected))),
            compatibility_error=float(abs(tau/(32*np.pi*fine[1])-1)),
            actual_integrated_normal=mass[1]*fine[0],actual_integrated_trace=mass[1]*tau,
            actual_source=actual))
    variation = metric_variation()
    gates = dict(moments=max(r['relative_error'] for r in rows)<1e-7,
        radial_refinement=max(r['radial_refinement'] for r in rows)<1e-7,
        global_zero_momentum=max(r['compatibility_error'] for r in rows)<1e-7,
        actual_source=abs(mass[0]/mass[1]-1)<1e-7 and
            max(a['source_refinement'] for r in rows for a in r['actual_source'])<1e-7,
        heat_metric_derivative=all(variation['controls'][1][key]<1e-6 and
            (variation['controls'][1][key]<variation['controls'][0][key] or
             max(r[key] for r in variation['controls'])<1e-8) for key in ('heat_error','source_error')),
        omitted_heat_detected=variation['omit_heat_error']>1e-3)
    paths = [PROTOCOL,'scripts/holographic_bulk_heat_wall.py','tests/test_holographic_bulk_heat_wall.py',
             'scripts/holographic_bulk_metric.py','scripts/entropy_remainder_bounds.py',
             'scripts/holographic_report_replay.py']
    return dict(rows=rows,source_mass=mass,metric_variation=variation,gates=gates,
        all_gates_pass=all(gates.values()),provenance={p:sha(ROOT/p) for p in paths},
        scope='Candidate heat source, finite tangential integrals and necessary zero-mode compatibility; not a full quantum metric/reference variation, global selected solution or entropy.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    report = json.loads(json.dumps(make_report()))
    if args.verify:
        verify(json.loads(OUT.read_text()),report)
        print('Full heat-wall replay matches')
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
