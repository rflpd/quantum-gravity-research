"""Audit export/reload parameter and residual changes without fitting."""
import json
import shlex
import numpy as np
from pulsar_sep_roundtrip import OUT
from pulsar_sep_stage import ROOT, WORK, digest


def fields(path):
    result = {}
    for line in path.read_text().splitlines():
        tokens = shlex.split(line, comments=True)
        if tokens:
            if tokens[0] in result:
                raise ValueError('Repeated parameter key')
            result[tokens[0]] = tokens[1:]
    return result


def audit():
    receipt = json.loads((OUT / 'checks.json').read_text())
    if receipt['status'] != 'EVALUATED':
        raise ValueError('Incomplete control')
    for name, sha in receipt['outputs'].items():
        if digest(OUT / name) != sha:
            raise ValueError('Artifact changed')
    original, saved = fields(WORK / 'model.par'), fields(OUT / 'export.par')
    changed_fields = {k: dict(before=original.get(k), after=saved.get(k))
                      for k in sorted(set(original) | set(saved)) if original.get(k) != saved.get(k)}
    native_a = (OUT / 'native-before.tsv').read_text().splitlines()
    native_b = (OUT / 'native-after.tsv').read_text().splitlines()
    if len(native_a) != len(native_b):
        raise ValueError('Parameter dimension changed')
    changed_native = []
    for a, b in zip(native_a, native_b):
        av, bv = a.split('\t'), b.split('\t')
        if av[:2] != bv[:2]:
            raise ValueError('Parameter identity changed')
        if av[2] != bv[2]:
            changed_native.append(dict(index=int(av[0]), name=av[1], before=av[2], after=bv[2]))
    a = np.genfromtxt(OUT / 'before.tsv', names=True)
    b = np.genfromtxt(OUT / 'after.tsv', names=True)
    for name in a.dtype.names:
        if name != 'residual_us' and not np.array_equal(a[name], b[name]):
            raise ValueError('Non-residual row changed')
    delta = b['residual_us'] - a['residual_us']
    return dict(native_parameters=len(native_a), changed_native_parameters=changed_native,
                changed_parameter_file_fields=changed_fields,
                residual_bytes_equal=receipt['residual_bytes_equal'],
                max_residual_change_ns=float(np.max(np.abs(delta))*1000),
                whitened_residual_change=float(np.linalg.norm(delta/a['error_us'])),
                historical_export_state_recovered=False, discovery=False)


if __name__ == '__main__':
    result = audit()
    with (OUT / 'audit.json').open('x') as stream:
        json.dump(result, stream, indent=2)
        stream.write('\n')
    print(json.dumps(result, indent=2))
