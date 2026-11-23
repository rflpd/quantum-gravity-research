import sys
from pathlib import Path
import unittest
import numpy as np

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from holographic_bulk_cap_join_variation import operator_grid,source_matrix


class JoinVariationTests(unittest.TestCase):
    def test_action_operators_are_symmetric(self):
        H,V,axes,spacing,indices = operator_grid((2,3,79))
        self.assertEqual((H-H.T).nnz,0)
        self.assertEqual((V-V.T).nnz,0)
        self.assertGreater(np.min(np.linalg.eigvalsh(H.toarray())),0.)
        S,boundary,join = source_matrix(axes,spacing,indices)
        np.testing.assert_allclose(S,S.T,rtol=1e-13,atol=1e-13)
        self.assertEqual(join,0.)
        self.assertEqual(S.shape,(len(boundary),len(boundary)))


if __name__ == '__main__':
    unittest.main()
