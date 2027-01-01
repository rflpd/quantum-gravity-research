"""Direct enumeration in period coordinates of hep-th/0212144, equations 8.36–39.

Use alpha'=2. Squared mass numerator is 288 times M^2. Below M^2=2
both GSO-subtracted oscillator numbers must vanish independently.
"""
from collections import Counter
from itertools import product

import sympy as sp


def printed(sign):
    assert sign in (1, -1)
    r = 3*sign
    return sp.Matrix([[r, 1, 1, 1], [-1, r, -1, 1],
                      [-1, 1, r, -1], [-1, -1, 1, r]])


def cost_matrices(sign):
    a = printed(sign)
    assert a.T*a == 12*sp.eye(4)
    g = a.T*sp.diag(8, 4, sp.Rational(8, 3), sp.Rational(4, 3))*a/12
    p = 288*g.inv()
    w = 72*g
    assert p*w == 144**2*sp.eye(4)
    assert all(t.is_Integer for t in list(p)+list(w))
    return p, w


def labels(q):
    # Lower bounds 36|n|^2 and 96|w|^2 in numerator units.
    floor = min(q.eigenvals())
    limit = int(sp.sqrt(575/floor))
    result = []
    for x in product(range(-limit, limit+1), repeat=4):
        if floor*sum(z*z for z in x) >= 576:
            continue
        v = sp.Matrix(x)
        cost = int((v.T*q*v)[0])
        if cost < 576:
            result.append((cost, x))
    return result


def enumerate_states(sign):
    momenta, winds = map(labels, cost_matrices(sign))
    spectator = Counter()
    for a, b, c, d in product(range(-1, 2), repeat=4):
        spectator[144*(a*a+b*b+c*c+d*d), a*c+b*d] += 1
    raw, physical = Counter(), Counter()
    witness = []
    for s, x in momenta:
        for t, w in winds:
            if s+t >= 576:
                continue
            spin = sum(a*b for a, b in zip(x, w))
            for (extra, shift), count in spectator.items():
                m = s+t+extra
                if m >= 576:
                    continue
                raw[m] += count
                if spin+shift == 0:
                    physical[m] += count
                    if m == 316:
                        witness.append((x, w, extra, count))
    return raw, physical, witness


def signature(sign, magnitudes):
    a = printed(sign)
    out = []
    for t in product(*[sorted({-m, m}) for m in magnitudes]):
        x = a.T*sp.Matrix(t)/12
        if all(z.is_Integer for z in x):
            out.append(tuple(map(int, x)))
    return sorted(out)


def run():
    raw, physical = [], []
    for sign in (1, -1):
        r, p, witness = enumerate_states(sign)
        raw.append(r)
        physical.append(p)
        print('matrix sign', sign)
        for matrix in cost_matrices(sign):
            print(matrix.tolist())
        print('at 316 raw, physical, physical polarizations', r[316], p[316], 256*p[316])
        for w in witness:
            print(w)
        print('nearest other masses /288', max(n for n in p if n < 316), min(n for n in p if n > 316))
        print('generic x, w', signature(sign, [4, 2, 0, 2]), signature(sign, [1, 1, 1, 3]))
    print('unconstrained equality below 576', raw[0] == raw[1])
    print('first physical differences /288',
          [(n, physical[0][n], physical[1][n]) for n in range(576)
           if physical[0][n] != physical[1][n]][:5])


if __name__ == "__main__":
    run()
