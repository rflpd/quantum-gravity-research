"""Follow up the retained prior-audit failure without weakening its threshold."""
import argparse
import json
from pathlib import Path
import unittest
import h5py
import numpy as np
from astropy.cosmology import Planck15, Planck18, FlatLambdaCDM
from gw_prior_audit import EVENT, OUT, ROOT, digest


def calculate():
    export=json.loads((EVENT/'extraction.json').read_text())
    assert digest(EVENT/'selected.h5')==export['export_sha256']
    with h5py.File(EVENT/'selected.h5','r') as hdf:
        s=hdf[export['group']+'/posterior_samples'][()]
    errors={}
    for name,cosmo in [('Planck15',Planck15),('Planck18',Planck18),
                       ('Planck15_LAL',FlatLambdaCDM(H0=67.9,Om0=.3065))]:
        e=cosmo.luminosity_distance(s['redshift']).value/s['luminosity_distance']-1
        errors[name]=dict(max_absolute_relative=float(np.max(np.abs(e))),
                          signed_quantiles=np.quantile(e,[0,.5,1]).tolist())
    return dict(status='DERIVED_COORDINATE_CONVENTION_MISMATCH_NOT_NEW_PHYSICS',
        rows=len(s), errors=errors, prior_cosmology='Planck15_LAL',
        empirically_matching_derived_coordinate_cosmology='Planck15',
        generating_postprocessing_code_verified=False,
        action='Use detector-frame masses and luminosity distance; recompute redshift for each model.',
        original_failed_gate_retained=True)


class Tests(unittest.TestCase):
    def test_matching_convention(self):
        r=calculate()
        self.assertLess(r['errors']['Planck15']['max_absolute_relative'],2e-8)
        self.assertGreater(r['errors']['Planck15_LAL']['max_absolute_relative'],1e-4)

    def test_independent_original_discrepancy(self):
        old=json.loads((OUT/'result.json').read_text())['calculation']
        current=calculate()['errors']['Planck15_LAL']['max_absolute_relative']
        self.assertAlmostEqual(old['sample_distance_redshift_max_relative_error'],current,places=11)

    def test_replay(self):
        saved=json.loads((OUT/'coordinate_diagnostic.json').read_text())
        self.assertEqual(saved['calculation'],calculate())
        self.assertEqual(saved['script_sha256'],digest(Path(__file__)))


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--test',action='store_true')
    args=parser.parse_args()
    if args.test:
        unittest.main(argv=['gw_prior_coordinate_diagnostic'])
    else:
        path=OUT/'coordinate_diagnostic.json'
        if path.exists():
            raise RuntimeError('Immutable diagnostic exists')
        result=dict(calculation=calculate(),script_sha256=digest(Path(__file__)))
        path.write_text(json.dumps(result,indent=2)+'\n')
        print(json.dumps(result,indent=2))
