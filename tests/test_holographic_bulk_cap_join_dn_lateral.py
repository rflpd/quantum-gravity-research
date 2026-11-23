import sys
from pathlib import Path
import unittest
from unittest.mock import patch

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_cap_join_dn_lateral as lateral


class LateralIsolation(unittest.TestCase):
    def test_parameters_and_restoration(self):
        previous=lateral.dn.L,lateral.dn.T
        config=(2,3,4,5,6)
        def fake(case):
            self.assertEqual(case,('decay',10.,config))
            self.assertEqual((lateral.dn.L,lateral.dn.T),(6.,8.))
            return {'response':1.}
        with patch.object(lateral,'radial_case',side_effect=fake):
            result=lateral.calculate_case(((6.,8.),config))
        self.assertEqual(result['lateral_box'],[6.,8.])
        self.assertEqual((lateral.dn.L,lateral.dn.T),previous)

    def test_exception_restoration(self):
        previous=lateral.dn.L,lateral.dn.T
        with patch.object(lateral,'radial_case',side_effect=ValueError('test')):
            with self.assertRaises(ValueError):
                lateral.calculate_case(lateral.CASES[3])
        self.assertEqual((lateral.dn.L,lateral.dn.T),previous)
