#!/usr/bin/env python3
"""Exact metric-mode and rational-kernel checks for the regular free sector."""
import hashlib
import json
from pathlib import Path
import sympy as s

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'data/derived/holographic-bulk-boundary-mode-kernel-v1'


def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()


def main():
    OUT.mkdir(exist_ok=False)
    names=['scripts/holographic_bulk_boundary_mode_kernel.py',
           'docs/holographic_bulk_boundary_mode_completion_20261024.md',
           'data/derived/holographic-bulk-boundary-mode-current-postprocess-v1/report.json']
    inputs={n:sha(ROOT/n) for n in names}
    z,r,E,kap=s.symbols('z r E kappa',positive=True)
    dt,dx=s.symbols('dt dx',real=True)
    g=s.diag(-1,1,1)/z**2
    indices=[(0,0),(0,1),(0,2),(1,1),(1,2),(2,2)]
    chi=s.exp(-E*z)*(1+E*z+(E*z)**2/2)
    f=-2*s.I*s.sqrt(kap)/E # amplitude per unit sigma
    rows=[]
    checks={}
    for eta in (-1,1):
        vec=chi*s.Matrix([f*(s.Rational(1,2)-z*z*E*E/4),
                          z*(-s.I*E*f)/2,
                          -eta*f*(s.Rational(1,2)+z*z*E*E/4)])
        def der(v,axis,field=True):
            if axis==1:return s.diff(v,z)
            return (-s.I*E if axis==0 else s.I*eta*E)*v if field else 0
        actual=s.Matrix(3,3,lambda a,b:s.simplify(sum(
            vec[c]*der(g[a,b],c,False)+g[c,b]*der(vec[c],a)+g[a,c]*der(vec[c],b)
            for c in range(3))))
        ss=E*z;poly=1+ss+ss**2/2
        amp=s.exp(-ss)*s.Matrix([-poly,-s.I*(1-ss**2/2)/2,eta*poly,
                                 ss,-eta*s.I*(1+ss**2/2)/2,-poly])
        residuals=[s.simplify(actual[a,b]-s.sqrt(kap)*E**2*amp[j])
                   for j,(a,b) in enumerate(indices)]
        limits=[s.limit(actual[a,b]/E**2,E,0,dir='+') for a,b in indices]
        checks[f'lie_components_eta_{eta}']=all(q==0 for q in residuals)
        checks[f'infrared_coefficients_eta_{eta}']=all(not q.has(s.oo,s.zoo,s.nan) for q in limits)
        rows.append({'eta':eta,'metric_amplitudes':[str(actual[a,b]) for a,b in indices],
                     'infrared_h_over_E_squared':[str(q) for q in limits]})
    # Exact tt/tt covariance after the two chiral E integrals.
    polynomial=s.Poly((1+E*z+E**2*z*z/2)*(1+E*r+E**2*r*r/2),E)
    moments=[]
    for eta in (-1,1):
        aa=z+r+s.I*dt-s.I*eta*dx
        value=sum(coef*s.factorial(power[0]+3)/aa**(power[0]+4)
                  for power,coef in polynomial.terms())*kap/(4*s.pi)
        moments.append(value)
    boundary=s.simplify(sum(moments).subs({z:0,r:0}))
    expected=3*kap/(2*s.pi)*(1/(dt-dx)**4+1/(dt+dx)**4)
    checks['boundary_tt_covariance']=s.simplify(boundary-expected)==0
    checks['inputs_unchanged']=all(sha(ROOT/n)==h for n,h in inputs.items())
    (OUT/'script.py').write_bytes(Path(__file__).read_bytes())
    report={'inputs':inputs,'checks':checks,'all_pass':all(checks.values()),
            'component_order':['tt','tz','tx','zz','zx','xx'],'mode_rows':rows,
            'tt_covariance_by_chirality':[str(q) for q in moments],
            'boundary_tt_covariance_separated':str(expected),
            'boundary_distribution_prescription':'Positive-frequency boundary value; displayed separated rational formula omits i0 notation only.',
            'scope':'Exact free boundary-mode coefficients and kernel; physical full contour and sourced constraints remain open.',
            'selected_source_residual_computed':False,'physical_full_covariance_established':False,
            'artifacts':{'script.py':sha(OUT/'script.py')}}
    with (OUT/'report.json').open('x') as out:json.dump(report,out,indent=2);out.write('\n')
    print(json.dumps({'all_pass':report['all_pass'],'checks':checks}))
    raise SystemExit(0 if report['all_pass'] else 1)


if __name__=='__main__':main()
