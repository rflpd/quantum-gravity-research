#!/usr/bin/env python3
"""Record current evidence classes without upgrading legacy results to validation."""

from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import shutil

ROOT = Path(__file__).resolve().parents[1]


def record(name):
    path = ROOT / name
    with path.open("rb") as stream:
        return {"path": name, "bytes": path.stat().st_size, "sha256": hashlib.file_digest(stream, "sha256").hexdigest()}


def main():
    protocol = ROOT / "config/physics_bridge_protocol_v1.json"
    frozen = json.loads(protocol.read_text())
    groups = [
        {"id": "MESSENGER_ODF_TNF", "class": "observation", "role": "development",
         "files": ["data/index/messenger_tracking_pilot_manifest.json", "data/index/messenger_tracking_pilot_decode.json", "data/index/messenger_tnf_pilot_manifest.json"],
         "units_clocks_frames": "ODF frequency Hz; raw epochs UTC seconds since 1950; model uses TDB seconds J2000 and SSB/J2000; TNF phase/count metadata per labels",
         "uncertainty": "Quality flags and TNF noise fields are retained; no validated full measurement covariance",
         "shared_inputs": ["same DSN tracking underlies ODF and TNF", "same spacecraft and station calibrations"]},
        {"id": "MESSENGER_support", "class": "published_model_dependent_estimate", "role": "shared calibration and reconstructed trajectory",
         "files": ["data/index/messenger_ancillary_manifest.json", "data/index/messenger_kernel_verification.json", "data/index/messenger_attitude_verification.json"],
         "units_clocks_frames": "Trajectory m, m/s in local API; native SPICE km, km/s; J2000, TDB. Antenna MET converted with mission SCLK; tabular UTC is ERT",
         "uncertainty": "Antenna-to-trajectory origin, station displacements, plasma and force-model uncertainties not closed",
         "shared_inputs": ["reconstructed SPK is fitted using tracking, not independent gravity evidence"]},
        {"id": "MESSENGER_residuals", "class": "local_model_prediction", "role": "development diagnostic",
         "files": ["data/derived/messenger_reference_residuals/precise_time_comparison.json"],
         "units_clocks_frames": "Residual Hz against reconstructed SPK, TDB seconds J2000",
         "uncertainty": "Not an orbit fit; artifact corrections are not gravity measurements", "shared_inputs": ["MESSENGER_ODF_TNF", "MESSENGER_support"]},
        {"id": "GW250114_strain", "class": "observation", "role": "development",
         "files": ["data/index/gw250114_pilot_manifest.json", "data/index/gw250114_native_rate_manifest.json"],
         "units_clocks_frames": "Dimensionless calibrated H1/L1 strain at GPS seconds; 4/16 kHz are versions of the SAME observations",
         "uncertainty": "Colored detector noise; calibration uncertainty and CW injections must be handled explicitly",
         "shared_inputs": ["identical event across sample rates and all repeated fits"]},
        {"id": "GW250114_published_posteriors", "class": "published_model_dependent_estimate", "role": "reference benchmark, NOT independent confirmation",
         "files": ["data/index/physics_bridge_reference_manifest.json", "data/derived/gw250114-pilot/inspection.json"],
         "units_clocks_frames": "Detector-frame redshifted solar masses; spin dimensionless; observed mode Hz and decay seconds",
         "uncertainty": "Posterior uncertainty conditional on supplied likelihood, priors and GR; source mass != detector mass",
         "shared_inputs": ["GW250114_strain", "full-signal posterior assumes GR"]},
        {"id": "GW250114_local_fits", "class": "local_model_prediction", "role": "model-dependent development inference",
         "files": ["data/derived/gw250114-ringdown/development_v1_comparison/comparison.json", "data/index/gw250114_reference_noise_audit.json"],
         "units_clocks_frames": "Detector-frame solar masses, dimensionless spin, Hz and ms; derived by fitting real strain under the Kerr/noise model",
         "uncertainty": "Saved posterior intervals and sampling diagnostics; preprocessing and other systematic errors not closed",
         "shared_inputs": ["GW250114_strain", "reference sky/timing choices", "repeated seeds are computation checks, not independent events"]},
        {"id": "ringdown_forecast", "class": "synthetic_control", "role": "unblinded numerical demonstration",
         "files": ["data/derived/black_hole_ringdown_forecast/summary.json"],
         "units_clocks_frames": "Hz and seconds for arbitrary independent synthetic mode errors",
         "uncertainty": "Assumed errors, not calibrated strain sensitivity", "shared_inputs": ["Kerr qnm equations"]}]
    for group in groups:
        group["files"] = [record(name) for name in group["files"]]
    named = {item["path"] for group in groups for item in group["files"]}
    legacy = [record(str(path.relative_to(ROOT))) for path in sorted((ROOT / "data/index").iterdir())
              if path.is_file() and str(path.relative_to(ROOT)) not in named and not path.name.startswith("physics_bridge_evidence_")]
    report = {"created_utc": datetime.now(timezone.utc).isoformat(), "protocol": record(str(protocol.relative_to(ROOT))),
              "evidence_groups": groups, "other_index_files": legacy,
              "other_index_policy": "Manifest inventory only, NOT a scientific revalidation. Legacy JWST, cosmology and equation-sandbox outputs are development/quarantined pending individual provenance review. Synthetic Mercury benchmarks are not measurements.",
              "free_disk_bytes": shutil.disk_usage(ROOT).free, "script": record(str(Path(__file__).relative_to(ROOT)))}
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
    output = ROOT / "data/index" / f"physics_bridge_evidence_{stamp}.json"
    output.write_text(json.dumps(report, indent=2) + "\n")
    register = ROOT / "data/index/physics_bridge_validation_register_v1.json"
    if not register.exists():
        register.write_text(json.dumps({"protocol": report["protocol"], "selection_rules": frozen["validation_selection"],
            "selected_observations": [], "selection_status": "Not yet run: baseline and sensitivity gates remain open",
            "independence_note": "No new validation observations have been fitted; existing pilots are development only"}, indent=2) + "\n")
    print(json.dumps({"evidence_manifest": str(output.relative_to(ROOT)), "validation_register": str(register.relative_to(ROOT)),
                      "classified_groups": len(groups), "other_index_files": len(legacy)}, indent=2))


if __name__ == "__main__":
    main()
