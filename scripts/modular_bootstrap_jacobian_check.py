"""Check derivative recurrence independently and compare both Newton routes."""
import json
import time
from pathlib import Path
import mpmath as mp
from modular_bootstrap_continuation import chain,laguerre_rows

with mp.workdps(70):
    max_error=mp.mpf(0)
    for t in (mp.mpf('-.25'),mp.mpf('.1'),mp.mpf(5)):
        vals,derivatives=laguerre_rows(t,12)
        for index,k in enumerate(range(1,24,2)):
            def direct(x):
                return mp.fsum((-1)**j*mp.binomial(k,j)*(4*mp.pi*x)**j/mp.factorial(j) for j in range(k+1))
            expected=mp.diff(direct,t)
            max_error=max(max_error,abs(derivatives[index]-expected)/max(1,abs(expected)))
    assert max_error<mp.mpf('1e-50')
rows=[]
for analytic in (False,True):
    start=time.perf_counter();result=chain(64,60,12,analytic)
    rows.append({'elapsed_seconds':time.perf_counter()-start,'result':result})
with mp.workdps(100):
    assert len(rows[0]['result']['chain'])==len(rows[1]['result']['chain'])==5
    for a,b in zip(rows[0]['result']['chain'],rows[1]['result']['chain']):
        assert abs(mp.mpf(a['gap'])-mp.mpf(b['gap']))<mp.mpf('1e-30')
report={'derivative_max_relative_error':str(max_error),'single_run_timing_not_statistical_benchmark':True,'runs':rows}
path=Path(__file__).resolve().parents[1]/'data/derived/modular-bootstrap/jacobian-check.json'
path.write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps({'derivative_error':str(max_error),'seconds':[r['elapsed_seconds'] for r in rows],'gap_agreement_digits':30}))
