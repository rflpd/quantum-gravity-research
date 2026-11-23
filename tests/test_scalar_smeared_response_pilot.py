from pathlib import Path
import sys
import unittest
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import scalar_smeared_response_pilot as smeared


class SmearedTests(unittest.TestCase):
    def test_direct_four_dimensional_fixture(self):
        self.assertLess(smeared.direct_fixture()['error'],1e-11)

    def test_constant_kernel_zero_frequency(self):
        self.assertAlmostEqual(abs(smeared.temporal(0,64,6)[0]),0)

    def test_window_mass(self):
        for n,sigma in ((64,.1),(64,.02)):
            _,w = smeared.window(n,sigma)
            self.assertLess(abs(sum(w)-1),1e-9)


if __name__=='__main__':
    unittest.main()
