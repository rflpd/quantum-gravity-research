import sys
from pathlib import Path
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
from holographic_bulk_weyl_trace_field import fields
from holographic_bulk_two_dimensional_probe import calculate


def test_adjoint_density_matches_direct_probe_components():
    coords, result = fields()
    sigma = np.exp(-(coords[:,None]**2+coords[None,:]**2)/(2*.5**2))
    measure = (10/65)**2
    direct = calculate(source=3, size=65, order=12)
    for name,key in (('heat','heat'),('covariance','covariance'),('reference','curvature_reference')):
        pairing = np.sum(sigma*result[name])*measure
        np.testing.assert_allclose(pairing, direct[key], rtol=1e-8, atol=1e-11)
    np.testing.assert_allclose(2*np.sum(sigma*result['identity_trace'])*measure,
                               direct['identity_W1'], rtol=1e-10)


def test_reflection_and_reference_integral():
    coords, result = fields(source=2, size=35, order=8)
    reflection = (-np.arange(len(coords))) % len(coords)
    for value in result.values():
        np.testing.assert_allclose(value, value[:,reflection], atol=1e-12)
    assert abs(np.sum(result['reference'])) < 1e-10
