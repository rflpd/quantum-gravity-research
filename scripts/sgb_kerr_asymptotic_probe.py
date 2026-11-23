"""Full Kerr large-radius check of diagonal asymptotic boundary equations."""
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np
import sympy as s

from sgb_kerr_source import metric_function
from sgb_linear_metric_operator import linear_action
from sgb_rotating_pilot import local_maps
from sgb_rotating_clustered import compare

ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT/'data/derived/sgb-asymptotic-angular-equations-v1/report.json'
OUT = ROOT/'data/derived/sgb-kerr-asymptotic-probe-v1/report.json'


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    data = json.loads(INPUT.read_text())
    r,u = s.symbols('r u',positive=True)
    C = s.symbols('C',real=True)
    functions = {name:s.Function(name)(u) for name in ('c','d','e','t')}
    constant = s.Rational(2,7)
    probes = [dict(name='angular_leading',order=0,c=constant+s.legendre(2,u),
                   d=s.legendre(4,u)/5,e=s.legendre(6,u)/7,t=s.legendre(2,u)/11),
              dict(name='angular_next',order=1,c=constant,d=-constant,
                   e=s.legendre(4,u)/5-constant,t=s.legendre(2,u)/3-constant),
              dict(name='regular_branch',order=1,c=constant,d=-constant,e=-constant,t=-constant)]
    components = ((0,0,2),(1,1,2),(2,2,2),(3,3,2),(1,2,3),(2,1,1))
    radii = np.array([256.,512.,1024.,2048.,4096.])
    mapping,_ = local_maps()
    background = metric_function()
    rows = []
    for probe in probes:
        fields = [probe['t']/r,-probe['c']/2,probe['c']+probe['d']/r,probe['c']+probe['e']/r]
        jets = s.lambdify((r,u),[value for h in fields for value in
                         (h,s.diff(h,r),s.diff(h,u),s.diff(h,r,2),s.diff(h,r,u),s.diff(h,u,2))],
                         'numpy',cse=True)
        substitutions = {C:constant}
        for name,fn in functions.items():
            for k in range(3):
                substitutions[s.diff(fn,u,k)] = s.diff(probe[name],u,k)
        sector = data['leading'] if probe['order']==0 else data['next_order_after_c_constant_d_minus_c']
        expressions = [s.sympify(sector[str((i,j))],locals={'u':u,'C':C}).xreplace(substitutions)
                       for i,j,_ in components]
        expected_fn = s.lambdify(u,expressions,'numpy',cse=True)
        for av in (0.,.85,.99):
            for uv in (.23,.71):
                expected = np.array(expected_fn(uv),dtype=float)
                actual = []
                for rv in radii:
                    bg = np.asarray(background(av,rv,uv),dtype=float)
                    h = np.asarray(mapping(av,rv,uv),dtype=float)@np.asarray(jets(rv,uv),dtype=float)
                    ricci = linear_action(bg,h)
                    einstein = ricci-.5*np.trace(ricci)*np.eye(4)
                    actual.append([rv**(power+probe['order'])*einstein[i,j] for i,j,power in components])
                actual = np.array(actual)
                errors = np.max(abs(actual-expected)/(1+abs(expected)),axis=1)
                extrapolated = 2*actual[-1]-actual[-2]
                extrap_error = float(np.max(abs(extrapolated-expected)/(1+abs(expected))))
                passed = bool(errors[-1]<.01 and extrap_error<1e-5
                              and (errors[-1]<1e-9 or errors[-1]<.6*errors[-2]))
                rows.append(dict(probe=probe['name'],a=av,u=uv,expected=expected.tolist(),
                                 scaled_values=actual.tolist(),errors=errors.tolist(),
                                 extrapolated_error=extrap_error,passed=passed))
    report = dict(radii=radii.tolist(),rows=rows,passed=all(row['passed'] for row in rows),
                  gates=dict(final_scaled_error=.01,first_order_extrapolated_error=1e-5,
                             final_error_ratio=.6,roundoff_floor=1e-9),
                  scope='Sampled full-Kerr operator asymptotics for three polynomial probes, six mixed components. Not tphi/physical-solution/global-convergence validation.',
                  hashes={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in
                          (INPUT,Path(__file__),ROOT/'scripts/sgb_kerr_source.py',
                           ROOT/'scripts/sgb_linear_metric_operator.py',ROOT/'scripts/sgb_rotating_pilot.py',
                           ROOT/'scripts/sgb_rotating_clustered.py')})
    if args.verify:
        compare(json.loads(OUT.read_text()),report)
    else:
        OUT.parent.mkdir(parents=True,exist_ok=True)
        OUT.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps([dict(probe=row['probe'],a=row['a'],u=row['u'],
                          final_error=row['errors'][-1],extrapolated_error=row['extrapolated_error'],
                          passed=row['passed']) for row in rows],indent=2))
    assert report['passed']


if __name__=='__main__':
    main()
