"""Compare explicit ISEM controls against native MST and fixed normalization."""
import hashlib
from importlib.metadata import version
import json
from pathlib import Path
import tomllib

import cybhpt_full
import numpy as np
from pybhpt.radial import RadialTeukolsky

from direct_wave_piecewise_integral import PiecewiseIn, angular_for


def main():
    parent = Path('data/derived/direct-wave-normalization-tolerance-v1')
    process = json.loads((parent/'report.json').read_text())
    assert process['status']=='complete'
    for name,digest in process['hashes'].items():
        assert hashlib.sha256(Path(name).read_bytes()).hexdigest()==digest
    paths = [Path(__file__),parent/'report.json',Path(cybhpt_full.__file__),
             Path('scripts/direct_wave_piecewise_integral.py'),
             Path('data/derived/direct-wave-angular-gate-v1/report.json'),
             Path('data/derived/direct-wave-frequency-gate-v1/angular.json')]
    rows = []
    for omega in (.5,-.5):
        levels = []
        for n in (64,80):
            path = parent/f'{omega}_{n}'/'radial.toml'
            paths.append(path)
            result = tomllib.loads(path.read_text())
            assert result['status']=='complete' and result['omega']==omega and result['N']==n
            assert result['method']=='ISEM-explicit-controls' and result['tolerance']==1e-14
            assert result['direct_P_present'] and result['GSN_solution_missing']
            assert result['normalization']=='UNIT_TEUKOLSKY_TRANS'
            assert Path(result['module_path']).resolve()==Path('data/raw/direct-wave-gsn-runtime-v1/package/src/GeneralizedSasakiNakamura.jl').resolve()
            assert not result['selector_used']
            assert result['matching_metadata']['N']==n
            assert result['matching_metadata']['N_candidates']==[n]
            levels.append(result)
        radii = np.array(levels[0]['radii'])
        expected = np.array([1+np.sqrt(1-.7**2)+g for g in (1e-5,1e-4,1e-3,.01)]+[1.8])
        assert np.array_equal(radii,expected) and np.array_equal(radii,levels[1]['radii'])
        angular = angular_for(omega)
        solver = PiecewiseIn(omega,angular['lam'])
        reference = solver.mst(radii)
        decoded = [np.array([[complex(*z) for z in r[key]] for key in ('values','derivatives')]) for r in levels]
        anchor = np.array([2.2,2.5,3.])
        rv,rd = solver.evaluate(anchor)
        up = RadialTeukolsky(-2,2,2,.7,omega,anchor)
        up.solve(method='GSN',bc='Up')
        ws = (rv*up.radialderivatives('Up')-up.radialsolutions('Up')*rd)/(anchor**2-2*anchor+.49)
        assert np.max(abs(ws/ws[0]-1))<1e-8
        binc = np.mean(ws)/(2j*omega)
        checks = []
        for raw,values in zip(levels,decoded):
            error = abs(values/reference-1)
            amplitude = float(abs(complex(*raw['incidence'])/binc-1))
            eig = float(abs(complex(*raw['lambda'])-angular['lam']))
            trans = float(abs(complex(*raw['transmission'])-1))
            checks.append(dict(N=raw['N'],relative_value_errors=error[0].tolist(),
                relative_derivative_errors=error[1].tolist(),maximum_relative_error=float(np.max(error)),
                incidence_relative_error=amplitude,eigenvalue_error=eig,transmission_error=trans,
                warnings=raw['warnings'],explicit_controls=raw['explicit_controls'],matching_metadata=raw['matching_metadata'],
                gate_pass=bool(np.isfinite(error).all() and np.max(error)<1e-6 and amplitude<1e-6
                               and eig<1e-10 and trans<1e-12 and raw['matching_metadata']['split_mismatch']<1e-8
                               and not raw['warnings'].strip())))
        refinement = float(np.max(abs(decoded[1]/decoded[0]-1)))
        amplitude_refinement = float(abs(complex(*levels[1]['incidence'])/complex(*levels[0]['incidence'])-1))
        rows.append(dict(amplitude_relative_refinement=amplitude_refinement,omega=omega,radii=radii.tolist(),levels=checks,
                         maximum_relative_refinement=refinement,
                         gate_pass=bool(all(r['gate_pass'] for r in checks) and np.isfinite(refinement) and refinement<1e-6 and np.isfinite(amplitude_refinement) and amplitude_refinement<1e-6)))
    out = Path('data/derived/direct-wave-normalization-tolerance-comparison-v1')
    out.mkdir(exist_ok=False)
    report = dict(rows=rows,gate_pass=all(r['gate_pass'] for r in rows),relative_threshold=1e-6,
                  packages={name:version(name) for name in ('numpy','scipy','pybhpt')},
                  hashes={str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},
                  scope='Five radii, two frequencies, two ISEM resolutions and normalization. Pinned low-level explicit-control direct P route without selector; no full-source repair or waveform validation.')
    (out/'report.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report),flush=True)


if __name__=='__main__':
    main()


