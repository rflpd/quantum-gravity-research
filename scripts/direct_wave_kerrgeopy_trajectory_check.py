"""Pinned independent analytic trajectory check; no radiation validation."""
import hashlib
import importlib.metadata
import json
from pathlib import Path
import sys
import traceback
import warnings

import numpy as np
from scipy.optimize import brentq

from direct_wave_quadrature_track import QuadratureTrack


def main():
    raw = Path('data/raw/direct-wave-kerrgeopy-runtime-v1')
    receipt = json.loads((raw/'receipts.json').read_text())
    for row in receipt['receipts']:
        assert hashlib.sha256((raw/row['path']).read_bytes()).hexdigest()==row['sha256']
    sys.path.insert(0,str((raw/'package').resolve()))
    out = Path('data/derived/direct-wave-kerrgeopy-trajectory-v1')
    out.mkdir(exist_ok=False)
    cpath = Path('data/derived/direct-wave-input-precision-v1/rebuilt.json')
    c = json.loads(cpath.read_text())
    c['quotient'] = np.asarray(c['quotient'])
    thresholds = dict(time_absolute=1e-7,phi_absolute=1e-8,radius_absolute=1e-10,theta_absolute=1e-12)
    report = dict(commit=receipt['commit'],thresholds=thresholds,
        parameters=dict(a=c['spin'],E=c['energy'],L=c['angular'],Q=0,
                        initial_phases=[0,'pi',0,0]),
        packages={name:importlib.metadata.version(name) for name in ('numpy','scipy','matplotlib','tqdm')},
        hashes={str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in
                (Path(__file__),raw/'receipts.json',cpath,Path('scripts/direct_wave_quadrature_track.py'))},
        scope='Selected exterior trajectory points only, shared GR but independent implementation; no waveform validation.')
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter('always')
        try:
            import kerrgeopy
            from kerrgeopy.plunge import plunging_trajectory
            from kerrgeopy.frequencies import plunging_mino_frequencies
            report['loaded_module'] = str(Path(kerrgeopy.__file__).resolve())
            assert Path(kerrgeopy.__file__).resolve().is_relative_to((raw/'package').resolve())
            a,E,L = c['spin'],c['energy'],c['angular']
            ur,_ = plunging_mino_frequencies(a,E,L,0.)
            t,r,theta,phi = plunging_trajectory(a,E,L,0.,initial_phases=(0,np.pi,0,0))
            report['initial_position'] = [float(f(0)) for f in (t,r,theta,phi)]
            targets = [c['rt']-.001,3.5,3.4,3.2,3.,2.5,2.,1.8]
            targets += [c['rp']+gap for gap in (.01,.001,.0001,.00001)]
            endpoint = float(np.sqrt(-np.log((min(targets)-c['rp'])/c['distance'])))+.01
            local = QuadratureTrack(c,endpoint,.005,32)
            rows = []
            for radius in targets:
                mino = brentq(lambda lam:r(lam)-radius,0,np.pi/ur,xtol=5e-15,rtol=1e-14)
                y = np.sqrt(-np.log((radius-c['rp'])/c['distance']))
                ref = local.sol(y)
                independent = [float(t(mino)),float(r(mino)),float(theta(mino)),float(phi(mino))]
                errors = dict(time_absolute=abs(independent[0]-ref[0]),
                    phi_absolute=abs(independent[3]-ref[1]),radius_absolute=abs(independent[1]-radius),
                    theta_absolute=abs(independent[2]-np.pi/2))
                rows.append(dict(radius=radius,mino_time=float(mino),local_time=float(ref[0]),
                    local_phi=float(ref[1]),independent_coordinates=independent,errors=errors,
                    gate_pass=bool(all(np.isfinite(v) and v<thresholds[k] for k,v in errors.items()))))
            report.update(rows=rows,execution_complete=True,gate_pass=all(row['gate_pass'] for row in rows),
                max_errors={key:max(row['errors'][key] for row in rows) for key in thresholds})
        except Exception as exc:
            report.update(execution_complete=False,error=f'{type(exc).__name__}: {exc}',traceback=traceback.format_exc())
        report['warnings'] = [str(w.message) for w in caught]
    (out/'report.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report),flush=True)


if __name__=='__main__':
    main()
