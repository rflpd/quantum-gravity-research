"""Run actual installed Bilby prior classes against independently saved references."""
import argparse
import hashlib
import importlib.metadata as metadata
import json
from pathlib import Path
import sys

import bilby
import bilby.gw.prior as priors
import h5py
import numpy as np
from scipy.interpolate import interp1d
from scipy.integrate import quad

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'data/derived/gw-prior-runtime-v1'
RAW=ROOT/'data/raw/gw-prior-runtime-v1'


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def evaluate():
    assert Path(sys.prefix).resolve()==ROOT/'.venv-prior-runtime'
    assert bilby.__version__=='2.6.0'
    assert np.__version__=='2.2.6'
    event=ROOT/'data/derived/gw-single-event-v1'
    info=json.loads((event/'extraction.json').read_text())
    assert sha(event/'selected.h5')==info['export_sha256']
    with h5py.File(event/'selected.h5','r') as h:
        data=h[info['group']+'/posterior_samples'][()]
    # Explicit constructors: no execution of serialized HDF prior strings.
    p=priors.UniformSourceFrame(10.,10000.,cosmology='Planck15_LAL',name='luminosity_distance')
    mc=priors.UniformInComponentsChirpMass(19.52668100794485,49.33142535169668)
    q=priors.UniformInComponentsMassRatio(.05,1.,equal_mass=False)
    with np.load(ROOT/'data/derived/gw-prior-interpolation-v1/reconstructed_table.npz',allow_pickle=False) as a:
        f=interp1d(a['distance_mpc'],a['density_per_mpc'],bounds_error=False,fill_value=0)
    sample_error=float(np.max(np.abs(p.prob(data['luminosity_distance'])/f(data['luminosity_distance'])-1)))
    grid=np.linspace(10.,10000.,10001)
    grid_error=float(np.max(np.abs(p.prob(grid)/f(grid)-1)))
    iq=quad(lambda x:(1+x)**.4/x**1.2,.05,1.,epsabs=1e-11)[0]
    expected=2*data['chirp_mass']/(mc.maximum**2-mc.minimum**2)*(
        (1+data['mass_ratio'])**.4/data['mass_ratio']**1.2/iq)
    actual=mc.prob(data['chirp_mass'])*q.prob(data['mass_ratio'])
    mass_error=float(np.max(np.abs(actual/expected-1)))
    assert sample_error<1e-10 and grid_error<1e-10 and mass_error<1e-10
    np.testing.assert_array_equal(p.prob([9.,10001.]),[0.,0.])
    assert abs(np.trapezoid(p.yy,p.xx)-1)<1e-12
    source_files={'bilby/gw/prior.py':ROOT/'data/raw/gw-prior-v1/gw_prior.py',
                  'bilby/gw/cosmology.py':ROOT/'data/raw/gw-prior-v1/cosmology.py',
                  'bilby/core/prior/interpolated.py':ROOT/'data/raw/gw-prior-interpolation-v1/interpolated.py'}
    installed=Path(bilby.__file__).parent.parent
    matches={k:sha(installed/k)==sha(v) for k,v in source_files.items()}
    assert all(matches.values())
    rows=json.loads((RAW/'receipts.json').read_text())
    for row in rows:
        assert sha(RAW/row['file'])==row['sha256']
    versions={d.metadata['Name']:d.version for d in metadata.distributions()}
    source_bytes=sum(r['bytes'] for r in rows)
    return dict(status='ACTUAL_BILBY_PRIOR_COMPARISON_PASSED_NOT_POPULATION_REPLAY',
        rows=len(data),sample_max_relative_error=sample_error,grid_max_relative_error=grid_error,
        mass_product_max_relative_error=mass_error,installed_source_matches=matches,
        runtime_versions=versions,python=sys.version,prefix=sys.prefix,
        checks_passed=['sample_density','support_grid_density','mass_density',
                       'outside_support','normalization','installed_source_identity','wheel_receipt_hashes'],
        new_dependency_and_metadata_bytes=source_bytes,cumulative_source_bytes=2414599571+source_bytes,
        full_production_environment_reproduced=False,selection_validated=False,
        sha256={str(p.relative_to(ROOT)):sha(p) for p in [Path(__file__),RAW/'receipts.json',
          event/'selected.h5',ROOT/'data/derived/gw-prior-interpolation-v1/reconstructed_table.npz']})


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--verify',action='store_true')
    args=parser.parse_args()
    result=evaluate()
    path=OUT/'result.json'
    if args.verify:
        saved=json.loads(path.read_text())
        assert saved==result
        print('Seven verification groups and exact runtime replay passed.')
    else:
        if path.exists():
            raise RuntimeError('Immutable result exists')
        OUT.mkdir(parents=True,exist_ok=True)
        path.write_text(json.dumps(result,indent=2)+'\n')
        print(json.dumps({k:v for k,v in result.items() if k not in ('runtime_versions','sha256')},indent=2))
