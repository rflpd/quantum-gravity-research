"""Regression tests for the two physical checks and the forecast controls."""
from decimal import Decimal as D
import hashlib
import json
from pathlib import Path
import sys
import unittest

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from modular_bootstrap_forecast import mp,fit,ROOT
from modular_bootstrap_controls import main as controls
from modular_bootstrap_tip import solve,gamma
from modular_bootstrap_certificate import certify
from flint import arb


class ReplicationTests(unittest.TestCase):
    def test_tip(self):
        slit, slope = solve(60)
        self.assertTrue(slit.contains(arb(1).asinh()/arb.pi()))
        self.assertTrue(arb('9.12663') < slope < arb('9.12664'))
        for s in ('0.24','0.275','0.285','0.32'):
            a = arb(s)*arb.pi()
            exact = 4/(3*arb.pi())*(2*arb.pi()*a.tanh()).sqrt()*a.sinh().log()
            self.assertTrue(abs(gamma(arb(s))-exact)<arb('1e-40'))

    def test_angular_and_positivity_controls(self):
        controls()

    def test_certificate_record(self):
        data = (ROOT/'tail-320.json').read_bytes()
        record = json.loads((ROOT/'strict-p200.json').read_text())
        self.assertEqual(record['source_sha256'],hashlib.sha256(data).hexdigest())
        self.assertEqual((record['c'],record['P']),(64,200))
        first = D(json.loads(data)['adjacent'][-1]['levels_t'][0])
        upper = D(record['upper_numerator'])/D(record['denominator'])
        self.assertLess(first+D('5.25')+D('1e-12'), upper)
        self.assertLessEqual(upper,D('8.087718997'))
        bad = dict(P=4,levels_t=['3','2'])
        with self.assertRaises(ValueError):
            certify(64,bad)

    def test_known_limits(self):
        with mp.workdps(60):
            for exponent in ('0.5','0.55','0.6','0.65'):
                y = {p:mp.mpf('7.5')+mp.mpf('1.8')*mp.exp(-4*(mp.mpf(p)/64)**mp.mpf(exponent))
                     for p in range(264,409,24)}
                result = fit(y,384,None,24)
                self.assertLess(abs(mp.mpf(result['D'])-mp.mpf('7.5')),mp.mpf('1e-25'))
                self.assertLess(abs(mp.mpf(result['s'])-mp.mpf(exponent)),mp.mpf('1e-25'))


if __name__=='__main__':
    unittest.main()
