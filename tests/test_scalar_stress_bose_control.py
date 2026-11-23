from pathlib import Path
import sys
import unittest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import scalar_stress_bose_control as bose


class BoseTests(unittest.TestCase):
    def test_scattering_selection(self):
        self.assertNotEqual(bose.scattering_angular(1,1,2,1),0)
        self.assertEqual(bose.scattering_angular(1,1,2,-1),0)

    def test_equal_occupations_no_scattering_commutator(self):
        self.assertEqual(bose.analytic(1,.2,.3,.4,.4,0,0,1,1),0)

    def test_same_location_equal_time(self):
        self.assertEqual(bose.analytic(0,.2,.3,.1,.2,1+2j,1+2j,2-1j,2-1j),0)

    def test_vacuum_pair_survives(self):
        self.assertNotEqual(bose.analytic(1,.2,.3,0,0,1,1,0,0),0)

    def test_negative_occupation(self):
        with self.assertRaises(ValueError):
            bose.thermal(-.1,10)


if __name__=='__main__':
    unittest.main()
