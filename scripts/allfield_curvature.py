"""Explicit curvature coefficient of the subtracted proper-time kernel.

Euclidean orthonormal frame, holding F,D,H independent in the raw basis.
No proper-time integration or physical loop prefactor is included.
"""
import mpmath as mp
import numpy as np
from scripts.allfield_second_derivative import jets


def riemann_projection(raw):
    pair = (raw-raw.transpose(1, 0, 2, 3)-raw.transpose(0, 1, 3, 2)
            +raw.transpose(1, 0, 3, 2))/4
    pair = (pair+pair.transpose(2, 3, 0, 1))/2
    return pair-(pair+pair.transpose(1, 2, 0, 3)+pair.transpose(2, 0, 1, 3))/3


def coefficient(field, time, omit_subtraction=False):
    frequencies, basis = jets.field_blocks(field)
    b, db, gf, ddb, dgf = [sum((basis[i]*v for i, v in enumerate(row)), jets.zeros(2))
                            for row in jets.green_vectors(frequencies, time)]
    e = jets.einsum
    eye = np.eye(4, dtype=object)
    raw = time/3*e('ac,bd->abcd', eye, b)
    raw -= 1j*time*time/24*(e('lv,vm,ab->labm', field, db, b)
                           +e('lv,am,vb->labm', field, db, b)
                           +e('lv,bm,va->labm', field, db, b)
                           +4*e('lv,mv,ab->labm', field, gf, b))
    raw += time/12*(e('ma,bn->mabn', db, db)+e('mb,an->mabn', db, db)
                    +e('mn,ab->mabn', ddb, b)+e('ab,mn->mabn', db, gf)
                    +e('nb,ma->mabn', db, gf)-e('ab,mn->mabn', b, dgf))
    raw *= jets.determinant(frequencies, time)
    if not omit_subtraction:
        raw += time/12*e('ac,bd->abcd', eye, eye)
    return riemann_projection(raw)


def contract(z, curvature):
    return sum(z[i]*curvature[i] for i in np.ndindex((4,)*4))


def original_response(field, curvature, time):
    ric = jets.einsum('abad->bd', curvature)
    scalar = np.asarray(jets.einsum('aa->', ric)).item()
    jet = {'F': field, 'R': curvature, 'Ricci': ric, 'scalar_R': scalar,
           'D': jets.zeros(3), 'H': jets.zeros(4), 'sqrtg': mp.mpf(1)}
    return jets.renormalized_kernel(jet, jets.coefficients(jet), time, 8)[0]


def curvature_fixture():
    raw = jets.zeros(4)
    for i in np.ndindex((4,)*4):
        a, b, c, d = i
        raw[i] = mp.mpf((a+1)*(c+2)+(b-d)**2+(a == c)*(b == d))/7
    return riemann_projection(raw)
