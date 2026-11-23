"""Conservative union bound on excluded two-stellar-component prior mass."""
import hashlib
import io
import json
from pathlib import Path
import zipfile
import numpy as np
from scipy.special import logsumexp
from scipy.stats import norm


def invalid_log_bound(data):
    gas,disk,bulge=(data[:,3:6]*np.abs(data[:,3:6])).T
    if np.any(disk<0) or np.any(bulge<0):
        raise ValueError('Requires nonnegative stellar coefficients')
    if np.any((gas<=0)&(disk==0)&(bulge==0)):
        return 0.
    terms=[]
    for g,d,b in zip(gas,disk,bulge):
        if g>=0:
            continue
        logbound=0.
        if d>0:
            logbound+=norm.logcdf(np.log10((-g/d)/.5)/.1)
        if b>0:
            logbound+=norm.logcdf(np.log10((-g/b)/.7)/.1)
        terms.append(logbound)
    return min(0.,float(logsumexp(terms))) if terms else -np.inf


def main():
    root=Path(__file__).resolve().parents[1]
    raw=root/'data/raw/sparc-source-gate-v1'
    for r in json.loads((raw/'receipts.json').read_text()):
        assert hashlib.sha256((raw/r['name']).read_bytes()).hexdigest()==r['sha256']
    sample_path=root/'data/derived/sparc-local-sample-v1/sample.json'
    sample=json.loads(sample_path.read_text())
    records=[]
    with zipfile.ZipFile(raw/'Rotmod_LTG.zip') as archive:
        for name in ('UGC02953','UGC05253','UGC09133'):
            member=next(r for r in sample['membership'] if r['galaxy']==name)
            data=np.loadtxt(io.BytesIO(archive.read(name+'_rotmod.dat')))[member['retained_row_indices']]
            bound=invalid_log_bound(data)
            records.append(dict(galaxy=name,log_excluded_prior_mass_upper_bound=bound,
                                excluded_mass_upper_bound=float(np.exp(bound))))
    out=root/'data/derived/sparc-bulge-domain-bound-v1'
    out.mkdir(exist_ok=False)
    (out/'results.json').write_text(json.dumps(dict(
        sample_sha256=hashlib.sha256(sample_path.read_bytes()).hexdigest(),galaxies=records),indent=2,allow_nan=False)+'\n')
    print(json.dumps(records,indent=2))


if __name__=='__main__':
    main()
