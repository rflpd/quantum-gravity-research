import unittest
from pathlib import Path
import numpy as np
from scripts.orca_rate_control import HondaFlux


class HondaTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.flux = HondaFlux(Path('data/raw/orca-flux-mirror-v1/frj-nu-20-01-000.d').read_text())

    def test_header_mapping(self):
        for pdg, expected in [(14, 8215), (-14, 8338.2), (12, 4018.7), (-12, 3919.1)]:
            self.assertAlmostEqual(float(self.flux.flux(pdg, .1, .95)), expected, places=7)

    def test_nodes(self):
        f = self.flux
        c, e = np.meshgrid(f.centers, 10 ** f.log_energy, indexing='ij')
        for j, pdg in enumerate([14, -14, 12, -12]):
            np.testing.assert_allclose(f.flux(pdg, e, c), f.values[:, :, j], rtol=1e-12)

    def test_midpoint_and_edge(self):
        f = self.flux
        e = 10 ** ((f.log_energy[4] + f.log_energy[5]) / 2)
        expected = np.prod(f.values[4:6, 4:6, 0]) ** .25
        self.assertAlmostEqual(float(f.flux(14, e, (f.centers[4] + f.centers[5]) / 2)), expected, places=9)
        self.assertEqual(float(f.flux(14, .01, 1)), float(f.flux(14, .1, .95)))

    def test_invalid(self):
        for e, c in [(0, 0), (1, 2), (float('nan'), 0)]:
            with self.assertRaises(ValueError):
                self.flux.flux(14, e, c)


if __name__ == '__main__':
    unittest.main()
