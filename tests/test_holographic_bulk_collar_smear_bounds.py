import json
import sys
from pathlib import Path
import unittest
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_collar_smear_bounds as bounds
import holographic_bulk_collar_smear_transport as collar


class CollarBoundTests(unittest.TestCase):
    def test_contact_response_not_covariance_contact(self):
        weight = collar.CollarWeight(.04, .4, 64)
        values = weight.values(weight.z)
        wb = weight.measure@(values[:, 0]*values[:, 1])
        wd = weight.measure@(values[:, 0]*values[:, 2])
        self.assertLess(abs(wb), 1e-10)
        self.assertGreater(wd, 0.)
        k, Q = np.array([.7, .2]), np.array([-.3, .5])
        _, contact = weight.covariance_matrix(np.linalg.norm(k))
        response = 2*contact[0, 1]+(Q@(k+Q)-Q@k)*contact[0, 2]
        self.assertAlmostEqual(response, 2*np.pi*(Q@Q)*wd, places=10)

    def test_saved_response_differences_below_bound(self):
        report = json.loads(collar.OUT.read_text())
        for row in report['rows']:
            run = row['fine']
            bound = bounds.cutoff_bound(run['epsilon'], run['radius'])['response']
            # Roundoff dominates when the analytic cutoff effect is tiny.
            self.assertLessEqual(abs(run['value']-run['uncut']), bound+1e-9)

    def test_weight_differences(self):
        e, R = .04, .4
        weight = collar.CollarWeight(e, R, 80)
        z, measure = weight.z, weight.measure
        w = np.exp(-z/e)/e
        exponential = np.stack([w, (.5-z/e)*w, (e*e+e*z+.5*z*z)*w], axis=1)
        compact = weight.values(z)
        measured = np.sqrt(measure@((compact-exponential)**2))
        bound = bounds.cutoff_bound(e, R)
        self.assertTrue(np.all(measured<=np.array([bound['dw'],bound['db'],bound['dd']])))
