import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from pulsar_sep_boost_compat import SRC, patch_source
from pulsar_sep_boost_compat_audit import audit


class BoostCompatibilityTest(unittest.TestCase):
    def test_explicit_constructor(self):
        source = patch_source((SRC / 'AllTheories3Bodies.cpp').read_text(), True)
        self.assertEqual(source.count('Stepper stepper(tolint, tolint, 1., 1., value_type(0), true);'), 2)
        self.assertNotIn('Stepper stepper(tolint, tolint, 1. ,1., true);', source)

    def test_frozen_control(self):
        result = audit()
        self.assertFalse(result['entire_historical_boost_reproduced'])
        self.assertFalse(result['new_physics'])
        self.assertTrue(result['bat_coordinates_unchanged'])


if __name__ == '__main__':
    unittest.main()
