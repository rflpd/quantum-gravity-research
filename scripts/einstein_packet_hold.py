"""E60. Sum the reserved E58 pair, including the dual and both signs."""
from flint import arb as R, ctx
from einstein_packet import levels, spin_end, tail


def reserved():
    return R(21)/100, R(19)/10, 0


def held():
    l, r, _ = reserved()
    pairs = [(l, r), (1/r, 1/l)]
    sums = [R(0, tail(a, b, spin_end(a)).upper()) for a, b in pairs]
    p = R.pi()
    for j in range(23, spin_end(l)):
        pts = levels(j, 9)
        for k, (a, b) in enumerate(pairs):
            rate = -p*(a+b)
            sums[k] += ((-2*p*a*j).exp()+(-2*p*b*j).exp())*sum(
                c*(rate*d).exp() for d, c in pts)
    return sums[0]-sums[1]/(l*r).sqrt()
