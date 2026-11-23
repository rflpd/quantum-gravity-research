"""Plain-data reference audit; never constructs objects from JSON type tags."""
import hashlib
import json
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]


def run():
    raw = ROOT/'data/raw/gw-reference-v1'
    receipt = json.loads((raw/'receipt.json').read_text())
    payload = (raw/receipt['source']['key']).read_bytes()
    assert receipt['status'] == 'VERIFIED'
    assert hashlib.md5(payload).hexdigest() == receipt['md5']
    assert hashlib.sha256(payload).hexdigest() == receipt['sha256']
    d = json.loads(payload)
    assert d['posterior']['__dataframe__'] is True
    p = d['posterior']['content']
    lengths = {len(v) for v in p.values()}
    assert len(lengths) == 1
    rows = lengths.pop()
    assert rows > 0 and all(np.all(np.isfinite(v)) for v in p.values())
    checks = {}
    for key in d['search_parameter_keys']:
        prior = d['priors'][key]
        assert prior['__name__'] in ('Uniform', 'LogUniform')
        args = prior['kwargs']
        assert args['minimum'] < args['maximum']
        values = np.asarray(p[key])
        assert np.all((values >= args['minimum']) & (values <= args['maximum']))
        checks[key] = dict(prior_type=prior['__name__'], minimum=args['minimum'], maximum=args['maximum'])
    for key in d['fixed_parameter_keys']:
        prior = d['priors'][key]
        assert prior['__name__'] == 'DeltaFunction'
        assert np.all(np.asarray(p[key]) == prior['kwargs']['peak'])
    # Preserve stored objects as dictionaries, including unresolved constraint definitions.
    result = dict(status='REFERENCE_METADATA_AUDIT_NOT_LIKELIHOOD_REPRODUCTION',
                  source_sha256=receipt['sha256'], script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                  posterior_rows=rows, posterior_columns=list(p),
                  search_parameter_keys=d['search_parameter_keys'], fixed_parameter_keys=d['fixed_parameter_keys'],
                  constraint_parameter_keys=d['constraint_parameter_keys'],
                  priors=d['priors'], sampler=d['sampler'], sampler_kwargs=d['sampler_kwargs'],
                  metadata=d['meta_data'], version=d['version'],
                  prior_support_checks=checks,
                  H0_reference_equal_weight_quantiles_05_50_95=np.quantile(p['H0'], [.05,.5,.95]).tolist(),
                  stored_sampling_seconds=d['sampling_time'], stored_num_likelihood_evaluations=d['num_likelihood_evaluations'],
                  likelihood_metadata_present=d['meta_data'].get('likelihood') is not None,
                  constraint_conversion_verified=False, exact_production_commit_verified=False,
                  cumulative_retained_source_bytes=receipt['cumulative_retained_source_bytes'])
    out = ROOT/'data/derived/gw-reference-v1/audit.json'
    if out.exists():
        assert json.loads(out.read_text()) == result
        print('Exact reference audit replay passed.')
    else:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(json.dumps(result, indent=2, allow_nan=False)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k not in
                     ('metadata','priors','sampler_kwargs','prior_support_checks','posterior_columns','search_parameter_keys')}, indent=2))


if __name__ == '__main__':
    run()
