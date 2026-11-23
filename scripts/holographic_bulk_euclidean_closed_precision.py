"""High-precision elementary coefficient evaluation, independent of hyp2f1 calls."""
import mpmath as mp


def closed_coefficients(x, digits=60):
    with mp.workdps(digits):
        x = mp.mpf(float(x))
        if x <= 1:
            raise ValueError('Separated Euclidean points require x>1.')
        def gfun(t):
            d = t*(t-1)
            return (3*(2*t-3)/(32*mp.pi*t*t*mp.sqrt(d))
                    -3*(4*d+3)/(64*mp.pi*d*d)
                    +9*(2*t-1)*mp.asinh(mp.sqrt(t-1))/(64*mp.pi*d**mp.mpf('2.5')))
        g, gp, gpp = (mp.diff(gfun, x, n) for n in range(3))
        d = x*(x-1)
        g1 = (d*d*gpp+4*d*(2*x-1)*gp+(12*d+1)*g)/3
        g3 = -(2*d*d*gpp/3+8*d*(2*x-1)*gp/3+(8*d+1)*g)/2
        g4 = -4*d/3*(d*gpp/4+(2*x-1)*gp+3*g)
        g5 = -(x-1)*(x*x*(x-1)*gpp/3+x*(8*x-5)*gp/3+(4*x-1)*g)
        return tuple(float(a) for a in (g1, 4*g5-3*g4, g3, g4, g5))
