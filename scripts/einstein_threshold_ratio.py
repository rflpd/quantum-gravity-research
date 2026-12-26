"""E134. Closed form integrals of the conditional large-spin limiting density."""
from flint import arb as R, ctx


def cumulative(delta):
    assert delta>=0
    a=R(21)/4
    p=2*R.pi()
    u=(delta/2).sqrt()
    alpha=p*(2*a).sqrt()
    beta=p*(2*a-4).sqrt()
    return 2*(R(2)/a).sqrt()*((alpha*u).sinh()/alpha-(beta*u).sinh()/beta)


def limits():
    cut=R(1)/12
    below=cumulative(cut)
    equal=cumulative(2*cut)-below
    wide=cumulative(R(2))-below
    assert R('0.01')<below<R('7.1') and 5000<wide<5*10**9
    return below,equal,wide,equal/below,wide/below


if __name__=='__main__':
    ctx.dps=80
    for t in limits():
        print(t.str(18))
