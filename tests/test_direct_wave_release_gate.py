"""Independent high-precision check of the release-condition audit."""
import json
from pathlib import Path
import unittest

import mpmath as mp


class ReleaseGateTest(unittest.TestCase):
    def test_high_precision_alternative_isco_formulas(self):
        report = json.loads(Path('data/derived/direct-wave-release-gate-v1/report.json').read_text())
        with mp.workdps(60):
            for row in report['rows']:
                a = mp.mpf(str(row['spin']))
                # ISCO marginal-stability equation, independent of the script's radicals.
                ri = mp.findroot(lambda r: r*r-6*r+8*a*mp.sqrt(r)-3*a*a,
                                 (mp.mpf('2.1'), mp.mpf('6')))
                e0 = mp.sqrt(1-2/(3*ri))
                angular = 2/(3*mp.sqrt(3))*(1+2*mp.sqrt(3*ri-2))
                energy = e0*(1+mp.mpf('0.00001'))

                def potential(r):
                    return (energy*(r*r+a*a)-a*angular)**2-(r*r-2*r+a*a)*(r*r+(angular-a*energy)**2)

                root = mp.findroot(potential, (ri*mp.mpf('1.03'), ri*mp.mpf('1.07')))
                self.assertLess(abs(potential(root)), mp.mpf('1e-50'))
                self.assertLess(abs(float(root/ri)-row['ratio']), 1e-10)
                self.assertGreater(abs(float(root/ri)-row['printed_ratio']), .0005)


if __name__ == '__main__':
    unittest.main()
