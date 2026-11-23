"""Compare independent Julia radial results with the unchanged local evaluator."""
import argparse
import hashlib
from importlib.metadata import version
import json
from pathlib import Path
import sys

import cybhpt_full
import numpy as np
import pybhpt.radial
from pybhpt.radial import RadialTeukolsky
from direct_wave_piecewise_integral import PiecewiseIn,angular_for


def main(parent):
    process=json.loads((parent/'report.json').read_text())
    assert process['status']=='complete'
    for path,value in process['hashes'].items():
        assert hashlib.sha256(Path(path).read_bytes()).hexdigest()==value
    radial_path=parent/'radial.json'
    data=json.loads(radial_path.read_text())
    assert data['batch_terminal'] and len(data['rows'])==8
    assert all(r['status']=='complete' for r in data['rows'])
    expected={(w,bc,level) for w in (.5,-.5) for bc in ('IN','UP') for level in (1,2)}
    assert {(r['omega'],r['bc'],r['level']) for r in data['rows']}==expected
    assert Path(data['module_path']).resolve()==Path('data/raw/direct-wave-gsn-runtime-v1/package/src/GeneralizedSasakiNakamura.jl').resolve()
    receipts_path=Path('data/raw/direct-wave-gsn-runtime-v1/receipts.json')
    receipts=json.loads(receipts_path.read_text())
    assert receipts['commit']=='c21fd88704aec780543a7af3b98c9d6b5b0b4f2e'
    for entry in receipts['rows']:
        blob=Path(entry['path']).read_bytes()
        assert len(blob)==entry['bytes']
        assert hashlib.sha256(blob).hexdigest()==entry['sha256']
        assert hashlib.sha1(f'blob {len(blob)}\0'.encode()+blob).hexdigest()==entry['git_blob']
    for row in data['rows']:
        assert row['normalization']=='UNIT_TEUKOLSKY_TRANS'
        assert row['algorithm']=='Vern9'
        assert row['radii']==[1.8,2.,2.2,2.5,3.,3.5]
        assert (row['inner'],row['outer'],row['tolerance'])=={
            1:(-30.,200.,1e-10),2:(-40.,400.,1e-12)}[row['level']]
        assert all(np.isfinite(np.array(row[k])).all() for k in
                   ('values','derivatives','lambda','transmission','rstar'))
    out=Path('data/derived/direct-wave-gsn-comparison-v1')
    out.mkdir(exist_ok=False)
    threshold=1e-6
    checks=[]
    for omega in (.5,-.5):
        group=[r for r in data['rows'] if r['omega']==omega]
        radii=np.asarray(group[0]['radii'])
        lam=angular_for(omega)['lam']
        rin=PiecewiseIn(omega,lam).evaluate(radii)
        up=RadialTeukolsky(-2,2,2,.7,omega,radii)
        up.solve(method='GSN',bc='Up')
        rup=np.array([up.radialsolutions('Up'),up.radialderivatives('Up')])
        decoded={}
        for row in group:
            key=row['bc'],row['level']
            decoded[key]=np.array([[complex(*z) for z in row[field]] for field in ('values','derivatives')])
        per_bc=[]
        for bc,local in (('IN',rin),('UP',rup)):
            fine,coarse=decoded[bc,2],decoded[bc,1]
            diff=abs(fine-local)/np.maximum(abs(local),1e-300)
            refinement=abs(fine-coarse)/np.maximum(abs(fine),1e-300)
            per_bc.append(dict(bc=bc,relative_value_errors=diff[0].tolist(),
                relative_derivative_errors=diff[1].tolist(),max_relative_difference=float(np.max(diff)),
                max_relative_refinement=float(np.max(refinement)),
                gate_pass=bool(np.isfinite(diff).all() and np.max(diff)<threshold
                               and np.isfinite(refinement).all() and np.max(refinement)<threshold)))
        def wronskian(i,u):
            return (i[0]*u[1]-u[0]*i[1])/(radii*radii-2*radii+.49)
        wi=wronskian(decoded['IN',2],decoded['UP',2])
        wl=wronskian(rin,rup)
        werror=float(np.max(abs(wi/wl-1)))
        wconst=float(np.max(abs(wi/wi[0]-1)))
        expected_star=radii+(1+np.sqrt(.51))/np.sqrt(.51)*np.log((radii-1-np.sqrt(.51))/2) \
            -(1-np.sqrt(.51))/np.sqrt(.51)*np.log((radii-1+np.sqrt(.51))/2)
        eigen_error=max(abs(complex(*r['lambda'])-lam) for r in group)
        star_error=max(float(np.max(abs(np.asarray(r['rstar'])-expected_star))) for r in group)
        trans_error=max(abs(complex(*r['transmission'])-1) for r in group)
        checks.append(dict(omega=omega,radii=radii.tolist(),boundary_checks=per_bc,
            wronskian_relative_difference=werror,wronskian_relative_constancy=wconst,
            eigenvalue_absolute_difference=float(eigen_error),rstar_absolute_difference=star_error,
            transmission_absolute_difference=float(trans_error),
            gate_pass=bool(all(r['gate_pass'] for r in per_bc) and werror<threshold and wconst<threshold
                           and eigen_error<1e-10 and star_error<1e-12 and trans_error<1e-12)))
    paths=[Path(__file__),parent/'report.json',radial_path,receipts_path,
        Path(cybhpt_full.__file__),Path(pybhpt.radial.__file__),
        Path('scripts/direct_wave_piecewise_integral.py'),
        Path('data/derived/direct-wave-angular-gate-v1/report.json'),
        Path('data/derived/direct-wave-frequency-gate-v1/angular.json')]
    report=dict(checks=checks,relative_threshold=threshold,gate_pass=all(r['gate_pass'] for r in checks),
        verified_source_files=len(receipts['rows']),source_commit=receipts['commit'],
        local_versions={name:version(name) for name in ('pybhpt','numpy','scipy')},
        python_version=sys.version,python_executable=sys.executable,
        hashes={str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},
        scope='Two real frequencies/six exterior radii, independent radial implementation only; no full source/waveform validation.')
    (out/'report.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report),flush=True)


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--parent',type=Path,default=Path('data/derived/direct-wave-gsn-matrix-v1'))
    main(parser.parse_args().parent)
