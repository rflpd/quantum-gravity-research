#!/usr/bin/env python3
"""Compare narrow and broad H-beta/[O III] models for selected JWST spectra."""

from __future__ import annotations

import argparse
import csv
import math
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np
from astropy.io import fits


LINES = {
    "H_beta": 0.4861,
    "OIII_4959": 0.4959,
    "OIII_5007": 0.5007,
}
C_KMS = 299792.458


DEFAULT_TARGETS = [
    {
        "target_name": "MSA 10025",
        "z": "7.882",
        "spectrum": "data/raw/msa10025-spectrum-products/jw02756-o001_s000010025_nirspec_clear-prism_x1d.fits",
        "role": "active_bridge_pressure_target",
    },
    {
        "target_name": "MSA 100004",
        "z": "7.884",
        "spectrum": "data/raw/msa100004-spectrum-products/jw02756-o001_s000100004_nirspec_clear-prism_x1d.fits",
        "role": "same_redshift_control_after_2d_trace_falsification",
    },
]


def as_float(value: str | None, default: float = float("nan")) -> float:
    try:
        return float(value)
    except Exception:
        return default


def load_spectrum(path: Path) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    with fits.open(path, memmap=True) as hdul:
        data = hdul["EXTRACT1D"].data
        wave = np.asarray(data["WAVELENGTH"], dtype=float)
        flux = np.asarray(data["FLUX"], dtype=float)
        err_name = "FLUX_ERROR" if "FLUX_ERROR" in data.names else "ERROR"
        err = np.asarray(data[err_name], dtype=float)
    good = np.isfinite(wave) & np.isfinite(flux) & np.isfinite(err) & (err > 0)
    wave, flux, err = wave[good], flux[good], err[good]
    order = np.argsort(wave)
    return wave[order], flux[order], err[order]


def gaussian(wave: np.ndarray, center: float, sigma: float) -> np.ndarray:
    return np.exp(-0.5 * ((wave - center) / sigma) ** 2)


def weighted_lstsq(design: np.ndarray, flux: np.ndarray, err: np.ndarray) -> tuple[np.ndarray, float]:
    weighted_design = design / err[:, None]
    weighted_flux = flux / err
    coeffs, *_ = np.linalg.lstsq(weighted_design, weighted_flux, rcond=None)
    model = design @ coeffs
    chi2 = float(np.sum(((flux - model) / err) ** 2))
    return coeffs, chi2


def fit_nonnegative_lines(
    continuum_design: np.ndarray,
    line_design: np.ndarray,
    flux: np.ndarray,
    err: np.ndarray,
) -> tuple[np.ndarray, float]:
    """Fast triage fit with continuum free and negative emission lines dropped."""
    design = np.column_stack([continuum_design, line_design])
    coeffs, _ = weighted_lstsq(design, flux, err)
    active = [idx for idx, coeff in enumerate(coeffs[2:]) if coeff > 0]
    if not active:
        cont_coeffs, chi2 = weighted_lstsq(continuum_design, flux, err)
        full = np.zeros(2 + line_design.shape[1], dtype=float)
        full[:2] = cont_coeffs
        return full, chi2

    active_design = np.column_stack([continuum_design, line_design[:, active]])
    active_coeffs, chi2 = weighted_lstsq(active_design, flux, err)
    full = np.zeros(2 + line_design.shape[1], dtype=float)
    full[:2] = active_coeffs[:2]
    for coeff_idx, line_idx in enumerate(active, start=2):
        full[2 + line_idx] = max(0.0, float(active_coeffs[coeff_idx]))
    model = design @ full
    chi2 = float(np.sum(((flux - model) / err) ** 2))
    return full, chi2


def information_criteria(chi2: float, n_points: int, n_params: int) -> tuple[float, float]:
    aic = chi2 + 2.0 * n_params
    bic = chi2 + n_params * math.log(max(n_points, 2))
    return aic, bic


def classify(delta_aic: float, delta_bic: float, broad_amp: float) -> str:
    if broad_amp <= 0:
        return "no-broad-component-preferred"
    if delta_aic > 10 and delta_bic > 6:
        return "broad-hbeta-supported"
    if delta_aic > 4:
        return "broad-hbeta-tentative"
    return "narrow-model-sufficient"


def model_family_design(
    wave: np.ndarray,
    expected: dict[str, float],
    velocity_kms: float,
    narrow_sigma: float,
    broad_sigma: float | None,
) -> tuple[list[str], np.ndarray]:
    shift = 1.0 + velocity_kms / C_KMS
    names = ["H_beta_narrow", "OIII_4959_narrow", "OIII_5007_narrow"]
    columns = [
        gaussian(wave, expected["H_beta"] * shift, narrow_sigma),
        gaussian(wave, expected["OIII_4959"] * shift, narrow_sigma),
        gaussian(wave, expected["OIII_5007"] * shift, narrow_sigma),
    ]
    if broad_sigma is not None:
        names.append("H_beta_broad")
        columns.append(gaussian(wave, expected["H_beta"] * shift, broad_sigma))
    return names, np.column_stack(columns)


def fit_family(
    wave: np.ndarray,
    flux: np.ndarray,
    err: np.ndarray,
    z: float,
    include_broad: bool,
    velocity_steps: int,
    narrow_sigma_steps: int,
    broad_sigma_steps: int,
) -> dict[str, object]:
    expected = {name: rest * (1.0 + z) for name, rest in LINES.items()}
    center = expected["OIII_5007"]
    mask = (wave >= expected["H_beta"] - 0.22) & (wave <= center + 0.24)
    if int(mask.sum()) < 10:
        raise ValueError("not enough samples in H-beta/[O III] fitting window")

    x, y, e = wave[mask], flux[mask], err[mask]
    x0 = float(np.nanmedian(x))
    continuum_design = np.column_stack([np.ones_like(x), x - x0])
    cont_coeffs, cont_chi2 = weighted_lstsq(continuum_design, y, e)

    velocities = np.linspace(-2500.0, 2500.0, velocity_steps)
    narrow_sigmas = np.linspace(0.012, 0.075, narrow_sigma_steps)
    broad_sigmas: list[float | None]
    if include_broad:
        broad_sigmas = list(np.linspace(0.08, 0.34, broad_sigma_steps))
    else:
        broad_sigmas = [None]

    best: dict[str, object] | None = None
    for velocity in velocities:
        for narrow_sigma in narrow_sigmas:
            for broad_sigma in broad_sigmas:
                names, line_design = model_family_design(x, expected, velocity, narrow_sigma, broad_sigma)
                coeffs, chi2 = fit_nonnegative_lines(continuum_design, line_design, y, e)
                if best is None or chi2 < float(best["chi2"]):
                    design = np.column_stack([continuum_design, line_design])
                    model = design @ coeffs
                    best = {
                        "wave": x,
                        "flux": y,
                        "err": e,
                        "continuum_model": continuum_design @ cont_coeffs,
                        "model": model,
                        "line_names": names,
                        "line_coeffs": coeffs[2:],
                        "chi2": chi2,
                        "continuum_chi2": cont_chi2,
                        "n_points": int(len(x)),
                        "n_params": int(np.count_nonzero(coeffs[2:] > 0) + 2 + 2),  # continuum, velocity, width(s)
                        "velocity_kms": float(velocity),
                        "narrow_sigma_um": float(narrow_sigma),
                        "broad_sigma_um": float(broad_sigma) if broad_sigma is not None else "",
                    }

    if best is None:
        raise ValueError("fit failed")
    aic, bic = information_criteria(float(best["chi2"]), int(best["n_points"]), int(best["n_params"]))
    best["aic"] = aic
    best["bic"] = bic
    best["delta_chi2_vs_continuum"] = float(best["continuum_chi2"]) - float(best["chi2"])
    return best


def coefficient(result: dict[str, object], name: str) -> float:
    names = list(result["line_names"])
    coeffs = np.asarray(result["line_coeffs"], dtype=float)
    if name not in names:
        return 0.0
    return float(coeffs[names.index(name)])


def plot_comparison(target_name: str, narrow: dict[str, object], broad: dict[str, object], out: Path) -> None:
    x = np.asarray(narrow["wave"], dtype=float)
    y = np.asarray(narrow["flux"], dtype=float)
    e = np.asarray(narrow["err"], dtype=float)

    fig, ax = plt.subplots(figsize=(9.8, 4.8), constrained_layout=True)
    ax.errorbar(x, y, yerr=e, color="#334155", linewidth=0.7, alpha=0.75, label="spectrum")
    ax.plot(x, np.asarray(narrow["continuum_model"], dtype=float), color="#64748b", linestyle="--", linewidth=1.0, label="continuum")
    ax.plot(x, np.asarray(narrow["model"], dtype=float), color="#2563eb", linewidth=1.4, label="narrow")
    ax.plot(x, np.asarray(broad["model"], dtype=float), color="#dc2626", linewidth=1.4, label="narrow+broad H-beta")
    ax.set_title(target_name)
    ax.set_xlabel("Observed wavelength (um)")
    ax.set_ylabel("Flux")
    ax.grid(alpha=0.18)
    ax.legend(loc="upper left", fontsize=8)
    out.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out, dpi=160)
    plt.close(fig)


def read_targets(path: Path | None) -> list[dict[str, str]]:
    if path is None:
        return DEFAULT_TARGETS
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def fit_target(
    row: dict[str, str],
    velocity_steps: int,
    narrow_sigma_steps: int,
    broad_sigma_steps: int,
    plot_dir: Path,
) -> dict[str, str]:
    target_name = row["target_name"]
    z = as_float(row["z"])
    spectrum = Path(row["spectrum"])
    wave, flux, err = load_spectrum(spectrum)
    narrow = fit_family(wave, flux, err, z, False, velocity_steps, narrow_sigma_steps, broad_sigma_steps)
    broad = fit_family(wave, flux, err, z, True, velocity_steps, narrow_sigma_steps, broad_sigma_steps)
    delta_aic = float(narrow["aic"]) - float(broad["aic"])
    delta_bic = float(narrow["bic"]) - float(broad["bic"])
    broad_amp = coefficient(broad, "H_beta_broad")
    hbeta_narrow = coefficient(narrow, "H_beta_narrow")
    oiii_5007 = coefficient(narrow, "OIII_5007_narrow")
    oiii_4959 = coefficient(narrow, "OIII_4959_narrow")
    plot_path = plot_dir / f"{target_name.lower().replace(' ', '_')}_broad_narrow_comparison.png"
    plot_comparison(target_name, narrow, broad, plot_path)

    return {
        "target_name": target_name,
        "role": row.get("role", ""),
        "z": f"{z:.6f}",
        "spectrum": str(spectrum),
        "n_points": str(narrow["n_points"]),
        "narrow_chi2": f"{float(narrow['chi2']):.6g}",
        "narrow_aic": f"{float(narrow['aic']):.6g}",
        "narrow_bic": f"{float(narrow['bic']):.6g}",
        "narrow_velocity_kms": f"{float(narrow['velocity_kms']):.3f}",
        "narrow_sigma_um": f"{float(narrow['narrow_sigma_um']):.6f}",
        "narrow_delta_chi2_vs_continuum": f"{float(narrow['delta_chi2_vs_continuum']):.6g}",
        "broad_chi2": f"{float(broad['chi2']):.6g}",
        "broad_aic": f"{float(broad['aic']):.6g}",
        "broad_bic": f"{float(broad['bic']):.6g}",
        "broad_velocity_kms": f"{float(broad['velocity_kms']):.3f}",
        "broad_narrow_sigma_um": f"{float(broad['narrow_sigma_um']):.6f}",
        "broad_hbeta_sigma_um": str(broad["broad_sigma_um"]),
        "delta_aic_narrow_minus_broad": f"{delta_aic:.6g}",
        "delta_bic_narrow_minus_broad": f"{delta_bic:.6g}",
        "hbeta_narrow_amp": f"{hbeta_narrow:.6g}",
        "oiii_4959_narrow_amp": f"{oiii_4959:.6g}",
        "oiii_5007_narrow_amp": f"{oiii_5007:.6g}",
        "hbeta_broad_amp": f"{broad_amp:.6g}",
        "hbeta_broad_to_narrow_amp": f"{broad_amp / hbeta_narrow:.6g}" if hbeta_narrow > 0 else "",
        "oiii_5007_to_hbeta_narrow": f"{oiii_5007 / hbeta_narrow:.6g}" if hbeta_narrow > 0 else "",
        "oiii_5007_to_4959_narrow": f"{oiii_5007 / oiii_4959:.6g}" if oiii_4959 > 0 else "",
        "broad_read": classify(delta_aic, delta_bic, broad_amp),
        "plot_path": str(plot_path),
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--targets", type=Path, help="Optional CSV with target_name,z,spectrum,role columns.")
    parser.add_argument("--out", type=Path, default=Path("data/index/broad_narrow_line_model_comparison.csv"))
    parser.add_argument("--plot-dir", type=Path, default=Path("data/derived/broad_narrow_line_models"))
    parser.add_argument("--velocity-steps", type=int, default=31)
    parser.add_argument("--narrow-sigma-steps", type=int, default=18)
    parser.add_argument("--broad-sigma-steps", type=int, default=14)
    parser.add_argument("--workers", type=int, default=1)
    args = parser.parse_args()

    target_rows = read_targets(args.targets)
    if args.workers > 1 and len(target_rows) > 1:
        rows = []
        with ProcessPoolExecutor(max_workers=args.workers) as executor:
            futures = [
                executor.submit(
                    fit_target,
                    row,
                    args.velocity_steps,
                    args.narrow_sigma_steps,
                    args.broad_sigma_steps,
                    args.plot_dir,
                )
                for row in target_rows
            ]
            for future in as_completed(futures):
                rows.append(future.result())
    else:
        rows = [
            fit_target(row, args.velocity_steps, args.narrow_sigma_steps, args.broad_sigma_steps, args.plot_dir)
            for row in target_rows
        ]
    rows.sort(key=lambda row: float(row["delta_aic_narrow_minus_broad"]), reverse=True)

    args.out.parent.mkdir(parents=True, exist_ok=True)
    with args.out.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)

    print(f"wrote {len(rows)} rows to {args.out}")
    for row in rows:
        print(
            f"{row['target_name']:>10} broad_read={row['broad_read']} "
            f"dAIC={float(row['delta_aic_narrow_minus_broad']):.2f} "
            f"dBIC={float(row['delta_bic_narrow_minus_broad']):.2f} "
            f"OIII5007/Hb={row['oiii_5007_to_hbeta_narrow'] or '-'}"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
