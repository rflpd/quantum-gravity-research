#!/usr/bin/env python3
"""Bounded four-mode matter-exchange calibration audit, not a gravity fit."""

import argparse
from datetime import datetime, timezone
import fcntl
import hashlib
import itertools
import json
import math
import os
from pathlib import Path
import resource
import shutil
import signal
import sys
import time

for key in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS",
            "NUMEXPR_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ[key] = "1"

import numpy as np
import scipy
from scipy.linalg import expm

ROOT = Path(__file__).resolve().parents[1]
CONFIG = ROOT / "config/discovery_mediation_calibration_v1.json"
CONFIG_HASH = "8983271056c0dc76bb87fd93c8d79e7af0ce50a7313f6902bf3246ab4abb487b"
DERIVATION = ROOT / "docs/quantum_mediation_calibration_derivation_20260917.md"
DERIVATION_HASH = "0b07c3f513d75f5b3770c50da53427b6b75b821155b3e6b9a96c0b49cd7fbd10"
OUTPUT = ROOT / "data/derived/discovery-mediation-v1"
BASIS = tuple(n for n in itertools.product(range(3), repeat=4) if sum(n) == 2)
BASIS_INDEX = {n: i for i, n in enumerate(BASIS)}
INITIAL = np.eye(10, dtype=complex)[:, BASIS_INDEX[(1, 0, 1, 0)]]
SUCCESS = [BASIS_INDEX[tuple(int(k == a or k == b) for k in range(4))]
           for a in (0, 1) for b in (2, 3)]


def digest(payload):
    return hashlib.sha256(payload).hexdigest()


def write_json(path, value):
    with Path(path).open("w") as stream:
        json.dump(value, stream, indent=2, allow_nan=False)
        stream.write("\n")


def load_configuration():
    if digest(CONFIG.read_bytes()) != CONFIG_HASH:
        raise ValueError("Frozen execution configuration changed")
    if digest(DERIVATION.read_bytes()) != DERIVATION_HASH:
        raise ValueError("Pre-run derivation changed; append results separately")
    config = json.loads(CONFIG.read_text())
    for name, expected in config["dependencies"].items():
        if digest((ROOT / name).read_bytes()) != expected:
            raise ValueError(f"Frozen dependency changed: {name}")
    return config


def probabilities(left, right):
    if (isinstance(left, (bool, np.bool_)) or isinstance(right, (bool, np.bool_))
            or not np.isfinite([left, right]).all()
            or not 0 <= left <= 1 or not 0 <= right <= 1):
        raise ValueError("Transfer probabilities must be finite and in [0,1]")
    return float(left), float(right)


def fidelity_bound(left, right):
    left, right = probabilities(left, right)
    direct, exchange = (1-left)*(1-right), left*right
    if direct + exchange == 0:
        raise ValueError("No successful event possible at these transfers")
    return .5 + math.sqrt(direct*exchange)/(direct+exchange)


def interval_bound(left_upper, right_upper):
    left, right = probabilities(left_upper, right_upper)
    return fidelity_bound(left, right) if max(left, right) <= .5 else 1.


def critical_symmetric_transfer(excess):
    if not np.isfinite(excess) or not 0 < excess < .5:
        raise ValueError("Fidelity excess must be strictly between 0 and 1/2")
    return (1-math.sqrt((1-2*excess)/(1+2*excess)))/2


def checked_generator(h):
    h = np.asarray(h, dtype=complex)
    if (h.shape != (4, 4) or not np.isfinite(h).all()
            or not np.allclose(h, h.conj().T, atol=1e-13, rtol=0)):
        raise ValueError("Expected finite Hermitian four-mode generator")
    return h


def fock_generator(h):
    h = checked_generator(h)
    result = np.zeros((10, 10), dtype=complex)
    for column, state in enumerate(BASIS):
        for j in range(4):
            if not state[j]:
                continue
            for i in range(4):
                target = list(state)
                coefficient = math.sqrt(target[j])
                target[j] -= 1
                coefficient *= math.sqrt(target[i]+1)
                target[i] += 1
                result[BASIS_INDEX[tuple(target)], column] += h[i, j]*coefficient
    return result


def induced_state(unitary):
    unitary = np.asarray(unitary, dtype=complex)
    if (unitary.shape != (4, 4) or not np.isfinite(unitary).all()
            or not np.allclose(unitary.conj().T @ unitary, np.eye(4), atol=1e-11, rtol=0)):
        raise ValueError("Expected a unitary four-mode propagator")
    x, y = unitary[:, 0], unitary[:, 2]
    state = np.zeros(10, dtype=complex)
    for k, occupation in enumerate(BASIS):
        occupied = [i for i, n in enumerate(occupation) for _ in range(n)]
        i, j = occupied
        state[k] = math.sqrt(2)*x[i]*y[i] if i == j else x[i]*y[j]+x[j]*y[i]
    return state


def evolve(generators):
    u, state = np.eye(4, dtype=complex), INITIAL.copy()
    for generator in generators:
        h = checked_generator(generator)
        u = expm(-1j*h) @ u
        state = expm(-1j*fock_generator(h)) @ state
    return u, state


def rotation_generators(left, right, phase=0.):
    left, right = probabilities(left, right)
    if not np.isfinite(phase):
        raise ValueError("Nonfinite output phase")
    h = np.zeros((4, 4), dtype=complex)
    for source, target, angle in ((0, 3, math.asin(math.sqrt(left))),
                                  (2, 1, math.asin(math.sqrt(right)))):
        h[target, source], h[source, target] = 1j*angle, -1j*angle
    readout = np.zeros((4, 4), dtype=complex)
    readout[1, 1] = phase
    return np.array([h, readout])


def cases(config):
    specs, items = config["cases"], []

    def add(kind, generators, **metadata):
        items.append(({"id": f"case{len(items):04d}", "kind": kind, **metadata}, generators))

    for left, right in itertools.product(specs["saturating_leakages"], repeat=2):
        if [left, right] in specs["exclude_zero_success_rotation_pairs"]:
            continue
        for phase_pi in specs["phase_multiples_of_pi"]:
            add("saturating_rotation", rotation_generators(left, right, phase_pi*np.pi),
                declared_left=left, declared_right=right, phase_pi=phase_pi)
    for kind, seeds in (("local", specs["local_seeds"]),
                        ("general", specs["general_seeds"]),
                        ("low_transfer", specs["low_transfer_seeds"])):
        for seed in seeds:
            rng = np.random.Generator(np.random.PCG64(seed))
            generators = []
            for _ in range(2):
                raw = rng.normal(size=(4, 4)) + 1j*rng.normal(size=(4, 4))
                h = (raw + raw.conj().T)/2
                h *= specs["general_segment_norm"]/np.linalg.norm(h, 2)
                factor = 0. if kind == "local" else specs["low_transfer_cross_block_factor"] if kind == "low_transfer" else 1.
                h[:2, 2:] *= factor
                h[2:, :2] *= factor
                generators.append(h)
            add(kind, np.array(generators), seed=seed)
    for angle in specs["same_path_rotation_angles"]:
        h = np.zeros((4, 4), dtype=complex)
        h[0, 2] = h[2, 0] = angle
        add("same_path_interference", np.array([h, np.zeros_like(h)]), angle=angle)
    for delta in specs["rare_success_delta"]:
        for phase_pi in specs["phase_multiples_of_pi"]:
            add("rare_success", rotation_generators(delta, 1-delta, phase_pi*np.pi),
                declared_left=delta, declared_right=1-delta, phase_pi=phase_pi)
    if len(items) != specs["quadratic_cases_expected"]:
        raise ValueError("Case count differs from frozen design")
    return items


def evaluate_case(metadata, generators, config):
    gates = config["gates"]
    u, fock = evolve(generators)
    induced = induced_state(u)
    matrix = induced[SUCCESS].reshape(2, 2)
    x, y = u[:, 0], u[:, 2]
    a, c, b, d = x[:2], x[2:], y[:2], y[2:]
    left = float(np.clip(np.vdot(c, c).real, 0, 1))
    right = float(np.clip(np.vdot(b, b).real, 0, 1))
    overlap = float(abs(np.vdot(a, b))**2)
    p = float(np.vdot(matrix, matrix).real)
    direct, exchange = (1-left)*(1-right), left*right
    determinant = float(abs(np.linalg.det(matrix)))
    gram = ((1-left)*right-overlap, left*(1-right)-overlap)
    if min(gram) < -gates["scalar_identity_tolerance"]:
        raise ArithmeticError("Invalid Gram determinant")
    errors = {
        "unitarity": float(np.max(abs(u.conj().T @ u-np.eye(4)))),
        "normalization": float(max(abs(np.vdot(induced, induced)-1), abs(np.vdot(fock, fock)-1))),
        "full_state": float(np.max(abs(induced-fock))),
        "probability_identity": abs(p-(direct+exchange-2*overlap)),
        "determinant_identity": abs(determinant-math.sqrt(max(0., gram[0])*max(0., gram[1]))),
        "orthogonality": float(abs(np.vdot(a, b)+np.vdot(c, d))),
    }
    passed = all(value <= gates["scalar_identity_tolerance"] for value in errors.values())
    passed = passed and errors["full_state"] <= gates["absolute_amplitude_tolerance"]
    row = {**metadata, "left_transfer": left, "right_transfer": right,
           "success_probability": p, "overlap_squared": overlap,
           "fidelity": None, "bound": None, "concurrence": None,
           "conditional_state_error": None, "conditional_tolerance": None,
           "phase_formula_error": None, "local_entanglement_error": None,
           "errors": errors, "pass": bool(passed)}
    if p > gates["zero_success_probability_threshold"]:
        fidelity = float(abs(np.trace(matrix))**2/(2*p))
        bound = fidelity_bound(left, right)
        concurrence = 2*determinant/p
        conditional_error = float(np.max(abs(matrix.reshape(4)/math.sqrt(p)
            - fock[SUCCESS]/np.linalg.norm(fock[SUCCESS]))))
        conditional_tolerance = 2*gates["absolute_amplitude_tolerance"]/math.sqrt(p)
        row.update(fidelity=fidelity, bound=bound, concurrence=concurrence,
                   conditional_state_error=conditional_error, conditional_tolerance=conditional_tolerance)
        row["pass"] &= (fidelity <= bound+gates["bound_tolerance"]
            and fidelity <= .5+.5*concurrence+gates["bound_tolerance"]
            and conditional_error <= conditional_tolerance)
        if metadata["kind"] in ("saturating_rotation", "rare_success"):
            expected = .5+(fidelity_bound(metadata["declared_left"], metadata["declared_right"])-.5)*math.cos(metadata["phase_pi"]*math.pi)
            row["phase_formula_error"] = abs(fidelity-expected)
            row["pass"] &= row["phase_formula_error"] <= gates["bound_tolerance"]
        if metadata["kind"] == "local":
            row["local_entanglement_error"] = concurrence
            row["pass"] &= concurrence <= gates["bound_tolerance"]
    return row, u, fock, induced


def two_body_control():
    hadamard = np.array([[1., 1.], [1., -1.]])/math.sqrt(2)
    local_h = np.pi/2*(np.eye(2)-hadamard)
    prep = np.zeros((4, 4), dtype=complex)
    prep[:2, :2] = prep[2:, 2:] = local_h
    readout = np.zeros_like(prep)
    readout[2:, 2:] = local_h
    prepared = expm(-1j*fock_generator(prep)) @ INITIAL
    interaction = np.diag([n[1]*n[3]*np.pi for n in BASIS])
    state = expm(-1j*fock_generator(readout)) @ expm(-1j*interaction) @ prepared
    logical = state[SUCCESS]
    success = float(np.vdot(logical, logical).real)
    fidelity = float(abs(logical[0]+logical[3])**2/(2*success))
    single_particle = expm(-1j*readout) @ expm(-1j*prep)
    transfer = float(max(np.sum(abs(single_particle[2:, 0])**2), np.sum(abs(single_particle[:2, 2])**2)))
    return {"scope": "OUT_OF_DOMAIN: quartic n_A1*n_B1, not quadratic dynamics",
            "success_probability": success, "fidelity": fidelity,
            "single_particle_cross_transfer": transfer,
            "quadratic_ceiling_inapplicable": .5,
            "pass": abs(fidelity-1) < 2e-10 and abs(success-1) < 2e-10 and transfer < 2e-10}


def directory_bytes(root):
    return sum(p.stat().st_size for p in Path(root).rglob("*") if p.is_file())


def previous_seconds(root):
    total = 0.
    for path in sorted(Path(root).glob("run_*/summary.json")):
        item = json.loads(path.read_text())
        charge = item["allocated_seconds"] if item["status"] == "RUNNING" else item["experiment_wall_seconds"]
        if not math.isfinite(charge) or charge < 0:
            raise ValueError("Invalid prior run accounting")
        total += charge
    return total


def resource_guard(config):
    resources = config["resources"]
    if directory_bytes(OUTPUT) > resources["output_bytes_max"]:
        raise RuntimeError("Output cap reached; preserve existing files")
    if shutil.disk_usage(ROOT).free < resources["free_disk_bytes_min"]:
        raise RuntimeError("Free disk reserve reached")


def experiment(config, out):
    rows, propagators, fock_states, induced_states, generators = [], [], [], [], []
    for metadata, h in cases(config):
        row, u, fock, induced = evaluate_case(metadata, h, config)
        rows.append(row)
        propagators.append(u)
        fock_states.append(fock)
        induced_states.append(induced)
        generators.append(h)
    write_json(out / "metrics.json", rows)
    np.savez_compressed(out / "states.npz", ids=np.array([r["id"] for r in rows]),
        generators=np.array(generators), propagators=np.array(propagators),
        fock_states=np.array(fock_states), induced_states=np.array(induced_states),
        basis=np.array(BASIS), success_indices=np.array(SUCCESS))
    phase_checks = []
    for index, row in enumerate(rows):
        if row["kind"] not in ("saturating_rotation", "rare_success") or row["phase_pi"] != 0:
            continue
        others = [j for j, item in enumerate(rows) if item["kind"] == row["kind"]
                  and item["declared_left"] == row["declared_left"]
                  and item["declared_right"] == row["declared_right"]]
        population_error = max(float(np.max(abs(abs(propagators[j])**2-abs(propagators[index])**2))) for j in others)
        success_error = max(abs(rows[j]["success_probability"]-row["success_probability"]) for j in others)
        phase_checks.append({"base_id": row["id"], "population_error": population_error,
                             "success_error": success_error,
                             "pass": max(population_error, success_error) <= config["gates"]["scalar_identity_tolerance"]})
    intervals = []
    for cap in config["cases"]["interval_upper_caps"]:
        bound = interval_bound(cap, cap)
        covered = [r for r in rows if r["fidelity"] is not None and max(r["left_transfer"], r["right_transfer"]) <= cap]
        intervals.append({"upper_cap": cap, "fidelity_ceiling": bound, "covered_cases": len(covered),
            "pass": all(r["fidelity"] <= bound+config["gates"]["bound_tolerance"] for r in covered)})
    thresholds = [{"fidelity_excess": d, "symmetric_transfer_threshold": critical_symmetric_transfer(d)}
                  for d in config["cases"]["target_fidelity_excesses"]]
    external = two_body_control()
    checks = {"phase_ambiguity": phase_checks, "interval_bounds": intervals,
              "measurement_thresholds": thresholds, "out_of_domain": external}
    write_json(out / "controls.json", checks)
    resource_guard(config)
    if not (all(r["pass"] for r in rows) and all(r["pass"] for r in phase_checks)
            and all(r["pass"] for r in intervals) and external["pass"]):
        raise ArithmeticError("Verification gate failed; all outputs preserved")
    valid = [r for r in rows if r["fidelity"] is not None]
    return {"quadratic_cases": len(rows), "conditional_cases": len(valid),
            "zero_success_cases": len(rows)-len(valid), "phase_calibration_groups": len(phase_checks),
            "out_of_domain_controls": 1, "all_gates_pass": True,
            "maximum_full_state_error": max(r["errors"]["full_state"] for r in rows),
            "maximum_conditional_state_error": max(r["conditional_state_error"] for r in valid),
            "maximum_bound_excess": max(r["fidelity"]-r["bound"] for r in valid),
            "minimum_positive_success_probability": min(r["success_probability"] for r in valid)}


def verify_bundle(directory, config):
    directory = Path(directory).resolve()
    manifest = json.loads((directory / "MANIFEST.json").read_text())
    for name, expected in manifest.items():
        path = directory / name
        if Path(name).name != name or path.is_symlink():
            raise ValueError("Manifest must contain regular local files")
        payload = path.read_bytes()
        if len(payload) != expected["bytes"] or digest(payload) != expected["sha256"]:
            raise ValueError(f"Artifact checksum mismatch: {name}")
    required = {"execution_config.json", "implementation.py", "derivation.md", "metrics.json", "states.npz", "controls.json", "summary.json"}
    if set(manifest) != required:
        raise ValueError("Missing or unexpected science artifact")
    summary = json.loads((directory / "summary.json").read_text())
    if summary["status"] != "COMPLETE_RESTRICTED_MODEL_CHECKS":
        raise ValueError("Science bundle was not completed")
    if digest((directory / "execution_config.json").read_bytes()) != CONFIG_HASH:
        raise ValueError("Bundle uses a different frozen configuration")
    if digest((directory / "derivation.md").read_bytes()) != DERIVATION_HASH:
        raise ValueError("Bundle derivation differs from frozen pre-run derivation")
    rows = json.loads((directory / "metrics.json").read_text())
    expected_cases = cases(config)
    if len(rows) != len(expected_cases):
        raise ValueError("Incomplete case coverage")
    differences = []
    scored = 0
    with np.load(directory / "states.npz", allow_pickle=False) as arrays:
        if not np.array_equal(arrays["basis"], BASIS) or not np.array_equal(arrays["success_indices"], SUCCESS):
            raise ValueError("Fock-basis convention changed")
        for i, (row, (metadata, h)) in enumerate(zip(rows, expected_cases)):
            if (any(row[k] != v for k, v in metadata.items()) or row["id"] != arrays["ids"][i]
                    or not np.array_equal(h, arrays["generators"][i])):
                raise ValueError("Stored case differs from frozen design")
            u, state = evolve(h)
            if (np.max(abs(u-arrays["propagators"][i])) > 2e-12
                    or np.max(abs(state-arrays["fock_states"][i])) > 2e-12
                    or np.max(abs(state-arrays["induced_states"][i])) > 2e-12):
                raise ValueError("Saved propagation does not reproduce")
            logical = state[SUCCESS]
            probability = float(np.vdot(logical, logical).real)
            differences.append(abs(probability-row["success_probability"]))
            scored += 1
            if probability <= config["gates"]["zero_success_probability_threshold"]:
                if row["fidelity"] is not None:
                    raise ValueError("Undefined conditional fidelity was scored")
                continue
            rho = np.outer(logical, logical.conj())/probability
            bell = np.array([1., 0., 0., 1.])/math.sqrt(2)
            fidelity = float(np.vdot(bell, rho @ bell).real)
            # Schmidt singular values give a check independent of the coefficient determinant.
            singular = np.linalg.svd(logical.reshape(2, 2)/math.sqrt(probability), compute_uv=False)
            concurrence = float(2*np.prod(singular))
            differences.extend((abs(fidelity-row["fidelity"]), abs(concurrence-row["concurrence"])))
            scored += 2
    maximum = max(differences)
    if maximum > config["gates"]["artifact_scalar_tolerance"]:
        raise ArithmeticError("Independent artifact scores disagree")
    return {"verified_manifest_members": len(manifest), "verified_cases": len(rows),
            "independently_recomputed_scores": scored, "maximum_scalar_discrepancy": maximum,
            "verified_source": str(directory), "source_manifest_sha256": digest((directory / "MANIFEST.json").read_bytes())}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--run", action="store_true")
    mode.add_argument("--verify-run", type=Path)
    args = parser.parse_args()
    config = load_configuration()
    if not args.run and args.verify_run is None:
        print("Frozen configuration, derivation and six source/parent dependencies verified; no science executed.")
        return
    resources = config["resources"]
    OUTPUT.mkdir(parents=True, exist_ok=True)
    with (OUTPUT / ".execution.lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        previous = previous_seconds(OUTPUT)
        remaining = resources["numerical_wall_seconds_max"]-previous
        if remaining <= 0:
            raise RuntimeError("Aggregate numerical allocation exhausted")
        if shutil.disk_usage(ROOT).free-resources["output_bytes_max"] < resources["free_disk_bytes_min"]:
            raise RuntimeError("Output reservation would breach disk reserve")
        resource_guard(config)
        created = datetime.now(timezone.utc)
        out = OUTPUT / f"run_{created.strftime('%Y%m%dT%H%M%S%fZ')}"
        out.mkdir()
        report = {"status": "RUNNING", "created_utc": created.isoformat(),
                  "role": "artifact_verification" if args.verify_run else "restricted_model_checks",
                  "allocated_seconds": remaining, "previous_experiment_seconds": previous,
                  "configuration_sha256": CONFIG_HASH, "derivation_sha256": DERIVATION_HASH,
                  "implementation_sha256": digest(Path(__file__).read_bytes()),
                  "python_version": sys.version, "numpy_version": np.__version__, "scipy_version": scipy.__version__,
                  "workers": 1, "inner_threads": 1,
                  "interpretation": "Restricted exact matter-only theorem check; novelty unresolved; not an observation or quantum gravity"}
        for source, name in ((CONFIG, "execution_config.json"), (DERIVATION, "derivation.md"), (Path(__file__), "implementation.py")):
            with (out / name).open("xb") as stream:
                stream.write(source.read_bytes())
        write_json(out / "summary.json", report)
        _, hard = resource.getrlimit(resource.RLIMIT_AS)
        cap = resources["working_memory_bytes_max"]
        if hard != resource.RLIM_INFINITY:
            cap = min(cap, hard)
        resource.setrlimit(resource.RLIMIT_AS, (cap, hard))

        def alarm_handler(signum, frame):
            raise TimeoutError("Aggregate numerical allocation reached")

        signal.signal(signal.SIGALRM, alarm_handler)
        started = time.monotonic()
        signal.setitimer(signal.ITIMER_REAL, remaining)
        failure = None
        try:
            if args.verify_run:
                report.update(verify_bundle(args.verify_run, config))
                report["status"] = "COMPLETE_ARTIFACT_VERIFICATION"
                write_json(out / "verification.json", {k: v for k, v in report.items() if k.startswith("verified_") or k.startswith("maximum_") or k.startswith("independently_")})
            else:
                report.update(experiment(config, out))
                report["status"] = "COMPLETE_RESTRICTED_MODEL_CHECKS"
            resource_guard(config)
        except Exception as error:
            failure = error
            report["status"] = "FAILED_PRESERVED"
            report["failure"] = f"{type(error).__name__}: {error}"
        finally:
            signal.setitimer(signal.ITIMER_REAL, 0)
            report["experiment_wall_seconds"] = time.monotonic()-started
            report["aggregate_experiment_seconds"] = previous+report["experiment_wall_seconds"]
            report["peak_rss_bytes"] = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss*1024
            report["address_space_limit_bytes"] = cap
            report["free_disk_bytes_after"] = shutil.disk_usage(ROOT).free
            report["budget_pass"] = (report["aggregate_experiment_seconds"] <= resources["numerical_wall_seconds_max"]
                and report["peak_rss_bytes"] <= cap and report["free_disk_bytes_after"] >= resources["free_disk_bytes_min"])
            write_json(out / "summary.json", report)
            manifest = {path.name: {"bytes": path.stat().st_size, "sha256": digest(path.read_bytes())}
                        for path in sorted(out.iterdir()) if path.is_file()}
            write_json(out / "MANIFEST.json", manifest)
            output_bytes = directory_bytes(OUTPUT)
            print(json.dumps({"output": str(out), "status": report["status"],
                "experiment_wall_seconds": report["experiment_wall_seconds"],
                "aggregate_experiment_seconds": report["aggregate_experiment_seconds"],
                "peak_rss_bytes": report["peak_rss_bytes"], "aggregate_output_bytes": output_bytes,
                "budget_pass": report["budget_pass"] and output_bytes <= resources["output_bytes_max"]}, indent=2), flush=True)
        if failure:
            raise failure
        if not report["budget_pass"] or output_bytes > resources["output_bytes_max"]:
            raise RuntimeError("Resource accounting failed")


if __name__ == "__main__":
    main()
