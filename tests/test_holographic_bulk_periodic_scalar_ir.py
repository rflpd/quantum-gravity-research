import sys
from pathlib import Path
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
from holographic_bulk_periodic_scalar_ir import zero_mode_coefficient
from holographic_bulk_local_quantum_ward import LocalContraction
from holographic_bulk_regulated_quantum_ward import NORMAL, cross_kernel


def test_compact_radial_smear_does_not_remove_periodic_zero_mode():
    calc = LocalContraction(source=3, size=33)
    assert zero_mode_coefficient(calc) > 0
    for z in (1., 40.):
        P, Pz = cross_kernel(z, np.array([0.]), calc.weight)
        np.testing.assert_allclose(P, NORMAL, rtol=1e-12)
        np.testing.assert_allclose(Pz, 0., atol=1e-14)
