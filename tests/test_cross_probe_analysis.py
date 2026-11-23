import hashlib
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

import numpy as np
from scipy.integrate import quad

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from cross_probe_analysis import BAO, OffsetGaussian, bao_shape, distance, expansion, sn_shape, summarize_toys
from cross_probe_fetch import validate
import cross_probe_analysis as analysis


class CrossProbeTests(unittest.TestCase):
    def test_analytic_distances(self):
        z=np.array([.01,.1,1.,2.33])
        np.testing.assert_allclose(distance(z,1),2*(1-1/np.sqrt(1+z)),atol=1e-14)
        np.testing.assert_allclose(distance(z,0),z,atol=1e-14)

    def test_independent_quad(self):
        for om,w in [(0.1,-1),(0.5,-1/3),(.3,-.8)]:
            reference=quad(lambda z:1/expansion(z,om,w),0,2.33,epsabs=1e-12)[0]
            self.assertAlmostEqual(distance([2.33],om,w)[0],reference,places=12)

    def test_bao_order(self):
        z=np.array([.3,.3,.3])
        kinds=['DH_over_rs','DV_over_rs','DM_over_rs']
        shape=bao_shape(z,kinds,.3)
        self.assertAlmostEqual(shape[0],1/expansion(.3,.3))
        self.assertAlmostEqual(shape[2],distance([.3],.3)[0])
        self.assertAlmostEqual(shape[1]**3,.3*shape[2]**2*shape[0])
        with self.assertRaises(ValueError):
            bao_shape(z,['unknown']*3,.3)

    def test_sn_redshift_convention(self):
        z=np.array([.1,.3])
        np.testing.assert_allclose(sn_shape(z,z+.01,.3)-sn_shape(z,z,.3),
                                  5*np.log10((1+z+.01)/(1+z)),atol=1e-14)

    def test_offset_projection_and_normalization(self):
        c=np.array([[2.,.4],[.4,1.]])
        g=OffsetGaussian(c)
        r=np.array([2.,-3.])
        inv=np.linalg.inv(c)
        one=np.ones(2)
        m=one@inv@r/(one@inv@one)
        score=g.score(r)
        self.assertAlmostEqual(score['offset'],m)
        self.assertAlmostEqual(score['chi2'],(r-m)@inv@(r-m))
        self.assertAlmostEqual(g.score(r+13)['chi2'],score['chi2'])
        self.assertAlmostEqual(g.normalization,np.linalg.slogdet(c)[1]+np.log(one@inv@one))

    def test_invalid_covariance(self):
        with self.assertRaises(ValueError):
            OffsetGaussian([[1,.2],[.1,1]])
        with self.assertRaises(np.linalg.LinAlgError):
            OffsetGaussian([[1,2],[2,1]])

    def test_bao_nested_and_amplitude(self):
        z=np.array([.3,.5,.5,1.,1.,2.,2.])
        kinds=['DV_over_rs']+['DM_over_rs','DH_over_rs']*3
        b=BAO(z,kinds,np.eye(7)*.01)
        for w in [-1.,-.8]:
            y=29.5*bao_shape(z,kinds,.3,w)
            fit=b.fit(y,True)
            self.assertAlmostEqual(fit['om'],.3,places=5)
            self.assertAlmostEqual(fit['w'],w,places=5)
            self.assertAlmostEqual(fit['A'],29.5,places=4)
            self.assertLess(fit['chi2'],1e-8)

    def test_hash_checks(self):
        data=b'abc'
        blob=hashlib.sha1(b'blob 3\0'+data).hexdigest()
        validate(data,3,blob)
        with self.assertRaises(ValueError):
            validate(b'abd',3,blob)
        with self.assertRaises(ValueError):
            validate(data,4,blob)

    def test_seed_replay(self):
        seeds=np.random.SeedSequence(20260922).spawn(2)
        a=seeds[0].generate_state(4)
        np.testing.assert_array_equal(np.random.default_rng(a).normal(size=10),
                                      np.random.default_rng(a).normal(size=10))
        self.assertFalse(np.array_equal(a,seeds[1].generate_state(4)))

    def test_missing_simulations_block_summary(self):
        self.assertFalse(summarize_toys([],{'T':0})['complete'])

    def test_finite_sample_power_matches_p_rule(self):
        rows=[]
        for name in ['null_028','null_030','null_032']:
            rows.extend(dict(group=name,success=True,T=float(i),extension={'boundary':False})
                        for i in range(256))
        rows.extend(dict(group='injection',success=True,T=254.5 if i<128 else 253.5)
                    for i in range(256))
        result=summarize_toys(rows,{'T':253.5})
        self.assertAlmostEqual(result['worst_grid_p'],3/257)
        self.assertEqual(result['injection_primary_pass_count'],128)

    def test_failed_gradient_starts_use_audited_fallback(self):
        original=analysis.minimize
        def failing_gradient(*args,**kwargs):
            result=original(*args,**kwargs)
            if kwargs.get('method')=='L-BFGS-B':
                result.success=False
                result.message='forced failure for fallback test'
            return result
        z=np.array([.3,.5,.5,1.,1.,2.,2.])
        kinds=['DV_over_rs']+['DM_over_rs','DH_over_rs']*3
        b=BAO(z,kinds,np.eye(7)*.01)
        with patch.object(analysis,'minimize',side_effect=failing_gradient):
            fit=b.fit(29.5*bao_shape(z,kinds,.3,-.8),True)
        self.assertEqual(sum(not t['success'] for t in fit['trials']),3)
        self.assertEqual(fit['trials'][-1]['method'],'Powell_fallback')
        self.assertLess(fit['chi2'],1e-8)


if __name__=='__main__':
    unittest.main()
