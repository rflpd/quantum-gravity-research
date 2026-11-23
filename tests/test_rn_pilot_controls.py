import json
import itertools
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

import mpmath as mp

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from rn_response_pilot import (CONFIG, baseline_gate, digest, load_configuration,
                               pair, response_gate, unpair)
from verify_rn_response_pilot import check_case_finite, direct_matching, verify_manifest


class RNPilotControls(unittest.TestCase):
    def test_frozen_inputs_and_budget(self):
        config = load_configuration()
        self.assertEqual(config['resources']['workers_max'],12)
        self.assertEqual(config['resources']['inner_threads'],1)
        self.assertLessEqual(config['resources']['workers_max'],32)
        with patch('rn_response_pilot.digest',return_value='0'*64):
            with self.assertRaises(ValueError):
                load_configuration()

    def test_incomplete_baseline_and_response_stop(self):
        config = json.loads(CONFIG.read_text())
        with tempfile.TemporaryDirectory() as folder:
            self.assertFalse(baseline_gate(config,Path(folder),{})['pass'])
            self.assertFalse(response_gate(config,Path(folder))['pass'])

    def test_precision_serialization(self):
        with mp.workdps(55):
            z = mp.sqrt(2)+mp.j*mp.sqrt(3)
            self.assertLess(abs(unpair(pair(z))-z),mp.mpf('1e-53'))

    def test_direct_matching_against_synthetic_invariant_basis(self):
        with mp.workdps(45):
            w0,w6,w9 = mp.mpc(2,3),mp.mpc(5,7),mp.mpc(11,13)
            c = {4:0,5:w0+w9,6:w0+w6+2*w9,7:2*w0,8:w0+w9/2}
            record = {'omega':pair(mp.mpc(2,-1)),
                      'responses':{str(i):{'delta_omega':pair(v)} for i,v in c.items()}}
            result = direct_matching(record)
            R0,R6,R9 = 6,14,26
            self.assertEqual(result['dirac'],[R0+R9,-24*R0+2*R6-22*R9,16*R0+28*R9])
            self.assertEqual(result['scalar'],[R0+R9,-3*R0-R6-4*R9,7*R0+R9])

    def test_manifest_tampering_and_unexpected_members(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            p = root/'example.json'
            p.write_text('{}')
            (root/'artifacts.json').write_text(json.dumps({'files':{'example.json':{'bytes':2,'sha256':digest(p)}}}))
            self.assertEqual(verify_manifest(root),1)
            p.write_text('[]')
            with self.assertRaisesRegex(ValueError,'hash mismatch'):
                verify_manifest(root)
            (root/'unexpected').write_text('retain')
            with self.assertRaisesRegex(ValueError,'inventory mismatch'):
                verify_manifest(root)
            self.assertEqual((root/'unexpected').read_text(),'retain')

    def test_nonfinite_artifacts_rejected(self):
        record = {'omega':['1','-1'],'frequency_identity':'0',
                  'responses':{'4':{'delta_omega':['0','0'],'zeta':[['0','0']],
                                   'linear_relative_residual':'0'}}}
        check_case_finite(record,'response')
        record['responses']['4']['delta_omega'] = ['inf','0']
        with self.assertRaisesRegex(ValueError,'Nonfinite'):
            check_case_finite(record,'response')

    def test_response_gate_detects_null_failure(self):
        config = json.loads(CONFIG.read_text())
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            for p,n,d,q in itertools.product(('minus','plus'),(36,48),(35,55),('0.3','0.6')):
                row = {'parity':p,'degree':n,'dps':d,'Q':q,'omega':['1','-1'],
                       'frequency_identity':'0','responses':{}}
                for c,value in ((4,0),(5,1),(6,1),(7,2),(8,1)):
                    row['responses'][str(c)] = {'delta_omega':['0',str(value)],'linear_relative_residual':'0'}
                (root/f'response_{p}_n{n}_p{d}_Q{q}.json').write_text(json.dumps(row))
            self.assertTrue(response_gate(config,root)['pass'])
            path = root/'response_minus_n36_p35_Q0.3.json'
            row = json.loads(path.read_text())
            row['responses']['4']['delta_omega'] = ['0','0.1']
            path.write_text(json.dumps(row))
            self.assertFalse(response_gate(config,root)['pass'])


if __name__=='__main__':
    unittest.main()
