import sys
import unittest
from pathlib import Path

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from holographic_bulk_heat_bridge import boundary_response, graph_response, path_row


class HeatBridgeTests(unittest.TestCase):
    def test_independent_measure_dictionary(self):
        for p in (.7,1.4):
            self.assertAlmostEqual(boundary_response(.4,p),graph_response(.4,p),places=10)

    def test_path_artifact_and_removal(self):
        for a in (.5,2.):
            row = path_row(.01,a)
            self.assertLess(abs(row['wall_excess']/(a/8)-1),.001)
            self.assertLess(abs(row['full']),.001)
            self.assertGreater(abs(row['boundary_only']),.05)


if __name__ == '__main__':
    unittest.main()
