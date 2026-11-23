"""Independent anti-causal convolution versus frequency-domain filtering."""
import hashlib
import json
from pathlib import Path

import numpy as np
from scipy.interpolate import CubicSpline
from scipy.signal import lfilter


def time_filter(x, dt, omega):
    # Integrate a piecewise-linear input against the exponential kernel exactly.
    gamma = -omega.imag
    alpha = gamma-1j*omega.real
    z = alpha*dt
    decay = np.exp(-z)
    j0 = -np.expm1(-z)/alpha
    j1 = (-np.expm1(-z)-z*decay)/(alpha*alpha)
    b = j1/dt
    a = j0-b
    forcing = a*x[:-1]+b*x[1:]
    integral = np.zeros(len(x),dtype=complex)
    integral[:-1] = lfilter([1], [1,-decay], forcing[::-1])[::-1]
    return x-2*gamma*integral


def main():
    base=Path('data/derived/direct-wave-decoded-v1')
    decoded=json.loads((base/'report.json').read_text())
    frozen=json.loads(Path('data/derived/direct-wave-pair-boundary-v1/report.json').read_text())
    reports=[]
    for sim in ('0305','0178'):
        meta=next(r for r in decoded['results'] if r['sim']==sim)
        path=base/f'{sim}.npz'
        assert hashlib.sha256(path.read_bytes()).hexdigest()==meta['output_sha256']
        config=next(r for r in frozen if r['sim']==sim and r['end']==140 and r['taper']==40)
        frequencies=[complex(*z) for z in config['frequencies']]
        with np.load(path) as data:
            spline=CubicSpline(data['time']-meta['full_norm_peak_time'],data['h22'],extrapolate=False)
        errors=[]
        for dt in (.1,.05,.025,.0125):
            t=np.arange(-1000,140,dt)
            x=spline(t)
            assert np.all(np.isfinite(x))
            window=np.ones(len(t))
            left=t<-960
            right=t>100
            window[left]=np.sin(np.pi*(t[left]+1000)/80)**2
            window[right]=np.sin(np.pi*(140-t[right])/80)**2
            x*=window
            temporal=x.copy()
            for omega in frequencies:
                temporal=time_filter(temporal,dt,omega)
            npad=round(819.2/dt)
            padded=np.pad(x,(npad,npad))
            w=2*np.pi*np.fft.fftfreq(len(padded),dt)
            factor=np.ones(len(w),dtype=complex)
            for omega in frequencies:
                factor*=(w-omega)/(w-np.conj(omega))
            spectral=np.fft.fft(factor*np.fft.ifft(padded))[npad:npad+len(t)]
            region=(t>=-20)&(t<-10)
            error=float(np.linalg.norm((temporal-spectral)[region])/np.linalg.norm(spectral[region]))
            errors.append(error)
            values={}
            for label,y in [('time',temporal),('fft',spectral)]:
                inst=1j*np.gradient(y,dt,edge_order=2)[region]/y[region]
                values[label]=dict(frequency_ratio=float(np.median(inst.real/config['two_Omega_H'])),
                                   damping_ratio=float(np.median(-inst.imag/config['kappa'])))
            reports.append(dict(sim=sim,dt=dt,relative_waveform_difference=error,**values))
        assert errors[-1]<1e-3
        assert all(b<a for a,b in zip(errors,errors[1:]))
    out=Path('data/derived/direct-wave-time-control-v1')
    out.mkdir(exist_ok=False)
    (out/'report.json').write_text(json.dumps(reports,indent=2)+'\n')
    print(json.dumps(reports,indent=2))


if __name__=='__main__':
    main()
