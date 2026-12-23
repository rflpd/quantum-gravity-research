"""Independent thermal crossing certificate for cL = cR = 64.

Use python-flint. The only data input is the list of decimal zero locations.
Write a = 11/4, b = 3, beta = 2*pi. For each polynomial P the primary
weight is exp(-beta*(t-a))*P(t), normalized to one at dimension eight.
The moment is the negative vacuum contribution in this normalization.

Full thermal crossing is understood with finite traces for every y > 0.
The Laguerre generating function at z gives the reduced thermal sum at
y=(1+z)/(1-z), multiplied by 1/(1-z) and a constant. Inversion and the
weight of the reduced sum make this even in z. On |z| <= r < 1,
Re y >= (1-r)/(1+r), giving a summable majorant. Thus odd coefficients
vanish and all finite combinations used below converge absolutely.

Denote weighted F,G by f,g, their moments by A,B and g(b) by e.
Then f <= 1_[a,b) <= f+(g-f)/e and 1_{a} <= g. The moment bounds
for the band are A and A+(B-A)/e, and the atom has upper bound B.
These are sharp as infima/suprema for just the two moments and real
nonnegative weights. For the band lower use masses A at a and (B-A)/e
at b. For the upper move the second point just below b and solve again
by continuity. For zero atom use f/g = A/B at an interior point.
For atom mass approaching B put the other point far out, avoiding zeros,
where f/g tends to minus infinity by the quotient degrees. None of those
finite examples establishes a fully crossing spectrum.
"""
import json
from pathlib import Path
from time import process_time

from flint import arb, arb_mat, arb_poly, ctx


def require(ok, label):
    if not ok:
        raise ArithmeticError(label)


def levels():
    path = Path(__file__).resolve().parents[1] / "data/derived/modular-bootstrap/high-p100.json"
    raw = json.loads(path.read_text())
    record, = [s["high"] for s in raw["selected"] if s["high"]["P"] == 100]
    roots = list(map(arb, record["levels_t"][1:]))
    require(raw["c"] == 64 and len(roots) == 49, "input")
    require(all(r > l for l, r in zip([arb(3)] + roots, roots)), "root order")
    return roots


def odd_basis(x):
    prev, cur = arb_poly([1]), 1 - x
    for k in range(1, 200):
        if k % 2:
            yield cur
        prev, cur = cur, ((2*k + 1 - x)*cur - k*prev)*(arb(1)/(k+1))


def check_peak(p, a, b, beta):
    """Prove exp(-beta*(t-a))*p(t) has just one interior extremum, a maximum."""
    # Map z > 0 to t = a + (b-a)*z/(1+z). Clear the positive denominator
    # of the derivative polynomial by multiplying by (1+z)^degree.
    d = p.derivative() - p*beta
    z = arb_poly([0, 1])
    shifted = d(a + z*(b-a))
    h = arb_poly([shifted[0]])
    for i in range(1, d.degree()+1):
        h = h*(1+z) + arb_poly([shifted[i]]).left_shift(i)
    signs = [1 if x > 0 else -1 if x < 0 else 0 for x in h]
    require(len(signs) == d.degree()+1 and 0 not in signs, "uncertain signs")
    changes = sum(x != y for x, y in zip(signs, signs[1:]))
    print("Derivative after substitution, positive and negative counts, changes",
          signs.count(1), signs.count(-1), changes)
    require(signs[0] == 1 and signs[-1] == -1 and changes == 1, "Descartes")


def main():
    start = process_time()
    ctx.prec = 2048
    a, b = arb(11)/4, arb(3)
    beta = 2*arb.pi()
    t = arb_poly([0, 1])
    roots = levels()
    basis = list(odd_basis(t*(2*beta)))
    derivatives = [p.derivative() for p in basis]
    rows = [[p(x) for p in polys] for x in roots for polys in (basis, derivatives)]
    rows.append([p(a) for p in basis])
    rows.append([p(b) for p in basis])
    square = arb_poly.from_roots(roots)**2
    results = {}
    for name, size in [('F', 100), ('G', 99)]:
        matrix = arb_mat([row[:size] for row in rows[:size]])
        rhs = arb_mat(size, 1, [int(i == 98) for i in range(size)])
        c = matrix.solve(rhs, algorithm="precond")
        p = sum((basis[i]*c[i, 0] for i in range(size)), arb_poly())
        # The certified nonsingular solve imposes exact value/derivative
        # equations. Divisibility follows algebraically from those equations.
        # Remainder containment alone would be insufficient.
        factor = square*(b-t) if name == "F" else square
        q, rem = divmod(p, factor)
        require(all(x.contains(0) for x in rem) and p(a).contains(1), "consistency")
        shifted = q(t+a)
        # Positive coefficients give global positivity. Weighted q decreases,
        # as do the remaining factors on [a,b], so both band maxima are 1.
        for poly in (shifted, shifted*beta-shifted.derivative()):
            require(poly.degree() == size and all(x > 0 for x in poly), name)
        print(name, "positive coefficients in Q and beta Q - Q' at a", size+1)
        vacuum = sum(n*(-beta*d).exp()*p(d-arb(21)/4) for d,n in enumerate((1,-2,1)))
        moment = -vacuum*(8*beta).exp()
        results[name] = p, moment
        print(name, "moment", moment.str(45))

    f, lower = results["F"]
    g, atom = results["G"]
    edge = g(b)*(-beta*(b-a)).exp()
    require(0 < edge < 1 and 0 < lower < atom, "moment ordering")
    print("Weighted G at 8.25", edge.str(40))
    print("Band upper using G alone", (atom/edge).str(45))
    # H has weighted endpoint values 1,1. Outside the band its G
    # coefficient is positive and its F coefficient is negative.
    h = f + (g-f)*(1/edge)
    check_peak(h, a, b, beta)
    upper = lower + (atom-lower)/edge
    print("Band upper using H", upper.str(45))
    integers = [x.unique_fmpz() for x in (lower.ceil(), upper.floor(), atom.floor())]
    require(None not in integers, "integer rounding")
    print("Integral band lower, band upper, atom upper", *integers)
    print('cpu seconds',process_time()-start)


if __name__ == "__main__":
    main()
