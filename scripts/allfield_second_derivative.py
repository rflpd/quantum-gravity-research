"""Second-field-derivative coefficient of the retained proper-time kernel.

Euclidean orthonormal frame; H[m,n,a,b]=nabla_b nabla_a F_mn.
Includes field determinant, not sqrt(g), proper-time weight, or loop prefactor.
"""
from pathlib import Path
import sys

import mpmath as mp
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import nled_jet_response as jets


def coefficient(field, time, omit_exchange=False):
    frequencies, basis = jets.field_blocks(field)
    vectors = jets.green_vectors(frequencies, time)
    b, db, gf = [sum((basis[i]*v for i, v in enumerate(row)), jets.zeros(2)) for row in vectors[:3]]
    raw = jets.einsum('ab,mn->mnab', b, db-2*gf)
    if not omit_exchange:
        raw += jets.einsum('mb,na->mnab', db, b)+jets.einsum('ma,nb->mnab', db, b)
    raw *= 1j*time*time*jets.determinant(frequencies, time)/8
    return (raw-raw.transpose(1, 0, 2, 3))/2


def contract(coefficient_tensor, direction):
    return sum(coefficient_tensor[i]*direction[i] for i in np.ndindex((4,)*4))


def original_response(field, direction, time):
    # Independent old projected-kernel route; all other operator inputs zero.
    jet = {'F': field, 'D': jets.zeros(3), 'H': direction,
           'R': jets.zeros(4), 'Ricci': jets.zeros(2),
           'scalar_R': mp.mpf(0), 'sqrtg': mp.mpf(1)}
    return jets.renormalized_kernel(jet, jets.coefficients(jet), time, 8)[0]


def fixture(scale):
    field = jets.zeros(2)
    for i, j, value in ((0, 1, '0.3'), (0, 2, '0.1'), (2, 3, '2')):
        field[i, j], field[j, i] = scale*mp.mpf(value), -scale*mp.mpf(value)
    k = list(map(mp.mpf, (1, -2, 3, 2)))
    a = list(map(mp.mpf, (2, 1, -1, 3)))
    # Third jet of a potential: preserves closure and flat derivative commutation.
    closed = jets.zeros(4)
    for m, n, i, j in np.ndindex((4,)*4):
        closed[m, n, i, j] = (k[m]*a[n]-k[n]*a[m])*k[i]*k[j]
    arbitrary = jets.zeros(4)
    arbitrary[0, 1, 2, 3], arbitrary[1, 0, 2, 3] = 1, -1
    arbitrary[2, 3, 1, 1], arbitrary[3, 2, 1, 1] = 2, -2
    return field, closed, arbitrary


def simplified_weak_response(field, direction, time):
    return time**3*sum(field[m, n]*direction[m, n, d, d]
                       for m, n, d in np.ndindex((4,)*3))/36
