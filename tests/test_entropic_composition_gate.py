import unittest
import numpy as np
from scripts.entropic_composition_gate import parameters, exponent


class CompositionTests(unittest.TestCase):
    def test_force_and_noise(self):
        rate, kick = parameters(1, 500)
        big_rate, big_kick = parameters(8, 500)
        self.assertAlmostEqual(big_rate*big_kick, 8*rate*kick)
        self.assertAlmostEqual(big_rate*big_kick**2/(8*rate*kick**2), 4)

    def test_partition_independence_requires_common_kick(self):
        delta = np.array([0., 0.1, 1., 10., 100.])
        masses = [1., 2., 5.]
        individual = sum(exponent(m, 500*m**(2/3), delta) for m in masses)
        combined = exponent(8., 500*8**(2/3), delta)
        np.testing.assert_allclose(individual, combined, atol=1e-12, rtol=1e-12)

    def test_invalid_parameters(self):
        with self.assertRaises(ValueError):
            parameters(0, 500)


if __name__ == '__main__':
    unittest.main()
