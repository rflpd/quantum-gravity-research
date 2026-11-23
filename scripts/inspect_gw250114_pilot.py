#!/usr/bin/env python3
"""Audit strain flags and predict Kerr modes conditional on published GR samples."""

import hashlib
import json
from pathlib import Path

import h5py
import numpy as np
from scipy.interpolate import PchipInterpolator
from black_hole_ringdown_forecast import SOLAR_TIME

ROOT = Path(__file__).resolve().parents[1]


def main():
    manifest_path = ROOT / "data/index/gw250114_pilot_manifest.json"
    manifest = json.loads(manifest_path.read_text())
    output = {"event": manifest["event"], "strain_quality": [], "inputs_sha256": {}}
    for item in manifest["products"]:
        path = ROOT / item["path"]
        with path.open("rb") as stream:
            digest = hashlib.file_digest(stream, "sha256").hexdigest()
        if digest != item["sha256"]:
            raise ValueError("Pilot file differs from download manifest")
        output["inputs_sha256"][item["path"]] = digest
        with h5py.File(path) as file:
            if item["kind"] == "strain":
                entry = {"detector": item["detector"], "nonfinite_samples_in_file": item["nonfinite_samples"],
                         "window_gps_seconds": [manifest["peak_gps_seconds"] - 8, manifest["peak_gps_seconds"] + 8]}
                for category, group, mask_name, short_names in (
                    ("quality", "quality/simple", "DQmask", "DQShortnames"),
                    ("injections", "quality/injections", "Injmask", "InjShortnames")):
                    mask = file[f"{group}/{mask_name}"]
                    origin, spacing = float(mask.attrs["Xstart"]), float(mask.attrs["Xspacing"])
                    first = int(np.floor((entry["window_gps_seconds"][0] - origin) / spacing))
                    stop = int(np.ceil((entry["window_gps_seconds"][1] - origin) / spacing))
                    if first < 0 or stop > len(mask):
                        raise ValueError("Quality window outside coverage")
                    values = mask[first:stop]
                    names = [name.decode() for name in file[f"{group}/{short_names}"][:]]
                    entry[category] = {name: bool(np.all((values & (1 << bit)) != 0)) for bit, name in enumerate(names)}
                strain = file["strain/Strain"]
                fs = item["sampling_rate"]
                bad_per_second = np.array([np.count_nonzero(~np.isfinite(strain[i * fs:(i + 1) * fs]))
                                           for i in range(item["duration"])])
                data_names = [name.decode() for name in file["quality/simple/DQShortnames"][:]]
                data_available = (file["quality/simple/DQmask"][:] & (1 << data_names.index("DATA"))) != 0
                entry["seconds_flagged_DATA_in_file"] = int(np.count_nonzero(data_available))
                entry["nonfinite_samples_flagged_DATA"] = int(np.sum(bad_per_second[data_available]))
                first = int(np.floor((entry["window_gps_seconds"][0] - item["GPSstart"]) * fs))
                stop = int(np.ceil((entry["window_gps_seconds"][1] - item["GPSstart"]) * fs))
                entry["nonfinite_samples_in_event_window"] = int(np.count_nonzero(~np.isfinite(strain[first:stop])))
                if entry["nonfinite_samples_flagged_DATA"] or entry["nonfinite_samples_in_event_window"]:
                    raise ValueError("Nonfinite strain inside available data or pilot event window")
                output["strain_quality"].append(entry)
            else:
                posterior_path = "bilby-NRSur7dq4_prod-reweighted/posterior_samples"
                samples = file[posterior_path][:]
                mass, spin = samples["final_mass"], samples["final_spin"]
                for values in (mass, spin, samples["final_mass_source"], samples["redshift"]):
                    if not np.all(np.isfinite(values)):
                        raise ValueError("Nonfinite posterior")
                np.testing.assert_allclose(mass, samples["final_mass_source"] * (1 + samples["redshift"]), rtol=1e-8)
                if np.any(mass <= 0) or np.any(spin < 0) or np.any(spin > .99):
                    raise ValueError("Posterior outside reviewed Kerr table")
                grid_path = ROOT / "data/derived/black_hole_ringdown_forecast/qnm_dimensionless_grid.npz"
                output["inputs_sha256"][str(grid_path.relative_to(ROOT))] = hashlib.sha256(grid_path.read_bytes()).hexdigest()
                with np.load(grid_path) as grid:
                    omega = PchipInterpolator(grid["spin"], grid["omega"], extrapolate=False)(spin)
                frequency = omega[:, ::2] / (2 * np.pi * mass[:, None] * SOLAR_TIME)
                damping = -mass[:, None] * SOLAR_TIME / omega[:, 1::2]
                fields = {"detector_final_mass_solar": mass, "source_final_mass_solar": samples["final_mass_source"],
                          "final_spin": spin, "predicted_f220_hz": frequency[:, 0], "predicted_tau220_s": damping[:, 0],
                          "predicted_f330_hz": frequency[:, 1], "predicted_tau330_s": damping[:, 1]}
                output["conditional_GR_prediction"] = {"posterior_dataset": posterior_path, "samples": len(samples),
                    "quantiles": [0.05, 0.5, 0.95],
                    "equal_tailed_90_percent_intervals": {key: np.quantile(value, [.05, .5, .95]).tolist() for key, value in fields.items()}}
    output["limitations"] = ["Conditional prediction under published full-signal GR inference, NOT an independent test of GR",
        "Predicted 330 is not a claim of mode detection; independent mode extraction and covariance remain outstanding",
        "Quality bits in a 16-second window do not replace glitch, stationarity and calibration assessment",
        "Use detector-frame redshifted mass for observed frequencies; source-frame relation checked explicitly",
        "QNM grid interpolation accuracy documented by separate synthetic forecast; no instrument likelihood here"]
    output["script_sha256"] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    path = ROOT / "data/derived/gw250114-pilot"
    path.mkdir(parents=True, exist_ok=True)
    (path / "inspection.json").write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
