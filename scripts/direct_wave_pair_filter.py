"""Fixed two-simulation rational-filter diagnostic, not a horizon fit."""
import hashlib
import json
from pathlib import Path
import socket

import numpy as np
from scipy.interpolate import CubicSpline
import qnm


def main(output='data/derived/direct-wave-pair-filter-v1', configurations=None,
         decoded='data/derived/direct-wave-decoded-v1',
         raw='data/raw/direct-wave-sxs-pair-v1'):
    def no_network(*args, **kwargs):
        raise RuntimeError('No downloads permitted in fixed waveform diagnostic')
    socket.socket.connect = no_network
    decoded = Path(decoded)
    provenance = json.loads((decoded/'report.json').read_text())
    reports, products = [], {}
    if configurations is None:
        configurations = ((.2,409.6,40,100),(.1,409.6,40,100),(.1,819.2,40,100),(.1,819.2,80,100))
    for sim in ('0305','0178'):
        path=decoded/f'{sim}.npz'
        expected=next(r for r in provenance['results'] if r['sim']==sim)
        assert hashlib.sha256(path.read_bytes()).hexdigest()==expected['output_sha256']
        with np.load(path) as d:
            t=d['time']-expected['full_norm_peak_time']
            spline=CubicSpline(t,d['h22'],extrapolate=False)
        meta=json.loads((Path(raw)/f'{sim}_metadata.json').read_text())
        mass=meta['remnant_mass']
        spin=float(np.linalg.norm(meta['remnant_dimensionless_spin']))
        rp=1+np.sqrt(1-spin*spin)
        horizon_frequency=spin/(rp*mass)
        surface_gravity=np.sqrt(1-spin*spin)/(2*rp*mass)
        modes=[(2,2,n,False) for n in range(7)]+[(2,-2,n,True) for n in range(2)]+[(3,2,0,False)]
        frequencies=[]
        for l,m,n,mirror in modes:
            omega=qnm.modes_cache(s=-2,l=l,m=m,n=n)(a=spin)[0]
            frequencies.append((-np.conj(omega) if mirror else omega)/mass)
        for dt,padding,taper,end in configurations:
            start=-1000.
            grid=np.arange(start,end,dt)
            h=spline(grid)
            assert np.all(np.isfinite(h))
            window=np.ones(len(grid))
            left=(grid-start)<taper
            right=(end-grid)<taper
            window[left]=np.sin(np.pi*(grid[left]-start)/(2*taper))**2
            window[right]=np.sin(np.pi*(end-grid[right])/(2*taper))**2
            h*=window
            npad=int(round(padding/dt))
            x=np.pad(h,(npad,npad))
            w=2*np.pi*np.fft.fftfreq(len(x),dt)
            factor=np.ones(len(w),dtype=complex)
            for omega in frequencies:
                factor*=(w-omega)/(w-np.conj(omega))
            y=np.fft.fft(factor*np.fft.ifft(x,norm='ortho'),norm='ortho')[npad:npad+len(grid)]
            good=np.abs(y)>1e-5*np.max(np.abs(y))
            inst=np.full(len(y),np.nan+1j*np.nan)
            inst[good]=1j*np.gradient(y,dt,edge_order=2)[good]/y[good]
            windows=[]
            for lo,hi in ((-20,-10),(-10,0),(0,10)):
                selected=(grid>=lo)&(grid<hi)&good
                assert np.any(selected)
                windows.append(dict(start=lo,stop=hi,samples=int(selected.sum()),
                    frequency_ratio_quantiles=np.quantile(inst[selected].real/horizon_frequency,[.1,.5,.9]).tolist(),
                    damping_ratio_quantiles=np.quantile(-inst[selected].imag/surface_gravity,[.1,.5,.9]).tolist()))
            reports.append(dict(sim=sim,dt=dt,padding=padding,taper=taper,end=end,mass=mass,spin=spin,
                two_Omega_H=horizon_frequency,kappa=surface_gravity,
                frequencies=[[float(z.real),float(z.imag)] for z in frequencies],windows=windows))
            key=f'{sim}_{dt}_{padding}_{taper}_{end}'
            keep=(grid>=-100)&(grid<=60)
            products[key]=dict(time=grid[keep],filtered=y[keep],instantaneous=inst[keep])
        print('Finished',sim,flush=True)
    out=Path(output)
    out.mkdir(exist_ok=False)
    for key,arrays in products.items():
        np.savez(out/f'{key}.npz',**arrays)
    (out/'report.json').write_text(json.dumps(reports,indent=2)+'\n')
    print(json.dumps(reports,indent=2))


if __name__=='__main__':
    main()
