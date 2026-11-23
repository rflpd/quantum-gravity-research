"""Consistent filtered-template prediction, with cross-filter injection gate."""
import hashlib
import json
from pathlib import Path

import numpy as np
from scipy.interpolate import CubicSpline

from scripts.direct_wave_nr_prediction import fit_model
from scripts.direct_wave_template_compare import trajectory
from scripts.direct_wave_time_control import time_filter


def templates(evaluate,poles,dt,end,taper,fft=False):
    u=np.linspace(-60,end,round((end+60)/dt)+1)
    values=evaluate(u)
    window=np.ones(len(u))
    edge=u>end-taper
    window[edge]=np.sin(np.pi*(end-u[edge])/(2*taper))**2
    outputs=[]
    for index in (1,2):
        y=values[index]*window
        if fft:
            pad=round(819.2/dt)
            x=np.pad(y,(pad,pad))
            w=2*np.pi*np.fft.fftfreq(len(x),dt)
            factor=np.ones(len(x),complex)
            for p in poles:
                factor*=(w-p)/(w-p.conjugate())
            y=np.fft.fft(factor*np.fft.ifft(x))[pad:pad+len(y)]
        else:
            for p in poles:
                y=time_filter(y,dt,p)
        outputs.append(CubicSpline(u,y,extrapolate=False))

    def result(time):
        assert np.all((time>=-60)&(time<=end))
        return None,outputs[0](time),outputs[1](time)
    return result


def main():
    base=Path('data/derived/direct-wave-nr-prediction-v1')
    original=json.loads((base/'report.json').read_text())
    sources={'high':Path('data/derived/direct-wave-pair-boundary-v1/report.json'),
             'low':Path('data/derived/direct-wave-resolution-filter-v1/report.json')}
    rows,controls,inputs=[],[],{}
    for level,path in sources.items():
        frozen=next(r for r in json.loads(path.read_text()) if r['sim']=='0305' and r['end']==140 and r['taper']==40)
        poles=[complex(*z)*frozen['mass'] for z in frozen['frequencies'][:3]]
        analytic=trajectory(frozen['spin'],'DOP853',1e-11,end=80)
        inputs[str(path)]=hashlib.sha256(path.read_bytes()).hexdigest()
        for dt,end,taper in ((.025,60,5),(.0125,60,5),(.0125,80,5),(.0125,80,10)):
            model=templates(analytic,poles,dt,end,taper)
            if level=='high' and end==80 and taper==5:
                injection=templates(analytic,poles,dt/2,end,taper,fft=True)
                t=np.linspace(-7,15,881)
                cal=t<=5
                for label,index in (('unscreened',1),('screened',2)):
                    target=(.7+.3j)*injection(t+15)[index]
                    offset,amp,error,boundary=fit_model(t[cal],target[cal],model,index)
                    pe=float(np.linalg.norm(amp*model(t[~cal]+offset)[index]-target[~cal])/np.linalg.norm(target[~cal]))
                    controls.append(dict(model=label,offset=offset,calibration_error=error,prediction_error=pe))
                    assert not boundary and abs(offset-15)<.01 and pe<.001
            for label,index in (('unscreened',1),('screened',2)):
                product=base/f'{level}_0.025_140_{label}.npz'
                inputs[str(product)]=hashlib.sha256(product.read_bytes()).hexdigest()
                with np.load(product) as d:
                    t,y=d['time'],d['target']
                cal=(t>=-7)&(t<=5)
                hold=(t>5)&(t<=15)
                offset,amp,error,boundary=fit_model(t[cal],y[cal],model,index)
                pe=float(np.linalg.norm(y[hold]-amp*model(t[hold]+offset)[index])/np.linalg.norm(y[hold]))
                rows.append(dict(level=level,template_dt=dt,template_end=end,template_taper=taper,
                                 model=label,offset=offset,amplitude=[float(amp.real),float(amp.imag)],
                                 calibration_relative_error=error,prediction_relative_error=pe,search_boundary=boundary))
    out=Path('data/derived/direct-wave-forward-fit-v1')
    out.mkdir(exist_ok=False)
    report=dict(results=rows,injection_controls=controls,inputs=inputs,
                source_report_sha256=hashlib.sha256((base/'report.json').read_bytes()).hexdigest(),
                scope='Fixed known-GR forward-filter comparison, not detector inference')
    (out/'report.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2))


if __name__=='__main__':
    main()
