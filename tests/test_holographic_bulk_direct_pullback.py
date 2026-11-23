import sys
from pathlib import Path
import numpy as np

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from holographic_bulk_direct_pullback import calculate
from holographic_bulk_weak_vector_probes import bump


def test_exact_heat_kernel_coordinate_variation():
    points=np.array([[.2,-.21],[.4,-.6],[-.3,-.4]])
    center=np.array([.1,-.35])
    a=.16**2/2
    Q=2*np.pi/10
    def vector(p):
        b,db=bump(p[...,1])
        v=np.stack((np.zeros_like(b),np.cos(Q*p[...,0])*p[...,1]*b),axis=-1)
        divergence=np.cos(Q*p[...,0])*(b+p[...,1]*db)
        return v,divergence
    v,div=vector(points)
    vb,divb=vector(center)
    r=points-center
    G=np.exp(-np.sum(r*r,axis=-1)/(4*a))/(4*np.pi*a)
    predicted=np.sum((v-vb)*(-r/(2*a))*G[:,None],axis=-1)+.5*(div+divb)*G
    def exact(epsilon):
        shifted=points+epsilon*v-center-epsilon*vb
        # This y-only displacement has a triangular Jacobian.
        return np.sqrt((1+epsilon*div)*(1+epsilon*divb))*np.exp(-np.sum(shifted*shifted,axis=-1)/(4*a))/(4*np.pi*a)
    step=1e-6
    np.testing.assert_allclose(predicted,(exact(step)-exact(-step))/(2*step),rtol=1e-8,atol=1e-9)


def test_resolved_pullback_and_covariance_negative_control():
    result=calculate(1537,source=2)
    assert max(row['relative_balance'] for row in result['rows'])<1e-5
    for row in result['rows']:
        omitted=-row['heat']/np.sqrt(2)
        assert abs((omitted+row['source_response'])/row['source_response'])>.01
