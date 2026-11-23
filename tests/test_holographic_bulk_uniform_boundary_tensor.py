import sys
from pathlib import Path
import numpy as np

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from holographic_bulk_uniform_boundary_tensor import calculate,exact


def test_uniform_anisotropic_finite_metric_derivatives():
    config=dict(source=3,size=129,length=10.,korder=96)
    result=calculate(**config)
    step=1e-5
    measured=[(exact(step,0,**config)-exact(-step,0,**config))/(2*step),
              (exact(0,step,**config)-exact(0,-step,**config))/(2*step)]
    np.testing.assert_allclose(measured,2*np.diag(result['tensor']),rtol=1e-8,atol=1e-8)
    assert result['x_scaling_relative']<1e-10
