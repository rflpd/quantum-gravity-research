import sys
import unittest
from pathlib import Path

import mpmath as mp

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_lapse_action as lapse


class LapseActionTests(unittest.TestCase):
    def test_christoffel_curvature_and_boundary(self):
        self.assertTrue(all(lapse.symbolic_checks().values()))

    def test_profile_derivatives(self):
        with mp.workdps(40):
            z, w, e, h = map(mp.mpf, ('.25', '.2', '.001', '.002'))
            for boundary in (0, 1):
                values = lapse.fields(z, w, boundary, e, h, True)
                for index, derivative in ((0, 2), (1, 3), (5, 6)):
                    measured = mp.diff(lambda t: lapse.fields(t, w, boundary, e, h, True)[index], z)
                    self.assertLess(abs(measured-values[derivative]), mp.mpf('1e-35'))
                second = mp.diff(lambda t: sum(lapse.fields(t, w, boundary, e, h, True)[:2]), z, 2)
                self.assertLess(abs(second-values[4]), mp.mpf('1e-35'))

    def test_fixed_upper_geometry(self):
        values = lapse.fields(mp.mpf('.4'), mp.mpf('.2'), 1, mp.mpf('.001'), mp.mpf('.002'), True)
        self.assertEqual(values, (0, 0, 0, 0, 0, 1, 0))

    def test_baseline(self):
        with mp.workdps(40):
            w = mp.mpf('.2')
            self.assertLess(abs(lapse.action(w, 0, 0, 0)-1/(8*mp.pi*mp.mpf('.4')**2)), mp.mpf('1e-35'))


if __name__ == '__main__':
    unittest.main()
