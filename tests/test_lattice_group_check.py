import unittest
from scripts.lattice_group_check import parse_around


class GroupTests(unittest.TestCase):
    def test_literals(self):
        self.assertEqual(parse_around('Around[1.2, 3e-2]'), (1.2, .03))
        self.assertEqual(parse_around(' Around[-.4, +2.] '), (-.4, 2))

    def test_reject_expressions(self):
        for value in ('Around[1,Sqrt[2]]', 'Around[1,-2]', 'Around[1,0]',
                      'Around[NaN,1]', 'Around[1e999,1]', 'Around[1,1];Print[1]',
                      '__import__("os")', 'Around[1,2,3]'):
            with self.subTest(value=value), self.assertRaises(ValueError):
                parse_around(value)
