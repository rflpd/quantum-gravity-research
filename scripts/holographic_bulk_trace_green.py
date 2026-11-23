"""Regular H3 inverse for the extra physical trace, without torus Green images."""
import numpy as np
from holographic_bulk_preparation_tail import TailContraction

OBSERVATIONS = ((.6, 0., 0.), (.6, .3, .4), (1., 0., 0.))


def green_times_four_pi(z, x, y, s, xx, yy):
    cosine = (z*z+s*s+(x-xx)**2+(y-yy)**2)/(2*z*s)
    sine = np.sqrt(np.maximum(cosine*cosine-1, 0.))
    inverse_exponential = 1/(cosine+sine)
    return inverse_exponential**2/sine


def radial_slice(job):
    name, index, s, measure, config = job
    calc = TailContraction(**config)
    tensor, scalar_trace = calc.preparation_tensor(s, order=24)
    prep_trace = s*s*tensor[0]
    xx, yy = np.meshgrid(calc.xy, calc.xy, indexing='ij')
    values = []
    for z, x, y in OBSERVATIONS:
        kernel = green_times_four_pi(z, x, y, s, xx, yy)
        # (-Box+3)^-1 is positive; our equation is (Box-3)psi=4pi G tau.
        factor = -measure*calc.d**2/s**3
        scalar = factor*np.sum(kernel*scalar_trace)
        prep = factor*np.sum(kernel*prep_trace)
        values.append(dict(scalar=float(scalar), preparation=float(prep), total=float(scalar+prep)))
    return dict(case=name, index=index, s=float(s), measure=float(measure), values=values)
