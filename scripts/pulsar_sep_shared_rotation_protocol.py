"""Freeze the audited shared-trajectory control before implementation."""
import json
from pathlib import Path
from pulsar_sep_stage import ROOT,digest

OUT=ROOT/'data/derived/pulsar-sep-shared-rotation-protocol-v1'
SOURCES=[
    '.tools/pulsar-nutimo-boost155-v1/Fittriple-compute.cpp',
    '.tools/pulsar-nutimo-boost155-v1/Fittriple-init.cpp',
    '.tools/pulsar-nutimo-boost155-v1/AllTheories3Bodies.cpp',
    '.tools/pulsar-nutimo-boost155-v1/AllTheories3Bodies.h',
    '.tools/pulsar-nutimo-boost155-v1/Delay_brut.cpp',
    '.tools/pulsar-nutimo-boost155-v1/Parameters.cpp',
    'data/derived/pulsar-sep-covariance-v3/checks.json',
    'data/derived/pulsar-sep-oman-rotation-v1/checks.json',
]


def protocol():
    return dict(status='FROZEN_NOT_EXECUTED',
        purpose='Full timing control using a single native baseline trajectory and sky-axis rotations',
        cases=[dict(name='zero',shift=0)]+[dict(name=f'oman__{h:g}__{s:+d}',shift=h*s) for h in (1.,.5) for s in (-1,1)],
        parameter='oman',relative_shift_units='native radian scale',
        one_model_instance=True,parameter_object_copies=False,
        baseline_integration_count=1,maximum_posterior_calls=5,
        numeric_trajectory_cache_only=True,rotate_from_untouched_cache_each_time=True,
        zero_path='Run unmodified integration once; copy to cache without altering states',
        splice='Replace only Integrate_Allways call in motion_changed block; retain following state-to-sp/si/so conversion',
        force_equal_fields=['integrator_type','nextra','length','timescale','mass','tolint','dt0','t0','ntneg',
                            'int_M0','int_M1','int_M2','int_SEP_D','int_Gg','int_gammabar','int_betabar'],
        grid_equal_fields=['ninterp','ts','tneg','tpos','tinterp','treference_in_interp'],
        observer_equal_fields=['RA','DEC','RA1','DEC1','distance','distance1','posepoch'],
        runtime_required=['integrator_type=3','nextra=0','x0.size=18','extrashift=0','roemer_second_order=-1',
                          'motion_changed=true for each call','fixed external pulse integers','remove_mean=true'],
        first_zero_residual_bytes_identical=True,native_parameter_maps_match_original=True,
        identity_fields=['index','sat_mjd','frequency_MHz','turn','bat_minus_reference_days','error_us'],
        rotation='Rodrigues about captured baseline (cosRA*cosDEC,sinRA*cosDEC,sinDEC)',
        expected_initial_rotation_max_relative_block_error=1e-12,
        preserve_original_initial_state_and_record_rotation_difference=True,
        recalculate_all_delay_splines=True,observer_vectors_unchanged=True,
        retain_native_phase_and_actual_centering=True,
        legacy_derivative_arrays='No reads/writes in active integration/timing path; guard disabled mode',
        comparison='Full-step odd/even predict held-out half-step with frozen sine/cosine law',
        separate_odd_even_relative_whitened_mismatch_max=.01,
        zero_response_denominator_policy='Fail; no omission',
        compare_with_original_independent_integrations=True,
        original_nuisance_qualification_replaced=False,fit_observations=False,new_physical_constraint=False,
        maximum_workers=1,native_threads=1,compile_timeout_seconds=60,link_timeout_seconds=60,
        evaluation_process_timeout_seconds=300,minimum_free_disk_gib=100,
        minimum_available_memory_gib=8,maximum_cache_bytes=512*1024**2,maximum_output_bytes=128*1024**2,
        no_step_tolerance_compiler_or_threshold_tuning=True,
        failure_policy='Preserve and close this shared-trajectory qualification attempt; no automatic numerical refinement',
        source_hashes={p:digest(ROOT/p) for p in SOURCES})


if __name__=='__main__':
    if OUT.exists():
        raise FileExistsError('Preserve frozen protocol')
    result=protocol()
    OUT.mkdir()
    (OUT/'protocol.json').write_text(json.dumps(result,indent=2)+'\n')
    print(result['status'],len(result['cases']),'cases')
