"""Symbolic radial equivalence and unmasked known-answer profile checks."""
import argparse
import json
from pathlib import Path

import mpmath as mp
import sympy as s
import sgb_native_horizon as native
import sgb_stable_boundary_profiles as stable
from sgb_boundary_profile_contract import OUT as SOURCE, ROOT, field_jets
from sgb_split_radial_design import digest

OUT = ROOT/'data/derived/sgb-stable-boundary-profile-check-v1'


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    source = json.loads((SOURCE/'report.json').read_text())
    for name,value in source['hashes'].items():
        assert digest(ROOT/name)==value
    r,p,u = s.symbols('r p u',positive=True)
    f,g = 3*p*p/r**2-2*p**3/r**3,p**3/r**2-p**4/r**3
    actual = stable.radial_profiles(p,r)
    assert all(s.simplify(v-s.diff(expr,r,j))==0 for values,expr in zip(actual,(f,g)) for j,v in enumerate(values))
    assert [actual[0][0].subs(r,p),actual[0][1].subs(r,p),actual[1][0].subs(r,p),actual[1][1].subs(r,p)]==[1,0,0,1]
    fields = [(1+u*u)/r**2,2*(1-u*u)/r**3,(1+u*u)/r**4]
    fields.append(fields[2]+(1-u*u)/r**2)
    fn = s.lambdify((r,u),field_jets(fields,r,u),'mpmath',cse=True)
    records = []
    for old in source['rows']:
        pairs = {}
        for digits in (80,100):
            with mp.workdps(digits):
                rv,uv,pv,av = mp.mpf(old['r']),mp.mpf(old['u']),mp.mpf(9)/5,mp.mpf(3)/5
                data = native.profiles(fn,av,pv,uv)
                values = stable.correction(data,pv,rv)
                pairs[str(digits)] = [mp.nstr(v,50) for v in values]
                if old['r']=='1.8':
                    fr,gr = stable.radial_profiles(pv,rv)
                    assert fr[0]==1 and fr[1]==0 and gr[0]==0 and gr[1]==1
        expected = old['pairs']['100']['expected']
        records.append(dict(r=old['r'],u=old['u'],pairs=pairs,expected=expected,
                            passed=pairs['80']==pairs['100']==expected))
    paths = [Path(__file__),Path(stable.__file__),Path(native.__file__),SOURCE/'report.json',ROOT/'scripts/sgb_boundary_profile_contract.py']
    report = dict(rows=records,passed=all(row['passed'] for row in records),symbolic_radial_equivalence=True,
                  exact_horizon_radial_identities=True,masked_entries=0,
                  hashes={str(path.relative_to(ROOT)):digest(path) for path in paths},
                  scope='All6radial formulas symbolically equivalent;12same rational-field cases unmasked50digit agreement at80/100.Original strict-failure artifact preserved. Not global basis composition,fit or physical qualification.')
    path = OUT/'report.json'
    if args.verify:
        assert json.loads(path.read_text())==report
        print('Stable boundary-profile check replay matches',flush=True)
    else:
        OUT.mkdir(parents=True,exist_ok=False)
        path.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({k:v for k,v in report.items() if k not in ('rows','hashes')},indent=2),flush=True)
    assert report['passed']


if __name__=='__main__':
    main()
