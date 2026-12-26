"""E54. Test both sides of scalar-only first-band feasibility at degree 201."""
import json
from pathlib import Path
from flint import arb as R, arb_poly as P, arb_mat as M, ctx
from einstein_common import T, roots, interpolate, divide, sign, positive_interval
from modular_integer_verify import decimal

SOURCE = Path(__file__).resolve().parents[1]/'data/derived/einstein/spinning.json'
GAP = R(11)/4
SHIFT = R(21)/4


def angle(m, t, j):
    if m == 0:
        return 1
    if m == 2:
        return t*t-2*j*j
    if m == 4:
        return t**4-8*j*j*t*t+8*j**4
    raise ValueError('harmonic')


def vacuum(m, f):
    q = (-2*R.pi()).exp()
    return sum((-q)**(l+r)*angle(m, l+r-SHIFT, l-r)*f(l+r-SHIFT)
               for l in (0, 1) for r in (0, 1))


def basis(released):
    """Triangular basis with exact double roots and additional simple zeros."""
    if released not in (0, 3):
        raise ValueError('node selection')
    nodes = roots(100)[released:]
    rows = []
    for m in (0, 2, 4):
        count = 3 + 2*released - m//2
        points = [GAP] + [R(2+i) for i in range(1, count)]
        polynomials = interpolate(nodes, m, count)
        for k, f in enumerate(polynomials):
            for x, prev in zip(points[:k], polynomials[:k], strict=True):
                f = f-prev*(f(x)/prev(x))
            x = points[k]
            norm = x**m*f(x)
            if not (norm.is_finite() and not norm.contains(0)):
                raise ArithmeticError('singular normalization')
            f = f*(1/norm)
            polynomials[k] = f
            rows.append((m, f, divide(f, nodes), vacuum(m, f)))
    return rows


def solve_control(rows, atoms):
    """Weights include exp(−2πΔ). Multiplicities may be positive real."""
    if not all(t >= GAP and type(j) is int and t >= abs(j)
               and (not j or t >= 3) for t, j in atoms):
        raise ValueError('outside scalar-only support')
    matrix = M([[f(t)*angle(m, t, j) for t, j in atoms] for m, f, _, _ in rows])
    sol = matrix.solve(M([[-v] for _, _, _, v in rows]))
    weights = [sol[i, 0] for i in range(len(atoms))]
    if not all(w > 0 for w in weights):
        raise ArithmeticError('control positivity')

    def residual(m, f):
        return vacuum(m, f) + sum(w*f(t)*angle(m, t, j)
                                  for w, (t, j) in zip(weights, atoms, strict=True))

    if not all(residual(m, f).contains(0) for m, f, _, _ in rows):
        raise ArithmeticError('control consistency')
    return weights, residual


def controls():
    rows = basis(0)
    x = 4*R.pi()*T
    first, third = 1-x, 1-3*x+3*x**2*R('0.5')-x**3*(R(1)/6)
    t = R(65)/16
    w6, r6 = solve_control(rows, [(GAP, 0), (t, 3), (t, 4), (R(27), 4),
                                  (R(28), 4), (R(35), 5)])
    t = R(499)/128
    w7, r7 = solve_control(rows+[(0, first, None, vacuum(0, first))],
                           [(GAP, 0), (t, 2), (t, 3), (R(19), 3),
                            (R(105)/2, 7), (R(54), 7), (R(70), 9)])
    miss6, miss7 = r6(0, first), r7(0, third)
    if not (miss6 < -752 and abs(miss7) > 0):
        raise ArithmeticError('held-out rows')
    return w6, w7, miss6, miss7


def exterior(a, b, c):
    """Arguments are the three radial quotients. Cover both spin signs."""
    for j in range(12):
        row = a + b*angle(2, T, j) + c*angle(4, T, j)
        sign(row, max(j, 3) if j else GAP)
    # z=1−2(J/t)^2. The polynomial is (a−C)+Bz+2Cz², positive for all real z.
    B, C = T**2*b, T**4*c
    sign(C, 12)
    sign(8*C*(a-C)-B**2, 12)


def verify(rows, coefficients):
    full, quot = [P([]) for _ in range(3)], [P([]) for _ in range(3)]
    V = R(0)
    for k, (m, f, q, v) in zip(coefficients, rows, strict=True):
        full[m//2] += k*f
        quot[m//2] += k*q
        V += k*v
    if not V > 0:
        raise ArithmeticError('vacuum')
    exterior(*quot)
    p = 2*R.pi()
    costs = []
    for j in (1, 2):
        f = full[0] + full[1]*angle(2, T, j) + full[2]*angle(4, T, j)
        if not positive_interval(f.derivative()-p*f, GAP, R(3)):
            raise ArithmeticError('weighted monotonicity')
        costs.append(-f(GAP))
    if not (0 < costs[0] < costs[1]):
        raise ArithmeticError('losses')
    required = (8*p).exp()*V
    return V, costs, required


def check():
    ctx.dps = 1200
    case = json.loads(SOURCE.read_text())
    coefs = [decimal(x) for x in case['coefficients']]
    V, costs, required = verify(basis(case['released']), coefs)
    counts = [required/c for c in costs]
    print('vacuum, losses, required', *(x.str(24) for x in (V, *costs, required)))
    print('denominators', *(x.str(24) for x in counts))
    if not (counts[0] > R('1.98e18') and counts[1] > R('1.26e18')):
        raise ArithmeticError('count bound')
    return counts


if __name__ == '__main__':
    check()
    _, _, r6, r7 = controls()
    print('held-out', r6.str(18), r7.str(18))
