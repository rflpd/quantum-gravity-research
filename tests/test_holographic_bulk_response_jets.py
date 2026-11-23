import sys
from pathlib import Path
import unittest

import numpy as np

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_response_jets as jets


class ResponseJetsTests(unittest.TestCase):
    def test_all_face_centers(self):
        points = dict(jets.points())
        self.assertEqual(len(points),7)
        for axis in range(3):
            for side in range(2):
                self.assertEqual(points[f'{axis}:{side}'][axis],jets.base.probe.BOX[axis][side])

    def test_derivative_error_not_hidden(self):
        row = {k:jets.base.packed(np.ones((3,3,3) if k=='first' else (3,3))) for k in jets.NAMES}
        altered = dict(row,first=jets.base.packed(2*np.ones((3,3,3))))
        errors = jets.differences(altered,row)
        self.assertEqual(errors['value'],0)
        self.assertEqual(errors['first'],1)
        self.assertEqual(errors['operator'],0)

    def test_saved_divergence(self):
        row = dict(point=[.06,1.95,.5],value=jets.base.packed(np.eye(3)),
                   first=jets.base.packed(np.zeros((3,3,3))))
        self.assertEqual(jets.residuals(row)['divergence'],0)
        first = np.zeros((3,3,3))
        first[1,1,2] = 1
        row['first'] = jets.base.packed(first)
        self.assertGreater(jets.residuals(row)['divergence'],1)


if __name__ == '__main__':
    unittest.main()
