import sys
from pathlib import Path
import unittest
import json

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from holographic_bulk_cap_join_refinement import calculate,ANCHOR


class JoinRefinementTests(unittest.TestCase):
    def test_exact_mode_reduction(self):
        result = calculate((3,5,79,24))
        anchor = json.loads(ANCHOR.read_text())['result']
        self.assertLess(abs(result['response']/anchor['direct_derivative']-1),1e-10)
        self.assertLess(abs(result['TrSG']/anchor['TrSG']-1),1e-10)


if __name__ == '__main__':
    unittest.main()
