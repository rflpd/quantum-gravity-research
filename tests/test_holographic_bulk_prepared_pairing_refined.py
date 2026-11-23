import sys
from pathlib import Path
import unittest

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_prepared_pairing_refined as refined


class PreparedPairingRefinedTests(unittest.TestCase):
    def test_unchanged_domain(self):
        self.assertEqual((refined.ZPANELS[0], refined.ZPANELS[-1]), refined.base.BOX[0])
        self.assertEqual((refined.XPANELS[0], refined.XPANELS[-1]), refined.base.BOX[1])

    def test_composite_moments(self):
        for panels in (refined.ZPANELS, refined.XPANELS):
            x, w = refined.rule(8, panels)
            self.assertTrue(np.all(w > 0))
            for degree in range(8):
                expected = (panels[-1]**(degree+1)-panels[0]**(degree+1))/(degree+1)
                self.assertAlmostEqual(np.dot(w, x**degree), expected, places=11)


if __name__ == '__main__':
    unittest.main()
