"""Conditional required drift prior strength, not an empirical prior estimate."""
import hashlib
import json
from pathlib import Path
import urllib.request
import numpy as np
from scipy.optimize import brentq


def main():
    out=Path('data/derived/eht-drift-prior-requirement-v1')
    out.mkdir(exist_ok=False)
    path=Path('data/derived/eht-two-night-identifiability-full-v1/projected_design.npz')
    with np.load(path) as data:
        g=data['signal']
        static=data['nightly_static']
        drift=data['nightly_linear'][:,4:]
    u,s,_=np.linalg.svd(static,full_matrices=False)
    u=u[:,s>s[0]*1e-10]
    g=g-u@(u.T@g)
    drift=drift-u@(u.T@drift)
    gg,gd,dd=g.T@g,g.T@drift,drift.T@drift
    def information(sigma_degrees_per_hour):
        if sigma_degrees_per_hour==0:
            return gg
        precision=0 if np.isinf(sigma_degrees_per_hour) else 1/np.deg2rad(sigma_degrees_per_hour)**2
        return gg-gd@np.linalg.solve(dd+np.eye(4)*precision,gd.T)
    def distance(sigma):
        return float(.3*np.sqrt(np.linalg.eigvalsh(information(sigma))[0]))
    report=dict(grid=[dict(sigma_degrees_per_hour=s,
        local_distance_range=(.3*np.sqrt(np.linalg.eigvalsh(information(s)))).tolist())
        for s in [0,.01,.03,.1,.3,1,3,10,100]],
        required_sigma_for_local_distance={str(target):brentq(lambda s:distance(s)-target,1e-8,100)
                                          for target in (3,5)},
        unpenalized_distance=distance(np.inf),
        assumptions=['Independent zero-mean Gaussian priors on four per-night spatial drift slopes.',
                     'Prior is hypothetical, not inferred from a paper or these observations.',
                     'Distance is local synthetic amplitude 0.3rad times sqrt(min Fisher eigenvalue).',
                     'No observed significance, finite-amplitude coverage, axion limit or guarantee.'],
        input_sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
        runner_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    # Independent endpoint check against the earlier nuisance projection.
    old=json.loads(path.with_name('report.json').read_text())['results']
    np.testing.assert_allclose(np.linalg.eigvalsh(information(0)),old['nightly_static']['eigenvalues'],rtol=1e-10)
    np.testing.assert_allclose(np.linalg.eigvalsh(information(np.inf)),old['nightly_linear']['eigenvalues'],rtol=1e-8)
    (out/'report.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2))
    url='https://almascience.hq.eso.org/alma-data/eht-2021'
    with urllib.request.urlopen(url,timeout=30) as response:
        data=response.read(2000001)
    assert len(data)<2000000
    (out/'alma-release.html').write_bytes(data)
    (out/'alma-receipt.json').write_text(json.dumps(dict(url=url,bytes=len(data),
        sha256=hashlib.sha256(data).hexdigest()),indent=2)+'\n')


if __name__=='__main__':
    main()
