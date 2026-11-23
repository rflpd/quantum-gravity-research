import sys
from pathlib import Path
import numpy as np

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from holographic_bulk_interior_normal_transport import vertex_coefficients


def test_ads_covariant_divergence_of_tail_vertex():
    x=.37
    z=np.linspace(.04,.35,21)
    Ar=lambda r:r*np.cos(x)
    Ai=lambda r:(r*r*np.sin(x))[...,None]
    divAi=lambda r:r*r*np.cos(x)
    def value(s):
        return vertex_coefficients(s,Ar,Ai,divAi)
    zz,zi=value(z)
    step=1e-6
    zzp,zip_=value(z+step)
    zzm,zim=value(z-step)
    dzz=(zzp-zzm)/(2*step)
    dzi=(zip_[...,0]-zim[...,0])/(2*step)
    divergence_Vi=np.cos(x)*(.4**3-z**3)/3
    # g=z^-2 I; Kzz=z^5 Vzz, Kzi=z^5 Vi/2, Kij=0.
    divergence_z=z**4*zz+z**5*dzz+.5*z**5*divergence_Vi
    divergence_x=.5*z**5*dzi
    np.testing.assert_allclose(divergence_z,-.5*z**5*Ar(z),rtol=1e-7,atol=1e-12)
    np.testing.assert_allclose(divergence_x,-.5*z**5*Ai(z)[...,0],rtol=1e-7,atol=1e-12)
