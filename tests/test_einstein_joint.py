import json
from pathlib import Path
import sys
import unittest
from flint import arb as R, ctx
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))

from einstein_joint_verify import CASE,check,check_domain
from einstein_joint_probes import probes
from einstein_fixed_spin import bound
from einstein_uniform import certify,errors


class Joint(unittest.TestCase):
    def test_joint(self):
        data = json.loads(CASE.read_text())
        result = check(data)
        self.assertLess(R(result['contraction']),R('5e-274'))
        self.assertLess(R(result['correction']),R('4e-478'))
        self.assertEqual(result['strip_per_sign_at_least'],data['points'][123][2]//2)
        self.assertEqual(data['points'][123][1],720)
        self.assertTrue(all(j!=948 for d,j,n in data['points']))

    def test_domain(self):
        data = json.loads(CASE.read_text())
        data['points'][123][2] += 1
        with self.assertRaises(ValueError):
            check_domain(data)
        data['points'][123] = ['725.2499',720,2]
        with self.assertRaises(ValueError):
            check_domain(data)

    def test_probes(self):
        (x,y),(u,v) = probes()
        self.assertTrue(R('0.995')<x/y<R('0.996'))
        self.assertTrue(R('1e-6')<u/v<R('2e-6'))

    def test_signed_spin(self):
        self.assertGreater(bound(),R('1e269'))

    def test_uniform(self):
        self.assertGreater(certify(verbose=False),R('0.012'))
        self.assertGreater(certify(panels=4096,blocks=8,verbose=False),R('0.012'))
        # Mapping J=(21/8)D². Integer threshold at D=19.
        self.assertTrue(947*8 < 21*19**2 <= 948*8)
        self.assertTrue(sum(errors(R(27)/2))<R('0.00268'))


if __name__=='__main__':
    unittest.main()
