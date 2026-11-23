"""Recompute model-dependent coordinates; do not overwrite published samples."""
import json
from pathlib import Path
import h5py
import numpy as np
from astropy.cosmology import FlatLambdaCDM
from scipy.optimize import brentq
from gw_prior_audit import ROOT, EVENT, OUT, dl, digest, H0, OM


def main():
    target=OUT/'prior_cosmology_roundtrip.json'
    if target.exists():
        raise RuntimeError('Immutable result exists')
    info=json.loads((EVENT/'extraction.json').read_text())
    assert digest(EVENT/'selected.h5')==info['export_sha256']
    with h5py.File(EVENT/'selected.h5','r') as h:
        s=h[info['group']+'/posterior_samples'][()]
    redshift=np.array([brentq(lambda z:dl(z)-d,0.,10.,xtol=1e-14)
                       for d in s['luminosity_distance']])
    source_mass=s['mass_1']/(1+redshift)
    astro=FlatLambdaCDM(H0=H0,Om0=OM)
    independent_error=float(np.max(np.abs(astro.luminosity_distance(redshift).value/
                                          s['luminosity_distance']-1)))
    roundtrip_error=float(np.max(np.abs(dl(redshift)/s['luminosity_distance']-1)))
    assert independent_error < 1e-10
    assert roundtrip_error < 1e-10
    assert np.all(redshift>0) and np.all(np.isfinite(redshift))
    np.testing.assert_allclose(source_mass*(1+redshift),s['mass_1'],rtol=1e-14)
    arrays=OUT/'prior_cosmology_coordinates.npz'
    np.savez_compressed(arrays,row_index=np.arange(len(s)),
                        prior_cosmology_redshift=redshift,
                        prior_cosmology_mass_1_source=source_mass)
    with np.load(arrays,allow_pickle=False) as saved:
        np.testing.assert_array_equal(saved['prior_cosmology_redshift'],redshift)
        np.testing.assert_array_equal(saved['prior_cosmology_mass_1_source'],source_mass)
    result=dict(status='COORDINATE_ROUNDTRIP_VERIFIED_NOT_POPULATION_INFERENCE',
        rows=len(s),cosmology=dict(H0=H0,Om0=OM,Tcmb0=0.),
        independent_astropy_max_relative_distance_error=independent_error,
        own_max_relative_distance_error=roundtrip_error,
        redshift_difference_quantiles=np.quantile(redshift-s['redshift'],[0,.5,1]).tolist(),
        source_mass_fractional_change_quantiles=np.quantile(source_mass/s['mass_1_source']-1,[0,.5,1]).tolist(),
        checks_passed=['finite_positive_redshift','distance_roundtrip','independent_astropy_distance',
                       'mass_roundtrip','serialized_coordinate_equality'],
        sha256={str(p.relative_to(ROOT)):digest(p) for p in
                (Path(__file__),ROOT/'scripts/gw_prior_audit.py',EVENT/'selected.h5',arrays)},
        original_samples_modified=False, new_source_bytes=0,
        cumulative_source_bytes=2414592537)
    target.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))


if __name__=='__main__':
    main()
