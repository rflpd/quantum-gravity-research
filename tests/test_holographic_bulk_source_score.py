import sys
from pathlib import Path
import numpy as np

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from holographic_bulk_source_ward_stable import log_gradient
from holographic_bulk_source_density import ket_density
from holographic_bulk_metric import source_grid


def test_log_derivative_and_underflow():
    x,y,w=source_grid(48,96)
    J,jx,jy=ket_density(x,y)
    sx,sy=log_gradient(x,y)
    assert np.all(np.isfinite(sx)) and np.all(np.isfinite(sy))
    assert np.any(J==0)
    safe=J>1e-100
    np.testing.assert_allclose(sx[safe],jx[safe]/J[safe],rtol=1e-12,atol=1e-12)
    np.testing.assert_allclose(sy[safe],jy[safe]/J[safe],rtol=1e-12,atol=1e-12)
    assert np.all(np.isfinite(w*sy))
