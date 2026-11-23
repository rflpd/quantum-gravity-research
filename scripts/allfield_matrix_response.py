"""Independent matrix-function evaluation for field derivative controls.

Requires invertible real antisymmetric Euclidean F. Avoids field_blocks and
scalar Green functions; not a replacement for their zero-field series.
"""
import mpmath as mp
import numpy as np
from scripts import allfield_second_derivative as second
from scripts import allfield_first_gradient as first
from scripts import allfield_curvature as curvature

jets = second.jets


def matrix_kernel(field, gradient, hessian, riemann, time, order=12):
    f = mp.matrix(field.tolist())
    z, identity = time*f, mp.eye(4)
    iz = z**-1
    ep, em = mp.expm(1j*z), mp.expm(-1j*z)
    sinz, cosz = (ep-em)/(2j), (ep+em)/2
    cotz, tanz = cosz*sinz**-1, sinz*cosz**-1
    b = jets.array(iz**2*(z*cotz-identity)/2)
    db, gf = jets.array(1j*(cotz-iz)), jets.array(-1j*tanz)
    ddb, dgf = jets.array(-2*z*cotz), jets.array(2*z*tanz)
    determinant = mp.sqrt(mp.det(z*tanz**-1))
    e = lambda expression, *args: np.asarray(jets.einsum(expression, *args)).item()
    ric = jets.einsum('abad->bd', riemann)
    scalar = e('aa->', ric)
    value = 1j*time*time/8*(e('mnab,ab,mn->', hessian, b, db-2*gf)
                           +e('mnab,mb,na->', hessian+hessian.transpose(0, 1, 3, 2), db, b))
    value += time/3*e('ab,ab->', ric, b)
    value -= 1j*time*time/24*(e('lv,labm,vm,ab->', field, riemann, db, b)
                             +e('lv,labm,am,vb->', field, riemann, db, b)
                             +e('lv,labm,bm,va->', field, riemann, db, b)
                             +4*e('lv,labm,mv,ab->', field, riemann, gf, b))
    value += time/12*(e('mabn,ma,bn->', riemann, db, db)+e('mabn,mb,an->', riemann, db, db)
                      +e('mabn,mn,ab->', riemann, ddb, b)+e('mabn,ab,mn->', riemann, db, gf)
                      +e('mabn,nb,ma->', riemann, db, gf)-e('mabn,ab,mn->', riemann, b, dgf))

    def integrand(u):
        d = 1-2*u
        exponential = mp.expm(-1j*z*d)
        bu = jets.array(iz**2*(z*sinz**-1*exponential+1j*z*d-identity)/2)
        du = jets.array(1j*iz*(z*sinz**-1*exponential-identity))
        fu = jets.array(exponential*cosz**-1)
        return [e('abc,mnd,an,bm,cd->', gradient, gradient, du, du, bu)
                +e('abc,mnd,an,bd,cm->', gradient, gradient, du, bu, du)
                +mp.mpf('1.5')*e('abc,mnd,cd,am,bn->', gradient, gradient, bu, fu, fu)]
    # Modest fixed fields in this audit; no spectral endpoint splitting used.
    value -= time**3/6*jets.magnetic.panels_integral(integrand, [mp.mpf(0), mp.mpf(1)], order)[0]
    return determinant*value+time*scalar/12


def projected_kernel(field, gradient, hessian, riemann, time, order=12):
    ric = jets.einsum('abad->bd', riemann)
    jet = {'F': field, 'D': gradient, 'H': hessian, 'R': riemann, 'Ricci': ric,
           'scalar_R': np.asarray(jets.einsum('aa->', ric)).item(), 'sqrtg': mp.mpf(1)}
    return jets.renormalized_kernel(jet, jets.coefficients(jet), time, order)[0]


def fixture(equal=False):
    field, h, _ = second.fixture(mp.mpf(1))
    if equal:
        field = jets.zeros(2)
        for i, j in ((0, 1), (2, 3)):
            field[i, j], field[j, i] = mp.mpf(2), mp.mpf(-2)
    gradient = first.fixture()[0]/7
    h /= 11
    r = curvature.curvature_fixture()
    variation = jets.zeros(2)
    for i, j, v in ((0, 2, '0.7'), (1, 3, '-0.2'), (0, 1, '0.1')):
        variation[i, j], variation[j, i] = mp.mpf(v), -mp.mpf(v)
    return field, gradient, h, r, variation


def audit(equal=False):
    with mp.workdps(55):
        field, d, h, r, variation = fixture(equal)
        time = mp.mpf('0.7')
        derivatives = {}
        for name, evaluate in (('matrix', matrix_kernel), ('projected', projected_kernel)):
            for step in map(mp.mpf, ('1e-5', '5e-6')):
                derivatives[name, str(step)] = (evaluate(field+step*variation, d, h, r, time)
                                                -evaluate(field-step*variation, d, h, r, time))/(2*step)
        fine = derivatives['matrix', '0.000005']
        scale = max(1, abs(fine))
        coarse = derivatives['matrix', '0.00001']
        independent = derivatives['projected', '0.000005']
        step = mp.mpf('5e-6')
        lower_order = (matrix_kernel(field+step*variation, d, h, r, time, 8)
                       -matrix_kernel(field-step*variation, d, h, r, time, 8))/(2*step)
        base_value = matrix_kernel(field, d, h, r, time)
        base_error = abs(base_value-projected_kernel(field, d, h, r, time))/max(1, abs(base_value))
        return {'equal_frequencies': equal, 'directional_C_F': mp.nstr(fine, 40),
                'base_error': str(base_error),
                'matrix_projected_error': str(abs(fine-independent)/scale),
                'step_error': str(abs(fine-coarse)/scale),
                'order_error': str(abs(fine-lower_order)/scale)}
