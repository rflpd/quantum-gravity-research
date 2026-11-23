"""Fixed known-covariance Gaussian likelihood; no covariance fitting."""
import numpy as np
from scipy.linalg import solve_triangular


class GaussianCovariance:
    def __init__(self, covariance):
        covariance = np.asarray(covariance,dtype=float)
        if (covariance.ndim != 2 or covariance.shape[0] != covariance.shape[1]
                or not covariance.size or not np.isfinite(covariance).all()
                or not np.allclose(covariance,covariance.T,rtol=1e-12,atol=0)):
            raise ValueError('Finite symmetric square covariance required')
        self.factor = np.linalg.cholesky(covariance)
        self.size = len(covariance)
        self.log_normalization = self.size*np.log(2*np.pi)+2*np.log(np.diag(self.factor)).sum()

    def whiten(self, values):
        values = np.asarray(values,dtype=float)
        if values.ndim < 1 or values.shape[-1] != self.size or not np.isfinite(values).all():
            raise ValueError('Finite vectors matching covariance required')
        flat = values.reshape(-1,self.size)
        return solve_triangular(self.factor,flat.T,lower=True).T.reshape(values.shape)

    def statistics(self, shape, observed):
        f,y = np.broadcast_arrays(self.whiten(shape),self.whiten(observed))
        precision = np.sum(f*f,axis=-1)
        if np.any(precision<=0):
            raise ValueError('Nonzero shape required')
        center = np.sum(f*y,axis=-1)/precision
        discrepancy = np.sum((y-center[...,None]*f)**2,axis=-1)
        peak = -.5*(discrepancy+self.log_normalization)
        return center,precision,peak,discrepancy
