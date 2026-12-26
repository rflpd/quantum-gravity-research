"""E60. Certify a real low-spin completion of 125 tests and check a held pair."""
import json
from flint import arb as R, arb_mat as M, ctx
from einstein_packet_cost import aggregate, inspect
from einstein_packet_hold import reserved, held
from einstein_packet_rows import moments
from einstein_chiral import constant, equation, samples, term
from einstein_chiral_cap import budget
from einstein_strip import pairs
from einstein_mixed import ROOT, SHIFT, column, high, low, vacuum


def system(rows, poly, costs):
    nodes, extra = json.loads((ROOT/'packet-nodes.json').read_text())
    pts = [(R(i)/32, j) for i, j in nodes+[v for v, _ in extra]]
    if len(nodes) != 127 or len(pts) != 129 or not all(
            type(j) is int and 0 <= j <= 22 and t >= max(R(11)/4, j) for t, j in pts):
        raise ValueError('support')
    active = [(R(6)/25, R(2), 0), (R(2)/5, R(1), 0)]
    cols = [column(rows, t, j)+[equation(t, j, s) for s in samples()]
            +[term(t, j, *s) for s in active] for t, j in pts]
    norm = (-2*R.pi()*SHIFT).exp()
    rhs = [-x-y for x, y in zip(vacuum(rows), poly, strict=True)]
    for k, s in enumerate(samples()):
        l, r, x = s
        rhs.append(-constant(s)-norm*(costs[205+2*k]-costs[206+2*k]/(l*r+x*x).sqrt()))
    for l, r, _ in active:
        k, = [k for k, (u, v) in enumerate(pairs()) if l.overlaps(u) and r.overlaps(v)]
        rhs.append(norm*R('0.99999')*(budget(l, r)-costs[k]))
    # Multiply the inverse by the uncertain RHS to avoid interval dependency.
    inv = M(cols[:127]).transpose().inv()
    target = M([[y] for y in rhs])
    first = (inv*target).entries()
    bad = [(int((32*t).unique_fmpz()), j) for (t, j), w in zip(pts, first) if w < 0]
    print('negative before repair', bad)
    if bad != [(277, 8), (504, 11)]:
        raise ArithmeticError('initial support')
    fixed = M([[R(w)] for _, w in extra])
    w = (inv*(target-M(cols[127:]).transpose()*fixed)).entries()+fixed.entries()
    if not all(x > 0 for x in w):
        raise ArithmeticError('weights')
    return [(t, j, x) for (t, j), x in zip(pts, w, strict=True)]


def check(pts, costs, hold):
    norm = (-2*R.pi()*SHIFT).exp()
    slacks = [1-sum(w*term(t, j, l, r, 0) for t, j, w in pts)/(norm*(budget(l, r)-v))
              for (l, r), v in zip(pairs(), costs[:205], strict=True)]
    print('remaining fraction of low budget', min(slacks).str(12))
    if not all(s > R('9e-6') for s in slacks):
        raise ArithmeticError('caps')
    l, r, x = s = reserved()
    diff = constant(s)+hold*norm+sum(w*equation(t, j, s) for t, j, w in pts)
    residual = diff/(norm*budget(l, r))
    print('reserved normalized S residual', residual.str(15))
    if not R('-8.545e-7') < residual < R('-8.543e-7'):
        raise ArithmeticError('held residual')
    return residual


if __name__ == '__main__':
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument('--workers', type=int, choices=range(1, 11), default=10)
    workers = parser.parse_args().workers
    ctx.dps = 450
    rows = low(25)+high()
    poly = moments(rows, workers)
    with ctx.workdps(85):
        costs = aggregate(workers)
        inspect(costs)
        hold = held()
    pts = system(rows, poly, costs)
    with ctx.workdps(90):
        check(pts, costs, hold)
