"""Absolute impact audit of saved upper-band resolution changes."""
import hashlib
import json
from pathlib import Path

import numpy as np
from scipy.integrate import simpson


def main():
    source=Path('data/derived/direct-wave-outer-bands-v1')
    report_path=source/'report.json'
    summary_path=source/'summary.json'
    report=json.loads(report_path.read_text())
    summary=json.loads(summary_path.read_text())
    assert report['batch_terminal'] and summary['all_bands_complete']
    arrays=source/'responses.npz'
    assert hashlib.sha256(arrays.read_bytes()).hexdigest()==summary['arrays_sha256']
    group=sorted([r for r in report['rows'] if r['band_name']=='upper' and r['order']==64],key=lambda r:r['index'])
    weights=np.array([r['weight'] for r in group])
    assert np.all(weights>0)
    low,high=[np.array([[complex(*z) for z in r['rows'][i]['totals']] for r in group]) for i in (0,1)]
    # For the finite quadrature sum, |sum w deltaZ exp(-iwu)| <= sum w |deltaZ|.
    delta_bound=np.sum(weights[:,None]*abs(high-low),axis=0)
    signal_bound=np.sum(weights[:,None]*abs(high),axis=0)
    with np.load(arrays) as data:
        time,base,fine,coarse=data['time'],data['base'],data['upper'],data['upper_coarse']
    w=np.array([r['omega'] for r in group])
    delta_response=np.sum(weights[:,None,None]*(high-low)[:,:,None]*np.exp(-1j*w[:,None,None]*time),axis=0)
    assert np.all(abs(delta_response)<=delta_bound[:,None]*(1+1e-12))
    rows=[]
    threshold=.001
    for left,right in ((100,200),(240,280),(280,320),(320,400)):
        mask=(time>=left)&(time<=right)
        n=np.sqrt(simpson(abs(base[:,mask])**2,x=time[mask],axis=1))
        source_budget=np.sqrt(right-left)*delta_bound/n
        freq_budget=np.sqrt(simpson(abs(fine[:,mask]-coarse[:,mask])**2,x=time[mask],axis=1))/n
        rows.append(dict(interval=[left,right],source_change_bound_relative=source_budget.tolist(),
            frequency_change_relative=freq_budget.tolist(),
            sum_of_change_indicators=(source_budget+freq_budget).tolist(),
            gate_pass=bool(np.all(source_budget+freq_budget<threshold)),
            sampled_contribution_envelope_relative=(np.sqrt(right-left)*signal_bound/n).tolist()))
    out=Path('data/derived/direct-wave-absolute-budget-v1')
    out.mkdir(exist_ok=False)
    result=dict(rows=rows,threshold=threshold,
        discrete_source_change_envelope=delta_bound.tolist(),
        all_pass=all(r['gate_pass'] for r in rows),
        scope='Bound on finite-sum resolution change only, NOT a bound on true integration error or uncomputed frequencies',
        strict_relative_failures_remain=45,
        hashes={str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in [Path(__file__),report_path,summary_path,arrays]})
    (out/'report.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))


if __name__=='__main__':
    main()
