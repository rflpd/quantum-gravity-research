"""Fixed-heat compact-minus-exponential assembly bounds, not total errors."""
import json
import math

from holographic_bulk_collar_smear_bounds import cutoff_bound, source_trace_bound


def assembly_bound(epsilon, radius, mass_upper, ell=.16, probe_radius=.5):
    if min(epsilon, radius, ell, probe_radius) <= 0 or mass_upper < 0:
        raise ValueError('Positive scales and nonnegative total both-cap mass required')
    radial = cutoff_bound(epsilon, radius)
    source = source_trace_bound(epsilon, radius, mass_upper, ell, probe_radius)
    W = 1/math.sqrt(2*epsilon)
    ec = 4*math.pi*radial['dw']*(2*W+radial['dw'])
    a = ell**2/2
    s = a/2
    S1, S2 = math.exp(-.5)/probe_radius, 1/probe_radius**2
    # Split Duhamel at a/2; early-time derivatives act on the long kernel.
    dh = a*(1/(2*math.sqrt(math.pi)*s**1.5)
            + S1/(2*math.sqrt(math.pi)*s)
            + S2/math.sqrt(8*math.pi*s))
    heat = 2*mass_upper/math.sqrt(8*math.pi*a)*dh*ec
    covariance = source['trace_bound']
    reference = radial['beta2']*S2*source['M0_upper']
    return dict(epsilon=epsilon, radius=radius, heat_bound=heat,
                covariance_bound=covariance, reference_bound=reference,
                identity_W1_bound=(heat+covariance)/math.sqrt(2),
                curvature_W1_bound=(heat+covariance+reference)/math.sqrt(2))


if __name__ == '__main__':
    print(json.dumps([assembly_bound(e, .4, .06366747292040159)
                      for e in (.01, .005)], indent=2))
