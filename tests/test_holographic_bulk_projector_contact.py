import sys
from pathlib import Path
import unittest

import numpy as np

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_projector_contact as contact


class ProjectorContactTests(unittest.TestCase):
    def test_scalar_and_vector_coefficients(self):
        result=contact.symbolic()
        self.assertEqual(result['scalar_jet_residuals'],['0']*3)
        self.assertEqual(result['contact_residuals'],['0']*9)
        self.assertEqual(result['normal_contact'],['-rho','-j1','-j2'])
        self.assertEqual(result['missing_direct_vector'],['rho','0','0'])
        self.assertEqual(result['missing_longitudinal_scalar'],['-3*rho','-j1','-j2'])

    def test_curved_vector_intertwiner(self):
        for row in contact.intertwiner():
            self.assertEqual(row['residuals'],['0']*3)

    def test_actual_normal_block(self):
        row=contact.actual(1.95,.5,512)
        np.testing.assert_allclose(row['advanced_normal_source'],row['stress'][0],rtol=1e-14,atol=1e-14)
        self.assertLess(abs(row['trace']),1e-12)


if __name__=='__main__':
    unittest.main()
