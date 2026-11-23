"""Dense explicit-gap trajectory from consistently rebuilt fixed physical inputs."""
import hashlib
import json
from pathlib import Path

import mpmath as mp
import numpy as np
from scipy.special import roots_legendre

from direct_wave_interval_refined_compare import verify
from direct_wave_quadrature_track import QuadratureTrack


def constants(c,dps=90):
    with mp.workdps(dps):
        a,e,l = [mp.mpf(c[k]) for k in ('spin','energy','angular')]
        root = mp.sqrt(1-a*a)
        rp = 1+root
        p = [e*e-1,mp.mpf(2),a*a*(e*e-1)-l*l,2*(l-a*e)**2]
        rt = mp.findroot(lambda r:mp.polyval(p,r),(mp.mpf('3.54'),mp.mpf('3.55')))
        q = [p[0],p[1]+rt*p[0]]
        q.append(p[2]+rt*q[1])
        assert abs(p[3]+rt*q[2])<mp.mpf(10)**(-dps+10)
        values = dict(spin=a,energy=e,angular=l,rp=rp,rt=rt,distance=rt-rp,
                      omega_h=a/(2*rp),kappa=root/(2*rp))
        encoded = {k:mp.nstr(v,dps) for k,v in values.items()}
        encoded['quotient'] = [mp.nstr(v,dps) for v in q]
    result = {k:np.longdouble(v) for k,v in encoded.items() if k!='quotient'}
    result['quotient'] = np.array(encoded['quotient'],dtype=np.longdouble)
    return result,encoded


def main():
    pilot_path = Path('data/derived/direct-wave-consistent-release-track-v1/report.json')
    pilot = verify(pilot_path)
    assert pilot['gate_pass']
    cpath = Path('data/derived/direct-wave-input-precision-v1/rebuilt.json')
    raw = json.loads(cpath.read_text())
    c,encoded = constants(raw)
    coarse,_ = constants(raw,60)
    assert all(np.array_equal(c[k],coarse[k]) for k in c)
    assert np.finfo(np.longdouble).nmant>=63
    out = Path('data/derived/direct-wave-consistent-dense-track-v1')
    out.mkdir(exist_ok=False)
    constant_path = out/'constants.json'
    constant_path.write_text(json.dumps(encoded,indent=2)+'\n')
    tracks = [QuadratureTrack(c,6.,step,order) for step,order in ((.005,32),(.0025,48))]
    radii = np.array([r['radius'] for r in pilot['rows']],dtype=np.longdouble)
    ys = np.sqrt(np.log(c['distance']/(radii-c['rp'])))
    reference = np.array(pilot['high_precision']['coordinates'],float).T
    errors = np.max(abs(tracks[-1].sol(ys)[:2]-reference),axis=1)
    paths = [Path(__file__),pilot_path,cpath,constant_path,Path('scripts/direct_wave_quadrature_track.py'),
             Path('scripts/direct_wave_interval_refined_compare.py')]
    rows = []
    for segment,name in (('exterior','direct-wave-interval-refined-input-v1'),
                         ('nearhorizon','direct-wave-nearhorizon-input-v1'),
                         ('tail','direct-wave-tail-grid-input-v1')):
        parent = Path('data/derived')/name
        assert verify(parent/'report.json')['gate_pass']
        data = np.load(parent/'nodes.npz')
        if segment=='exterior':
            gap = data['radii'].astype(np.longdouble)-c['rp']
        else:
            gap = data['gaps'].astype(np.longdouble)
        y = np.sqrt(np.log(c['distance']/gap))
        values = tracks[-1].sol(y)
        change = np.max(abs(values-tracks[0].sol(y)),axis=1)
        rates = tracks[-1].rates(y)
        jacobian = rates[0]/(2*y*(gap if segment=='exterior' else 1))
        path = out/f'{segment}.npz'
        np.savez(path,gaps=gap,y=y,radii=c['rp']+gap,states=values,
                 jacobian=jacobian,weights=data['weights'],orders=data['orders'])
        paths.extend([parent/'report.json',parent/'nodes.npz',path])
        rows.append(dict(segment=segment,nodes=len(y),refinement_changes=change.tolist(),
                         gate_pass=bool(np.max(change)<1e-11)))
    yend = np.sqrt(np.log(c['distance']/(np.longdouble(3.5)-c['rp'])))
    ys,weights,orders = [],[],[]
    for order in (32,64):
        x,w = roots_legendre(order)
        ys.extend(yend*(x.astype(np.longdouble)+1)/2)
        weights.extend(yend*w.astype(np.longdouble)/2)
        orders.extend([order]*order)
    y = np.array(ys,dtype=np.longdouble)
    gap = c['distance']*np.exp(-y*y)
    values = tracks[-1].sol(y)
    change = np.max(abs(values-tracks[0].sol(y)),axis=1)
    path = out/'startup.npz'
    np.savez(path,y=y,gaps=gap,radii=c['rp']+gap,states=values,
             jacobian=tracks[-1].rates(y)[0],weights=np.array(weights),orders=np.array(orders))
    paths.append(path)
    rows.append(dict(segment='startup',nodes=len(y),refinement_changes=change.tolist(),
                     gate_pass=bool(np.max(change)<1e-11)))
    report = dict(rows=rows,reference_coordinate_errors=errors.tolist(),absolute_threshold=1e-11,
                  gate_pass=bool(np.max(errors)<1e-11 and all(r['gate_pass'] for r in rows)),
                  mantissa_bits=int(np.finfo(np.longdouble).nmant),endpoint_y=6.,
                  hashes={str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},
                  scope='Consistent fixed-binary64 a,E,L rebuilt60/90digits, retained longdouble derived constants, dense quadrature at two resolutions. Exterior fixed radii, near/tail fixed explicit gaps relative to consistent horizon; startup NEW y quadrature to r3.5. Reference checked at seven exterior radii; no source/radial recomputation or full-source validation.')
    (out/'report.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({k:v for k,v in report.items() if k!='hashes'}),flush=True)


if __name__ == '__main__':
    main()
