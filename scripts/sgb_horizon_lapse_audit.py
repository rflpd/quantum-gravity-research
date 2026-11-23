"""Independent lapse-based horizon coefficient and leading-pole audit."""
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np
import sympy as s

from sgb_rotating_pilot import basis_jets, local_maps
from sgb_rotating_fit_diagnostics import kappa_row

ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT/'data/derived/sgb-rotating-refinement-v1/report.json'
OUT = ROOT/'data/derived/sgb-horizon-lapse-audit-v1/report.json'


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    a,r,u,p,z = s.symbols('a r u p z',real=True)
    h = s.symbols('h1:5',real=True)
    d = s.symbols('d1:5',real=True)
    fields = [v+w*(r-p) for v,w in zip(h,d)]
    sigma = r*r+a*a*u*u
    delta = r*r-2*r+a*a
    gtt = -(1-2*r/sigma)+z*fields[0]
    gtp = -2*a*r*(1-u*u)/sigma*(1+z*fields[1])
    gpp = (1-u*u)*(r*r+a*a+2*a*a*r*(1-u*u)/sigma)*(1+z*fields[3])
    lapse = -gtt+gtp**2/gpp
    lapse0 = lapse.subs(z,0)
    lapse1 = s.diff(lapse,z).subs(z,0)

    def horizon(expr):
        return s.factor(expr.subs(r,p).subs(a*a,p*(2-p)))

    A0 = horizon(s.diff(lapse0,r))
    A1 = horizon(s.diff(lapse1,r))
    B0 = s.factor((p*p+p*(2-p)*u*u)/(2*(p-1)))
    B1 = B0*h[2]
    k0 = (p-1)/(2*p)
    assert s.factor(A0/B0-4*k0*k0)==0
    # Differentiate kappa^2=A/(4B), rather than using the pilot's K derivative.
    k1 = s.factor((A1/B0-A0*B1/B0**2)/(8*k0))
    direct = s.lambdify((p,u,*h,*d),k1,'numpy',cse=True)
    K = (-2*a*r*(1-u*u)/sigma)**2/((1-u*u)*(r*r+a*a+2*a*a*r*(1-u*u)/sigma))
    inherited_A1 = horizon(-d[0]+s.diff(K,r)*(2*fields[1]-fields[3])+K*(2*d[1]-d[3]))
    assert s.factor(A1-inherited_A1)==0
    assert s.factor(k1-k0/2*(inherited_A1/A0-h[2]))==0
    null_value = horizon(lapse1)
    expected_null = -h[0]+p*(2-p)*(1-u*u)/(p*p+p*(2-p)*u*u)*(2*h[1]-h[3])
    assert s.factor(null_value-expected_null)==0

    # For epsilon=r-p, dt=dv-C/epsilon dr and dphi=dpsi-Omega_H*C/epsilon dr.
    # A constant Omega_H makes the angular square finite; its difference is O(epsilon).
    C0 = 1/(2*k0)
    C1 = -k1/(2*k0*k0)
    pole1 = s.factor(B1-A1*C0*C0-2*A0*C0*C1)
    assert pole1==0
    omitted_correction = s.factor(B1-A1*C0*C0)
    assert omitted_correction != 0
    negative_control = float(omitted_correction.subs({p:s.Rational(3,2),u:s.Rational(1,3),
                            **dict.fromkeys(h,0),**dict.fromkeys(d,0),h[2]:1}))
    assert negative_control != 0

    data = json.loads(INPUT.read_text())
    av = data['a']
    rp = 1+np.sqrt(1-av*av)
    _,kfun = local_maps()
    rows = []
    for row in data['rows']:
        n,lmax = row['n'],row['lmax']
        full = np.array(row['coefficients'])
        errors = []
        for uv in np.linspace(-.993,.993,43):
            jets = (basis_jets(1,uv,n,lmax,rp)@full).reshape(4,6)
            value = float(direct(rp,uv,*jets[:,0],*jets[:,1]))
            errors.append(abs(value-kappa_row(av,uv,n,lmax,kfun)@full))
        rows.append(dict(n=n,lmax=lmax,weighting=row['weighting'],max_difference=max(errors)))
    assert max(row['max_difference'] for row in rows)<1e-9
    report = dict(symbolic=dict(lapse_horizon_first_order=str(null_value),
                    lapse_slope_background=str(A0),radial_pole_background=str(B0),
                    kappa_background=str(k0),kappa_first_order=str(k1),
                    corrected_ingoing_simple_pole=str(pole1),
                    uncorrected_simple_pole=str(omitted_correction)),
                  negative_control=negative_control,rows=rows,
                  scope='Nonextremal leading-pole algebra under smooth Taylor fields, fixed null horizon, constant Omega_H and kappa. Not global regularity or a field-equation solution.',
                  hashes={str(path.relative_to(ROOT)):hashlib.sha256(path.read_bytes()).hexdigest()
                          for path in (INPUT,Path(__file__),ROOT/'scripts/sgb_rotating_fit_diagnostics.py',
                                       ROOT/'scripts/sgb_rotating_pilot.py')})
    if args.verify:
        assert json.loads(OUT.read_text())==report
    else:
        OUT.parent.mkdir(parents=True,exist_ok=True)
        OUT.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(dict(rows=rows,negative_control=negative_control,leading_pole=str(pole1)),indent=2))


if __name__=='__main__':
    main()
