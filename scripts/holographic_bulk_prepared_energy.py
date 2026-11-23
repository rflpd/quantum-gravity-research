"""Independent linear state-energy target and exact zero-heat collar integral."""
import argparse
import json

import numpy as np
from scipy.integrate import quad
import sympy as s

from entropy_remainder_bounds import ROOT,sha
from holographic_bulk_metric import source_grid
from holographic_report_replay import verify

OUT = ROOT/'data/derived/holographic-bulk-prepared-energy-v1/report.json'


def density(z,a):
    return 9/(64*(z*z+a*a)**2.5)-315*a*a*z*z/(256*(z*z+a*a)**4.5)


def excised(w,a):
    return 9*w*(w*w-4*a*a)/(256*(w*w+a*a)**3.5)


def source_energy(w,order):
    _,eta,weights = source_grid(order,2*order)
    return float(-2*np.sqrt(2)*np.dot(weights,excised(w,np.abs(eta))))


def symbolic():
    z,a = s.symbols('z a',positive=True)
    primitive = 9*z*(4*a*a-z*z)/(256*(z*z+a*a)**s.Rational(7,2))
    rho = 9/(64*(z*z+a*a)**s.Rational(5,2))-315*a*a*z*z/(256*(z*z+a*a)**s.Rational(9,2))
    return bool(s.simplify(s.diff(primitive,z)-rho)==0)


def make_report():
    rows = []
    for a in (.3,.6,1.2):
        full = quad(lambda z:density(z,a),0,np.inf,epsabs=1e-12,epsrel=1e-12)[0]
        for w in (.02,.08):
            direct = quad(lambda z:density(z,a),w,np.inf,epsabs=1e-12,epsrel=1e-12)[0]
            exact = float(excised(w,a))
            rows.append(dict(a=a,wall=w,full=full,excised=exact,relative_error=abs(direct-exact)/abs(exact)))
    source = []
    for w in (.08,.04,.02):
        coarse,fine = source_energy(w,64),source_energy(w,96)
        source.append(dict(wall=w,excised_energy=fine,missing_collar=-fine,refinement=abs(coarse-fine)/abs(fine)))
    gates = dict(primitive=symbolic(),full_energy=all(abs(r['full'])<1e-10/r['a']**4 for r in rows),
                 excised=max(r['relative_error'] for r in rows)<1e-10,
                 source_refinement=max(r['refinement'] for r in source)<1e-6)
    paths = ['scripts/holographic_bulk_prepared_energy.py','scripts/holographic_bulk_metric.py',
             'docs/holographic_bulk_prepared_energy_protocol_20261013.md','tests/test_holographic_bulk_prepared_energy.py']
    return dict(rows=rows,source=source,gates=gates,all_gates_pass=all(gates.values()),
                provenance={p:sha(ROOT/p) for p in paths})


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    report = make_report()
    if args.verify:
        verify(json.loads(OUT.read_text()),report)
        print('Full prepared-energy replay matches')
    else:
        payload = json.dumps(report,indent=2,sort_keys=True)+'\n'
        OUT.parent.mkdir(parents=True,exist_ok=True)
        with OUT.open('x') as handle:
            handle.write(payload)
    print(json.dumps(report['gates'],indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Failed gates retained')
