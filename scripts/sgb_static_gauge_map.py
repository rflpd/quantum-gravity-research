"""Map static areal gauge to common rr/angular H3; preserve invariant checks."""
import argparse
import hashlib
import json
from pathlib import Path
import sympy as s

ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT / 'data/derived/sgb-static-metric-solution-v1/report.json'
OUT = ROOT / 'data/derived/sgb-static-gauge-map-v1/report.json'


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    raw = INPUT.read_bytes()
    data = json.loads(raw)
    r = s.symbols('r',positive=True)
    clean = lambda e:s.factor(s.cancel(e))
    f = 1-2/r
    f1 = s.sympify(data['F1'],locals={'r':r})
    gtt1 = s.sympify(data['gtt1'],locals={'r':r})
    m1 = s.sympify(data['m1'],locals={'r':r})
    c = s.symbols('c:7')
    trial = sum(c[i]*r**(1-i) for i in range(7))
    ode = r*(r-2)*s.diff(trial,r)-(r-1)*trial-r*r*f1/2
    solutions = s.solve(s.Poly(s.fraction(s.together(ode))[0],r).coeffs(),c,dict=True)
    assert len(solutions)==1
    xi = clean(trial.subs(solutions[0]))
    h1 = clean(gtt1-xi*s.diff(f,r))
    h3 = clean(2*xi/r)
    transformed_rr = clean(-f1/f**2-xi*s.diff(f,r)/f**2+2*s.diff(xi,r)/f)
    assert clean(transformed_rr-h3/f)==0
    homogeneous = s.sqrt(r*(r-2))
    assert s.simplify(r*(r-2)*s.diff(homogeneous,r)-(r-1)*homogeneous)==0
    h30 = s.limit(h3,r,s.oo)
    h31 = s.limit(r*(h3-h30),r,s.oo)
    assert clean(h30+h31)==0
    assert s.limit(h1,r,s.oo)==0
    assert h1.subs(r,2)==0
    assert clean(xi.subs(r,2)-s.sympify(data['horizon_shift']))==0
    # Misner-Sharp mass in R=r+zeta*xi: M=R*(1-g^rr*(dR/dr)^2)/2.
    invrr1 = clean(f1+xi*s.diff(f,r)-2*f*s.diff(xi,r))
    mass1 = clean(xi*(1-f)/2-r*(invrr1+2*f*s.diff(xi,r))/2)
    assert clean(mass1-m1)==0 and s.limit(mass1,r,s.oo)==0
    kappa1 = clean(-(s.diff(h1,r).subs(r,2)+s.diff(f,r).subs(r,2)*h3.subs(r,2))/4)
    assert kappa1==s.Rational(73,480)
    # Local coefficient of sqrt(r-2) from adding C*homogeneous cannot be smooth.
    radial_scale = s.limit(xi/r,r,s.oo)
    cancel_scale_C = -radial_scale
    report = dict(input_sha256=hashlib.sha256(raw).hexdigest(),
        map='R_areal = r + zeta*xi(r); M_ADM=1; time unchanged',
        xi=str(xi),H1=str(h1),H3=str(h3),H4=str(h3),
        homogeneous_solution=str(homogeneous),
        smooth_branch_homogeneous_coefficient='0',
        asymptotic_radial_scale=str(radial_scale),H3_infinity=str(h30),H3_inverse_r=str(h31),
        horizon_areal_shift=str(xi.subs(r,2)),surface_gravity_correction=str(kappa1),
        mass_correction=str(mass1),ADM_mass_correction='0',
        alternative_zero_scale_C=str(cancel_scale_C),
        alternative_issue='Nonzero C adds square-root behavior at coordinate horizon; do not require both zero radial scale and analytic H functions',
        H2='Undetermined at a=0: its t-phi prefactor vanishes. Do not solve or infer it from static metric.',
        scope='Static gauge/normalization regression, not a rotating boundary-value solution')
    if args.verify:
        assert json.loads(OUT.read_text())==report
    else:
        OUT.parent.mkdir(parents=True,exist_ok=True)
        OUT.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2))


if __name__=='__main__':
    main()
