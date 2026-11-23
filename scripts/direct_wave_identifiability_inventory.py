"""Four-coefficient structural identifiability audit, not a theory fit."""
import hashlib
import json
from pathlib import Path

import numpy as np

from direct_wave_isem_grid_compare_v2 import verify


def main():
    base = Path('data/derived')
    paths = [base/'direct-wave-tight-full-comparison-v1/report.json',
             base/'direct-wave-transfer-full-comparison-v1/report.json']
    reports = [verify(p) for p in paths]
    assert all(r['gate_pass'] for r in reports)
    selected = sorted([r for report in reports for r in report['totals'] if r['N']==80],key=lambda r:r['omega'])
    assert [r['omega'] for r in selected]==[-.5,.2,.5,.7]
    omega = np.array([r['omega'] for r in selected])
    coefficients = np.array([complex(*r['independent_total']) for r in selected])
    assert np.all(abs(coefficients)>0)
    phase = coefficients/abs(coefficients)
    # Fractional complex source variations span a separate two-real-dimensional
    # plane at each frequency. Scaling by |Z| prevents weak-signal conditioning
    # from being mistaken for a structural rank deficiency.
    source = np.zeros((8,8))
    for j,value in enumerate(phase):
        source[2*j:2*j+2,2*j:2*j+2] = [[value.real,-value.imag],[value.imag,value.real]]
    def real_vector(values):
        return np.column_stack((values.real,values.imag)).ravel()
    restricted = np.column_stack([real_vector(phase),real_vector(1j*phase),real_vector(-1j*omega*phase)])
    full_singular = np.linalg.svd(source,compute_uv=False)
    restricted_singular = np.linalg.svd(restricted,compute_uv=False)
    rank = int(np.count_nonzero(full_singular>1e-12))
    restricted_rank = int(np.count_nonzero(restricted_singular>1e-12))
    projector = np.eye(8)-source@np.linalg.pinv(source,rcond=1e-12)
    residual = float(np.linalg.norm(projector,ord=2))
    assert rank==8 and restricted_rank==3 and residual<1e-12
    paths.extend([Path(__file__),Path('scripts/direct_wave_isem_grid_compare_v2.py')])
    scope_docs = ['heavy_curvature_results_20260918.md','heavy_species_results_20260918.md',
                  'curvature_boundary_scope_20260924.md','allfield_physical_extension_assessment_20260924.md',
                  'direct_wave_current_theory_gate_20260926.md','direct_wave_window_sensitivity_20260926.md',
                  'direct_wave_forward_fit_20260926.md']
    paths.extend(Path('docs')/p for p in scope_docs)
    out = base/'direct-wave-identifiability-inventory-v1'
    out.mkdir(exist_ok=False)
    report = dict(frequencies=omega.tolist(),coefficients=[[z.real,z.imag] for z in coefficients],
                  real_data_dimension=8,free_complex_source_nuisance_rank=rank,
                  free_source_singular_values=full_singular.tolist(),
                  unconstrained_response_projector_norm=residual,
                  restricted_amplitude_phase_time_rank=restricted_rank,
                  restricted_singular_values=restricted_singular.tolist(),
                  restricted_residual_dimensions=8-restricted_rank,
                  conditional_identity='Z=G*I; for nonzero f, Gnew=G*f and Inew=I/f give identical Z. The computed Z already contains response; do not multiply it by G again.',
                  measurement_status='Computed GR coefficients, not telescope or detector observations',
                  diagnostic_integrity_pass=True,
                  hashes={str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},
                  scope='Structural local rank check under arbitrary independent complex source values at four frequencies; such freedom need not correspond to a physically admissible trajectory. Restricted rank uses only common amplitude, phase and time shift and is not a justified source prior or a detection forecast. Known degeneracy, no novel theorem.')
    (out/'report.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({k:v for k,v in report.items() if k!='hashes'}),flush=True)


if __name__ == '__main__':
    main()
