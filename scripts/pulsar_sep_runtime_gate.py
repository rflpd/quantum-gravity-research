#!/usr/bin/env python3
"""Local dependency inventory and coordinate diagnostic, not barycentring."""
from decimal import Decimal
import hashlib
import json
import math
from pathlib import Path
import shlex
import shutil
import subprocess
import tarfile

import numpy as np

import pulsar_sep_residuals as residual
import pulsar_sep_rows as rows

ROOT = residual.ROOT
OUTPUT = ROOT/'data/derived/pulsar-sep-runtime-v1/checks.json'


def norm_budget(chi2, change):
    if not math.isfinite(chi2) or not math.isfinite(change) or chi2 < 0 or change <= 0:
        raise ValueError('Finite nonnegative chi2 and positive budget required')
    return change/(math.sqrt(chi2+change)+math.sqrt(chi2))


def main():
    parpath = ROOT/'data/derived/pulsar-sep-analysis-v1/text/00028.txt'
    mapping = {}
    for line in parpath.read_text().splitlines():
        tokens = shlex.split(line, comments=True)
        if tokens:
            if tokens[0] in mapping:
                raise ValueError('Duplicate parameter key')
            mapping[tokens[0]] = tokens[1:]
    epoch = Decimal(mapping['treference'][0])
    path = residual.OUT/'PL3GR-max-bestfit.npz'
    data = residual.arrays(path.read_bytes())
    with tarfile.open(rows.ARCHIVE, 'r:bz2') as archive:
        member = next(m for m in archive if m.name.endswith('_clipped.tim'))
        raw, _ = rows.parse(archive.extractfile(member).read().decode('ascii'))
    if len(raw) != len(data['toas']):
        raise ValueError('Count mismatch')
    correction = np.array([float((epoch+Decimal(str(t))-r['mjd'])*86400)
                           for t, r in zip(data['toas'], raw)])
    package_names = ['g++', 'gfortran', 'libboost-dev', 'liblapack-dev',
                     'libgsl-dev', 'libcfitsio-dev', 'autoconf', 'automake', 'libtool']
    packages = subprocess.run(['dpkg-query', '-W', *package_names], capture_output=True,
                              text=True, timeout=15)
    sources = ROOT/'data/raw/pulsar-sep-model-v1/nutimo.tar.bz2'
    anchors = {
        'nutimo/src/Constants.h': ['typedef float errortype;', 'typedef long double value_type;'],
        'nutimo/src/Parameters.cpp': ['timeshift = treference ;'],
        'nutimo/src/Fittriple-init.cpp': ['tempo2_psr[0].obsn[i].bat - parameters.timeshift',
                                       'errors[i] = tempo2_psr[0].obsn[i].toaErr'],
    }
    with tarfile.open(sources, 'r:bz2') as archive:
        for name, needles in anchors.items():
            text = archive.extractfile(name).read().decode('utf-8')
            if not all(n in text for n in needles):
                raise ValueError('Source anchor mismatch')
    chi2 = residual.statistics(data)['chi2']
    result = {
        'tools_on_path': {name: shutil.which(name) for name in ('tempo2', 'g++', 'gfortran', 'make', 'pkg-config', 'mpic++')},
        'package_query': {'returncode': packages.returncode, 'stdout': packages.stdout, 'stderr': packages.stderr},
        'time_reference_mjd': str(epoch), 'index_order_implied_BAT_minus_SAT_seconds': {
            'min': float(correction.min()), 'max': float(correction.max())},
        'independent_barycentric_replay': False, 'full_row_identity_proven': False,
        'source_anchors': anchors, 'reference_chi2': chi2, 'chosen_chi2_budget': .02,
        'sufficient_whitened_difference_norm': norm_budget(chi2, .02),
        'hashes': {str(p.relative_to(ROOT)): hashlib.sha256(p.read_bytes()).hexdigest()
                   for p in (parpath, path, rows.ARCHIVE, sources, Path(__file__),
                             ROOT/'scripts/pulsar_sep_residuals.py', ROOT/'scripts/pulsar_sep_rows.py',
                             ROOT/'docs/pulsar_sep_runtime_scope_20260924.md')}}
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    with OUTPUT.open('x') as stream:
        json.dump(result, stream, indent=2, allow_nan=False)
        stream.write('\n')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
