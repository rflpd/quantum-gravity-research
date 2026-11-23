"""Partition a fixed source quadrature without changing its weights or caps."""
import numpy as np


def partition(calc, index, count):
    n = len(calc.bx)//2
    if not 0 <= index < count <= n:
        raise ValueError('Require 0 <= index < count <= ket source count.')
    ket = np.array_split(np.arange(n), count)[index]
    selected = np.concatenate((ket, ket+n))
    for name in ('bx', 'by', 'weights', 'fy'):
        setattr(calc, name, getattr(calc, name)[selected])
    return dict(index=index, count=count, ket_start=int(ket[0]), ket_stop=int(ket[-1]+1),
                source_weight=float(np.sum(calc.weights)))
