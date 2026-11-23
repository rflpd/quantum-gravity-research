"""Can a shifted unfiltered plunge represent its three-pole filtered version?"""
import hashlib
import json
from pathlib import Path

import numpy as np

from scripts.direct_wave_nr_prediction import fit_model
from scripts.direct_wave_template_compare import trajectory
from scripts.direct_wave_time_control import time_filter


def main():
    source=Path('data/derived/direct-wave-pair-boundary-v1/report.json')
    frozen=next(r for r in json.loads(source.read_text())
                if r['sim']=='0305' and r['end']==140 and r['taper']==40)
    poles=[complex(*z)*frozen['mass'] for z in frozen['frequencies'][:3]]
    shift=sum(-2*p.imag/abs(p)**2 for p in poles)
    evaluate=trajectory(frozen['spin'],'DOP853',1e-11)
    rows=[]
    for dt,end,taper in ((.05,50,5),(.025,50,5),(.025,60,5),(.025,60,10)):
        u=np.arange(-60,end+dt/2,dt)
        u=np.minimum(u,end)
        corrected=u-15+shift
        cal=(corrected>=-7)&(corrected<=5)
        hold=(corrected>5)&(corrected<=15)
        taper_window=np.ones(len(u))
        edge=u>end-taper
        taper_window[edge]=np.sin(np.pi*(end-u[edge])/(2*taper))**2
        for label,index in (('unscreened',1),('screened',2)):
            original=evaluate(u)[index]
            filtered=original*taper_window
            for pole in poles:
                filtered=time_filter(filtered,dt,pole)
            offset,amp,error,boundary=fit_model(corrected[cal],filtered[cal],evaluate,index)
            pred=amp*evaluate(corrected[hold]+offset)[index]
            rows.append(dict(dt=dt,end=end,taper=taper,model=label,time_offset=offset,
                             amplitude=[float(amp.real),float(amp.imag)],search_boundary=boundary,
                             calibration_relative_error=error,
                             prediction_relative_error=float(np.linalg.norm(pred-filtered[hold])/np.linalg.norm(filtered[hold])),
                             calibration_samples=int(cal.sum()),prediction_samples=int(hold.sum())))
    out=Path('data/derived/direct-wave-source-filter-control-v1')
    out.mkdir(exist_ok=False)
    report=dict(results=rows,spin=frozen['spin'],origin_u=15,filter_shift_remnant=float(shift),
                pole_source_sha256=hashlib.sha256(source.read_bytes()).hexdigest(),
                scope='Known-source filter shape control; not an event or NR alignment')
    (out/'report.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2))


if __name__=='__main__':
    main()
