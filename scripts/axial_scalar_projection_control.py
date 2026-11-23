#!/usr/bin/env python3
"""L=2,M=0 angular vertex and submass KG normalization controls."""

import json
from pathlib import Path
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.special import sph_harm
import sympy as sp
from massive_horizon_channel_gate import ROOT, source, sha


def coefficient(li, mi, lj, mj):
    for ell, azimuth in ((li,mi),(lj,mj)):
        if ell < 0 or int(ell)!=ell or int(azimuth)!=azimuth or abs(azimuth)>ell:
            raise ValueError('Invalid spherical harmonic index')
    if mi+mj != 0 or mj == 0:
        return 0j
    if li == lj+1:
        a = np.sqrt(((lj+1)**2-mj*mj)/((2*lj+1)*(2*lj+3)))
    elif li == lj-1:
        a = np.sqrt((lj*lj-mj*mj)/((2*lj-1)*(2*lj+1)))
    else:
        return 0j
    return 1j*mj*(-1.)**mi*np.sqrt(15/(8*np.pi))*a


def quadrature(li,mi,lj,mj,n):
    x, weights = leggauss(n)
    theta = np.arccos(x)[:,None]
    phi = (np.arange(32)*2*np.pi/32)[None,:]
    # X^phi_20=sqrt(15/(8*pi))*cos(theta); X^theta_20=0.
    integrand = (np.sqrt(15/(8*np.pi))*x[:,None]*sph_harm(mi,li,phi,theta)
                 *1j*mj*sph_harm(mj,lj,phi,theta))
    return np.sum(weights[:,None]*integrand)*2*np.pi/32


def calculate():
    receipt = source()
    w = sp.Symbol('omega',positive=True)
    normalizer = 1/sp.sqrt(4*sp.pi*w)
    kg = sp.simplify(2*w*2*sp.pi*normalizer**2)
    source_match = sp.simplify(sp.sqrt(w/sp.pi)/(2*w)-normalizer)
    rows = []
    for li in range(4):
        for lj in range(4):
            for mi in range(-li,li+1):
                for mj in range(-lj,lj+1):
                    c = coefficient(li,mi,lj,mj)
                    values = [quadrature(li,mi,lj,mj,n) for n in (20,32)]
                    rows.append(dict(indices=[li,mi,lj,mj],coefficient=[c.real,c.imag],
                                     quadrature_error=max(abs(v-c) for v in values),
                                     antisymmetry_error=abs(c+coefficient(lj,mj,li,mi))))
    error = max(r['quadrature_error'] for r in rows)
    antisym = max(r['antisymmetry_error'] for r in rows)
    # Ordered distinct-mode pair vertex: -i*(wi-wj)*Cij times radial factors.
    c = coefficient(1,1,2,-1)
    wi,wj = .2,.3
    vertex = -1j*(wi-wj)*c
    wrong_sum_vertex = -1j*(wi+wj)*c
    return dict(status='AXIAL_20_VERTEX_CONTROL_NOT_STRESS_RESPONSE',source=receipt,
                script_sha256=sha(Path(__file__).read_bytes()),
                normalization=str(normalizer),kg_delta_coefficient=str(kg),
                source_normalization_difference=str(source_match),rows=rows,
                max_quadrature_error=error,max_antisymmetry_error=antisym,
                negative_control_vertex_error=abs(vertex-wrong_sum_vertex),
                all_checks_pass=bool(kg==1 and source_match==0 and error<1e-12 and antisym<1e-12
                                     and abs(vertex-wrong_sum_vertex)>.01),
                scope='Minimal scalar; unit-sphere axial vector; L=2,M=0; no conjugates on scalar pair',
                limitations=['Pair-annihilation vertex only, not occupation-weighted stress commutator.',
                             'External angular modes other than 20 and the tensor angular vertex not implemented.',
                             'No contact terms, renormalization, mode sum or gravitational frequency shift.'])


if __name__=='__main__':
    report = calculate()
    out = ROOT/'data/derived/axial-scalar-projection-v1/report.json'
    out.parent.mkdir(parents=True,exist_ok=True)
    out.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({k:v for k,v in report.items() if k!='rows'},indent=2))
    if not report['all_checks_pass']:
        raise AssertionError('Angular projection failed; results retained')
