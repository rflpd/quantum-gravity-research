"""Post-review controls, separate from the frozen production provenance."""

import sys
from pathlib import Path
import unittest

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_cap_wall as subject
from holographic_bulk_heat_wall import closed_moments


class CapWallControls(unittest.TestCase):
    def test_full_gaussian_pipeline(self):
        row = subject.profile_check(8., 512, filtered=False)
        expected = closed_moments(.04, .16)
        self.assertLess(abs(row['normal']/expected[0]-1), 1e-3)
        np.testing.assert_allclose(np.diag(row['moment'])/expected[1], 1., atol=2e-3, rtol=0)
        self.assertLess(row['flux_error'], 1e-12)
        self.assertLess(row['anisotropy'], 1e-12)
        # Periodic images may generate a small curl even for a radial plane profile.
        self.assertLess(row['curl_fraction'], 1e-3)


if __name__ == '__main__':
    unittest.main()
