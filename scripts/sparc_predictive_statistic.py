"""Prespecified conditional rotation-curve shape discrepancy, not significance."""
import numpy as np


def shape_discrepancy(observed, shape, error):
    observed, shape, error = np.broadcast_arrays(
        np.asarray(observed,dtype=float), np.asarray(shape,dtype=float), np.asarray(error,dtype=float))
    if observed.shape[-1] < 2 or not all(np.isfinite(x).all() for x in (observed,shape,error)):
        raise ValueError('At least two finite points required')
    if np.any(error <= 0):
        raise ValueError('Positive errors required')
    whitened_shape, whitened_data = shape/error, observed/error
    denominator = np.sum(whitened_shape**2,axis=-1)
    if np.any(denominator <= 0):
        raise ValueError('Nonzero shape required')
    amplitude = np.sum(whitened_shape*whitened_data,axis=-1)/denominator
    return np.sum((whitened_data-amplitude[...,None]*whitened_shape)**2,axis=-1)
