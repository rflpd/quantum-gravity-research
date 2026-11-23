"""Verify diagnostic profile identities, boundary enforcement and axis drift."""
import argparse
import hashlib
import json
from pathlib import Path

import mpmath as mp
import numpy as np
import sympy as s
from sgb_infinity_profile import boundary_data,defects,infinity_jets
from sgb_spectral_precision_audit import polynomial_jets,spectral_jets
from sgb_rotating_clustered import compare

ROOT = Path(__file__).resolve().parents[1]
FIT = ROOT/'data/derived/sgb-covered-radial-sequence-v1/report.json'
OUT = ROOT/'data/derived/sgb-infinity-profile-audit-v1/report.json'


def compute():
    x,h = s.symbols('x h',nonzero=True)
    f,g = 1-3*(x/h)**2+2*(x/h)**3,x*(1-x/h)**2
    assert [s.simplify(e) for e in (f.subs(x,0)-1,s.diff(f,x).subs(x,0),g.subs(x,0),s.diff(g,x).subs(x,0)-1)]==[0]*4
    assert all(s.simplify(e)==0 for e in (f.subs(x,h),g.subs(x,h),s.diff(f,x).subs(x,h),s.diff(g,x).subs(x,h)))
    rows = []
    with mp.workdps(100):
        a = mp.mpf(float(.85))
        rp = mp.mpf(float(1+np.sqrt(1-.85**2)))
        root = 1+mp.sqrt(1-a*a)
        for fit in json.loads(FIT.read_text())['rows']:
            coeff = np.array(fit['coefficients']).reshape(4,fit['n']+1,16)
            data = boundary_data(coeff)
            errors, horizon, jets, axes = [],[],[],[]
            for us in ('0','.319','.9346353082573287','.997','1'):
                u = mp.mpf(us)
                d = defects(data,rp,u)
                polynomials = polynomial_jets(u,30,'legendre')
                for k in range(3):
                    v = [mp.fsum(c*polynomials[2*j][k] for j,c in enumerate(field))+d[i][0][k] for i,field in enumerate(data[0])]
                    dx = [mp.fsum(c*polynomials[2*j][k] for j,c in enumerate(field))+d[i][1][k] for i,field in enumerate(data[1])]
                    c = data[2] if k==0 else 0
                    errors += list(map(abs,(v[0],v[1]-rp*dx[2]/2,v[2]+rp*dx[2],v[3]+rp*dx[2],v[2]-c,rp*dx[0]+v[2],rp*dx[3]+v[2])))
                at_horizon = infinity_jets(d,rp/root,rp,root)
                horizon += [abs(at_horizon[6*i+j]) for i in range(4) for j in (0,1,2,4,5)]
            for xs in ('.01','.5','.99'):
                xv = mp.mpf(xs)
                before = spectral_jets(coeff[2],range(0,31,2),xv,mp.mpf(1),rp)[0]-spectral_jets(coeff[3],range(0,31,2),xv,mp.mpf(1),rp)[0]
                correction = infinity_jets(defects(data,rp,mp.mpf(1)),xv,rp,root)
                axes.append(dict(x=float(xv),before=float(before),after=float(before+correction[12]-correction[18])))
            r,u = rp/mp.mpf('.3'),mp.mpf('.371')
            actual = infinity_jets(defects(data,rp,u),rp/r,rp,root)
            for field in range(4):
                value = lambda rr,uu: infinity_jets(defects(data,rp,uu),rp/rr,rp,root)[6*field]
                for j,orders in enumerate(((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))):
                    jets.append(abs(actual[6*field+j]-mp.diff(value,(r,u),orders)))
            assert max(errors+horizon+jets)<mp.mpf('1e-65')
            rows.append(dict(n=fit['n'],boundary_max=float(max(errors)),horizon_value_slope_max=float(max(horizon)),jet_check_max=float(max(jets)),axis_samples=axes))
    paths = [Path(__file__),FIT]+[ROOT/'scripts'/p for p in ('sgb_infinity_profile.py','sgb_spectral_precision_audit.py','sgb_rotating_clustered.py')]
    return dict(rows=rows,symbolic_profiles=[str(f),str(g)],hashes={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},
                scope='Exact-infinity diagnostic projection of frozen coefficients; preserves horizon values/first radial derivatives, not global equations or exact axis regularity. No refit.')


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    report = compute()
    if args.verify:
        compare(json.loads(OUT.read_text()),report)
        print('Infinity profile audit replay passed')
    else:
        OUT.parent.mkdir(parents=True,exist_ok=False)
        OUT.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report['rows'],indent=2))


if __name__=='__main__':
    main()
