#!/usr/bin/env python3
"""Fit a simple redshifted H-beta/[O III] line complex in candidate spectra."""

from __future__ import annotations

import argparse
import csv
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


def weighted_lstsq_nonnegative_lines(
    continuum_design: np.ndarray,
    line_design: np.ndarray,
    flux: np.ndarray,
    err: np.ndarray,
) -> tuple[np.ndarray, float]:
    """Fit continuum freely while requiring selected emission amplitudes >= 0."""
    best_coeffs: np.ndarray | None = None
    best_chi2 = float("inf")
    n_lines = line_design.shape[1]

    for active_mask in range(1 << n_lines):
        active_indices = [idx for idx in range(n_lines) if active_mask & (1 << idx)]
        if active_indices:
            design = np.column_stack([continuum_design, line_design[:, active_indices]])
        else:
            design = continuum_design
        coeffs, chi2 = weighted_lstsq(design, flux, err)
        if active_indices and np.any(coeffs[2:] < 0):
            continue
        full_coeffs = np.zeros(2 + n_lines, dtype=float)
        full_coeffs[:2] = coeffs[:2]
        for src_idx, line_idx in enumerate(active_indices, start=2):
            full_coeffs[2 + line_idx] = coeffs[src_idx]
        if chi2 < best_chi2:
            best_chi2 = chi2
            best_coeffs = full_coeffs

    if best_coeffs is None:
        coeffs, chi2 = weighted_lstsq(continuum_design, flux, err)
        best_coeffs = np.zeros(2 + n_lines, dtype=float)
        best_coeffs[:2] = coeffs
        best_chi2 = chi2
    return best_coeffs, best_chi2


def fit_complex(
    wave: np.ndarray,
    flux: np.ndarray,
    err: np.ndarray,
    z: float,
    window_um: float,
    nonnegative_lines: bool,
    velocity_steps: int,
    sigma_steps: int,
) -> dict[str, object]:
    expected = {name: rest * (1.0 + z) for name, rest in LINES.items()}
    center = expected["OIII_5007"]
    mask = (wave >= center - window_um) & (wave <= center + 0.55 * window_um)
    if mask.sum() < 8:
        raise ValueError("not enough samples in fitting window")

    x = wave[mask]
    y = flux[mask]
    e = err[mask]
    x0 = np.nanmedian(x)

    continuum_design = np.column_stack([np.ones_like(x), x - x0])
    cont_coeffs, cont_chi2 = weighted_lstsq(continuum_design, y, e)

    best: dict[str, object] | None = None
    velocity_offsets = np.linspace(-3500.0, 3500.0, velocity_steps)
    sigmas = np.linspace(0.018, 0.115, sigma_steps)
    c_kms = 299792.458

    for velocity in velocity_offsets:
        shift = 1.0 + velocity / c_kms
        shifted_centers = {name: obs * shift for name, obs in expected.items()}
        for sigma in sigmas:
            line_design = np.column_stack(
                [
                    gaussian(x, shifted_centers["H_beta"], sigma),
                    gaussian(x, shifted_centers["OIII_4959"], sigma),
                    gaussian(x, shifted_centers["OIII_5007"], sigma),
                ]
            )
            design = np.column_stack([continuum_design, line_design])
            if nonnegative_lines:
                coeffs, chi2 = weighted_lstsq_nonnegative_lines(continuum_design, line_design, y, e)
            else:
                coeffs, chi2 = weighted_lstsq(design, y, e)
            if best is None or chi2 < float(best["chi2"]):
                model = design @ coeffs
                best = {
                    "chi2": chi2,
                    "coeffs": coeffs,
                    "model": model,
                    "velocity_offset_kms": velocity,
                    "sigma_um": sigma,
                    "centers": shifted_centers,
                    "wave": x,
                    "flux": y,
                    "err": e,
                    "continuum_model": continuum_design @ cont_coeffs,
                    "continuum_chi2": cont_chi2,
                    "dof": max(1, len(x) - len(coeffs)),
                    "continuum_dof": max(1, len(x) - len(cont_coeffs)),
                    "nonnegative_lines": nonnegative_lines,
                }

    if best is None:
        raise ValueError("fit failed")

    coeffs = np.asarray(best["coeffs"], dtype=float)
    best["continuum_intercept"] = coeffs[0]
    best["continuum_slope"] = coeffs[1]
    best["h_beta_amp"] = coeffs[2]
    best["oiii_4959_amp"] = coeffs[3]
    best["oiii_5007_amp"] = coeffs[4]
    best["delta_chi2_vs_continuum"] = float(best["continuum_chi2"]) - float(best["chi2"])
    best["reduced_chi2"] = float(best["chi2"]) / float(best["dof"])
    return best


def plot_fit(result: dict[str, object], title: str, out: Path) -> None:
    x = np.asarray(result["wave"], dtype=float)
    y = np.asarray(result["flux"], dtype=float)
    e = np.asarray(result["err"], dtype=float)
    model = np.asarray(result["model"], dtype=float)
    continuum = np.asarray(result["continuum_model"], dtype=float)

    fig, ax = plt.subplots(figsize=(9.5, 4.8), constrained_layout=True)
    ax.errorbar(x, y, yerr=e, color="#334155", linewidth=0.7, alpha=0.75, label="spectrum")
    ax.plot(x, continuum, color="#64748b", linestyle="--", linewidth=1.0, label="continuum-only")
    ax.plot(x, model, color="#dc2626", linewidth=1.5, label="line-complex fit")
    centers = result["centers"]
    assert isinstance(centers, dict)
    ymax = np.nanpercentile(y, 98.5)
    for line, center in centers.items():
        ax.axvline(float(center), color="#2563eb", linewidth=0.8, alpha=0.8)
        ax.text(float(center), ymax, line, rotation=90, va="top", ha="right", fontsize=8, color="#2563eb")
    ax.set_title(title)
    ax.set_xlabel("Observed wavelength (um)")
    ax.set_ylabel("Flux")
    ax.grid(alpha=0.18)
    ax.legend(loc="upper left", fontsize=8)
    out.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out, dpi=160)
    plt.close(fig)


def find_manifest_row(manifest: Path, msa_id: str) -> dict[str, str]:
    with manifest.open(newline="", encoding="utf-8") as handle:
        for row in csv.DictReader(handle):
            if str(int(row["msa_id"])) == str(int(msa_id)):
                return row
    raise ValueError(f"MSA {msa_id} not found in {manifest}")


def read_manifest_rows(manifest: Path, msa_id: str) -> list[dict[str, str]]:
    with manifest.open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    if msa_id.lower() == "all":
        return rows
    wanted = {str(int(part.strip())) for part in msa_id.split(",")}
    return [row for row in rows if str(int(row["msa_id"])) in wanted]


def fit_one(
    item: dict[str, str],
    window_um: float,
    plot_dir: Path,
    nonnegative_lines: bool,
    velocity_steps: int,
    sigma_steps: int,
) -> dict[str, str]:
    msa_id = str(int(item["msa_id"]))
    z = float(item["z_spec"])
    path = Path(item["local_path"])
    wave, flux, err = load_spectrum(path)
    fit = fit_complex(wave, flux, err, z, window_um, nonnegative_lines, velocity_steps, sigma_steps)
    plot_path = plot_dir / f"msa_{int(msa_id):06d}_hbeta_oiii_complex_fit.png"
    plot_fit(fit, f"MSA {int(msa_id)} z={z:.4f} H-beta/[O III] complex", plot_path)

    return {
        "msa_id": msa_id,
        "multiband_id": item["multiband_id"],
        "z_spec": f"{z:.6f}",
        "spectrum": str(path),
        "fit_mode": "nonnegative_lines" if nonnegative_lines else "unconstrained_lines",
        "velocity_offset_kms": f"{float(fit['velocity_offset_kms']):.3f}",
        "sigma_um": f"{float(fit['sigma_um']):.6f}",
        "chi2": f"{float(fit['chi2']):.6g}",
        "reduced_chi2": f"{float(fit['reduced_chi2']):.6g}",
        "continuum_chi2": f"{float(fit['continuum_chi2']):.6g}",
        "delta_chi2_vs_continuum": f"{float(fit['delta_chi2_vs_continuum']):.6g}",
        "h_beta_center_um": f"{float(fit['centers']['H_beta']):.6f}",
        "oiii_4959_center_um": f"{float(fit['centers']['OIII_4959']):.6f}",
        "oiii_5007_center_um": f"{float(fit['centers']['OIII_5007']):.6f}",
        "h_beta_amp": f"{float(fit['h_beta_amp']):.6g}",
        "oiii_4959_amp": f"{float(fit['oiii_4959_amp']):.6g}",
        "oiii_5007_amp": f"{float(fit['oiii_5007_amp']):.6g}",
        "plot_path": str(plot_path),
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--msa-id", default="10025", help="MSA id, comma-separated ids, or 'all'")
    parser.add_argument("--manifest", type=Path, default=Path("data/raw/top-candidate-spectra/downloaded_top_candidate_spectra.csv"))
    parser.add_argument("--out", type=Path, default=Path("data/index/candidate_line_complex_fits.csv"))
    parser.add_argument("--plot-dir", type=Path, default=Path("data/derived/candidate_line_complex_fits"))
    parser.add_argument("--window-um", type=float, default=0.24)
    parser.add_argument("--velocity-steps", type=int, default=61)
    parser.add_argument("--sigma-steps", type=int, default=36)
    parser.add_argument("--allow-negative-lines", action="store_true")
    args = parser.parse_args()

    rows = [
        fit_one(
            item,
            args.window_um,
            args.plot_dir,
            nonnegative_lines=not args.allow_negative_lines,
            velocity_steps=args.velocity_steps,
            sigma_steps=args.sigma_steps,
        )
        for item in read_manifest_rows(args.manifest, args.msa_id)
    ]

    existing = []
    if args.out.exists() and args.msa_id.lower() != "all":
        replacing = {row["msa_id"] for row in rows}
        with args.out.open(newline="", encoding="utf-8") as handle:
            existing = [r for r in csv.DictReader(handle) if r.get("msa_id") not in replacing]
    existing.extend(rows)
    existing.sort(key=lambda r: int(r["msa_id"]))
    args.out.parent.mkdir(parents=True, exist_ok=True)
    with args.out.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(existing)

    print(f"Wrote {args.out}")
    for row in sorted(rows, key=lambda r: float(r["delta_chi2_vs_continuum"]), reverse=True):
        print(
            "MSA {msa_id:>6} delta_chi2={delta_chi2_vs_continuum:>9} "
            "v_offset={velocity_offset_kms:>8} km/s sigma={sigma_um} "
            "OIII5007_amp={oiii_5007_amp}".format(**row)
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
