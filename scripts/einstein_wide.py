"""Checks for the c=64 CLM first cell. See the accompanying analytic bounds."""
from flint import arb as R, ctx


def tail(y, derivative=False, cutoff=6148):
    """Upper bound on the H-weighted exterior at heights y or higher."""
    p = 2*R.pi()
    b = R(cutoff)
    rate = p*y - 7*(R(21)/(4*b)).sqrt()
    if not rate > 0:
        raise ValueError("envelope is not decreasing with this bound")
    # Each integer shell [n,n+1] has reference mass ≤ 2(2n+3).
    # The derivative case includes (2πt-1/2) on this shell.
    ratio = (1+1/b)**2 * (-rate).exp()
    assert ratio < 1
    return 2*(2*b+3)*(-rate*b).exp()*(p*(b+1) if derivative else 1)/(1-ratio)


def check():
    a = R(21)/4
    p = 2*R.pi()
    k = 126
    assert k**2 <= a*3072 < (k+1)**2
    A = 2*p*(a*3073).sqrt()
    assert A < 1600
    kernel = 2*p**2*3073*9*R(2).zeta()+12*R(3073*9).sqrt()
    assert kernel < R("4e6")
    assert kernel*R("1e190")+R("1e205") < R("2e205")
    assert p*(a.sqrt()-(a-2).sqrt())*45 > 2
    leading = (2*p*a.sqrt()*45).exp()/8
    assert leading > R("1e561")
    # Coefficients of Chebyshev expansion and the derivative on [45,55].
    transfer = 1 + 2*sum(20**i for i in range(1,k+1))
    derivative = R(2)*sum(i*i for i in range(1,k+1))/5
    lower = leading/(110*derivative*transfer)-R("2e205")*7
    assert lower > R("1e380")
    assert (leading-R("2e205"))/3073 > 1
    assert p*3070*(R("2e7")*(p*a).exp()+R("2e205")) < R("1e211")
    # Maximum atom location for any M≥1, and a fixed positive K there.
    first = (R(3).sqrt()+R(56)/(64*(k+1)**3))**2
    assert first < R("3.01")
    K = (p*3-R(1)/2)*(-p*R("3.01")).exp()
    assert K > R("1e-8")
    assert 2*(p*a+1)*(p*a).exp() < R("1e17")
    exterior = tail(R(1),True)
    assert exterior < R("1e-16190")
    assert (R("1e370")*K-R("1e211"))/exterior > R("1e16500")
    return lower, K, exterior


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    ctx.dps = 90
    for x in check():
        print(x.str(15))
