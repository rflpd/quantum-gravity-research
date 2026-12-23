import json
import sys
import unittest
from pathlib import Path
from fractions import Fraction as F
from flint import arb as R,ctx
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import einstein_inverse as inverse
import einstein_inverse_check as calibration
import einstein_band as band
import einstein_scalar as scalar
import einstein_scalar_check as second
import einstein_clear_verify as clear


class Inverse(unittest.TestCase):
    def setUp(self):
        ctx.dps = 100

    def test_scalar(self):
        for b,floor in ((R(11)/4,11511880811709250553),(R(3),92286974093646422686)):
            mass,tail = scalar.mass(b)
            self.assertTrue(floor<mass<floor+1 and tail<R('1e-63'))
            direct = second.direct(b)
            self.assertTrue(direct.contains(mass) and direct.rad()<1000)
        with self.assertRaises(ArithmeticError):
            scalar.mass(R(3),10)

    def test_counts(self):
        a,b,c = band.combined()
        self.assertEqual(int(a.ceil().unique_fmpz()),143515137983883399729)
        self.assertEqual(int(b.floor().unique_fmpz()),238092118394845613385)
        self.assertEqual(int(c.floor().unique_fmpz()),1027686414889880877018)
        with self.assertRaises(ValueError):
            band.bound(100,cut='2.75')

    def test_isolated(self):
        for full,tag in ((False,'s'),(True,'st')):
            data = json.loads((clear.ROOT/f'clear-{tag}.json').read_text())
            first,weight,next_level = clear.check(data,full)
            self.assertTrue(R('1.64e20')<first<R('1.67e20') and weight>0)
            self.assertTrue(next_level>R('8.25'))
            data['support'][1][0] = 99
            with self.assertRaises(ValueError):
                clear.check(data,full)
            data['support'][0][1] = 12
            data['support'][1][0] = 100
            with self.assertRaises(ValueError):
                clear.check(data,full)

    def test_uniform(self):
        values = inverse.certified()
        self.assertTrue(values['net']>R('.16'))
        self.assertTrue(values['upper']<R('3.13e16'))
        self.assertTrue(calibration.challenge()>R('6.44'))

    def test_transform(self):
        for r in (8,85):
            angular,density = calibration.cross(r)
            self.assertTrue(angular.overlaps(density))
        with self.assertRaises(ArithmeticError):
            calibration.cross(100)

    def test_fejer(self):
        # Evaluate at cos(theta)=2y-1 by the exact T_k recurrence.
        for n in (1,2,16,21):
            for y in (F(0),F(1,4),F(1,2),F(3,4),F(1)):
                t = 2*y-1
                a,b = F(1),t
                result = F(1,n)
                for i in range(1,n):
                    result += F(2*(n-i),n*n)*b
                    a,b = b,2*t*b-a
                self.assertEqual(result,1 if y==1 else (1-b)/(2*n*n*(1-y)))
                self.assertTrue(0<=result<=1 and n*n*(1-y)*result<=1)


if __name__=='__main__':
    unittest.main()
