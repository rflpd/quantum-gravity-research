"""Finite geometry-sum control for the derivative of a coupled coefficient."""
import sys
from pathlib import Path
import unittest
import numpy as np
from scipy.special import logsumexp

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_cap_open_functional as cap


def audit():
    phi=np.array([.6,-.4])
    S=np.diag([.7,.3])
    Hs=[np.array([[3.,.2,.4,.1],[.2,2.5,.1,.3],[.4,.1,2.,.2],[.1,.3,.2,1.8]]),
        np.array([[1.5,.1,.6,.2],[.1,2.,.3,.1],[.6,.3,2.5,.4],[.2,.1,.4,2.]])]
    dHs=[np.diag([.2,-.1,.3,.1]),np.diag([-.1,.3,-.2,.4])]
    rates=np.array([1.2,-.8])
    offsets=np.array([.2,-.1])
    def logs(e,l):
        return np.array([offsets[i]+e*rates[i]+cap.log_cap(H+e*dHs[i],S,0.,phi,l)
                         for i,H in enumerate(Hs)])
    values=[];derivatives=[]
    for H,dH in zip(Hs,dHs):
        _,_,_,c,Q=cap.conditional(H,S,2)
        dc,dQ,_=cap.tangent(H,dH,S,np.zeros_like(S),2)
        values.append(-(c+phi@Q@phi)/np.sqrt(2))
        derivatives.append(-(dc+phi@dQ@phi)/np.sqrt(2))
    values,derivatives=np.array(values),np.array(derivatives)
    logweights=logs(0.,0.)
    weights=np.exp(logweights-logsumexp(logweights))
    step=1e-5
    scores=(logs(step,0.)-logs(-step,0.))/(2*step)
    direct=float(weights@derivatives)
    connected=float(weights@(values*scores)-(weights@values)*(weights@scores))
    exact=cap.mixed_difference(lambda e,l:float(logsumexp(logs(e,l))))
    return dict(direct=direct,connected=connected,exact=exact,
                combined_error=abs(direct+connected-exact),omitted_error=abs(direct-exact))


class GeometryAverageControl(unittest.TestCase):
    def test_weight_variation_cannot_be_dropped(self):
        result=audit()
        self.assertLess(result['combined_error'],1e-6)
        self.assertGreater(result['omitted_error'],.01)
