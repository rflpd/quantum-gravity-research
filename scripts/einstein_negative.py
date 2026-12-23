"""Thermal variation check for the full first repair, conditional on E34 and E36."""
from flint import arb as R, ctx


def initial_variation():
    # Sum the absolute density majorant on integer shells.
    r = R(3)/100
    p = 2*R.pi()
    a = R(21)/4
    cut = 30000
    peak = 100*2*(2*cut+3)*cut*(p*a/r).exp()
    delta = p*r-4*R.pi()*(a/cut).sqrt()
    assert delta > 0
    geometric = (1+R(1)/cut)*(-delta).exp()
    assert geometric < 1
    upper = 100*2*(2*cut+3)*(-delta*cut).exp()/(1-geometric)
    # 2(2n+3)(n+2)^3 ≤ 64(n+1)^4 ≤ 64·24 binomial(n+4,4).
    correction = R("1e215")*64*24/(1-(-p*r).exp())**5
    assert peak+upper+correction < R("1e490")
    return peak+upper+correction


def required_negative(joint):
    r = R(3)/100
    p = 2*R.pi()
    b = R(10)/141 if joint else R(1)/14
    weight = R('2e98') if joint else R(2)
    # sup_{y≥b} √y exp(-2π(y-r)t) ≤ exp(-2π(b-r)t) for t>6148
    assert 1/(2*b) < p*6148
    required = R("4e20")*R(13).sqrt()*(p*((b-r)*6148-39)).exp()/(2*weight)
    # All changes are at t≥3. Real S at r has a strictly positive difference kernel.
    assert (-(p*3)*(1/r-r)).exp()/r < R(1)/2
    # Signed zero with kernel in [1/2,1] times thermal weight implies TV ≤3 negative.
    neg = required/3 - 2*initial_variation()
    assert neg > R("1e502" if joint else "1e608")
    return neg


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    ctx.dps = 80
    print("initial upper",initial_variation().str(10))
    print("scalar negative lower",required_negative(False).str(10))
    print("joint negative lower",required_negative(True).str(10))
