"""Fixed-bin diagnosis of archived weighted draws; no new fits."""
import hashlib
import importlib.metadata
import json
from pathlib import Path
import numpy as np
from scipy.special import logsumexp

EDGES = np.array([-2., 0., .5, 1., 2., 2.9, 3.])
PARAMETERS = ['log_mh', 'log_c', 'log_mld', 'log_variance', 'log_length']


def run_settings(source, record):
    if 'settings' in record:
        return record['settings']
    if source == 'sparc-ddo154-nested-v2':
        return dict(nlive=400, sample='rwalk', walks=25, cap=200000, dlogz=.05)
    raise ValueError('Missing settings for unknown archive')


def summarize(samples, logwt):
    samples, logwt = np.asarray(samples), np.asarray(logwt)
    if samples.ndim != 2 or samples.shape[1] != 5 or logwt.shape != (len(samples),):
        raise ValueError('Expected N by 5 samples and N log weights')
    if not len(samples) or not np.isfinite(samples).all() or not np.isfinite(logwt).all():
        raise ValueError('Empty or nonfinite archive')
    if np.any((samples[:, 4] < EDGES[0]) | (samples[:, 4] > EDGES[-1])):
        raise ValueError('Length outside the frozen prior')
    total = logsumexp(logwt)
    bins = []
    for i, (lo, hi) in enumerate(zip(EDGES[:-1], EDGES[1:])):
        mask = (samples[:, 4] >= lo) & ((samples[:, 4] <= hi) if i == len(EDGES)-2 else (samples[:, 4] < hi))
        n = int(mask.sum())
        record = dict(low=float(lo), high=float(hi), count=n, mass=0.,
                      weight_ess=None, max_conditional_weight=None, quantiles=None)
        if n:
            sublog = logwt[mask]
            norm = logsumexp(sublog)
            w = np.exp(sublog-norm)
            q = {}
            for j, name in enumerate(PARAMETERS):
                values = samples[mask, j]
                order = np.argsort(values, kind='stable')
                cdf = np.cumsum(w[order])
                cdf[-1] = 1.
                q[name] = values[order[np.searchsorted(cdf, [.16, .5, .84])]].tolist()
            record.update(mass=float(np.exp(norm-total)), weight_ess=float(1/(w@w)),
                          max_conditional_weight=float(w.max()), quantiles=q)
        bins.append(record)
    assert np.isclose(sum(b['mass'] for b in bins), 1., rtol=0, atol=1e-12)
    assert sum(b['count'] for b in bins) == len(samples)
    return bins


def main():
    root = Path(__file__).resolve().parents[1]
    sources = [root/'data/derived/sparc-ddo154-crossmethod-v1',
               root/'data/derived/sparc-ddo154-nested-v2']
    out = root/'data/derived/sparc-ddo154-bin-diagnostic-v2'
    out.mkdir(exist_ok=False)
    paths = [Path(__file__), root/'docs/sparc_ddo154_bin_diagnostic_protocol_20260925.md',
             sources[1]/'runner_before_refinement.py', sources[1]/'design.json']
    old_design = json.loads((sources[1]/'design.json').read_text())
    assert hashlib.sha256(paths[-2].read_bytes()).hexdigest() == old_design['hashes']['scripts/sparc_ddo154_nested.py']
    jobs = []
    for source in sources:
        summary = source/'summary.json'
        paths.append(summary)
        for r in json.loads(summary.read_text())['runs']:
            if r['name'] not in ('iso_literal', 'iso_density'):
                continue
            folder = source/r['settings']['sample'] if source == sources[0] else source
            archive = folder/(r['name']+'-'+str(r['seed'])+'.npz')
            assert hashlib.sha256(archive.read_bytes()).hexdigest() == r['sample_sha256']
            paths.append(archive)
            jobs.append((source.name, r, archive))
    hashes = {str(p.relative_to(root)): hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}
    (out/'design.json').write_text(json.dumps(dict(hashes=hashes, edges=EDGES.tolist(),
        packages={d.metadata['Name']: d.version for d in importlib.metadata.distributions()}), indent=2)+'\n')
    results = []
    for source, r, archive in jobs:
        with np.load(archive) as a:
            bins = summarize(a['samples'], a['logwt'])
        results.append(dict(source=source, name=r['name'], seed=r['seed'],
            settings=run_settings(source, r), original_run_gate=r['run_gate'], bins=bins))
    assert len(results) == 12
    assert all(hashlib.sha256((root/p).read_bytes()).hexdigest() == h for p, h in hashes.items())
    (out/'summary.json').write_text(json.dumps(dict(runs=results, hashes_verified=True),
                                              indent=2, allow_nan=False)+'\n')
    for r in results:
        print(r['name'], r['seed'], 'mass', [round(b['mass'], 5) for b in r['bins']],
              'ESS', [round(b['weight_ess'], 1) if b['weight_ess'] else None for b in r['bins']])


if __name__ == '__main__':
    main()
