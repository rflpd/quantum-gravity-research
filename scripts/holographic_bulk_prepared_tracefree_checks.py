#!/usr/bin/env python3
"""Check original complex heat shift and Gaussian norm algebra, not propagation."""
import hashlib
import json
from pathlib import Path
import numpy as np
from scipy.integrate import quad
from holographic_bulk_continuum_preparation import ContinuumPreparation

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'data/derived/holographic-prepared-tracefree-20261026/checks-v1.json'
ell=.16
obj=ContinuumPreparation.__new__(ContinuumPreparation)
obj.bx=np.array([-.2,.3,-.2,.3])
obj.by=np.array([-.45,-.8,.45,.8])
errs=[]; wrong=[]
for x in [-.25,.07,.4]:
    for y in [-.5,.5]:
        f,grad=obj.source(x,y)
        for shift in [.025,.06,.1]:
            fs,gs=obj.source(x+1j*shift,y)
            phase=np.exp(shift**2/(2*ell**2)-1j*shift*(x-obj.bx)/ell**2)
            expected_grad=np.stack((phase*(grad[0]-1j*shift/ell**2*f),phase*grad[1]))
            scale=max(float(np.max(np.abs(fs))),1.e-30)
            errs.append(float(np.max(np.abs(fs-phase*f)))/scale)
            errs.append(float(np.max(np.abs(gs-expected_grad)))/max(float(np.max(np.abs(gs))),1.e-30))
            wrong.append(float(np.max(np.abs(fs-np.exp(-1j*shift*(x-obj.bx)/ell**2)*f)))/scale)

# Exact nonperiodic model K=f^2=exp(-x^2/ell^2), unitary Fourier convention.
# This tests the bilinear threshold and Parseval normalization independently.
rows=[]
norm0=ell*np.sqrt(np.pi/2)
for fraction in [.1,.5,.9]:
    sigma=fraction*ell**2/4
    coefficient=1/(2*sigma)-2/ell**2
    # Scale the quadrature to avoid a narrow Gaussian integration window.
    lhs=norm0/np.sqrt(coefficient)*quad(lambda r:np.exp(-r*r),-np.inf,np.inf)[0]
    freq_coefficient=ell**2/2-2*sigma
    backward_norm=(ell**2/2)/np.sqrt(freq_coefficient)*quad(lambda r:np.exp(-r*r),-np.inf,np.inf)[0]
    rhs=np.sqrt(2*np.pi*sigma)*backward_norm
    rows.append({'sigma':sigma,'relative_error':float(abs(lhs/rhs-1)),
                 'squared_norm_ratio':float(backward_norm/norm0),
                 'exact_ratio':float(1/np.sqrt(1-fraction))})

# Completing the square in the convolution of the two original Gaussian legs.
conv=[]
for k in [0.,2.,7.,15.]:
    measured=quad(lambda p:np.exp(-ell**2*(p*p+(k-p)**2)/2),-np.inf,np.inf)[0]
    exact=np.sqrt(np.pi)/ell*np.exp(-ell**2*k*k/4)
    conv.append(float(abs(measured/exact-1)))
gates={
 'actual_source_complex_shift_and_gradient':max(errs)<2.e-13,
 'adverse_missing_growth_detected':max(wrong)>.1,
 'gaussian_average_parseval':max(r['relative_error'] for r in rows)<1.e-12,
 'bilinear_fourier_convolution':max(conv)<1.e-10,
 'strict_margin_and_endpoint':bool(all(1/(2*r['sigma'])-2/ell**2>0 for r in rows)
     and abs(1/(2*(ell**2/4))-2/ell**2)<1.e-12),
 'norm_growth_matches_threshold':max(abs(r['squared_norm_ratio']/r['exact_ratio']-1) for r in rows)<1.e-12
}
paths=['docs/holographic_bulk_prepared_tracefree_argument_20261026.md',
       'scripts/holographic_bulk_prepared_tracefree_checks.py',
       'scripts/holographic_bulk_continuum_preparation.py',
       'scripts/holographic_bulk_heat_preparation.py',
       'scripts/holographic_bulk_source_functional_derivatives.py']
report={'all_pass':all(gates.values()),'gates':gates,
        'max_actual_source_error':max(errs),'max_adverse_error':max(wrong),
        'rows':rows,'convolution_errors':conv,
        'scope':'Source implementation and Gaussian algebra only. No tensor evolution or entropy claim.',
        'input_sha256':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in paths}}
OUT.parent.mkdir(parents=True,exist_ok=True)
if OUT.exists():
    if json.loads(OUT.read_text())!=report:raise SystemExit('Refusing different evidence overwrite.')
else:OUT.write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
raise SystemExit(0 if report['all_pass'] else 1)
