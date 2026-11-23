"""Prespecified 0305 three-pole source-model prediction test, not GR test."""
import hashlib
import json
from pathlib import Path

import numpy as np
from scipy.interpolate import CubicSpline
from scipy.optimize import minimize_scalar

from scripts.direct_wave_template_compare import trajectory


def fit_model(time, target, evaluate, index):
    def trial(shift):
        model = evaluate(time+shift)[index]
        amp = np.vdot(model,target)/np.vdot(model,model)
        return float(np.linalg.norm(target-amp*model)/np.linalg.norm(target)), amp

    grid = np.linspace(-30,40,71)
    errors = [trial(x)[0] for x in grid]
    best = int(np.argmin(errors))
    lo,hi = grid[max(0,best-1)],grid[min(len(grid)-1,best+1)]
    result = minimize_scalar(lambda x:trial(x)[0],bounds=(lo,hi),method='bounded',
                             options={'xatol':1e-9})
    assert result.success
    error,amp = trial(result.x)
    return float(result.x),amp,error,bool(best in (0,len(grid)-1))


def main():
    roots = (
        ('high','data/derived/direct-wave-decoded-v1','data/derived/direct-wave-pair-boundary-v1/report.json'),
        ('low','data/derived/direct-wave-resolution-decoded-v1','data/derived/direct-wave-resolution-filter-v1/report.json'),
    )
    rows,products,inputs = [],{},{}
    for level,decoded,report_path in roots:
        base = Path(decoded)
        decode_report = json.loads((base/'report.json').read_text())
        meta = next(r for r in decode_report['results'] if r['sim']=='0305')
        path = base/'0305.npz'
        assert hashlib.sha256(path.read_bytes()).hexdigest()==meta['output_sha256']
        frozen = next(r for r in json.loads(Path(report_path).read_text())
                      if r['sim']=='0305' and r['end']==140 and r['taper']==40)
        poles = [complex(*z) for z in frozen['frequencies'][:3]]
        mass,spin = frozen['mass'],frozen['spin']
        shift = sum(-2*z.imag/abs(z)**2 for z in poles)
        inputs[level] = dict(decoded_sha256=meta['output_sha256'],
                             pole_report_sha256=hashlib.sha256(Path(report_path).read_bytes()).hexdigest())
        with np.load(path) as data:
            spline = CubicSpline(data['time']-meta['full_norm_peak_time'],data['h22'],extrapolate=False)
        evaluate = trajectory(spin,'DOP853',1e-11)
        for dt,end,taper in ((.05,140,40),(.025,140,40),(.05,100,20)):
            t = np.arange(-1000,end,dt)
            h = spline(t)
            assert np.all(np.isfinite(h))
            window = np.ones(len(t))
            left,right = t<-1000+taper,t>end-taper
            window[left] = np.sin(np.pi*(t[left]+1000)/(2*taper))**2
            window[right] = np.sin(np.pi*(end-t[right])/(2*taper))**2
            pad = round(819.2/dt)
            x = np.pad(h*window,(pad,pad))
            freq = 2*np.pi*np.fft.fftfreq(len(x),dt)
            factor = np.ones(len(x),complex)
            for pole in poles:
                factor *= (freq-pole)/(freq-pole.conjugate())
            y = np.fft.fft(factor*np.fft.ifft(x))[pad:pad+len(t)]
            corrected = (t+shift)/mass
            cal = (corrected>=-7)&(corrected<=5)
            hold = (corrected>5)&(corrected<=15)
            for label,index in (('unscreened',1),('screened',2)):
                offset,amp,error,boundary = fit_model(corrected[cal],y[cal],evaluate,index)
                predicted = amp*evaluate(corrected[hold]+offset)[index]
                prediction_error = float(np.linalg.norm(predicted-y[hold])/np.linalg.norm(y[hold]))
                rows.append(dict(level=level,dt=dt,end=end,taper=taper,model=label,
                                 mass=mass,spin=spin,filter_shift_native=float(shift),
                                 time_offset=offset,amplitude=[float(amp.real),float(amp.imag)],
                                 calibration_samples=int(cal.sum()),prediction_samples=int(hold.sum()),
                                 calibration_relative_error=error,prediction_relative_error=prediction_error,
                                 search_boundary=boundary))
                key=f'{level}_{dt}_{end}_{label}'
                keep=cal|hold
                products[key]=dict(time=corrected[keep],target=y[keep],
                                    model=amp*evaluate(corrected[keep]+offset)[index])
    out=Path('data/derived/direct-wave-nr-prediction-v1')
    out.mkdir(exist_ok=False)
    for key,arrays in products.items():
        np.savez(out/f'{key}.npz',**arrays)
    report=dict(results=rows,inputs=inputs,calibration=[-7,5],prediction=[5,15],
                scope='Known-GR approximation check; no detector likelihood or statistical significance')
    (out/'report.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(rows,indent=2))


if __name__=='__main__':
    main()
