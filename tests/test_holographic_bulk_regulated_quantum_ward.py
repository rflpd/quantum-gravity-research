import sys
from pathlib import Path
import numpy as np

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from holographic_bulk_regulated_quantum_ward import cross_kernel,NORMAL
from holographic_bulk_collar_smear_transport import CollarWeight


def test_cross_propagator_inhomogeneous_equation():
    weight=CollarWeight(.04,.4,48)
    p=np.array([0.,.7,3.,20.,80.])
    step=1e-6
    for z in (.03,.16,.28):
        P,_=cross_kernel(z,p,weight)
        plus=cross_kernel(z+step,p,weight)[1]
        minus=cross_kernel(z-step,p,weight)[1]
        measured=(plus-minus)/(2*step)-p*p*P
        expected=NORMAL*weight.base(z)[1]
        np.testing.assert_allclose(measured,expected,rtol=1e-6,atol=1e-7)


def test_smearing_cross_propagator_recovers_compact_covariance():
    weight=CollarWeight(.04,.4,40)
    for p in (.7,2.):
        values=np.array([cross_kernel(float(z),np.array([p]),weight)[1][0] for z in weight.z])
        reconstructed=NORMAL*np.sum(weight.measure*weight.base(weight.z)[0]*values)
        original=weight.covariance_matrix(p)[0][0,0]
        np.testing.assert_allclose(reconstructed,original,rtol=1e-10,atol=1e-10)
