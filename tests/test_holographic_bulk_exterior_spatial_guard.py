import copy
from pathlib import Path
import sys

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
from holographic_bulk_exterior_spatial_guard import bind_binaries, replay_terms
from holographic_bulk_euclidean_kernel_fast import contract


def test_binding_and_changed_binary_rejection():
    required = {'/lib/atlas/libblas.so': 'atlas', '/lib/atlas/liblapack.so': 'lapack', '/explicit/openblas.so': 'blas'}
    manifest = dict(library='/explicit/openblas.so', binary_sha256=required.copy())
    audit = dict(reported_library_postrun_sha256=required.copy())
    qualification = dict(binary_sha256={'/explicit/openblas.so': 'blas'})
    assert bind_binaries(manifest, audit, qualification, required)['selected_sha256'] == 'blas'
    for path in required:
        changed = required.copy()
        changed[path] = 'different'
        with pytest.raises(ValueError):
            bind_binaries(manifest, audit, qualification, changed)
    manifest['library'] = '/unqualified/openblas.so'
    with pytest.raises(ValueError, match='qualified'):
        bind_binaries(manifest, audit, qualification, required)


def test_exact_contraction_replay_and_corruption():
    point = [.8, .3, .4]
    nodes = np.array([[.5, .1, .2], [.7, -.2, .6]])
    volumes = np.array([.1, .2])
    tensor = np.stack([np.eye(3), np.diag([1., -2., .3])])
    terms = (16*np.pi*volumes*nodes[:, 0]**4)[:, None, None]*contract(point, nodes, tensor)
    row = dict(job=dict(point=point, nodes=nodes.tolist(), volumes=volumes.tolist()),
               results={o: dict(tensor=tensor.tolist(), terms=terms.tolist()) for o in ('24', '32')})
    replay_terms(row)
    changed = copy.deepcopy(row)
    changed['results']['32']['terms'][0][0][0] += .001
    with pytest.raises(ValueError, match='exact replay'):
        replay_terms(changed)
    changed = copy.deepcopy(row)
    changed['job']['volumes'][0] *= 2
    with pytest.raises(ValueError, match='exact replay'):
        replay_terms(changed)
