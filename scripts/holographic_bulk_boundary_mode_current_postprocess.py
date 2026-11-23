#!/usr/bin/env python3
"""Exact processing of the preserved current derivation; retains failed v1."""
import hashlib
import json
from pathlib import Path
import sympy as s

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'data/derived/holographic-bulk-boundary-mode-current-postprocess-v1'


def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()


def main():
    OUT.mkdir(exist_ok=False)
    names=['scripts/holographic_bulk_boundary_mode_current_postprocess.py',
           'docs/holographic_bulk_boundary_mode_current_correction_20261024.md',
           'data/derived/holographic-bulk-boundary-mode-current-v1/report.json']
    inputs={n:sha(ROOT/n) for n in names}
    old=json.loads((ROOT/names[-1]).read_text())
    z,k,kap=s.symbols('z k kappa',positive=True)
    chif=s.Function('chi');chi=chif(z)
    loc={'z':z,'k':k,'kappa':kap,'chi':chif,'I':s.I,'Derivative':s.Derivative}
    current=[s.sympify(v,locals=loc) for v in old['density_current']]
    primitive=s.I*k*((1-k*k*z*z/2)*s.diff(chi,z)**2+2*k*k*chi**2)/(4*kap)
    low=s.simplify(primitive.subs({s.diff(chi,z):0,chi:1}))
    high=s.simplify(primitive.subs({s.diff(chi,z):0,chi:0}))
    integrated=s.simplify(high-low)
    # Boundary stress from the extrinsic curvature and AdS counterterm.
    lam,hh=s.symbols('lambda H')
    eta=s.diag(-1,1);h2=s.Matrix([[hh,hh],[hh,hh]])
    gamma=eta/z**2+lam*h2
    extrinsic=-z*gamma.diff(z)/2
    trace=s.simplify(s.trace(gamma.inv()*extrinsic))
    ren=s.simplify(-(extrinsic-trace*gamma+gamma)/kap)
    by_res=ren.diff(lam).subs(lam,0)-h2/kap
    positive_charge=-(s.I*k)**3/(2*kap)
    canonical_charge=-positive_charge
    sig1=-s.I*k/(2*s.sqrt(kap));sig2=s.I*k/(2*s.sqrt(kap))
    dsig1=s.I*k*sig1;dsig2=-s.I*k*sig2
    scalar=s.simplify(dsig2*sig1-dsig1*sig2)
    checks={
      'failed_v1_preserved':old['all_pass'] is False,
      'canonical_P_factor_half_preserved':old['canonical_P_relation']['half'] is True,
      'exact_radial_primitive':s.simplify(current[0]-s.diff(primitive,z))==0,
      'upper_endpoint_zero':high==0,
      'Brown_York_linearization':all(s.simplify(v)==0 for v in by_res),
      'canonical_charge_orientation':s.simplify(integrated-canonical_charge)==0,
      'canonical_boundary_scalar_norm':s.simplify(integrated-scalar)==0,
      'inputs_unchanged':all(sha(ROOT/n)==v for n,v in inputs.items()),
    }
    (OUT/'script.py').write_bytes(Path(__file__).read_bytes())
    report={'inputs':inputs,'checks':checks,'all_pass':all(checks.values()),
      'primitive':str(primitive),'lower_endpoint':str(low),'upper_endpoint':str(high),
      'integrated_current_density':str(integrated),'canonical_boundary_scalar_density':str(scalar),
      'Brown_York_trace_K':str(trace),'Brown_York_tensor':str(ren),
      'positive_energy_charge_variation':str(positive_charge),
      'current_orientation':'delta_2 Theta[h1]-delta_1 Theta[h2]; minus positive-energy charge variation',
      'scope':'Full-slice free boundary-mode normalization, formal Fourier density with compact radial cutoff; wavepacket/domain qualifications required.',
      'physical_full_covariance_established':False,'selected_source_residual_computed':False,
      'wedge_RT_charge_evaluated':False,'artifacts':{'script.py':sha(OUT/'script.py')}}
    with (OUT/'report.json').open('x') as f:json.dump(report,f,indent=2);f.write('\n')
    print(json.dumps({'all_pass':report['all_pass'],'checks':checks,'integrated':str(integrated)}))
    raise SystemExit(0 if report['all_pass'] else 1)


if __name__=='__main__':main()
