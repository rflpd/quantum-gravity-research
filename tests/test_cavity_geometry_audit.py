import importlib.util
from pathlib import Path
import unittest

import numpy as np
from astropy.utils import iers

SPEC = importlib.util.spec_from_file_location('geometry', Path(__file__).resolve().parents[1]/'scripts/cavity_geometry_audit.py')
G = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(G)


class GeometryTests(unittest.TestCase):
    def test_wgs84_independent_cartesian(self):
        a, f = 6378137., 1/298.257223563
        e2 = f*(2-f)
        for lat, lon, h in [(51.4268, .3442, 24), (51.4268, -.3442, 24), (52.295, 10.4578, 75)]:
            p, l = np.deg2rad([lat, lon])
            n = a/np.sqrt(1-e2*np.sin(p)**2)
            xyz = [(n+h)*np.cos(p)*np.cos(l), (n+h)*np.cos(p)*np.sin(l), (n*(1-e2)+h)*np.sin(p)]
            np.testing.assert_allclose(G.location(lat, lon, h).itrs.cartesian.xyz.value, xyz, rtol=0, atol=2e-9)

    def test_notebook_output_independent_replay(self):
        iers.conf.auto_download = False
        grid = np.arange(833*1000-20, 874020, 60)
        with iers.earth_orientation_table.set(iers.IERS_B.open(iers.IERS_B_FILE)):
            projection, _ = G.geometry(grid, .3442)
        self.assertEqual(len(grid), 684)
        self.assertAlmostEqual(float(projection.mean()), -.41509007919670454, places=12)


if __name__ == '__main__':
    unittest.main()
