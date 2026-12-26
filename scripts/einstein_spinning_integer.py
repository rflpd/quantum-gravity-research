"""E54. Certify integer controls with two spin sectors sharing the first level."""
import json
from flint import arb as R, arb_mat as M, ctx
from einstein_spinning import GAP, SHIFT, T, SOURCE, angle, basis, decimal, vacuum


def prepare(rows, support):
    """Add two exterior levels so that 24 dimensions can move independently."""
    p = 2*R.pi()
    atoms = support[:2] + [(t+R('1e-8'), j) for t, j in support[2:]]
    extra = [(R('3.5'), 1), (R('4.5'), 2)]

    def column(t, j):
        return [f(t)*angle(m, t, j) for m, f, _, _ in rows]

    B = M([column(*atom) for atom in atoms]).transpose()
    w = B.solve(M([[-v] for _, _, _, v in rows])).entries()
    if not all(x > 0 for x in w):
        raise ArithmeticError('control weights')
    a, b = B.solve(M([column(*atom) for atom in extra]).transpose()).transpose().tolist()
    terms = list(zip(w, a, b, strict=True))
    eps = min((x/(4*(abs(y)+abs(z)))).lower() for x, y, z in terms if abs(y)+abs(z) > 0)
    w = [x-eps*(y+z) for x, y, z in terms] + [eps, eps]
    points = []
    for (t, j), weight in zip(atoms+extra, w, strict=True):
        unit = 2 if j else 1
        copies = (weight*((t+SHIFT)*p).exp()/unit+R('0.5')).floor().unique_fmpz()
        if copies is None or copies < 1 or type(j) is not int or j < 0:
            raise ArithmeticError('integer rounding')
        points.append((t, j, unit*int(copies)))
    return points


def certify(rows, points):
    """Interval Newton on a square system. Use only the final inclusion for proof."""
    p = 2*R.pi()
    if len(points) != 26 or not all(type(n) is int and n > 0 and type(j) is int
                                    and j >= 0 and (not j or n%2 == 0)
                                    for t, j, n in points):
        raise ValueError('multiplicities')
    if not (points[0][:2] == (GAP, 0) and points[1][0] == GAP and points[1][1] in (1, 2)):
        raise ValueError('first level')
    fixed = M([[v] for _, _, _, v in rows])
    pols = []
    for i, (t, j, n) in enumerate(points):
        fs = [f*angle(m, T, j) for m, f, _, _ in rows]
        if i < 2:
            fixed += M([[f(t)] for f in fs])*(n*(-p*(t+SHIFT)).exp())
        else:
            pols.append((t, n, fs, [f.derivative()-p*f for f in fs]))

    def state(steps, radius=0):
        residual = fixed
        cols = []
        for (t, n, fs, ds), s in zip(pols, steps, strict=True):
            y = t+s
            residual = residual + M([[f(y)] for f in fs])*(n*(-p*(y+SHIFT)).exp())
            box = y+R(0, radius)
            weight = n*(-p*(box+SHIFT)).exp()
            cols.append([d(box)*weight for d in ds])
        return residual, M(cols).transpose()

    steps = [R(0)]*24
    for _ in range(8):
        F, J = state(steps)
        move = J.solve(-F).entries()
        if max(abs(x) for x in move) < R('1e-190'):
            break
        steps = [(x+y).mid() for x, y in zip(steps, move, strict=True)]
    radius = R('1e-150')
    F, J = state(steps, radius)
    size = max(abs(x) for x in J.solve(-F).entries())
    if not size < radius:
        raise ArithmeticError('interval Newton inclusion')
    boxes = points[:2] + [(t+s+R(0, radius), j, n)
                          for (t, j, n), s in zip(points[2:], steps, strict=True)]
    if not all(t > max(j, 3) for t, j, n in boxes[2:]):
        raise ArithmeticError('exterior')
    first = 1-2*p*T
    held = vacuum(0, first) + sum(n*(-p*(t+SHIFT)).exp()*first(t) for t, j, n in boxes)
    if held.contains(0):
        raise ArithmeticError('held-out first derivative')
    return boxes, size, held


def check():
    ctx.dps = 1200
    rows = basis(3)
    sources = json.loads(SOURCE.with_name('spinning_controls.json').read_text())
    out = []
    for mode, support in zip((1, 2), sources, strict=True):
        points = prepare(rows, [(decimal(t), j) for t, j in support])
        boxes, size, miss = certify(rows, points)
        if boxes[1][1] != mode:
            raise ValueError('spin sector')
        print('sector', mode, 'counts', points[0][2], points[1][2],
              'Newton', size.str(8), 'held-out', miss.str(14), flush=True)
        out.append((boxes, size, miss))
    return out


if __name__ == '__main__':
    check()
