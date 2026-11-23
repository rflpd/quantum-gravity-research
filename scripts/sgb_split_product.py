"""Split binary64 inputs into <=27-bit parts before extended multiplication."""
import numpy as np


def split(values):
    values = np.asarray(values,dtype=np.float64)
    assert np.isfinite(values).all()
    mantissa,exponent = np.frexp(values)
    high = np.ldexp(np.trunc(np.ldexp(mantissa,27)),exponent-27)
    low = values-high
    assert np.array_equal(high+low,values)
    return high.astype(np.longdouble),low.astype(np.longdouble)


def product(row,matrix):
    ah,al = split(row)
    bh,bl = split(matrix)
    total = np.zeros(matrix.shape[1],dtype=np.longdouble)
    correction = np.zeros_like(total)
    for i in range(len(row)):
        # Each partial product needs <=54 significant bits, below the63-bit mantissa.
        for term in (ah[i]*bh[i],ah[i]*bl[i],al[i]*bh[i],al[i]*bl[i]):
            updated = total+term
            correction += np.where(abs(total)>=abs(term),(total-updated)+term,(term-updated)+total)
            total = updated
    return total+correction
