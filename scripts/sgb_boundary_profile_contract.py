"""Symbolic boundary-profile contract plus independent production-jet checks."""
import argparse
import json
from pathlib import Path

import mpmath as mp
import sympy as s
import sgb_native_horizon as native
from sgb_split_radial_design import digest

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/'data/derived/sgb-boundary-profile-contract-v1'


def field_jets(fields,r,u):
    return [s.diff(f,r,dr,u,du) for f in fields for dr,du in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    h1,h1r,h2,h2r,h3,h4,h4r,k0,k1,c,b,kr,wr = s.symbols('h1 h1r h2 h2r h3 h4 h4r K0 K1 c b kref wref')
    null = -h1+k0*(2*h2-h4)
    kappa = c*(-h1r+k1*(2*h2-h4)+k0*(2*h2r-h4r))-b*h3
    omega = h2-h4
    slope,e = (kappa-kr)/c,wr-omega
    changes = {h1:h1+null+2*k0*e,h1r:h1r+slope+2*k1*e,h2:h2+e}
    transformed = [s.simplify(q.subs(changes,simultaneous=True)) for q in (null,kappa,omega)]
    assert transformed==[0,kr,wr]
    correction = s.Matrix([null+2*k0*e,slope+2*k1*e,e])
    variables = (h1,h1r,h2,h2r,h3,h4,h4r,kr,wr)
    assert all(s.diff(v,x,y)==0 for v in correction for x in variables for y in variables)
    assert all(s.simplify(v.subs({x:0 for x in variables}))==0 for v in correction)
    assert all(s.simplify(v)==0 for v in (transformed[0],(transformed[1]-kr)/c,wr-transformed[2]))
    r,u = s.symbols('r u',positive=True)
    p = s.Rational(9,5)
    a = s.Rational(3,5)
    f,g = 3*p*p/r**2-2*p**3/r**3,p**3/r**2-p**4/r**3
    assert [f.subs(r,p),s.diff(f,r).subs(r,p),g.subs(r,p),s.diff(g,r).subs(r,p)]==[1,0,0,1]
    assert all(s.limit(v,r,s.oo)==0 and s.limit(r*v,r,s.oo)==0 for v in (f,g))
    fields = [(1+u*u)/r**2,2*(1-u*u)/r**3,(1+u*u)/r**4]
    fields.append(fields[2]+(1-u*u)/r**2)
    K = 4*a*a*r*r*(1-u*u)/((r*r+a*a*u*u)*((r*r+a*a*u*u)*(r*r+a*a)+2*a*a*r*(1-u*u)))
    K0,K1 = K.subs(r,p),s.diff(K,r).subs(r,p)
    bh = [v.subs(r,p) for v in fields]
    br = [s.diff(v,r).subs(r,p) for v in fields]
    sigma = p*p+a*a*u*u
    kap = p/(2*sigma)*(-br[0]+K1*(2*bh[1]-bh[3])+K0*(2*br[1]-br[3]))-(p-1)/(4*p)*bh[2]
    D = -bh[0]+K0*(2*bh[1]-bh[3])
    S = 2*sigma/p*(kap-kap.subs(u,0))
    E = (bh[1]-bh[3]).subs(u,0)-(bh[1]-bh[3])
    independent = [f*D+g*S+2*f*K0*E+2*g*K1*E,f*E,s.Integer(0),s.Integer(0)]
    raw_jets = field_jets(fields,r,u)
    exact_jets = field_jets(independent,r,u)
    fn = s.lambdify((r,u),raw_jets,'mpmath',cse=True)
    records = []
    for rs in ('1.8','2.7','10','100'):
        for us in ('0','.37','.99'):
            exact = [v.subs({r:s.Rational(rs),u:s.Rational(us)}) for v in exact_jets]
            pairs,errors = {},{}
            for digits in (80,100):
                with mp.workdps(digits):
                    rv,uv,pv,av = mp.mpf(rs),mp.mpf(us),mp.mpf(9)/5,mp.mpf(3)/5
                    data = native.profiles(fn,av,pv,uv)
                    actual = native.correction(data,pv,rv)
                    expected = [mp.mpf(int(v.p))/int(v.q) for v in exact]
                    pairs[str(digits)] = dict(actual=[mp.nstr(v,50) for v in actual],expected=[mp.nstr(v,50) for v in expected])
                    errors[str(digits)] = mp.nstr(max(abs(v-w)/(1+abs(w)) for v,w in zip(actual,expected)),30)
            records.append(dict(r=rs,u=us,pairs=pairs,errors=errors,
                                passed=pairs['80']==pairs['100'] and pairs['100']['actual']==pairs['100']['expected']))
    paths = [Path(__file__),Path(native.__file__)]+[ROOT/'scripts'/f'{name}.py' for name in ('sgb_nullness_profile','sgb_kappa_profile','sgb_omega_profile')]
    report = dict(symbolic_boundary_result=[str(v) for v in transformed],linearity=True,
                  idempotence_and_identity_on_compliant_fields=True,
                  constant_and_inverse_radius_field_terms_unchanged=True,H3_H4_unchanged=True,
                  rows=records,passed=all(row['passed'] for row in records),
                  max_relative_jet_error=max(float(v) for row in records for v in row['errors'].values()),
                  hashes={str(p.relative_to(ROOT)):digest(p) for p in paths},
                  scope='Generic boundary-value algebra,reference quantities linear at u0,f/g decay.Synthetic rational-spin field production jets independently differentiated at12points. Not full global basis/design certification or physical charge proof.')
    path = OUT/'report.json'
    if args.verify:
        assert json.loads(path.read_text())==report
        print('Boundary-profile contract replay matches',flush=True)
    else:
        OUT.mkdir(parents=True,exist_ok=False)
        path.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({k:v for k,v in report.items() if k not in ('rows','hashes')},indent=2),flush=True)
    assert report['passed']


if __name__=='__main__':
    main()
