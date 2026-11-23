"""Freeze nuisance mapping and a bounded derivative protocol before execution."""
import json
import shlex
import tarfile
from pulsar_sep_stage import ROOT, WORK, digest

OUT = ROOT / 'data/derived/pulsar-sep-nuisance-protocol-v1'


def fitted_rows(text):
    result = []
    seen = set()
    for line in text.splitlines():
        tokens = shlex.split(line, comments=True)
        if len(tokens) == 4 and tokens[3] == '1':
            if tokens[0] in seen:
                raise ValueError('Duplicate fitted name')
            seen.add(tokens[0])
            result.append(dict(name=tokens[0], serialized_value=tokens[1], native_scale=tokens[2]))
    return result


def protocol():
    rows = fitted_rows((WORK / 'model.par').read_text())
    if len(rows) != 27 or any(r['name'].startswith('SEP_') for r in rows):
        raise ValueError('Unexpected fitted nuisance set')
    return dict(status='FROZEN_NOT_EXECUTED', parameters=rows,
                native_shift_interface='Fittriple::Set_fitted_parameter_relativeshifts',
                native_mapping_must_be_captured_and_matched=True,
                scale_is_internal_not_serialized_value_units=True,
                relative_steps=[1.0, 0.5], signs=[-1, 1], evaluations=109,
                evaluation_count_includes_one_zero_control=True,
                maximum_workers=32, native_threads_per_worker=1,
                minimum_available_memory_gib=8, minimum_free_disk_gib=100,
                total_wall_budget_seconds=1800, per_case_timeout_seconds=180,
                output_budget_gib=1, fixed_pulse_counts=True, keep_remove_mean=True,
                require_zero_residual_bytes_identical=True,
                identity_guards=['index', 'sat_mjd', 'frequency_MHz', 'turn', 'error_us'],
                bat_change_policy='Record legitimate astrometric BAT changes; require finite values, not equality',
                differentiation='D_h=(r(+h)-r(-h))/(2h); h is fraction of native parameter scale',
                derivative_agreement_max_relative_norm=0.01,
                even_to_odd_max_norm_ratio=0.01,
                small_step_odd_minimum_whitened_norm=0.01,
                thresholds_are_screening_heuristics_not_error_bounds=True,
                failed_column_policy='Do not silently omit or tune; no full-nuisance interpretation if any column unqualified',
                projection='Whiten by errors; column-normalize; SVD; report raw singular spectrum and numerical rank',
                svd_relative_rank_threshold=1e-10,
                rank_sensitivity_thresholds=[1e-8, 1e-12],
                rank_sensitivity_policy='Report all three, never select the most favorable result',
                response_to_project='Previously frozen odd SEP secant at +/-1e-6, not a certified infinitesimal derivative',
                fit_data_or_mismatch=False, new_physical_constraint=False,
                historical_reproduction_still_failed=True)


def main():
    if OUT.exists():
        raise FileExistsError('Preserve preregistration')
    result = protocol()
    OUT.mkdir()
    archive = ROOT / 'data/raw/pulsar-sep-model-v1/nutimo.tar.bz2'
    if digest(archive) != 'b6bb9ea07292763ce6fe0ad10b54189f986c5e6fe3d5b0b32ea5272d3cf32c61':
        raise ValueError('Source archive changed')
    with tarfile.open(archive) as source:
        (OUT / 'released-Compute_gradients.cpp').write_bytes(source.extractfile('nutimo/src/Compute_gradients.cpp').read())
    files = [WORK / 'model.par', OUT / 'released-Compute_gradients.cpp'] + [ROOT / '.tools/pulsar-nutimo-v1' / n for n in ('Parameters.cpp', 'Fittriple-init.cpp', 'Fittriple-compute.cpp')]
    result['source_hashes'] = {str(p.relative_to(ROOT)): digest(p) for p in files}
    with (OUT / 'protocol.json').open('x') as stream:
        json.dump(result, stream, indent=2)
        stream.write('\n')
    print('FROZEN_NOT_EXECUTED: 27 nuisance parameters; 109 evaluations including zero control')


if __name__ == '__main__':
    main()
