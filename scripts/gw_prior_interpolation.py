"""Source-guided numerical reconstruction, not execution of a Bilby installation."""
import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import shutil
import urllib.request
import unittest

import h5py
import numpy as np
from astropy import units as u
from astropy.cosmology import FlatLambdaCDM, z_at_value
from scipy.integrate import cumulative_trapezoid
from scipy.interpolate import interp1d

from gw_prior_audit import ROOT, EVENT, H0, OM, ddl, z_density, digest

RAW=ROOT/'data/raw/gw-prior-interpolation-v1'
OUT=ROOT/'data/derived/gw-prior-interpolation-v1'
COSMO=FlatLambdaCDM(H0=H0,Om0=OM)


def acquire():
    if RAW.exists():
        raise RuntimeError('Source exists: no automatic acquisition retry')
    if shutil.disk_usage(ROOT).free < 100*1024**3+65536:
        raise RuntimeError('Disk floor')
    url='https://raw.githubusercontent.com/bilby-dev/bilby/v2.6.0/bilby/core/prior/interpolated.py'
    with urllib.request.urlopen(url,timeout=30) as r:
        data=r.read(65537)
    if len(data)>65536:
        raise RuntimeError('Source cap')
    RAW.mkdir(parents=True)
    (RAW/'interpolated.py').write_bytes(data)
    receipt=dict(url=url,bytes=len(data),sha256=hashlib.sha256(data).hexdigest(),
                 utc=datetime.now(timezone.utc).isoformat())
    (RAW/'receipt.json').write_text(json.dumps(receipt,indent=2)+'\n')
    return receipt


def table(n=1000):
    # Match the reviewed source ordering, including expanded redshift endpoints.
    zmin=z_at_value(COSMO.luminosity_distance,10*u.Mpc).value
    zmax=z_at_value(COSMO.luminosity_distance,10000*u.Mpc).value
    z=np.linspace(.99*zmin,1.01*zmax,n)
    distances=COSMO.luminosity_distance(z).value
    density= COSMO.differential_comoving_volume(z).value/(1+z)/np.gradient(distances,z)
    d=np.linspace(10,10000,n)
    y=interp1d(distances,density,bounds_error=False,fill_value=0)(d)
    y/=np.trapezoid(y,d)
    return d,y


def calculate():
    old=json.loads((ROOT/'data/derived/gw-prior-v1/result.json').read_text())['calculation']
    info=json.loads((EVENT/'extraction.json').read_text())
    assert digest(EVENT/'selected.h5')==info['export_sha256']
    with h5py.File(EVENT/'selected.h5','r') as h:
        observed=h[info['group']+'/posterior_samples']['luminosity_distance']
    with np.load(ROOT/'data/derived/gw-prior-v1/prior_cosmology_coordinates.npz',allow_pickle=False) as a:
        z=a['prior_cosmology_redshift']
    norm=old['distance_normalization_per_steradian']
    exact=z_density(z)/ddl(z)/norm
    results={}
    # Probe the entire support using redshift points plus exact distance endpoints.
    zg=np.linspace(*old['redshift_limits'],10001)
    distances=COSMO.luminosity_distance(zg).value
    distances[0],distances[-1]=10.,10000.
    continuous=z_density(zg)/ddl(zg)/norm
    for n in (1000,2000,4000):
        d,y=table(n)
        pdf=interp1d(d,y,bounds_error=False,fill_value=0)
        error=pdf(observed)/exact-1
        full=pdf(distances)/continuous-1
        results[str(n)]=dict(sample_relative_error_quantiles=np.quantile(error,[0,.5,1]).tolist(),
            sample_max_absolute_relative_error=float(np.max(np.abs(error))),
            support_grid_max_absolute_relative_error=float(np.max(np.abs(full))),
            support_grid_max_error_distance=float(distances[np.argmax(np.abs(full))]),
            normalization=float(np.trapezoid(y,d)),
            support_grid_L1_difference=float(np.trapezoid(np.abs(pdf(distances)-continuous),distances)))
    return dict(status='SOURCE_GUIDED_RECONSTRUCTION_NOT_PRODUCTION_REPLAY',
        rows=len(observed),results=results,
        current_versions=dict(numpy=np.__version__,astropy=__import__('astropy').__version__,
                              scipy=__import__('scipy').__version__),
        changed_numerical_api='np.trapezoid replaces removed np.trapz; same trapezoidal formula',
        actual_bilby_instance_executed=False,population_likelihood_ready=False)


class Tests(unittest.TestCase):
    def test_normalization_support_and_monotonic_cdf(self):
        d,y=table()
        self.assertTrue(np.all(y>0))
        self.assertAlmostEqual(np.trapezoid(y,d),1.,places=14)
        self.assertTrue(np.all(np.diff(cumulative_trapezoid(y,d,initial=0))>=0))
        f=interp1d(d,y,bounds_error=False,fill_value=0)
        np.testing.assert_array_equal(f([9.,10001.]),[0.,0.])

    def test_independent_interpolation(self):
        d,y=table()
        x=np.linspace(10.,10000.,5003)
        np.testing.assert_allclose(np.interp(x,d,y),interp1d(d,y)(x),rtol=1e-14)

    def test_artifacts(self):
        r=json.loads((OUT/'result.json').read_text())
        self.assertEqual(r['calculation'],calculate())
        for path,value in r['sha256'].items():
            self.assertEqual(digest(ROOT/path),value)
        receipt=json.loads((RAW/'receipt.json').read_text())
        self.assertEqual(digest(RAW/'interpolated.py'),receipt['sha256'])


def main():
    if OUT.exists():
        raise RuntimeError('Immutable output exists; use --test')
    receipt=acquire()
    result=calculate()
    paths=[Path(__file__),RAW/'interpolated.py',ROOT/'data/raw/gw-prior-v1/gw_prior.py',
           ROOT/'data/raw/gw-prior-v1/cosmology.py',EVENT/'selected.h5',
           ROOT/'data/derived/gw-prior-v1/result.json',
           ROOT/'data/derived/gw-prior-v1/prior_cosmology_coordinates.npz']
    output=dict(calculation=result,sha256={str(p.relative_to(ROOT)):digest(p) for p in paths},
                new_source_bytes=receipt['bytes'],cumulative_source_bytes=2414592537+receipt['bytes'])
    OUT.mkdir(parents=True)
    d,y=table()
    np.savez_compressed(OUT/'reconstructed_table.npz',distance_mpc=d,density_per_mpc=y)
    output['sha256'][str((OUT/'reconstructed_table.npz').relative_to(ROOT))]=digest(OUT/'reconstructed_table.npz')
    (OUT/'result.json').write_text(json.dumps(output,indent=2)+'\n')
    print(json.dumps(output,indent=2))


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--test',action='store_true')
    args=parser.parse_args()
    if args.test:
        unittest.main(argv=['gw_prior_interpolation'])
    else:
        main()
