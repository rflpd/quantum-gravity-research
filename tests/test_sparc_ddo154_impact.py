import ast
import hashlib
import json
from pathlib import Path
import unittest
import numpy as np
from astropy import constants as C, units as U
from scipy.stats import multivariate_normal
from scripts.sparc_ddo154_impact import halo_velocity,model_terms,G,H


class DDO154ImpactTests(unittest.TestCase):
    def test_against_reviewed_ancillary_functions(self):
        source = Path(__file__).resolve().parents[1]/'data/raw/sparc-covariance-followup-v1/fit_nfw_iso.py'
        self.assertEqual(hashlib.sha256(source.read_bytes()).hexdigest(),
                         '561c801378c6cf08edde6137b395a0e614c735634fd15dbab35bd189c22cbc92')
        names = {'jax_fc_nfw','jax_fc_iso','jax_vvir','jax_rvir','jax_vhalo'}
        nodes = [n for n in ast.parse(source.read_text()).body if isinstance(n,ast.FunctionDef) and n.name in names]
        self.assertEqual({n.name for n in nodes},names)
        scope = dict(jnp=np,C=C,U=U,H0=73*U.km/U.s/U.Mpc,__builtins__={})
        exec(compile(ast.Module(body=nodes,type_ignores=[]),str(source),'exec'),scope)
        radius = np.array([.5,1.,2.,5.,10.])
        for logmass in (9.,11.,13.):
            for logc in (.5,1.5,2.5):
                for mode,author_mode in (('nfw','nfw'),('iso_literal','iso')):
                    expected = scope['jax_vhalo'](dict(log_mh=logmass,log_c=logc),radius,author_mode)
                    np.testing.assert_allclose(halo_velocity(radius,logmass,logc,mode),expected,rtol=1e-8)
                rvir = (G*10**logmass/(100*H**2))**(1/3)
                np.testing.assert_allclose(halo_velocity(radius,logmass,logc,'iso_density')**2,
                    halo_velocity(radius,logmass,logc,'iso_literal')**2*radius/rvir,rtol=1e-12)

    def test_likelihood_normalization(self):
        path = Path(__file__).resolve().parents[1]/'data/raw/sparc-cds-identity-v1/identity.json'
        data = np.array(json.loads(path.read_text())['data'])
        theta = [10.,1.,-.3,1.,0.]
        for gp in (False,True):
            result = model_terms(theta,data,'iso_density',gp)
            cov = np.diag(data[:,2]**2)
            if gp:
                cov += 10**theta[3]*np.exp(-.5*((data[:,0,None]-data[None,:,0])/10**theta[4])**2)
            self.assertAlmostEqual(result['log_likelihood'],
                multivariate_normal.logpdf(data[:,1],mean=result['mean'],cov=cov),places=9)
