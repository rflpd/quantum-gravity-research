from pathlib import Path
import sys
import unittest

import numpy as np

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_moving_entropy as moving


class MovingEntropyTests(unittest.TestCase):
    def test_centered_angles_and_prediction(self):
        p = moving.parameters(0.,0.,.04)
        self.assertAlmostEqual(p['average'],2*np.arctan(.04))
        self.assertEqual(p['tilt'],0.)
        self.assertAlmostEqual(moving.prediction(0.,0.,.04)['d2'],-2/3)

    def test_invalid_parameters(self):
        for r in (0.,.5,np.nan):
            with self.assertRaises(ValueError):
                moving.parameters(.5,.7,r)

    def test_coefficient_derivation(self):
        self.assertEqual(moving.coefficient_algebra()['residual'],'0')
        self.assertEqual(moving.coefficient_algebra()['replica_coefficient'],'2/3')

    def test_transformed_wave(self):
        for row in moving.wave_controls():
            self.assertLess(row['factorization_error'],1e-12)
            self.assertLess(row['shift_error'],1e-12)

    def test_complex_phases(self):
        actual = moving.oscillator_control(.5,.7,12)
        plain = moving.oscillator_control(.5,.7,12,False)
        self.assertLess(actual['relative_error'],1e-8)
        self.assertAlmostEqual(actual['direct']/plain['direct'],1.,places=12)

    def test_reflection_and_centered_regression(self):
        self.assertAlmostEqual(moving.bulk(.5,.7,.04)/moving.bulk(-.5,.7,.04),1.,places=12)
        old = moving.relative.bulk_quadratic(1.5,2*np.arctan(.04),moving.relative.GRIDS[1])['relative_entropy']
        self.assertAlmostEqual(moving.bulk(0.,0.,.04)/old,1.,places=12)


if __name__ == '__main__':
    unittest.main()
