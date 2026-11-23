#!/usr/bin/env python3
"""Blind redshift-grid scout for [O III] doublet candidates in WIDE 1D spectra."""

from __future__ import annotations

import argparse
import csv
import re
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np
from astropy.io import fits


LINES = {
    "OII_3727": 0.3727,
    "H_beta": 0.4861,
    "OIII_4959": 0.4959,
    "OIII_5007": 0.5007,
}


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def robust_sigma(values: np.ndarray) -> float:
    finite = values[np.isfinite(values)]
    if finite.size < 5:
        return float("nan")
    med = np.nanmedian(finite)
    mad = np.nanmedian(np.abs(finite - med))
    if mad > 0:
        return float(1.4826 * mad)
    return float(np.nanstd(finite))


def finite_median(values: np.ndarray, default: float = 0.0) -> float:
    finite = values[np.isfinite(values)]
    if finite.size == 0:
        return default
    return float(np.median(finite))


def target_name_from(path: Path) -> str:
    match = re.search(r"hlsp_wide_jwst_nirspec_([^_]+)_", path.name)
    if match:
        return match.group(1)
    return path.stem


def read_spectrum(path: Path, extraction: str) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    with fits.open(path, memmap=True) as hdul:
        if extraction not in hdul:
            raise KeyError(f"missing extraction {extraction}")
        data = hdul[extraction].data
        wave = np.asarray(data["WAVELENGTH"], dtype=float)
        flux = np.asarray(data["FLUX"], dtype=float)
        err = np.asarray(data["FLUX_ERR"], dtype=float)
    valid = np.isfinite(wave) & np.isfinite(flux) & np.isfinite(err) & (err > 0)
    wave = wave[valid]
    flux = flux[valid]
    err = err[valid]
    order = np.argsort(wave)
    return wave[order], flux[order], err[order]


def line_contrast(wave: np.ndarray, flux: np.ndarray, err: np.ndarray, obs_um: float, half_window_um: float) -> dict[str, float]:
    distance = np.abs(wave - obs_um)
    line_mask = distance <= half_window_um
    side_mask = (distance >= 1.7 * half_window_um) & (distance <= 5.0 * half_window_um)
    n_line = int(line_mask.sum())
    n_side = int(side_mask.sum())
    if n_line == 0 or n_side < 5:
        return {
            "snr": np.nan,
            "contrast": np.nan,
            "line_flux": np.nan,
            "side_median": np.nan,
            "n_line": n_line,
            "n_side": n_side,
        }
    line_flux = float(np.nansum(flux[line_mask]))
    side_median = finite_median(flux[side_mask])
    contrast = line_flux - side_median * n_line
    side_sigma = robust_sigma(flux[side_mask] - side_median)
    err_noise = float(np.sqrt(np.nansum(err[line_mask] ** 2)))
    side_noise = side_sigma * np.sqrt(n_line) if np.isfinite(side_sigma) else 0.0
    noise = max(err_noise, side_noise, 1e-99)
    return {
        "snr": contrast / noise,
        "contrast": contrast,
        "line_flux": line_flux,
        "side_median": side_median,
        "n_line": n_line,
        "n_side": n_side,
    }


def scan_file(path: Path, extraction: str, z_min: float, z_max: float, z_step: float, half_window_um: float) -> dict[str, str]:
    target = target_name_from(path)
    try:
        wave, flux, err = read_spectrum(path, extraction)
    except Exception as exc:
        return {
            "target_name": target,
            "filename": path.name,
            "extraction": extraction,
            "best_z": "",
            "oxygen_score": "",
            "o3_5007_snr": "",
            "o3_4959_snr": "",
            "hbeta_snr": "",
            "oii_snr": "",
            "o32_proxy": "",
            "read": f"read-error:{exc.__class__.__name__}",
        }
    if wave.size < 30:
        return {
            "target_name": target,
            "filename": path.name,
            "extraction": extraction,
            "best_z": "",
            "oxygen_score": "",
            "o3_5007_snr": "",
            "o3_4959_snr": "",
            "hbeta_snr": "",
            "oii_snr": "",
            "o32_proxy": "",
            "read": "too-few-valid-bins",
        }

    best: dict[str, float] = {"score": -np.inf}
    for z in np.arange(z_min, z_max + 0.5 * z_step, z_step):
        obs = {line: rest * (1.0 + z) for line, rest in LINES.items()}
        if obs["OIII_5007"] < wave[0] or obs["OIII_5007"] > wave[-1] or obs["OIII_4959"] < wave[0] or obs["OIII_4959"] > wave[-1]:
            continue
        stats = {line: line_contrast(wave, flux, err, obs_um, half_window_um) for line, obs_um in obs.items()}
        o5007 = stats["OIII_5007"]["snr"]
        o4959 = stats["OIII_4959"]["snr"]
        hb = stats["H_beta"]["snr"]
        oii = stats["OII_3727"]["snr"]
        if not np.isfinite(o5007) or not np.isfinite(o4959):
            continue
        ratio_penalty = abs((o5007 / max(o4959, 1e-6)) - 2.98) if o4959 > 0 else 4.0
        score = o5007 + 0.65 * o4959 + 0.25 * max(hb, 0.0) - 0.3 * max(oii, 0.0) - 0.4 * min(ratio_penalty, 5.0)
        if score > best["score"]:
            o32_proxy = (stats["OIII_5007"]["contrast"] + stats["OIII_4959"]["contrast"]) / max(stats["OII_3727"]["contrast"], 1e-99)
            best = {
                "z": float(z),
                "score": float(score),
                "o5007": float(o5007),
                "o4959": float(o4959),
                "hb": float(hb) if np.isfinite(hb) else np.nan,
                "oii": float(oii) if np.isfinite(oii) else np.nan,
                "o32_proxy": float(o32_proxy) if np.isfinite(o32_proxy) else np.nan,
            }

    if not np.isfinite(best["score"]):
        read = "oxygen-outside-coverage"
    elif best["o5007"] >= 8 and best["o4959"] >= 3 and (not np.isfinite(best["oii"]) or best["oii"] < 3):
        read = "strong-oiii-weak-oii-candidate"
    elif best["o5007"] >= 5 and best["o4959"] >= 2:
        read = "strong-oiii-candidate"
    elif best["o5007"] >= 3:
        read = "weak-oiii-candidate"
    else:
        read = "no-oxygen-doublet-candidate"

    return {
        "target_name": target,
        "filename": path.name,
        "extraction": extraction,
        "best_z": f"{best.get('z', np.nan):.6g}" if np.isfinite(best.get("z", np.nan)) else "",
        "oxygen_score": f"{best.get('score', np.nan):.6g}" if np.isfinite(best.get("score", np.nan)) else "",
        "o3_5007_snr": f"{best.get('o5007', np.nan):.6g}" if np.isfinite(best.get("o5007", np.nan)) else "",
        "o3_4959_snr": f"{best.get('o4959', np.nan):.6g}" if np.isfinite(best.get("o4959", np.nan)) else "",
        "hbeta_snr": f"{best.get('hb', np.nan):.6g}" if np.isfinite(best.get("hb", np.nan)) else "",
        "oii_snr": f"{best.get('oii', np.nan):.6g}" if np.isfinite(best.get("oii", np.nan)) else "",
        "o32_proxy": f"{best.get('o32_proxy', np.nan):.6g}" if np.isfinite(best.get("o32_proxy", np.nan)) else "",
        "read": read,
    }


def plot_rows(rows: list[dict[str, str]], out: Path, top: int) -> None:
    selected = rows[:top]
    if not selected:
        return
    labels = [f"{row['target_name']} {row['filename'].split('_')[-1].replace('.fits', '')}" for row in selected][::-1]
    scores = [float(row.get("oxygen_score") or 0) for row in selected][::-1]
    colors = ["#b91c1c" if row["read"] == "strong-oiii-weak-oii-candidate" else "#2563eb" for row in selected][::-1]
    fig, ax = plt.subplots(figsize=(10, max(4.8, 0.38 * len(selected))), constrained_layout=True)
    ax.barh(labels, scores, color=colors)
    ax.set_xlabel("Blind oxygen-doublet score")
    ax.set_title("WIDE 1D Blind [O III] Scout")
    ax.grid(axis="x", alpha=0.2)
    out.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out, dpi=160)
    plt.close(fig)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--manifest", type=Path, default=Path("data/raw/wide-spec1d-pilot/downloaded_wide_spec1d_pilot.csv"))
    parser.add_argument("--out", type=Path, default=Path("data/index/wide_blind_oxygen_candidates.csv"))
    parser.add_argument("--plot", type=Path, default=Path("data/derived/wide_blind_oxygen/oxygen_scores.png"))
    parser.add_argument("--extraction", default="EXTRACT5PIX1D")
    parser.add_argument("--z-min", type=float, default=0.25)
    parser.add_argument("--z-max", type=float, default=9.4)
    parser.add_argument("--z-step", type=float, default=0.002)
    parser.add_argument("--half-window-um", type=float, default=0.018)
    parser.add_argument("--workers", type=int, default=1)
    parser.add_argument("--plot-top", type=int, default=30)
    args = parser.parse_args()

    paths = [Path(row["local_path"]) for row in read_csv(args.manifest) if row.get("downloaded") == "yes"]
    paths = [path for path in paths if path.exists()]
    with ThreadPoolExecutor(max_workers=max(1, args.workers)) as executor:
        rows = list(
            executor.map(
                lambda path: scan_file(path, args.extraction, args.z_min, args.z_max, args.z_step, args.half_window_um),
                paths,
            )
        )
    rows.sort(key=lambda row: float(row.get("oxygen_score") or -999), reverse=True)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    with args.out.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0].keys()) if rows else ["target_name"])
        writer.writeheader()
        writer.writerows(rows)
    plot_rows(rows, args.plot, args.plot_top)

    print(f"wrote {len(rows)} rows to {args.out}")
    print(f"wrote plot to {args.plot}")
    for row in rows[:25]:
        print(
            f"{row['target_name']:>18} z={row['best_z']:>7} score={row['oxygen_score']:>8} "
            f"O5007={row['o3_5007_snr']:>7} O4959={row['o3_4959_snr']:>7} OII={row['oii_snr']:>7} {row['read']}"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
