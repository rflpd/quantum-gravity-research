"""Analytic boundary target specified without fitting a source or coordinate map."""
import mpmath as mp


def fields(r, u, a, root, c, k):
    z = root/r
    f = z*z*(3-2*z)
    g = root*z*z*(1-z)
    sigma = root*root+a*a*u*u
    slope = -c/root**2-sigma*((root-1)*c*(1-1/root)/(2*root**2)+2*k/root)
    h1 = -c/r+(c/root)*f+slope*g
    h3 = c*(1-1/r)
    h2 = (h3-2*c*(1-root/r)**2)/2
    return [h1, h2, h3, h3]


def jets(r, u, a, root, c, k):
    result = []
    for index in range(4):
        def field(radial, angular):
            return fields(radial, angular, a, root, c, k)[index]
        result.extend(mp.diff(field, (r, u), order)
                      for order in ((0, 0), (1, 0), (0, 1), (2, 0), (1, 1), (0, 2)))
    return result
