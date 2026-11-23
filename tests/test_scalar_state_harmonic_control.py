from pathlib import Path
import sys
import unittest
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import scalar_state_harmonic_control as harmonic


class HarmonicTests(unittest.TestCase):
    def test_first_coupling(self):
        self.assertAlmostEqual(harmonic.coupling(1,2),3/(4*np.pi))

    def test_symmetry(self):
        self.assertAlmostEqual(harmonic.coupling(2,3),harmonic.coupling(3,2))

    def test_excluded_partners(self):
        for l,k in ((1,0),(1,1),(1,3),(2,2),(2,4)):
            self.assertEqual(harmonic.coupling(l,k),0)


if __name__=='__main__':
    unittest.main()
