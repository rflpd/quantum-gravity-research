"""Joint-sample finite-redshift pushforward of published propagation posteriors."""
import hashlib
import json
from pathlib import Path

import numpy as np
from scipy.stats import ks_2samp

ROOT = Path(__file__).resolve().parents[1]
ZS = [.1,.5,1.]


def ratio(xi,n,z):
    return 1+(np.asarray(xi)-1)*(-np.expm1(-np.asarray(n)*np.log1p(z)))


def main():
    xi=np.array([.5,1.,3.]);n=np.array([.1,2.,8.])
    np.testing.assert_array_equal(ratio(xi,n,0),np.ones(3))
    np.testing.assert_array_equal(ratio(np.ones(3),n,1),np.ones(3))
    np.testing.assert_array_equal(ratio(xi,np.zeros(3),1),np.ones(3))
    for z in ZS:
        np.testing.assert_allclose(ratio(xi,n,z),xi+(1-xi)/(1+z)**n,rtol=1e-14)
    # The derivative at z=0 is n*(Xi0-1).
    np.testing.assert_allclose((ratio(xi,n,1e-5)-ratio(xi,n,-1e-5))/2e-5,n*(xi-1),rtol=1e-8)
    base=ROOT/'data/raw/gw-xi-priors-v1'
    receipt=json.loads((base/'receipt.json').read_text())
    assert receipt['complete']
    samples={}
    for r in receipt['files']:
        payload=(base/r['source']['key']).read_bytes()
        assert hashlib.sha256(payload).hexdigest()==r['sha256']
        d=json.loads(payload)
        name='narrow' if '_narrow.' in r['source']['key'] else 'wide'
        samples[name]={k:np.asarray(d['posterior']['content'][k]) for k in ('H0','Xi0','n')}
    keep=(samples['wide']['H0']>=65)&(samples['wide']['H0']<=77)
    samples['wide_H0_restricted']={k:v[keep] for k,v in samples['wide'].items()}
    result={}
    ratios={}
    for name,p in samples.items():
        x,n=p['Xi0'],p['n']
        assert np.all(np.isfinite(x)) and np.all(np.isfinite(n)) and np.all(x>0) and np.all(n>0)
        tail=x>2
        ratios[name]={str(z):ratio(x,n,z) for z in ZS}
        result[name]=dict(rows=len(x),Xi0_above2_count=int(tail.sum()),
                         tail_n_below_half_fraction=float(np.mean(n[tail]<.5)) if tail.any() else None,
                         slope_at_zero_quantiles=np.quantile(n*(x-1),[.05,.5,.95]).tolist(),
                         redshifts={})
        for z in ZS:
            values=ratios[name][str(z)]
            assert np.all(values>=np.minimum(1,x)) and np.all(values<=np.maximum(1,x))
            direct=x+(1-x)/(1+z)**n
            np.testing.assert_allclose(values,direct,rtol=1e-14,atol=1e-14)
            result[name]['redshifts'][str(z)]=dict(
                ratio_quantiles05_50_95=np.quantile(values,[.05,.5,.95]).tolist(),
                high_Xi0_tail_ratio_quantiles05_50_95=np.quantile(values[tail],[.05,.5,.95]).tolist() if tail.any() else None)
    artifact=dict(status='PUBLISHED_POSTERIOR_PUSHFORWARD_NOT_NEW_OBSERVATION',
                  equation_source='https://arxiv.org/html/2605.27227v2#S2.E11',
                  redshifts=ZS,tail_diagnostic=dict(Xi0_strictly_above=2,n_strictly_below=.5),
                  source_sha256={r['source']['key']:r['sha256'] for r in receipt['files']},
                  script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                  results=result,
                  restricted_vs_narrow_CDF_distance={str(z):float(ks_2samp(ratios['narrow'][str(z)],ratios['wide_H0_restricted'][str(z)]).statistic) for z in ZS},
                  simultaneous_credible_band=False, shared_likelihood_verified=False,
                  independent_GR_test=False)
    out=ROOT/'data/derived/gw-xi-observable-v1/result.json'
    if out.exists():
        assert json.loads(out.read_text())==artifact
        print('Exact observable replay and limiting-case checks passed.')
    else:
        out.parent.mkdir(parents=True,exist_ok=True)
        out.write_text(json.dumps(artifact,indent=2,allow_nan=False)+'\n')
    print(json.dumps(artifact,indent=2))


if __name__=='__main__':
    main()
