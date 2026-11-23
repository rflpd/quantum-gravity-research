"""Asymptotic coefficient consistency; not charge claims for off-shell metrics."""
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np
import sympy as s

from sgb_rotating_boundaries import field_row
from sgb_rotating_clustered import compare

ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT/'data/derived/sgb-rotating-clustered-v1/report.json'
STATIC = ROOT/'data/derived/sgb-static-gauge-map-v1/report.json'
OUT = ROOT/'data/derived/sgb-asymptotic-charge-audit-v1/report.json'


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    z,R,c,d,e,t,b,a = s.symbols('z R c d e t b a',real=True)
    radius = R*(1-z*c/2)-z*e/2
    gt = -1+(2+z*t)/radius
    gr = (1+2/radius)*(1+z*(c+d/radius))*s.diff(radius,R)**2
    gp = -2*a*(1+z*b)/radius
    mt = s.simplify(s.limit(R*s.diff(gt,z).subs(z,0),R,s.oo)/2)
    ms = s.simplify(s.limit(R*s.diff(gr,z).subs(z,0),R,s.oo)/2)
    dj = s.simplify(-s.limit(R*s.diff(gp,z).subs(z,0),R,s.oo)/2)
    assert s.simplify(mt-(t+c)/2)==0
    assert s.simplify(ms-(d+c)/2)==0
    assert s.simplify(dj-a*(b+c/2))==0
    f = 1-2*(1+z*mt)/R
    B = 1+2*(1+z*ms)/R
    einstein_rr = (-1+1/B)/R**2+s.diff(f,R)/(f*B*R)
    leading_rr = s.simplify(s.limit(R**3*s.diff(einstein_rr,z).subs(z,0),R,s.oo))
    assert s.simplify(leading_rr-(t-d))==0
    static = json.loads(STATIC.read_text())
    r = s.symbols('r',positive=True)
    static_c = s.limit(s.sympify(static['H3'],locals={'r':r}),r,s.oo)
    static_t = s.limit(r*s.sympify(static['H1'],locals={'r':r}),r,s.oo)
    assert s.simplify(static_c+static_t)==0

    data = json.loads(INPUT.read_text())
    nodes,weights = np.polynomial.legendre.leggauss(64)
    rp = 1+np.sqrt(1-.85**2)
    rows = []
    for row in data['rows']:
        n,lmax = row['n'],row['lmax']
        ells = list(range(0,lmax+1,2))
        full = np.array(row['coefficients'])
        values = np.array([[field_row(i,0,u,n,ells)@full for i in range(4)] for u in nodes])
        slopes = np.array([[rp*field_row(i,0,u,n,ells,1)@full for i in range(4)] for u in nodes])
        cv,dv,tv,bv = values[:,2],slopes[:,2],slopes[:,0],values[:,1]
        average = lambda v:float(weights@v/2)
        rows.append(dict(n=n,lmax=lmax,weighting=row['weighting'],
            radial_scale_coefficient_mean=average(cv),
            radial_scale_angular_range=float(np.ptp(cv)),
            radial_scale_anisotropic_max=float(np.max(abs(cv-average(cv)))),
            spatial_mass_proxy_mean=average((dv+cv)/2),
            lapse_mass_proxy_mean=average((tv+cv)/2),
            spin_proxy_mean=average(.85*(bv+cv/2)),
            leading_rr_monopole=average(tv-dv),
            leading_rr_anglewise_max=float(np.max(abs(tv-dv)))))
    paths = (INPUT,STATIC,Path(__file__),ROOT/'scripts/sgb_rotating_boundaries.py',
             ROOT/'scripts/sgb_rotating_clustered.py',
             ROOT/'data/raw/metrics-high-spin-feasibility-v1/2510.05208v2.html')
    report = dict(symbolic=dict(lapse_mass_shift=str(mt),spatial_mass_shift=str(ms),
                    angular_momentum_shift=str(dj),leading_radial_Einstein_coefficient=str(leading_rr),
                    static_mass_balance=str(s.simplify(static_c+static_t))),rows=rows,
                  scope='Charge formulas derived for angle-independent leading asymptotics. Numerical angular averages are proxies for unvalidated off-shell fits, not measured ADM charges.',
                  hashes={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths})
    if args.verify:
        compare(json.loads(OUT.read_text()),report)
    else:
        OUT.parent.mkdir(parents=True,exist_ok=True)
        OUT.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2))


if __name__=='__main__':
    main()
