"""Build only a source partition's Fourier amplitudes, retaining original weights."""
import numpy as np
from holographic_bulk_continuum_plane_blas import BlasContinuumPlane
from holographic_bulk_continuum_collar import cap_transform
from holographic_bulk_metric import source_grid


def build_partition(source, index, count, **config):
    bx, by, weights = source_grid(source, 2*source)
    if not 0 <= index < count <= len(bx):
        raise ValueError('Invalid source partition.')
    selected = np.array_split(np.arange(len(bx)), count)[index]
    # Momentum/radial operators do not depend on source-quadrature order.
    calc = BlasContinuumPlane(source=2, **config)
    calc.bx = np.tile(bx[selected], 2)
    calc.by = np.concatenate((by[selected], -by[selected]))
    calc.weights = np.tile(weights[selected], 2)
    fy = cap_transform(calc.q, by[selected], order=config.get('transition', 64))
    calc.fy = np.concatenate((fy, fy.conj()))
    part = dict(index=index, count=count, ket_start=int(selected[0]), ket_stop=int(selected[-1]+1),
                source_weight=float(np.sum(calc.weights)))
    return calc, part
