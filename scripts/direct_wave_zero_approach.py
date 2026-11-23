"""Two-sided small-frequency sampling; no assumed zero-frequency solution."""
from concurrent.futures import ThreadPoolExecutor, as_completed
import hashlib
import json
from pathlib import Path

import numpy as np

from direct_wave_offgrid_band import case


def main():
    out=Path('data/derived/direct-wave-zero-approach-v1')
    out.mkdir(exist_ok=False)
    magnitudes=[.04,.02,.01,.005,.0025,.00125]
    frequencies=[s*w for s in (-1,1) for w in magnitudes]
    paths=[Path(__file__),Path('scripts/direct_wave_offgrid_band.py'),
           Path('scripts/direct_wave_matched_band.py'),Path('scripts/direct_wave_piecewise_integral.py')]
    hashes={str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}
    rows=[]
    with ThreadPoolExecutor(max_workers=12) as pool:
        futures=[pool.submit(case,out,0,i,w,0.) for i,w in enumerate(frequencies)]
        for future in as_completed(futures):
            row=future.result()
            rows.append(row)
            (out/'report.json').write_text(json.dumps(dict(rows=sorted(rows,key=lambda r:r['index']),
                batch_terminal=len(rows)==len(frequencies),hashes=hashes,
                scope='Isolated samples approaching zero, not a gap integral or strain limit'),indent=2)+'\n')
            print(json.dumps(dict(omega=row['omega'],status=row['status'],stderr=row.get('stderr',''))),flush=True)
    summaries=[]
    for sign in (-1,1):
        selected=sorted([r for r in rows if r['omega']*sign>0],key=lambda r:-abs(r['omega']))
        values=[]
        for r in selected:
            if r['status']!='complete':
                continue
            for run in r['rows']:
                assert hashlib.sha256(Path(run['arrays']).read_bytes()).hexdigest()==run['arrays_sha256']
            z=np.array([complex(*v) for v in r['rows'][-1]['totals']])
            values.append(dict(omega=r['omega'],amplitudes=abs(z).tolist(),
                coefficients=r['rows'][-1]['totals'],source_sampling=r['sampling_relative'],
                sampling_pass=max(r['sampling_relative'])<1e-8))
        slopes=[]
        for a,b in zip(values,values[1:]):
            slopes.append(dict(frequencies=[a['omega'],b['omega']],
                log_amplitude_slopes=(np.log(np.array(b['amplitudes'])/a['amplitudes'])/
                                      np.log(abs(b['omega']/a['omega']))).tolist()))
        summaries.append(dict(sign=sign,values=values,slopes=slopes))
    result=dict(sides=summaries,all_cases_completed=all(r['status']=='complete' for r in rows),
        scope='Empirical slopes only; no analytic limit, tail bound, or full waveform')
    (out/'summary.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result),flush=True)


if __name__=='__main__':
    main()
