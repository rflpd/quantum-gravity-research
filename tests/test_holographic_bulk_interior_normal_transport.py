import sys
from pathlib import Path
import numpy as np

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from holographic_bulk_interior_normal_transport import displacement,flow,exact_operator,predicted,vertex_coefficients
from numpy.polynomial.legendre import leggauss


def test_reconstructs_boundary_trivial_gauge_vector():
    x=.37
    f=.7*np.cos(.6*x)
    fp=-.42*np.sin(.6*x)
    g=.4*np.sin(.9*x)
    z=np.linspace(.001,.4,31)
    radial,tangent=displacement(z,lambda s:4*s*s*f,
                                lambda s:(2*s*g+s**3*fp)[...,None],
                                lambda s:(4*s*s*fp)[...,None])
    vz,vx,_=flow(z,x)
    np.testing.assert_allclose(radial,vz,atol=1e-14)
    np.testing.assert_allclose(tangent[...,0],vx,atol=1e-14)


def test_general_normal_and_shift_response():
    z=np.linspace(.001,.4,31)
    radial,tangent=displacement(z,lambda s:2*s*s,
                                lambda s:np.stack((3*s,4*s),axis=-1),
                                lambda s:np.stack((5*s*s,6*s*s),axis=-1))
    np.testing.assert_allclose(radial,z**3/2,atol=1e-14)
    np.testing.assert_allclose(tangent,np.stack((1.5*z*z-5*z**4/16,2*z*z-6*z**4/16),axis=-1),atol=1e-14)


def test_fixed_scalar_operator_variation_and_joint_covariance():
    step=1e-5
    measured=(exact_operator(step)[0]-exact_operator(-step)[0])/(2*step)
    np.testing.assert_allclose(measured,predicted(),rtol=1e-7,atol=1e-9)
    base=exact_operator(0)[0]
    for amp in (-.01,.01):
        value,residual=exact_operator(amp,joint=True)
        np.testing.assert_allclose(value,base,rtol=1e-12,atol=1e-12)
        assert residual<1e-12


def test_tail_vertex_pairing_and_symmetric_index_factor():
    nodes,weights=leggauss(64)
    R=.4
    z=(nodes+1)*R/2
    measure=weights*R/2
    # Coefficients of cos(x), sin(x), cos(x) respectively.
    zz,zi=vertex_coefficients(z,lambda r:r,lambda r:(r*r)[...,None],lambda r:r*r,R)
    pairing=np.pi*np.sum(measure*(zz*z*z+zi[...,0]*z))
    expected=np.pi*(3*R**5/20+R**7/112)
    np.testing.assert_allclose(pairing,expected,rtol=1e-12)
    # sqrt(g)=z^-3, H=z^2 h; the mixed metric index appears twice.
    Kzz=z**5*zz
    Kzx=z**5*zi[...,0]/2
    metric_pair=np.pi*np.sum(measure*z**-3*(Kzz+2*Kzx/z))
    np.testing.assert_allclose(metric_pair,pairing,rtol=1e-12)
