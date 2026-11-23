"""Independent numerical diagnostics, not interval certification or replication.

Source: https://hexagonmath.org/pdf/2611.00174v1, eq. (6.21),
table 4 row 9. Check two equivalent derivative implementations at two
precisions. A finite grid cannot prove an inequality on a continuum.
"""
import json
from pathlib import Path
import mpmath as mp


def scan(dps):
    with mp.workdps(dps):
        tip = mp.asinh(1) / mp.pi

        def rho(r):
            return 4 / (3 * mp.pi) * mp.acosh(mp.sinh(mp.pi * (tip + r)))

        def log_derivative(r):
            u = mp.pi * (tip + r)
            return mp.pi * mp.cosh(u) / (mp.sqrt(mp.sinh(u)**2 - 1) * mp.acosh(mp.sinh(u)))

        first = [mp.mpf('0.000001') + (mp.mpf('.64') - mp.mpf('0.000001')) * i / 1000 for i in range(1001)]
        second = [mp.mpf('.18') + (8 - mp.mpf('.18')) * i / 1000 for i in range(1001)]
        a = max(mp.mpf('1.3') * r * log_derivative(r) for r in first)
        b = max(log_derivative(r) for r in second)
        differences = [abs(log_derivative(r) - mp.diff(lambda x: mp.log(rho(x)), r)) for r in (mp.mpf('.000001'), mp.mpf('.18'), mp.mpf('.64'), mp.mpf(8))]
        assert max(differences) < mp.mpf('1e-35'), 'Derivative implementations disagree'
        assert a < mp.mpf('.95') and b < mp.mpf('3.10'), 'Sampled claimed inequality fails'
        return {'dps': dps, 'first_sample_max': str(a), 'second_sample_max': str(b), 'derivative_disagreement': str(max(differences))}


if __name__ == '__main__':
    rows = [scan(60), scan(100)]
    with mp.workdps(110):
        for key in ('first_sample_max', 'second_sample_max'):
            assert abs(mp.mpf(rows[0][key]) - mp.mpf(rows[1][key])) < mp.mpf('1e-45')
    report = {'source': 'https://hexagonmath.org/pdf/2611.00174v1',
              'scope': 'Table 4 row 9 sampled diagnostics only; no continuum or tail certification',
              'central_result_reproduced': False, 'results': rows,
              'mpmath_version': mp.__version__}
    dest = Path(__file__).resolve().parents[1] / 'data/derived/modular-bootstrap/input-checks.json'
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(json.dumps(report, indent=2) + '\n')
    print(json.dumps(report, indent=2))
