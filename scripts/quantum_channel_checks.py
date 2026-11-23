"""Finite two-qubit assumption checks; not a gravity model or experimental fit."""

import numpy as np
from scipy.linalg import expm

X = np.array([[0., 1.], [1., 0.]])
Z = np.diag([1., -1.])
I = np.eye(2)


def density(state):
    state = np.asarray(state, dtype=complex)
    if state.shape != (4,) or not np.isfinite(state).all():
        raise ValueError("Expected a finite two-qubit state")
    norm = np.linalg.norm(state)
    if norm == 0:
        raise ValueError("State cannot have zero norm")
    state = state / norm
    return np.outer(state, state.conj())


def negativity(rho):
    rho = np.asarray(rho, dtype=complex)
    if (rho.shape != (4, 4) or not np.isfinite(rho).all()
            or not np.allclose(rho, rho.conj().T, atol=1e-12, rtol=0)
            or not np.isclose(np.trace(rho), 1., atol=1e-12, rtol=0)
            or np.linalg.eigvalsh(rho).min() < -1e-12):
        raise ValueError("Expected a normalized positive two-qubit density matrix")
    partial_transpose = rho.reshape(2, 2, 2, 2).transpose(0, 3, 2, 1).reshape(4, 4)
    return float(-np.minimum(np.linalg.eigvalsh(partial_transpose), 0.).sum())


def local_evolution(theta):
    if not np.isfinite(theta):
        raise ValueError("Phase must be finite")
    initial = np.array([1., 0., 0., 0.], dtype=complex)
    generator = np.kron(X, I) + np.kron(I, X)
    exact = expm(-1j * theta * generator) @ initial
    single = np.array([np.cos(theta), -1j*np.sin(theta)])
    independent = np.kron(single, single)
    truncated = (np.eye(4)-1j*theta*generator) @ initial
    return exact, independent, truncated


def direct_quantum_interaction(theta):
    if not np.isfinite(theta):
        raise ValueError("Phase must be finite")
    return expm(-1j*theta*np.kron(Z, Z)) @ np.full(4, .5)


def classical_mixture():
    rho = np.zeros((4, 4), dtype=complex)
    for probability, left, right in ((.2, .3, -.2), (.3, -.4, .8), (.5, .7, .1)):
        first = expm(-1j*left*X) @ np.array([1., 0.])
        second = expm(-1j*right*Z) @ np.array([1., 1.])/np.sqrt(2)
        rho += probability*density(np.kron(first, second))
    return rho
