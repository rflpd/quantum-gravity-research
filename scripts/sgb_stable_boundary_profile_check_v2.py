"""Canonical numeric serialization for the unchanged stable profile formulas."""
import argparse
import json
from pathlib import Path

import mpmath as mp
import sympy as s
import sgb_native_horizon as native
import sgb_stable_boundary_profiles as stable
from sgb_boundary_profile_contract import OUT as SOURCE, ROOT, field_jets
from sgb_split_radial_design import digest

OUT = ROOT/'data/derived/sgb-stable-boundary-profile-check-v2'
FIRST = ROOT/'data/derived/sgb-stable-boundary-profile-check-v1/report.json'


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    first = json.loads(FIRST.read_text())
    source = json.loads((SOURCE/'report.json').read_text())
    for report in (first,source):
        for name,value in report['hashes'].items():
            assert digest(ROOT/name)==value
    assert first['symbolic_radial_equivalence'] and first['exact_horizon_radial_identities']
    r,p,u = s.symbols('r p u',positive=True)
    expected_radial = (3*p*p/r**2-2*p**3/r**3,p**3/r**2-p**4/r**3)
    actual = stable.radial_profiles(p,r)
    assert all(s.simplify(v-s.diff(expr,r,j))==0 for values,expr in zip(actual,expected_radial) for j,v in enumerate(values))
    fields = [(1+u*u)/r**2,2*(1-u*u)/r**3,(1+u*u)/r**4]
    fields.append(fields[2]+(1-u*u)/r**2)
    fn = s.lambdify((r,u),field_jets(fields,r,u),'mpmath',cse=True)
    rows = []
    for old in source['rows']:
        pairs = {}
        for digits in (80,100):
            with mp.workdps(digits):
                rv,uv,pv,av = mp.mpf(old['r']),mp.mpf(old['u']),mp.mpf(9)/5,mp.mpf(3)/5
                values = stable.correction(native.profiles(fn,av,pv,uv),pv,rv)
                pairs[str(digits)] = [mp.nstr(mp.mpf(v),50) for v in values]
                if old['r']=='1.8':
                    f,g = stable.radial_profiles(pv,rv)
                    assert f[0]==1 and f[1]==0 and g[0]==0 and g[1]==1
        expected = old['pairs']['100']['expected']
        rows.append(dict(r=old['r'],u=old['u'],pairs=pairs,expected=expected,passed=pairs['80']==pairs['100']==expected))
    paths = [Path(__file__),Path(stable.__file__),Path(native.__file__),SOURCE/'report.json',FIRST,ROOT/'scripts/sgb_boundary_profile_contract.py']
    report = dict(rows=rows,passed=all(r['passed'] for r in rows),symbolic_radial_equivalence=True,
                  exact_horizon_radial_identities=True,masked_entries=0,
                  hashes={str(p.relative_to(ROOT)):digest(p) for p in paths},
                  scope='Unchanged stable arithmetic; all numbers converted to mpf before50digit serialization so integer zero is0.0.No thresholds/masks. All12known-answer cases rerun at80/100. Prior numerical and serialization failures retained.No global fit.')
    path = OUT/'report.json'
    if args.verify:
        assert json.loads(path.read_text())==report
        print('Stable canonical profile check replay matches',flush=True)
    else:
        OUT.mkdir(parents=True,exist_ok=False)
        path.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({k:v for k,v in report.items() if k not in ('rows','hashes')},indent=2),flush=True)
    assert report['passed']


if __name__=='__main__':
    main()
