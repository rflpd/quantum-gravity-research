"""Strict semantic checks for future reuse and frozen exterior manifests."""
import numpy as np


def validate_jobs(jobs, sources, observers=(0, 1), radius=.4):
    expected = {(source, observer) for source in sources for observer in observers}
    found = set()
    declarations = {}
    keys = set()
    for job in jobs:
        pair = job['source'], job['point_index']
        if pair not in expected or job['key'] in keys:
            raise ValueError('Unexpected source/observer or duplicate job key.')
        keys.add(job['key'])
        found.add(pair)
        indices = job['indices']
        count = job['total_nodes']
        if isinstance(count, bool) or not isinstance(count, int) or count <= 0:
            raise ValueError('Invalid node count.')
        if not indices or any(isinstance(i, bool) or not isinstance(i, int) or not 0 <= i < count for i in indices):
            raise ValueError('Invalid indices.')
        if len(set(indices)) != len(indices):
            raise ValueError('Duplicate indices.')
        nodes, volumes, point = (np.asarray(job[k], dtype=float) for k in ('nodes', 'volumes', 'point'))
        if nodes.shape != (len(indices), 3) or volumes.shape != (len(indices),) or point.shape != (3,):
            raise ValueError('Malformed geometry shape.')
        if not all(np.all(np.isfinite(a)) for a in (nodes, volumes, point)) or np.any(volumes <= 0):
            raise ValueError('Nonfinite geometry or nonpositive measure.')
        if not np.isfinite(job['z']) or job['z'] <= radius or point[0] <= radius or np.any(nodes[:, 0] != job['z']):
            raise ValueError('Inconsistent ring depth or exterior support.')
        if pair not in declarations:
            declarations[pair] = (point, np.zeros(count, dtype=int))
        old_point, coverage = declarations[pair]
        if len(coverage) != count or not np.array_equal(point, old_point):
            raise ValueError('Changed observer or node count.')
        coverage[indices] += 1
    if found != expected or any(np.any(coverage != 1) for _, coverage in declarations.values()):
        raise ValueError('Missing source/observer or nonunit spatial coverage.')


def validate_transition(old_jobs, new_jobs):
    old = {j['source'] for j in old_jobs}
    new = {j['source'] for j in new_jobs}
    if not old or not new or old & new:
        raise ValueError('Old/new source groups must be nonempty and disjoint.')
    validate_jobs(old_jobs, old)
    validate_jobs(new_jobs, new)
