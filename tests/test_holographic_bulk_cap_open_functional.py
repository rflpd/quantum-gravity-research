import sys
from pathlib import Path
import unittest
import json
import numpy as np

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_cap_open_functional as cap


class OpenFunctionalTests(unittest.TestCase):
    def test_report_serializes(self):
        report=cap.make_report()
        self.assertEqual(json.loads(json.dumps(report)),report)

    def test_nonzero_join_and_chart(self):
        for seed in (17,29,41):
            result=cap.case(seed)
            self.assertLess(result['geometry_error'],1e-5)
            self.assertLess(result['chart_error'],1e-5)
            self.assertLess(result['scalar_momentum_error'],1e-5)

    def test_source_and_reference_variations(self):
        H=np.array([[3.,.2],[.2,2.]])
        S=np.array([[.7]])
        dS=np.array([[.3]])
        phi=np.array([.8])
        dc,dQ,_=cap.tangent(H,np.zeros_like(H),S,dS,1)
        predicted=-(dc+phi@dQ@phi)/np.sqrt(2)
        measured=cap.mixed_difference(lambda e,l:cap.log_cap(H,S+e*dS,0.,phi,l))
        self.assertAlmostEqual(predicted,measured,places=7)
        measured=cap.mixed_difference(lambda e,l:cap.log_cap(H,S,e,phi,l))
        self.assertAlmostEqual(measured,1/np.sqrt(2),places=8)
