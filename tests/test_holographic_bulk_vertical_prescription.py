import sys
import unittest
from pathlib import Path

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_vertical_prescription as prescription
import holographic_bulk_vertical_edge as edge


class VerticalPrescriptionTests(unittest.TestCase):
    def test_constant_probe_shared_target(self):
        second,difference=prescription.alternate(.5,0.,.1)
        first=edge.smeared(.5,0.,.1)
        self.assertEqual(second,first['target'])
        self.assertEqual(difference,0j)

    def test_finite_difference_from_edge_contacts(self):
        second,difference=prescription.alternate(.5,1.3,.1)
        first=edge.smeared(.5,1.3,.1)
        self.assertLess(abs(second-first['full']-difference),1e-13)
        self.assertGreater(abs(difference),1e-8)


if __name__=='__main__':
    unittest.main()
