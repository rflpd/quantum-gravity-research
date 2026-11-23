"""Exact domain bounds for the restricted Euclidean interchange argument."""
from fractions import Fraction as F


def bounds(amplitude=F(1, 100)):
    lo, hi = F(39, 100), F(41, 100)
    u_max = 1+hi**2/3+hi**3/7
    g0 = (2+lo+lo**2/3-amplitude*u_max, 2+hi+hi**2/3+amplitude*u_max)
    g1 = (1+lo**2/7, 1+hi**2/7)
    g2 = (3-hi/4+lo**2/5, 3-lo/4+hi**2/5)
    v_prime_abs = 1-3*lo**2/5
    a_prime = (1+lo**2/3-amplitude*v_prime_abs, 1+hi**2/3+amplitude*v_prime_abs)
    positive = min(g0+g1+g2+a_prime) > 0
    frequency_squared = None
    if positive:
        frequency_squared = (a_prime[0]**2/(g1[1]*g2[1]), a_prime[1]**2/(g1[0]*g2[0]))
    return {'g00': g0, 'g11': g1, 'g22': g2, 'A_y_prime': a_prime,
            'frequency_squared': frequency_squared, 'positive': positive,
            'frequency_in_half_to_seven_tenths': bool(positive and frequency_squared[0] > F(1, 4)
                                                     and frequency_squared[1] < F(49, 100))}


if __name__ == '__main__':
    import json
    result = bounds()
    print(json.dumps({key: [str(v) for v in value] if isinstance(value, tuple) else value
                      for key, value in result.items()}, indent=2))
