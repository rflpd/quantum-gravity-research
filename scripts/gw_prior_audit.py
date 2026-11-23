"""Independent continuous-prior audit, not a Bilby likelihood replication."""
import argparse
import ast
import hashlib
import json
from pathlib import Path
import unittest

import h5py
import numpy as np
from astropy.cosmology import FlatLambdaCDM
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.special import hyp2f1

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT/'data/raw/gw-prior-v1'
OUT = ROOT/'data/derived/gw-prior-v1'
EVENT = ROOT/'data/derived/gw-single-event-v1'
NODES, WEIGHTS = np.polynomial.legendre.leggauss(96)
C = 299792.458
H0, OM = 67.9, .3065


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def constants(string):
    call = ast.parse(string, mode='eval').body
    if not isinstance(call, ast.Call):
        raise ValueError('Expected serialized prior call')
    return {k.arg:ast.literal_eval(k.value) for k in call.keywords
            if k.arg in ('minimum','maximum','cosmology')}


def dc(z):
    z = np.asarray(z)
    points = z[...,None]*(NODES+1)/2
    return C/H0*z/2*np.sum(WEIGHTS/np.sqrt(OM*(1+points)**3+1-OM), axis=-1)


def dl(z):
    return (1+np.asarray(z))*dc(z)


def ddl(z):
    return dc(z)+(1+z)*C/H0/np.sqrt(OM*(1+z)**3+1-OM)


def z_density(z):
    return C/H0*dc(z)**2/np.sqrt(OM*(1+z)**3+1-OM)/(1+z)


def components(mc,q):
    primary = mc*(1+q)**.2/q**.6
    return np.array([primary, q*primary])


def jacobian(mc,q):
    return mc*(1+q)**.4/q**1.2


def calculate():
    export = json.loads((EVENT/'extraction.json').read_text())
    assert digest(EVENT/'selected.h5') == export['export_sha256']
    p = {k:constants(v[0]) for k,v in export['prior_strings'].items()}
    a,b = [p['chirp_mass'][k] for k in ('minimum','maximum')]
    lo,hi = [p['mass_ratio'][k] for k in ('minimum','maximum')]
    iq = quad(lambda q:(1+q)**.4/q**1.2,lo,hi,epsabs=1e-11)[0]
    primitive = lambda q:-5*q**(-.2)*hyp2f1(-.4,-.2,.8,-q)
    corners = np.array([components(mc,q) for mc in (a,b) for q in (lo,hi)])
    lower, upper = corners.min(axis=0),corners.max(axis=0)
    constraints_inactive = all(lower[i] >= p[f'mass_{i+1}']['minimum'] and
                               upper[i] <= p[f'mass_{i+1}']['maximum'] for i in range(2))
    dmin,dmax = [p['luminosity_distance'][k] for k in ('minimum','maximum')]
    assert p['luminosity_distance']['cosmology']=='Planck15_LAL'
    zlo,zhi = [brentq(lambda z:dl(z)-d,0,10,xtol=1e-14) for d in (dmin,dmax)]
    norm = quad(z_density,zlo,zhi,epsabs=1e-4,epsrel=1e-11)[0]
    def distance_pdf(d):
        z = brentq(lambda z:dl(z)-d,0,10,xtol=1e-14)
        return z_density(z)/ddl(z)/norm
    integral_d = quad(distance_pdf,dmin,dmax,epsabs=1e-9)[0]
    astro = FlatLambdaCDM(H0=H0,Om0=OM)
    grid = np.linspace(zlo,zhi,51)
    ratio_points = np.array([10.,100.,1000.,5000.,10000.])
    with h5py.File(EVENT/'selected.h5','r') as hdf:
        samples = hdf[export['group']+'/posterior_samples'][()]
    reconstructed = components(samples['chirp_mass'],samples['mass_ratio'])
    sample_mass_error = float(np.max(np.abs(reconstructed-np.array([samples['mass_1'],samples['mass_2']]))))
    z = samples['redshift']
    sample_dl_rel = float(np.max(np.abs(dl(z)/samples['luminosity_distance']-1)))
    in_support = ((samples['chirp_mass']>=a)&(samples['chirp_mass']<=b)&
                  (samples['mass_ratio']>=lo)&(samples['mass_ratio']<=hi)&
                  (samples['luminosity_distance']>=dmin)&(samples['luminosity_distance']<=dmax))
    return dict(status='CONTINUOUS_PRIOR_AUDIT_NOT_FULL_BILBY_REPLAY', parameters=p,
        q_integral_quad=iq,q_integral_special_function=float(primitive(hi)-primitive(lo)),
        component_mass_area=float((b*b-a*a)/2*iq),
        component_mass_min=lower.tolist(),component_mass_max=upper.tolist(),
        component_constraints_inactive=bool(constraints_inactive),
        redshift_limits=[zlo,zhi],distance_pdf_integral=float(integral_d),
        distance_normalization_per_steradian=float(norm),
        astropy_distance_max_relative_error=float(np.max(np.abs(dl(grid)/astro.luminosity_distance(grid).value-1))),
        distances_mpc=ratio_points.tolist(),
        normalized_distance_prior_over_euclidean=[float(distance_pdf(d)/(3*d*d/(dmax**3-dmin**3))) for d in ratio_points],
        sample_count=len(samples),sample_support_violations=int(np.sum(~in_support)),
        sample_mass_max_absolute_error=sample_mass_error,
        sample_distance_redshift_max_relative_error=sample_dl_rel,
        sample_source_mass_max_relative_error=float(np.max(np.abs(samples['mass_1_source']*(1+z)/samples['mass_1']-1))),
        interpolation_replay_verified=False, calibration_handling_verified=False,
        inference_ready=False)


class Tests(unittest.TestCase):
    def test_jacobian(self):
        for mc in (20.,35.,49.):
            for q in (.05,.3,1.):
                eps=1e-5
                numeric = np.column_stack(((components(mc+eps,q)-components(mc-eps,q))/(2*eps),
                    (components(mc,q+eps)-components(mc,q-eps))/(2*eps)))
                self.assertAlmostEqual(abs(np.linalg.det(numeric))/jacobian(mc,q),1.,places=6)

    def test_normalization_and_independent_cosmology(self):
        r=calculate()
        self.assertAlmostEqual(r['q_integral_quad'],r['q_integral_special_function'],places=10)
        self.assertTrue(r['component_constraints_inactive'])
        self.assertAlmostEqual(r['distance_pdf_integral'],1.,places=8)
        self.assertLess(r['astropy_distance_max_relative_error'],1e-10)

    def test_real_sample_coordinates(self):
        r=calculate()
        self.assertEqual(r['sample_support_violations'],0)
        self.assertLess(r['sample_mass_max_absolute_error'],1e-9)
        self.assertLess(r['sample_source_mass_max_relative_error'],1e-10)
        self.assertLess(r['sample_distance_redshift_max_relative_error'],1e-4)

    def test_replay_and_hashes(self):
        saved=json.loads((OUT/'result.json').read_text())
        self.assertEqual(saved['calculation'],calculate())
        for name,value in saved['sha256'].items():
            self.assertEqual(digest(ROOT/name),value)
        for row in json.loads((RAW/'receipts.json').read_text()):
            self.assertEqual(digest(RAW/row['file']),row['sha256'])


def main():
    if OUT.exists():
        raise RuntimeError('Immutable audit exists; use --test')
    result=calculate()
    rows=json.loads((RAW/'receipts.json').read_text())
    paths=[EVENT/'selected.h5',EVENT/'extraction.json',Path(__file__),RAW/'receipts.json']
    added=sum(r['bytes'] for r in rows)
    output=dict(calculation=result,sha256={str(p.relative_to(ROOT)):digest(p) for p in paths},
                new_source_bytes=added,cumulative_source_bytes=2414471233+added)
    OUT.mkdir(parents=True)
    (OUT/'result.json').write_text(json.dumps(output,indent=2)+'\n')
    print(json.dumps(output,indent=2))


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--test',action='store_true')
    args=parser.parse_args()
    if args.test:
        unittest.main(argv=['gw_prior_audit'])
    else:
        main()
