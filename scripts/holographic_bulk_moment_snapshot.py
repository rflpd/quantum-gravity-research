"""Validated reusable radial moments; source partitions do not alter U,V,W."""
import hashlib
import json
from pathlib import Path
import numpy as np
from holographic_bulk_continuum_plane_blas import BlasContinuumPlane

ROOT = Path(__file__).resolve().parents[1]
DEPENDENCIES = ('holographic_bulk_preparation_tail.py',
                'holographic_bulk_regulated_quantum_ward.py',
                'holographic_bulk_collar_smear_transport.py')


def metadata(calc, z, order):
    weight = calc.weight
    return dict(z=float(z), moment_order=int(order), epsilon=weight.epsilon,
                radius=weight.radius, radial_order=weight.order,
                normalization=weight.normalization,
                code={name: hashlib.sha256((ROOT/'scripts'/name).read_bytes()).hexdigest()
                      for name in DEPENDENCIES})


def write_snapshot(path, calc, z, order=24):
    moments = calc.moments(z, order)
    with Path(path).open('xb') as stream:
        np.savez(stream, metadata=json.dumps(metadata(calc, z, order), sort_keys=True),
                 p=calc.unique, U=moments[0], V=moments[1], W=moments[2])
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def read_snapshot(path, calc, z, order=24):
    with np.load(path, allow_pickle=False) as saved:
        if json.loads(str(saved['metadata'])) != metadata(calc, z, order):
            raise ValueError('Moment snapshot regulator, depth, order or code mismatch.')
        if not np.array_equal(saved['p'], calc.unique):
            raise ValueError('Moment snapshot momentum ordering mismatch.')
        moments = tuple(np.array(saved[name], copy=True) for name in ('U', 'V', 'W'))
    if any(a.shape != calc.unique.shape or not np.all(np.isfinite(a)) for a in moments):
        raise ValueError('Invalid moment snapshot arrays.')
    for a in moments:
        a.setflags(write=False)
    return moments


class CachedMomentPlane(BlasContinuumPlane):
    def __init__(self, base, path, z, order=24):
        self.__dict__.update(base.__dict__)
        self.snapshot_key = (float(z), int(order))
        self.snapshot_moments = read_snapshot(path, base, z, order)

    def moments(self, z, order):
        if (float(z), int(order)) != self.snapshot_key:
            raise ValueError('Cached plane requested at a different depth or moment order.')
        return self.snapshot_moments
