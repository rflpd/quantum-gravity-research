import sys
from pathlib import Path
import unittest
import numpy as np
from scipy.integrate import quad
from scipy.special import ndtr

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from chronometer_prediction import AmplitudeLikelihood, log_cdf_interval, systematic_covariance, tasks, summary
from cross_probe_followup_audit import astropy_magnitudes, precision_projection
from cross_probe_analysis import sn_shape


class ChronometerTests(unittest.TestCase):
    def test_marginalization_against_direct_integral(self):
        shape=np.array([1.,1.5,2.])
        cov=np.array([[25.,3.,1.],[3.,100.,4.],[1.,4.,144.]])
        data=np.array([70.,100.,150.])
        model=AmplitudeLikelihood(shape,cov)
        result=model.score(data)
        inv=np.linalg.inv(cov)
        integrand=lambda h:np.exp(-.5*((data-h*shape)@inv@(data-h*shape)-result['chi2']))
        integral=quad(integrand,20,120,epsabs=1e-10)[0]
        expected=result['chi2']+np.linalg.slogdet(cov)[1]-2*np.log(integral/100)+np.log(2*np.pi)
        self.assertAlmostEqual(result['score'],expected,places=10)

    def test_logcdf_extreme_tails(self):
        for lo,hi in [(-2,1),(-30,-29),(29,30)]:
            value=log_cdf_interval(lo,hi)
            self.assertTrue(np.isfinite(value))
            self.assertAlmostEqual(value,log_cdf_interval(-hi,-lo),places=12)
        self.assertAlmostEqual(np.exp(log_cdf_interval(-2,1)),ndtr(1)-ndtr(-2))

    def test_known_amplitude(self):
        e=np.array([1.,1.4,2.])
        r=AmplitudeLikelihood(e,np.eye(3)).score(72*e)
        self.assertAlmostEqual(r['H0_unconstrained_profile'],72)
        self.assertLess(r['chi2'],1e-20)

    def test_covariance_components_and_no_extrapolation(self):
        templates=np.array([[.1,1,99,10,5],[1.,1,99,10,5]])
        z=np.array([.2,.5]); h=np.array([70.,90.]); err=np.array([3.,4.])
        nominal,full,modes=systematic_covariance(z,h,err,templates)
        np.testing.assert_allclose(nominal,np.diag(err**2)+np.outer(h*.01,h*.01)+np.outer(h*.05,h*.05))
        np.testing.assert_allclose(full,np.diag(err**2)+np.outer(h*.01,h*.01)+np.outer(h*.1,h*.1))
        with self.assertRaises(ValueError):
            systematic_covariance(np.array([.2,1.1]),h,err,templates)

    def test_independent_distance_and_projection(self):
        z=np.array([.02,.3,1.3]); zhel=z+.001
        independent=astropy_magnitudes(z,zhel,.3)
        original=sn_shape(z,zhel,.3)
        np.testing.assert_allclose(independent-original,np.repeat((independent-original)[0],3),atol=1e-10)
        cov=np.array([[2.,.1],[.1,1.]])
        np.testing.assert_allclose(precision_projection(cov)@np.ones(2),0,atol=1e-14)

    def test_tasks_fixed_and_unique(self):
        a=tasks(); b=tasks()
        self.assertEqual(a,b)
        self.assertEqual(len(a),4096)
        self.assertEqual(len(set(tuple(t['seed']) for t in a)),4096)
        self.assertEqual(sum(t['group']=='injection' for t in a),1024)

    def test_incomplete_trials_rejected(self):
        with self.assertRaises(ValueError):
            summary([],{'T':0})

    def test_power_uses_exact_finite_sample_rule(self):
        rows=[]
        for group in range(6):
            for value in range(512):
                rows.append(dict(index=len(rows),group=f'null_{group}',T=float(value)))
        for i in range(1024):
            rows.append(dict(index=len(rows),group='injection',T=509.5 if i<512 else 506.5,
                             T_calibration=1. if i<256 else -1.))
        result=summary(rows,{'T':506.5})
        self.assertAlmostEqual(result['worst_grid_p'],6/513)
        self.assertEqual(result['primary_power_count'],512)
        self.assertEqual(result['power_with_CC_calibration_count'],256)


if __name__=='__main__':
    unittest.main()
