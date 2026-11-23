"""Curved varying-field boundary map and mixed current density checks."""
import unittest
import mpmath as mp
from scripts import weak_loop_curved_current as curved


class CurvedCurrentTest(unittest.TestCase):
    def test_curved_boundary_map_and_current(self):
        with mp.workdps(60):
            base, metric, photon = curved.fixture()
            errors, currents = [], []
            for step in map(mp.mpf, ('1e-10', '5e-11')):
                for tangent in (metric, photon):
                    difference = curved.potential_density(base, tangent, False)-curved.potential_density(base, tangent, True)
                    direct = (curved.boundary_density(curved.shift(base, tangent, step))
                              -curved.boundary_density(curved.shift(base, tangent, -step)))/(2*step)
                    errors.append(max(abs(v) for v in difference-direct))
                si = curved.mixed_current(base, metric, photon, step, False)
                reduced = curved.mixed_current(base, metric, photon, step, True)
                errors.append(max(abs(v) for v in si-reduced))
                currents.append(reduced)
            self.assertLess(max(errors), mp.mpf('1e-18'))
            self.assertLess(max(abs(v) for v in currents[1]-currents[0]), mp.mpf('1e-18'))
            wrong = curved.mixed_current(base, metric, photon, mp.mpf('5e-11'), True, True)
            self.assertGreater(max(abs(v) for v in currents[1]-wrong), mp.mpf('1e-8'))
            self.assertGreater(max(abs(v) for v in currents[1]), mp.mpf('1e-8'))


if __name__ == '__main__':
    unittest.main()
