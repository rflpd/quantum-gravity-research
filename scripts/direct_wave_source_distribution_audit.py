"""Original distributional source versus its integrated operator, not a waveform."""
import hashlib
import json
from pathlib import Path

from bs4 import BeautifulSoup
import mpmath as mp
import numpy as np

from direct_wave_generic_plunge import rhs
from direct_wave_source_operator import coefficients, apply_full


def literal_coefficients(r, a, energy, angular, omega, lam, s0, s1):
    # Direct transcription of Su et al. (40)-(47), without the reduced Q operator.
    delta = r*r-2*r+a*a
    bcap = angular-a*energy
    p = energy*(r*r+a*a)-a*angular
    cap = r*r+bcap*bcap
    v = mp.sqrt(p*p-delta*cap)
    tcap = a*bcap+(r*r+a*a)*p/delta
    b = a*omega-2
    k = (r*r+a*a)*omega-2*a
    ell = s1+b*s0
    norm = mp.sqrt(2*mp.pi)*tcap
    nn0 = -cap**2*((2*b-2j*a/r)*ell-lam*s0)/(2*norm*(p+v)**2)
    mn0 = 1j*bcap*cap*ell*(1j*k/delta+2/r)/(norm*(p+v))
    mm0 = bcap**2*s0*(-1j*mp.diff(lambda x: ((x*x+a*a)*omega-2*a)/(x*x-2*x+a*a), r)
                           -k*k/delta**2+2j*k/(r*delta))/(2*norm)
    mn1 = 1j*bcap*cap*ell/(norm*(p+v))
    mm1 = bcap**2*s0*(1j*k/delta+1/r)/norm
    mm2 = bcap**2*s0/(2*norm)
    return nn0+mn0+mm0, mn1+mm1, mm2


def rel(a, b):
    return float(abs(a-b)/max(abs(b), mp.mpf('1e-100')))


def main():
    mp.mp.dps = 70
    out = Path('data/derived/direct-wave-source-distribution-v1')
    out.mkdir(exist_ok=False)
    paths = [Path(__file__), Path('scripts/direct_wave_source_operator.py'),
             Path('scripts/direct_wave_generic_plunge.py')]
    extracts = {}
    for folder in ('direct-wave-independent-decomposition-v1', 'direct-wave-response-gate-v1'):
        root = Path('data/raw') / folder
        receipt = root / 'receipts.json'
        paths.append(receipt)
        for entry in json.loads(receipt.read_text()):
            path = root / entry['name']
            assert hashlib.sha256(path.read_bytes()).hexdigest() == entry['sha256']
            paths.append(path)
        soup = BeautifulSoup((root / 'paper.html').read_text(), 'html.parser')
        if 'independent' in folder:
            extracts['equations'] = {str(i): [m.get('alttext', m.get_text()) for m in
                soup.find(id=f'S4.E{i}').find_all('math')] for i in range(39, 60)}
        else:
            extracts['window_paragraph'] = next(p.get_text(' ', strip=True) for p in soup.select('p')
                if 'The source integrand is multiplied by a window' in p.get_text())
    (out / 'source_extracts.json').write_text(json.dumps(extracts, indent=2) + '\n')
    paths.append(out / 'source_extracts.json')
    radial_path = Path('data/derived/direct-wave-gsn-matrix-v1/radial.json')
    radial_receipt = Path('data/derived/direct-wave-gsn-comparison-v1/report.json')
    checked = json.loads(radial_receipt.read_text())
    assert checked['gate_pass']
    for path, digest in checked['hashes'].items():
        assert hashlib.sha256(Path(path).read_bytes()).hexdigest() == digest
    input_path = Path('data/derived/direct-wave-input-precision-v1/rebuilt.json')
    positive = Path('data/derived/direct-wave-angular-gate-v1/report.json')
    negative = Path('data/derived/direct-wave-frequency-gate-v1/angular.json')
    paths.extend([radial_path, radial_receipt, input_path, positive, negative])
    c = json.loads(input_path.read_text())
    radial = json.loads(radial_path.read_text())
    # High-precision weights avoid amplifying double-precision quadrature errors
    # by sigma^-2 in the second derivative of the approximate delta function.
    nodes, weights = mp.gauss_quadrature(96, 'legendre')
    rows = []
    for omega in (.5, -.5):
        angular = (next(r['runs'][-1] for r in json.loads(positive.read_text())['rows'] if r['c'] == .35)
                   if omega == .5 else next(r['high'] for r in json.loads(negative.read_text()) if r['omega'] == omega))
        row = next(r for r in radial['rows'] if r['omega'] == omega and r['bc'] == 'IN' and r['level'] == 2)
        args = [mp.mpf(x) for x in (.7, c['energy'], c['angular'], omega,
                                  angular['lam'], angular['s0'], angular['s1'])]
        a, energy, angular_momentum, w, lam, _, _ = args
        for radius in (2., 2.5, 3.):
            r0 = mp.mpf(radius)
            j = row['radii'].index(radius)
            value, first = [mp.mpc(*row[k][j]) for k in ('values', 'derivatives')]
            delta = r0*r0-2*r0+a*a
            k = (r0*r0+a*a)*w-2*a
            potential = (k*k+4j*(r0-1)*k)/delta-8j*w*r0-lam
            second = (2*(r0-1)*first-potential*value)/delta
            coeff = lambda r: literal_coefficients(r, *args)
            a0, a1, a2 = coeff(r0)
            expected = a0*value-a1*first+a2*second
            local_c = coefficients(radius, .7, c['energy'], c['angular'], omega, 2,
                                   angular['lam'], angular['s0'], angular['s1'])
            local = apply_full(local_c, complex(value), complex(first), complex(second))
            results = []
            for sigma in map(mp.mpf, ('.002', '.001', '.0005')):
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
                results.append(mp.fsum(terms))
            extrapolated = [(4*results[i+1]-results[i])/3 for i in (0, 1)]
            # A window attached to the particle at fixed time is a scalar here.
            # A spatial window outside radial derivatives instead differentiates wR.
            win, win_prime, win_second = mp.mpf('.37'), mp.mpf('.1'), mp.mpf('.1')
            spatial = a0*win*value-a1*(win_prime*value+win*first)+a2*(win_second*value+2*win_prime*first+win*second)
            temporal = win*expected
            y = np.sqrt(np.log(c['distance']/(radius-c['rp'])))
            rates = rhs(y, None, c)
            tcap = a*(angular_momentum-a*energy)+(r0*r0+a*a)*(energy*(r0*r0+a*a)-a*angular_momentum)/delta
            measure_error = rel(mp.mpf(float(rates[0]/rates[2])), tcap/(r0*r0))
            record = dict(omega=omega, radius=radius, sigmas=[.002,.001,.0005],
                          finite_width_relative_errors=[rel(v, expected) for v in results],
                          extrapolated_relative_error=rel(extrapolated[-1], expected),
                          extrapolation_change=rel(extrapolated[-1], extrapolated[0]),
                          literal_vs_local_error=rel(mp.mpc(local), expected),
                          measure_relative_error=measure_error,
                          spatial_window_negative_control=rel(spatial, temporal))
            record['gate_pass'] = (record['extrapolated_relative_error'] < 1e-9 and
                record['extrapolation_change'] < 1e-9 and record['literal_vs_local_error'] < 1e-10
                and measure_error < 1e-10)
            rows.append(record)
            print(json.dumps(record), flush=True)
    report = dict(rows=rows, gate_pass=all(r['gate_pass'] for r in rows), mp_dps=70,
                  quadrature_nodes=96, gaussian_range=[-12,12],
                  negative_control_detected=all(r['spatial_window_negative_control'] > 1e-4 for r in rows),
                  hashes={str(p): hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},
                  scope='Manufactured quadratic radial test using independent radial values as jets; source distribution, measure and window placement only. Not a full physical source integral or waveform.')
    (out / 'report.json').write_text(json.dumps(report, indent=2) + '\n')
    print(json.dumps(dict(gate_pass=report['gate_pass'], negative_control_detected=report['negative_control_detected'])), flush=True)


if __name__ == '__main__':
    main()
