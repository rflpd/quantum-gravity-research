import sys
import unittest
from pathlib import Path

import numpy as np

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from holographic_bulk_cap_external import mass_enclosure,metric_tail_upper,moment


class CapExternalTests(unittest.TestCase):
    def test_mass_envelope(self):
        lo,hi = mass_enclosure(128)
        self.assertLess(lo,.06356570838083121)
        self.assertGreater(hi,.06356570838083121)

    def test_tail_monotone(self):
        self.assertGreater(metric_tail_upper(.07,.08,.2,64),metric_tail_upper(.07,.08,.2,128))

    def test_moment_at_zero(self):
        self.assertAlmostEqual(moment(1,2.,0.),.25)
        self.assertAlmostEqual(moment(3,2.,0.),.375)
        self.assertTrue(np.isfinite(metric_tail_upper(.07,.08,.2,1000)))


if __name__ == '__main__':
    unittest.main()
