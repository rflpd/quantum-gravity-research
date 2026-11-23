import sys
from pathlib import Path
import unittest
from unittest.mock import patch

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_cap_join_dn_box as box


class BoxIsolation(unittest.TestCase):
    def test_constants_set_and_restored(self):
        before = box.dn.L,box.dn.T,box.dn.Z
        def fake(config):
            self.assertEqual((box.dn.L,box.dn.T,box.dn.Z),(4.,5.,3.))
            return {'response':1.,'config':list(config)}
        with patch.object(box.dn,'calculate',side_effect=fake):
            result = box.calculate_case(((4.,5.,3.),(2,3,4,5,6)))
        self.assertEqual(result['box'],[4.,5.,3.])
        self.assertEqual((box.dn.L,box.dn.T,box.dn.Z),before)

    def test_exception_restores_constants(self):
        before = box.dn.L,box.dn.T,box.dn.Z
        with patch.object(box.dn,'calculate',side_effect=ValueError('test')):
            with self.assertRaises(ValueError):
                box.calculate_case(((4.,5.,3.),(2,3,4,5,6)))
        self.assertEqual((box.dn.L,box.dn.T,box.dn.Z),before)
