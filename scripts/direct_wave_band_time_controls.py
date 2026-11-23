"""Declared candidate interval controls using archived spectra only."""
import hashlib
import json
from pathlib import Path

import numpy as np
from scipy.integrate import simpson, trapezoid
from scipy.special import betainc
from scipy.optimize import brentq

from direct_wave_generic_plunge import geometry
from direct_wave_quadrature_track import QuadratureTrack


def taper(w,width):
    if width==0:
        return np.ones_like(w)
    return betainc(4,4,np.clip((w-.1)/width,0,1))*betainc(4,4,np.clip((.9-w)/width,0,1))


def norm(v,t):
    return np.sqrt(simpson(abs(v)**2,x=t))


def main():
    root=Path('data/derived')
    sp=root/'direct-wave-band-intervals-l4/spectrum.npz'
    sm=root/'direct-wave-band-intervals-l4/report.json'
    gp=root/'direct-wave-offgrid-band-v1/report.json'
    assert hashlib.sha256(sp.read_bytes()).hexdigest()==json.loads(sm.read_text())['spectrum_sha256']
    with np.load(sp) as d:
        w,z=d['omega'],d['raw_coefficients']
    report=json.loads(gp.read_text())
    assert report['batch_terminal'] and all(r['status']=='complete' for r in report['rows'])
    group=sorted([r for r in report['rows'] if r['order']==64],key=lambda r:r['index'])
    gw=np.array([r['omega'] for r in group])
    weights=np.array([r['weight'] for r in group])
    gz=np.array([[complex(*v) for v in r['rows'][-1]['totals']] for r in group])
    time=np.linspace(0,400,1601)
    out=root/'direct-wave-band-time-controls-v1'
    out.mkdir(exist_ok=False)
    rows=[]
    untapered=None
    for width in (0.,.05,.1):
        v=z*taper(w,width)[:,None]
        integrand=v[:,:,None]*np.exp(-1j*w[:,None,None]*time)
        fine=simpson(integrand,x=w,axis=0)
        trap=trapezoid(integrand,x=w,axis=0)
        coarse=simpson(integrand[::2],x=w[::2],axis=0)
        gauss=np.sum(weights[:,None,None]*gz[:,:,None]*taper(gw,width)[:,None,None]*
                     np.exp(-1j*gw[:,None,None]*time),axis=0)
        if width==0:
            untapered=fine
        intervals=[]
        for left,right in ((100,200),(300,400)):
            mask=(time>=left)&(time<=right)
            t=time[mask]
            base=fine[1,mask]
            n=norm(base,t)
            intervals.append(dict(interval=[left,right],
                source_window_ratios=[float(norm(fine[j,mask]-base,t)/n) for j in (0,2)],
                frequency_refinement=float(norm(coarse[1,mask]-base,t)/n),
                trapezoid_difference=float(norm(trap[1,mask]-base,t)/n),
                gauss_difference=float(norm(gauss[1,mask]-base,t)/n),
                time_norm_refinement=float(abs(norm(base[::2],t[::2])/n-1)),
                band_taper_change=float(norm(base-untapered[1,mask],t)/norm(untapered[1,mask],t))))
        path=out/f'case_{width}.npz'
        np.savez(path,time=time,fine=fine,coarse=coarse,trapezoid=trap,gauss=gauss)
        rows.append(dict(width=width,intervals=intervals,arrays=str(path),arrays_sha256=hashlib.sha256(path.read_bytes()).hexdigest()))
    inp=root/'direct-wave-input-precision-v1/rebuilt.json'
    c=json.loads(inp.read_text())
    c['quotient']=np.asarray(c['quotient'])
    end=brentq(lambda y:geometry(y,c)[2]+80,0,20)
    track=QuadratureTrack(c,end,.005,32)
    # Geometric source markers only, not a mapping to observer arrival times.
    markers=[]
    for fraction in (.99,.9,.75):
        radius=c['rp']+fraction*c['distance']
        y=np.sqrt(-np.log(fraction))
        markers.append(dict(gap_fraction=fraction,radius=float(radius),source_time=float(track.sol(y)[0])))
    result=dict(rows=rows,source_markers=markers,
        scope='Saved positive-band inverse, exploratory interval; source markers are not observer times',
        candidate=[100,200],negative_control=[300,400],diagnostic_threshold=.01,
        hashes={str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in [Path(__file__),sp,sm,gp,inp]})
    (out/'report.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))


if __name__=='__main__':
    main()
