"""Batched shared-quadrature likelihood and importance-weight summaries."""

import numpy as np
from scipy.special import logsumexp


def validate_audit_config(config):
    covariances = ["scaled_acf_squared","scaled_acf_literal","unscaled_factor_then_scaled"]
    inputs = ["released"]+[f"{window}_{case}" for window in ("integer","peak")
        for case in ("even_implicit_n","odd_implicit_n","odd_explicit_n")]
    if config["covariance_variants"] != covariances or config["input_variants"] != inputs:
        raise ValueError("This audit version requires the declared covariance/input order")
    if len(config["reference_runs"]) != 2 or len(set(config["reference_runs"])) != 2:
        raise ValueError("Expected two distinct source runs")
    if config["workers"] != 4 or len(config["worker_cpus"]) != 4 or len(set(config["worker_cpus"])) != 4:
        raise ValueError("This audit version partitions 8192 draws across four workers")
    size = config["evaluation_batch_size"]
    if not isinstance(size,int) or size <= 0 or 2048 % size:
        raise ValueError("Batch size must divide each 2048-draw partition")


def normalized_weights(log_weights):
    values = np.asarray(log_weights, dtype=float)
    if values.ndim != 1 or not len(values) or not np.isfinite(values).all():
        raise ValueError("Expected a finite, nonempty log-weight vector")
    return np.exp(values-logsumexp(values))


def weighted_quantiles(values, weights, probabilities=(.05, .5, .95)):
    values, weights, probabilities = map(np.asarray, (values, weights, probabilities))
    if values.ndim != 1 or weights.shape != values.shape or not len(values):
        raise ValueError("Expected aligned nonempty vectors")
    if not np.isfinite(values).all() or not np.isfinite(weights).all() or np.any(weights < 0) or weights.sum() <= 0:
        raise ValueError("Invalid values or probability weights")
    if not np.isfinite(probabilities).all() or np.any((probabilities < 0) | (probabilities > 1)):
        raise ValueError("Invalid quantile probabilities")
    order = np.argsort(values)
    x, w = values[order], weights[order]/weights.sum()
    keep = w > 0
    x, w = x[keep], w[keep]
    return np.interp(probabilities, np.cumsum(w)-.5*w, x)


def weighted_shift(values, weights):
    """Return a paired mean shift and its influence series for MCSE estimation."""
    values, weights = np.asarray(values), np.asarray(weights)
    if values.ndim != 1 or values.shape != weights.shape or not np.isfinite(values).all():
        raise ValueError("Expected aligned finite vectors")
    if np.any(weights < 0) or not np.isfinite(weights).all() or weights.sum() <= 0:
        raise ValueError("Invalid probability weights")
    weights = weights/weights.sum()
    mean = float(weights@values)
    baseline_mean = float(values.mean())
    influence = len(values)*weights*(values-mean)-(values-baseline_mean)
    return mean-baseline_mean, influence


def make_batched_likelihood(design, factor_groups, strains):
    """Reuse triangular solves across seven data controls for each covariance.

    Returns [parameter batch, covariance group, input case]. Only data and
    covariance change; the shared signal prior and design are unchanged.
    """
    import jax
    import jax.numpy as jnp
    import jax.scipy as jsp
    from scipy.linalg import solve_triangular
    groups = []
    for factors in factor_groups:
        white_y = np.stack([np.stack([solve_triangular(l, y, lower=True) for l, y in zip(factors, case)]) for case in strains])
        noise = -.5*np.sum(white_y**2, axis=(1,2))-sum(np.log(np.diag(l)).sum() for l in factors)
        groups.append((jnp.asarray(factors), jnp.asarray(white_y), jnp.asarray(noise)))

    def calculate(theta):
        matrix = jax.vmap(design)(theta)
        batch, detectors, n, rank = matrix.shape
        result = []
        for factors, white_y, noise in groups:
            white = jnp.stack([jsp.linalg.solve_triangular(factors[d], matrix[:,d].transpose(1,0,2).reshape(n,-1),
                lower=True).reshape(n,batch,rank).transpose(1,0,2) for d in range(detectors)], axis=1)
            precision = jnp.eye(rank)+jnp.einsum("bdnk,bdnl->bkl",white,white)
            rhs = jnp.einsum("bdnk,idn->bki",white,white_y)
            chol = jsp.linalg.cholesky(precision,lower=True)
            solved = jsp.linalg.cho_solve((chol,True),rhs)
            result.append(noise[None,:]+.5*jnp.einsum("bki,bki->bi",rhs,solved)
                -jnp.log(jnp.diagonal(chol,axis1=-2,axis2=-1)).sum(axis=1)[:,None])
        return jnp.stack(result,axis=1)

    return jax.jit(calculate)
