#!/usr/bin/env python3
"""Pre-fit Doppler check against archived SPICE; not a fitted GR test."""

import argparse
import hashlib
import json
from pathlib import Path
import sys

import numpy as np
from tudatpy.interface import spice
from tudatpy.astro import time_representation as time_rep
from tudatpy.dynamics import environment_setup as env
from tudatpy.estimation import observable_models_setup as models
from tudatpy.estimation import observations, observations_setup as setup

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data/raw/messenger-tracking-pilot"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--product", default="mess_rs_15035_035_odf")
    parser.add_argument("--media", action="store_true")
    parser.add_argument("--compression-ratio", type=int, default=12)
    parser.add_argument("--light-time-trace", action="store_true")
    time_mode = parser.add_mutually_exclusive_group()
    time_mode.add_argument("--ionosphere-boundary-diagnostic", action="store_true")
    time_mode.add_argument("--precise-ionosphere-time", action="store_true")
    args = parser.parse_args()
    if args.light_time_trace and (args.product != "mess_rs_15035_035_odf" or args.compression_ratio != 1 or not args.media):
        raise ValueError("Read-only light-time trace requires February uncompressed media pilot")
    if args.ionosphere_boundary_diagnostic and (not args.media or args.product != "mess_rs_15035_035_odf"):
        raise ValueError("Boundary diagnostic requires February product and --media")
    if args.precise_ionosphere_time and not args.media:
        raise ValueError("Precise ionosphere time requires --media")
    if args.product not in {"mess_rs_15035_035_odf", "mess_rs_15006_006_odf"}:
        raise ValueError("Only verified pilot products supported")
    kernel_root = Path.home() / ".tudat/resource/spice_kernels"
    for name in ("naif0012.tls", "pck00011.tpc", "gm_de431.tpc", "tudat_merged_spk_kernel.bsp"):
        spice.load_kernel(str(kernel_root / name))
    spice.load_kernel(str(ROOT / "data/raw/messenger-kernels/msgr_140501_150429_recon_gsfc_1.bsp"))
    wrapped = setup.observations_wrapper.process_odf_data_single_file(
        str(RAW / "data-odf/2015" / (args.product + ".dat")), "MESSENGER", True)
    observable = models.model_settings.dsn_n_way_averaged_doppler_type
    collection = setup.observations_wrapper.create_odf_observed_observation_collection(
        wrapped, [observable], [time_rep.Time(0, np.nan), time_rep.Time(0, np.nan)])
    count_raw = collection.concatenated_observations.size
    if args.compression_ratio < 1:
        raise ValueError("Compression ratio must be positive")
    if args.compression_ratio > 1:
        collection = setup.observations_wrapper.create_compressed_doppler_collection(collection, args.compression_ratio, 10)
    low, high = collection.time_bounds_time_object
    start, stop = low.to_float() - 3600, high.to_float() + 3600
    print(f"Loaded {count_raw} supported observations; {collection.concatenated_observations.size} compressed", flush=True)
    settings = env.get_default_body_settings(["Earth", "Sun", "Mercury"], "SSB", "J2000")
    settings.get("Earth").shape_settings = env.shape.oblate_spherical_spice()
    settings.get("Earth").rotation_model_settings = env.rotation_model.gcrs_to_itrs(
        env.rotation_model.iau_2006, "J2000")
    settings.get("Earth").gravity_field_settings.associated_reference_frame = "ITRS"
    settings.get("Earth").ground_station_settings = env.ground_station.dsn_stations()
    settings.add_empty_settings("MESSENGER")
    settings.get("MESSENGER").ephemeris_settings = env.ephemeris.interpolated_spice(
        start, stop, 10.0, "Mercury", "J2000")
    bodies = env.create_system_of_bodies(settings)
    setup.observations_wrapper.set_odf_information_in_bodies(wrapped, bodies)
    corrections = [models.light_time_corrections.first_order_relativistic_light_time_correction(["Sun"])]
    precise_table = None
    if args.media:
        corrections.append(models.light_time_corrections.dsn_tabulated_tropospheric_light_time_correction(
            [str(p) for p in sorted((RAW / "calib/tro").glob("*.txt"))]))
        ionosphere_files = sorted((RAW / "calib/ion").glob("*.txt"))
        if args.ionosphere_boundary_diagnostic:
            audit = json.loads((ROOT / "data/index/messenger_media_boundary_audit.json").read_text())
            diagnostic = ROOT / audit["diagnostic_copy"]["path"]
            if hashlib.sha256(diagnostic.read_bytes()).hexdigest() != audit["diagnostic_copy"]["sha256"]:
                raise ValueError("Boundary diagnostic calibration checksum mismatch")
            original = RAW / "calib/ion/mess_rs_2015032_060_dp_ion.txt"
            if original not in ionosphere_files or hashlib.sha256(original.read_bytes()).hexdigest() != audit["ion_sha256"]:
                raise ValueError("Boundary diagnostic original calibration mismatch")
            ionosphere_files = [diagnostic if p.name == "mess_rs_2015032_060_dp_ion.txt" else p for p in ionosphere_files]
        if args.precise_ionosphere_time:
            from messenger_precise_time import load_adapter
            adapter, adapter_build = load_adapter()
            precise_table = adapter.IonosphereTable([str(p) for p in ionosphere_files], ["DSS-15", "DSS-34", "DSS-65"])
            corrections.append(precise_table.settings())
        else:
            corrections.append(models.light_time_corrections.dsn_tabulated_ionospheric_light_time_correction(
                [str(p) for p in ionosphere_files], {236: "MESSENGER"}))
    model_settings = [models.model_settings.dsn_n_way_doppler_averaged(link, corrections)
                      for link in collection.link_definitions_per_observable[observable]]
    simulators = setup.observations_simulation_settings.create_observation_simulators(model_settings, bodies)
    observations.compute_residuals_and_dependent_variables(collection, simulators, bodies)
    residuals = np.asarray(collection.get_concatenated_residuals()).ravel()
    if not residuals.size or not np.all(np.isfinite(residuals)):
        raise ValueError("Invalid predicted observables")
    output = ROOT / "data/derived/messenger_reference_residuals"
    output.mkdir(parents=True, exist_ok=True)
    suffix = args.product + ("_media" if args.media else "_no_media") + f"_c{args.compression_ratio}"
    if args.ionosphere_boundary_diagnostic:
        suffix += "_boundary_diagnostic"
    if args.precise_ionosphere_time:
        suffix += "_precise_time"
    if args.light_time_trace:
        suffix += "_trace"
        build = json.loads((ROOT / "data/index/messenger_doppler_trace_build.json").read_text())
        for name, expected in (("native/messenger_doppler_trace.cpp", build["source_sha256"]),
                               (build["extension_path"], build["extension_sha256"]),
                               (build["kernel_path"], build["kernel_sha256"])):
            if hashlib.sha256((ROOT / name).read_bytes()).hexdigest() != expected:
                raise ValueError("Doppler trace build integrity mismatch")
        sys.path.insert(0, str(ROOT / ".tools/native"))
        import messenger_doppler_trace
        target_indices = {388, 389, 390, 391, 4532, 4533, 4534, 4535}
        traces, offset = [], 0
        for links in collection.sorted_observation_sets.values():
            for sets in links.values():
                for single in sets:
                    for index in range(single.number_of_observables):
                        if offset + index in target_indices:
                            value = messenger_doppler_trace.trace(simulators[0], single, index)
                            value["collection_index"] = offset + index
                            value["tdb_seconds_j2000"] = float(collection.concatenated_times[offset + index])
                            traces.append(value)
                    offset += single.number_of_observables
        if offset != len(residuals) or len(traces) != len(target_indices):
            raise ValueError("Trace observation alignment failed")
        (output / (suffix + "_light_times.json")).write_text(json.dumps({"build": build, "traces": traces}, indent=2) + "\n")
    np.savetxt(output / (suffix + ".csv"), np.column_stack([
        np.array(collection.concatenated_times, dtype=float),
        np.asarray(collection.concatenated_observations).ravel(), residuals,
        np.asarray(collection.concatenated_link_definition_ids).ravel()]),
        delimiter=",", header="tdb_seconds_j2000,observed_hz,residual_hz,link_id", comments="")
    report = {"product": args.product, "media_corrections": args.media, "compression_ratio": args.compression_ratio,
              "ionosphere_boundary_diagnostic": args.ionosphere_boundary_diagnostic,
              "precise_ionosphere_time": args.precise_ionosphere_time,
              "model_script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              "python_executable": sys.executable, "argv": sys.argv,
              "odf_sha256": hashlib.sha256((RAW / "data-odf/2015" / (args.product + ".dat")).read_bytes()).hexdigest(),
              "raw_supported_count": count_raw, "compressed_count": len(residuals),
              "rms_hz": float(np.sqrt(np.mean(residuals**2))), "mean_hz": float(np.mean(residuals)),
              "median_absolute_hz": float(np.median(np.abs(residuals))), "max_absolute_hz": float(np.max(np.abs(residuals))),
              "ignored_odf_types": [str(t) for t in wrapped.ignored_odf_observable_types],
              "limitations": ["No orbit fit", "No antenna phase-center/attitude model", "Approximate default station coordinates",
                              "No solar plasma model", "No station displacement model", "No anomaly significance assigned"],
              "interpretation": "Observation-model debugging against fitted reference trajectory; no new-physics inference."}
    if args.ionosphere_boundary_diagnostic:
        report["limitations"].append("Diagnostic interval extension is not a validated scientific correction")
    if precise_table is not None:
        report["time_adapter_build"] = adapter_build
        report["time_adapter_statistics"] = precise_table.stats()
        report["limitations"].append("Pilot-specific timing adapter, approximate DSN coordinates; not a complete orbit fit")
    if args.media:
        report["ionosphere_inputs_sha256"] = {str(p.relative_to(ROOT)): hashlib.sha256(p.read_bytes()).hexdigest()
                                              for p in ionosphere_files}
    (output / (suffix + ".json")).write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(report, indent=2), flush=True)


if __name__ == "__main__":
    main()
