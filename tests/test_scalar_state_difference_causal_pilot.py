from pathlib import Path
import sys
import unittest
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import scalar_state_difference_causal_pilot as pilot


class CausalStateTests(unittest.TestCase):
    def test_zero_state_change(self):
        a = np.ones((3,3))
        self.assertEqual(pilot.project([a*0]*4,[a]*4,np.ones(3)),0)

    def test_linearity(self):
        a = np.arange(9).reshape(3,3)
        d = [a+k for k in range(4)]
        e = [a.T-k for k in range(4)]
        self.assertAlmostEqual(pilot.project([2*v for v in d],e,np.ones(3)),
                               2*pilot.project(d,e,np.ones(3)))

    def test_constant_angular_mode_derivatives(self):
        jets = pilot.causal_jets(dict(parameter=0,values=[0,0,.5,0,0],derivatives=[.2,.1]),6)
        np.testing.assert_array_equal(jets[1],0)
        np.testing.assert_array_equal(jets[2],0)
        np.testing.assert_array_equal(jets[3],0)


if __name__=='__main__':
    unittest.main()
