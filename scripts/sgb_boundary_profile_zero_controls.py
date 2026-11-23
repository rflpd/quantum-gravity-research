"""Exact pointwise zero controls for the retained contract comparison failure."""
import argparse
import json
from pathlib import Path

import mpmath as mp
import sympy as s
from sgb_boundary_profile_contract import OUT as SOURCE, ROOT
from sgb_split_radial_design import digest

OUT = ROOT/'data/derived/sgb-boundary-profile-zero-controls-v1'


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    source = json.loads((SOURCE/'report.json').read_text())
    for name,value in source['hashes'].items():
        assert digest(ROOT/name)==value
    r,p,D,S,E,K,Kr = s.symbols('r p D S E K Kr',nonzero=True)
    f,g = 3*p*p/r**2-2*p**3/r**3,p**3/r**2-p**4/r**3
    h1 = f*D+g*S+2*f*K*E+2*g*Kr*E
    assert s.simplify(s.diff(h1,r).subs(r,p).subs({S:0,E:0}))==0
    assert s.simplify(s.diff(f,r).subs(r,p))==0
    controls,failures = [],[]
    for row in source['rows']:
        for index,expected in enumerate(row['pairs']['100']['expected']):
            actual = [row['pairs'][d]['actual'][index] for d in ('80','100')]
            if actual==[expected,expected]:
                continue
            certified = row['r']=='1.8' and (index in (7,10) or (index==1 and row['u']=='0'))
            assert certified and expected=='0.0'
            with mp.workdps(120):
                bounded = all(abs(mp.mpf(v))<mp.mpf('1e-70') for v in actual)
            record = dict(r=row['r'],u=row['u'],jet=index,exact_zero=True,raw=actual,tail_below_1e_70=bounded)
            controls.append(record)
            if not bounded:
                failures.append(record)
    assert len(controls)==5
    paths = [Path(__file__),SOURCE/'report.json']
    report = dict(controls=controls,passed=not failures,failures=failures,
                  raw_contract_passed=source['passed'],
                  hashes={str(p.relative_to(ROOT)):digest(p) for p in paths},
                  scope='Five pointwise zero identities: H2_r/H2_ru vanish because f_r(p)=0;H1_r at reference u0 vanishes because S=E=0. Raw contract remains failed. All other50digit numerical entries match.1e-70 bounds only certified-zero tails;no blanket mask or physical acceptance.')
    path = OUT/'report.json'
    if args.verify:
        assert json.loads(path.read_text())==report
        print('Boundary-profile exact-zero controls replay matches',flush=True)
    else:
        OUT.mkdir(parents=True,exist_ok=False)
        path.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2),flush=True)
    assert report['passed']


if __name__=='__main__':
    main()
