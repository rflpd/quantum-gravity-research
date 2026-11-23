"""Raw first-gradient coefficient of the retained proper-time kernel.

Gradient indexing is D[a,b,c]=nabla_c F_ab. The u integral is included;
the proper-time t integral, measure and loop prefactor are not.
"""
from pathlib import Path
import sys

import mpmath as mp
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import nled_jet_response as jets


def coefficient(field, gradient, time, order=24, omit_second_slot=False):
    frequencies, basis = jets.field_blocks(field)
    points = {mp.mpf(0), mp.mpf(1)}
    for frequency in frequencies:
        if frequency:
            for point in (1/(time*frequency), 10/(time*frequency)):
                if 0 < point < 1:
                    points.update((point, 1-point))

    def integrand(u):
        b, db, gf = [sum((basis[i]*v for i, v in enumerate(row)), jets.zeros(2))
                     for row in jets.green_vectors(frequencies, time, u)]
        result = (jets.einsum('mnd,an,bm,cd->abc', gradient, db, db, b)
                  + jets.einsum('mnd,an,bd,cm->abc', gradient, db, b, db)
                  + mp.mpf('1.5')*jets.einsum('mnd,cd,am,bn->abc', gradient, b, gf, gf))
        if not omit_second_slot:
            result += (jets.einsum('abc,an,bm,cd->mnd', gradient, db, db, b)
                       + jets.einsum('abc,an,bd,cm->mnd', gradient, db, b, db)
                       + mp.mpf('1.5')*jets.einsum('abc,cd,am,bn->mnd', gradient, b, gf, gf))
        return list(result.flat)

    result = np.array(jets.magnetic.panels_integral(integrand, sorted(points), order), dtype=object).reshape((4,)*3)
    result *= -time**3*jets.determinant(frequencies, time)/6
    return (result-result.transpose(1, 0, 2))/2


def contract(p, variation):
    return sum(p[i]*variation[i] for i in np.ndindex((4,)*3))


def original_kernel(field, gradient, time, order):
    jet = {'F': field, 'D': gradient, 'H': jets.zeros(4), 'R': jets.zeros(4),
           'Ricci': jets.zeros(2), 'scalar_R': mp.mpf(0), 'sqrtg': mp.mpf(1)}
    return jets.renormalized_kernel(jet, jets.coefficients(jet), time, order)[0]


def fixture():
    k, a = list(map(mp.mpf, (1, -2, 3, 2))), list(map(mp.mpf, (2, 1, -1, 3)))
    l, v = list(map(mp.mpf, (2, 1, -1, 1))), list(map(mp.mpf, (1, 3, 2, -2)))
    d, variation = jets.zeros(3), jets.zeros(3)
    for i, j, c in np.ndindex((4,)*3):
        d[i, j, c] = (k[i]*a[j]-k[j]*a[i])*k[c]
        variation[i, j, c] = (l[i]*v[j]-l[j]*v[i])*l[c]
    return d, variation
