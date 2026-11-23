#!/usr/bin/env python3
"""Independent numeric replay of saved residual statistics, not new fits."""
import hashlib
import io
import json
import math
from pathlib import Path
import resource
import tarfile
import zipfile

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
ARCHIVE = ROOT/'data/raw/pulsar-sep-analysis-v1/Analysis.tar.bz2'
OUT = ROOT/'data/derived/pulsar-sep-residual-v1'
MODELS = ('PL2GR-mean', 'PL3GR-max-bestfit', 'planetGR-max-bestfit')


def arrays(blob):
    with zipfile.ZipFile(io.BytesIO(blob)) as archive:
        infos = archive.infolist()
        names = [i.filename for i in infos]
        if len(names) > 32 or len(names) != len(set(names)) or sum(i.file_size for i in infos) > 2*1024**2:
            raise ValueError('NPZ member budget/duplicates')
        for info in infos:
            if '/' in info.filename or not info.filename.endswith('.npy'):
                raise ValueError('Unexpected NPZ member')
            with archive.open(info) as stream:
                version = np.lib.format.read_magic(stream)
                if version == (1, 0):
                    shape, order, dtype = np.lib.format.read_array_header_1_0(stream)
                elif version == (2, 0):
                    shape, order, dtype = np.lib.format.read_array_header_2_0(stream)
                else:
                    raise ValueError('Unsupported NPY version')
                if dtype.hasobject or dtype.kind not in 'fiu' or math.prod(shape)*dtype.itemsize > 2*1024**2:
                    raise ValueError('Unsafe/non-numeric array')
    with np.load(io.BytesIO(blob), allow_pickle=False) as loaded:
        return {key: loaded[key].copy() for key in loaded.files}


def statistics(data):
    r, e, npar = (data[k] for k in ('res', 'errs', 'npar'))
    if r.ndim != 1 or e.shape != r.shape or npar.size != 1:
        raise ValueError('Unexpected residual schema')
    if not np.all(np.isfinite(r)) or not np.all(np.isfinite(e)) or np.any(e <= 0):
        raise ValueError('Invalid residuals/errors')
    k0 = float(npar.ravel()[0])
    if not math.isfinite(k0) or not k0.is_integer() or not 0 < k0 < r.size:
        raise ValueError('Invalid parameter count')
    k, n = int(k0), r.size
    ratio = r.astype(float)/e.astype(float)
    chi2 = float(np.dot(ratio, ratio))
    independent = math.fsum((float(x)/float(y))**2 for x, y in zip(r, e))
    if abs(chi2-independent) > 1e-12*max(1, abs(independent)):
        raise ArithmeticError('Independent summation failed')
    weights = 1/e.astype(float)**2
    mean = float(np.dot(r.astype(float), weights)/np.sum(weights))
    centered = math.fsum(((float(x)-mean)/float(y))**2 for x, y in zip(r, e))
    return {'N': n, 'npar': k, 'chi2': chi2, 'chi2_fsum': independent,
            'reduced_chi2': chi2/(n-k), 'table_AIC': chi2+2*k,
            'table_BIC': chi2+k*math.log(n), 'weighted_mean_residual': mean,
            'centered_chi2_diagnostic': centered,
            'schema': {key: {'shape': list(value.shape), 'dtype': str(value.dtype)} for key, value in data.items()}}


def comparison(results):
    a, b, c = (results[k]['statistics'] for k in MODELS)
    checks = [
        ('PL2_chi2', a['chi2'], 15531.9, .05),
        ('PL2_reduced', a['reduced_chi2'], 1.24814, .00001),
        ('PL3_chi2', b['chi2'], 15511.9, .05),
        ('PL3_reduced', b['reduced_chi2'], 1.2466, .00005),
        ('PL3_AIC', b['table_AIC'], 15573.9, .05),
        ('PL3_BIC', b['table_BIC'], 15804.3, .05),
        ('planet_delta_chi2', c['chi2']-b['chi2'], 2.4, .05),
        ('planet_delta_AIC', c['table_AIC']-b['table_AIC'], 4.4, .05),
        ('planet_delta_BIC', c['table_BIC']-b['table_BIC'], 12, .5),
    ]
    return [{'name': name, 'actual': actual, 'published_rounded': ref,
             'tolerance': tol, 'pass': abs(actual-ref) <= tol} for name, actual, ref, tol in checks]


def main():
    resource.setrlimit(resource.RLIMIT_CPU, (60, 60))
    if OUT.exists():
        raise FileExistsError('Preserve existing outputs')
    expected = json.loads((ROOT/'data/derived/pulsar-sep-analysis-v1/acquisition.json').read_text())['sha256']
    with ARCHIVE.open('rb') as stream:
        actual = hashlib.file_digest(stream, 'sha256').hexdigest()
    if actual != expected:
        raise ValueError('Source integrity mismatch')
    OUT.mkdir(parents=True)
    wanted = {f'Analysis/Synthesis/residuals-{model}.npz': model for model in MODELS}
    results = {}
    with tarfile.open(ARCHIVE, 'r|bz2') as archive:
        for member in archive:
            if member.name not in wanted:
                continue
            model = wanted[member.name]
            if not member.isfile() or member.size > 2*1024**2 or model in results:
                raise ValueError('Unexpected source member')
            blob = archive.extractfile(member).read()
            data = arrays(blob)
            with (OUT/f'{model}.npz').open('xb') as stream:
                stream.write(blob)
            results[model] = {'member': member.name, 'sha256': hashlib.sha256(blob).hexdigest(),
                              'statistics': statistics(data)}
    if set(results) != set(MODELS):
        raise ValueError('Missing selected products')
    result = {'scope': 'Saved-residual arithmetic, not a timing model or new inference',
              'results': results, 'published_checks': comparison(results),
              'hashes': {str(p.relative_to(ROOT)): hashlib.sha256(p.read_bytes()).hexdigest()
                         for p in (Path(__file__), ROOT/'docs/pulsar_sep_residual_scope_20260924.md')},
              'archive_sha256': actual}
    with (OUT/'checks.json').open('x') as stream:
        json.dump(result, stream, indent=2, allow_nan=False)
        stream.write('\n')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
