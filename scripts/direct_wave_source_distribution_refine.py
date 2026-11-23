"""Refine the failed manufactured-source case without changing its gates."""
import hashlib
import json
from pathlib import Path

import mpmath as mp

from direct_wave_source_distribution_audit import literal_coefficients, rel


def main():
    mp.mp.dps = 70
    parent = Path('data/derived/direct-wave-source-distribution-v1/report.json')
    old = json.loads(parent.read_text())
    for name, digest in old['hashes'].items():
        assert hashlib.sha256(Path(name).read_bytes()).hexdigest() == digest
    failed = [r for r in old['rows'] if not r['gate_pass']]
    assert len(failed) == 1 and (failed[0]['omega'], failed[0]['radius']) == (-.5, 2.)
    out = Path('data/derived/direct-wave-source-distribution-refinement-v1')
    out.mkdir(exist_ok=False)
    input_path = Path('data/derived/direct-wave-input-precision-v1/rebuilt.json')
    radial_path = Path('data/derived/direct-wave-gsn-matrix-v1/radial.json')
    angular_path = Path('data/derived/direct-wave-frequency-gate-v1/angular.json')
    c = json.loads(input_path.read_text())
    angular = next(r['high'] for r in json.loads(angular_path.read_text()) if r['omega'] == -.5)
    row = next(r for r in json.loads(radial_path.read_text())['rows']
               if r['omega'] == -.5 and r['bc'] == 'IN' and r['level'] == 2)
    args = [mp.mpf(x) for x in (.7, c['energy'], c['angular'], -.5,
                              angular['lam'], angular['s0'], angular['s1'])]
    a, _, _, omega, lam, _, _ = args
    r0 = mp.mpf(2)
    index = row['radii'].index(2.)
    value, first = [mp.mpc(*row[key][index]) for key in ('values', 'derivatives')]
    delta = r0*r0-2*r0+a*a
    k = (r0*r0+a*a)*omega-2*a
    potential = (k*k+4j*(r0-1)*k)/delta-8j*omega*r0-lam
    second = (2*(r0-1)*first-potential*value)/delta
    coeff = lambda r: literal_coefficients(r, *args)
    a0, a1, a2 = coeff(r0)
    expected = a0*value-a1*first+a2*second
    levels = []
    all_integrals = []
    for order in (96, 128):
        nodes, weights = mp.gauss_quadrature(order, 'legendre')
        integrals = []
        for sigma in map(mp.mpf, ('.001', '.0005', '.00025')):
            terms = []
            for node, weight in zip(nodes, weights):
                x = 12*node
                r = r0+sigma*x
                aa0, aa1, aa2 = coeff(r)
                da1 = mp.diff(lambda z: coeff(z)[1], r)
                da2 = mp.diff(lambda z: coeff(z)[2], r)
                dda2 = mp.diff(lambda z: coeff(z)[2], r, 2)
                polynomial = value+first*(r-r0)+second*(r-r0)**2/2
                distribution = aa0+da1-aa1*x/sigma+dda2-2*da2*x/sigma+aa2*(x*x-1)/sigma**2
                terms.append(12*weight*mp.exp(-x*x/2)/mp.sqrt(2*mp.pi)*polynomial*distribution)
            integrals.append(mp.fsum(terms))
        extrapolated = [(4*integrals[i+1]-integrals[i])/3 for i in (0, 1)]
        result = dict(order=order, sigmas=[.001,.0005,.00025],
                      finite_width_relative_errors=[rel(z, expected) for z in integrals],
                      extrapolated_relative_error=rel(extrapolated[-1], expected),
                      extrapolation_change=rel(extrapolated[-1], extrapolated[0]),
                      integrals=[[str(z.real), str(z.imag)] for z in integrals])
        result['gate_pass'] = result['extrapolated_relative_error'] < 1e-9 and result['extrapolation_change'] < 1e-9
        levels.append(result)
        all_integrals.append(integrals)
        print(json.dumps(result), flush=True)
    quadrature_error = max(rel(a, b) for a, b in zip(*all_integrals))
    paths = [Path(__file__), Path('scripts/direct_wave_source_distribution_audit.py'),
             parent, input_path, radial_path, angular_path]
    passed = all(r['gate_pass'] for r in levels) and quadrature_error < 1e-12
    report = dict(omega=-.5, radius=2., levels=levels, quadrature_relative_change=quadrature_error,
                  gate_pass=passed, prior_passed_cases=5, prior_failed_case_preserved=True,
                  original_threshold=1e-9, mp_dps=70,
                  hashes={str(p): hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},
                  scope='Refinement of one manufactured distributional-source check, not a waveform.')
    (out / 'report.json').write_text(json.dumps(report, indent=2) + '\n')
    print(json.dumps(dict(gate_pass=passed, quadrature_relative_change=quadrature_error)), flush=True)


if __name__ == '__main__':
    main()
