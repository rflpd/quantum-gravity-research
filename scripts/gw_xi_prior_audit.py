"""Same-data posterior support comparison, not a reproduced gravity test."""
import hashlib
import json
from pathlib import Path

import numpy as np
from scipy.stats import ks_2samp, spearmanr

ROOT = Path(__file__).resolve().parents[1]


def main():
    base = ROOT/'data/raw/gw-xi-priors-v1'
    receipt = json.loads((base/'receipt.json').read_text())
    assert receipt['complete']
    runs = {}
    for record in receipt['files']:
        payload = (base/record['source']['key']).read_bytes()
        assert hashlib.sha256(payload).hexdigest() == record['sha256']
        assert hashlib.md5(payload).hexdigest() == record['md5']
        name = 'narrow' if '_narrow.' in record['source']['key'] else 'wide'
        runs[name] = json.loads(payload)
    a,b = runs['narrow'],runs['wide']
    diffs = sorted(k for k in a['priors'].keys()|b['priors'].keys() if a['priors'].get(k)!=b['priors'].get(k))
    assert diffs == ['H0'] and a['search_parameter_keys']==b['search_parameter_keys']
    summaries = {}
    posts = {}
    for name,d in runs.items():
        p = {k:np.asarray(v) for k,v in d['posterior']['content'].items()}
        assert len({len(v) for v in p.values()})==1
        assert all(np.all(np.isfinite(v)) for v in p.values())
        for k in d['search_parameter_keys']:
            prior = d['priors'][k]
            assert prior['__name__'] in ('Uniform','LogUniform')
            bounds = prior['kwargs']
            assert np.all((p[k]>=bounds['minimum']) & (p[k]<=bounds['maximum']))
        posts[name] = p
        summaries[name] = dict(rows=len(p['H0']),
                              quantiles05_50_95={k:np.quantile(p[k],[.05,.5,.95]).tolist() for k in ('H0','Xi0','n')},
                              H0_Xi0_spearman=float(spearmanr(p['H0'],p['Xi0']).statistic),
                              likelihood_metadata=d['meta_data'].get('likelihood'))
    limits = a['priors']['H0']['kwargs']
    keep = (posts['wide']['H0']>=limits['minimum']) & (posts['wide']['H0']<=limits['maximum'])
    assert np.any(keep)
    restricted = {k:v[keep] for k,v in posts['wide'].items()}
    result = dict(status='SAME_DATA_PRIOR_SENSITIVITY_DESCRIPTIVE_ONLY',
                  source_sha256={r['source']['key']:r['sha256'] for r in receipt['files']},
                  script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                  differing_stored_prior_keys=diffs, priors={s:d['priors'] for s,d in runs.items()},
                  summaries=summaries,
                  wide_H0_restricted_rows=int(keep.sum()), wide_H0_restricted_fraction=float(keep.mean()),
                  restricted_quantiles05_50_95={k:np.quantile(restricted[k],[.05,.5,.95]).tolist() for k in ('H0','Xi0','n')},
                  restricted_vs_narrow_empirical_CDF_distance={k:float(ks_2samp(restricted[k],posts['narrow'][k]).statistic) for k in ('H0','Xi0','n')},
                  shared_likelihood_verified=False, constraint_conversion_verified=False,
                  same_underlying_observations=True, significance_test_performed=False,
                  cumulative_retained_source_bytes=receipt['cumulative_retained_source_bytes'])
    out = ROOT/'data/derived/gw-xi-priors-v1/audit.json'
    if out.exists():
        assert json.loads(out.read_text())==result
        print('Exact prior comparison replay passed.')
    else:
        out.parent.mkdir(parents=True,exist_ok=True)
        out.write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k!='priors'},indent=2))


if __name__=='__main__':
    main()
