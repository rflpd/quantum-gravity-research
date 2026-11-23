"""Nested-band sensitivity and source-coordinate markers, not full waveform timing."""
import hashlib
import json
from pathlib import Path

import numpy as np
from scipy.integrate import simpson
from scipy.special import betainc
from scipy.optimize import brentq

from direct_wave_generic_plunge import geometry
from direct_wave_quadrature_track import QuadratureTrack


def window(w,lo,hi,width):
    if width==0:
        return ((w>=lo)&(w<=hi)).astype(float)
    return betainc(4,4,np.clip((w-lo)/width,0,1))*betainc(4,4,np.clip((hi-w)/width,0,1))


def main():
    root=Path('data/derived')
    source=root/'direct-wave-band-intervals-l4/spectrum.npz'
    sm=root/'direct-wave-band-intervals-l4/report.json'
    assert hashlib.sha256(source.read_bytes()).hexdigest()==json.loads(sm.read_text())['spectrum_sha256']
    with np.load(source) as d:
        w,z=d['omega'],d['raw_coefficients']
    gp=root/'direct-wave-offgrid-time-refinement-v1/report.json'
    data=json.loads(gp.read_text())
    assert data['batch_terminal'] and all(r['status']=='complete' for r in data['rows'])
    g=sorted(data['rows'],key=lambda r:r['index'])
    gw=np.array([r['omega'] for r in g])
    weights=np.array([r['weight'] for r in g])
    gz=np.array([[complex(*v) for v in r['rows'][-1]['totals']] for r in g])
    time=np.linspace(0,400,1601)
    out=root/'direct-wave-bandwidth-timing-v1'
    out.mkdir(exist_ok=False)
    rows=[]
    reference=None
    cases=[(.1,.9,0.),(.1,.9,.05),(.15,.9,.05),(.1,.85,.05),(.15,.85,.05),(.2,.8,.05)]
    for i,(lo,hi,width) in enumerate(cases):
        uniform=simpson(z[:,:,None]*window(w,lo,hi,width)[:,None,None]*
                        np.exp(-1j*w[:,None,None]*time),x=w,axis=0)
        gauss=np.sum(weights[:,None,None]*gz[:,:,None]*window(gw,lo,hi,width)[:,None,None]*
                     np.exp(-1j*gw[:,None,None]*time),axis=0)
        if reference is None:
            reference=gauss
        intervals=[]
        for left,right in ((100,200),(240,280),(280,320),(320,400)):
            mask=(time>=left)&(time<=right)
            t=time[mask]
            def norm(v):
                return np.sqrt(simpson(abs(v[mask])**2,x=t))
            n=norm(gauss[1])
            intervals.append(dict(interval=[left,right],
                cross_grid=float(norm(uniform[1]-gauss[1])/n),
                change_from_full_band=float(norm(gauss[1]-reference[1])/norm(reference[1])),
                startup_ratios=[float(norm(gauss[j]-gauss[1])/n) for j in (0,2)]))
        path=out/f'case_{i}.npz'
        np.savez(path,time=time,uniform=uniform,gauss=gauss)
        rows.append(dict(band=[lo,hi],taper_width=width,
            peak_times=[float(time[np.argmax(abs(v))]) for v in gauss],
            baseline_peak=float(max(abs(gauss[1]))),intervals=intervals,
            arrays=str(path),arrays_sha256=hashlib.sha256(path.read_bytes()).hexdigest()))
    ip=root/'direct-wave-input-precision-v1/rebuilt.json'
    c=json.loads(ip.read_text())
    c['quotient']=np.asarray(c['quotient'])
    end=brentq(lambda y:geometry(y,c)[2]+80,0,20)
    track=QuadratureTrack(c,end,.005,32)
    markers=[]
    for radius in (3.,2.5,2.,1.8):
        y=np.sqrt(np.log(c['distance']/(radius-c['rp'])))
        t=float(track.sol(y)[0])
        star=float(geometry(y,c)[2])
        markers.append(dict(radius=radius,source_time=t,tortoise=star,outgoing_coordinate=t-star))
    result=dict(rows=rows,markers=markers,
        scope='Nested-band sensitivity only; t-rstar is a coordinate marker, not an exact scattered-wave arrival time',
        hashes={str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in [Path(__file__),source,sm,gp,ip]})
    (out/'report.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))


if __name__=='__main__':
    main()
