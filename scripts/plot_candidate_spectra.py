#!/usr/bin/env python3
"""Plot downloaded top-candidate spectra with expected line markers."""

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
    "LyA": 0.121567,
    "CIV": 0.1549,
    "HeII": 0.1640,
    "CIII]": 0.1909,
    "MgII": 0.2800,
    "NeV": 0.3426,
    "OII": 0.3727,
    "Hg": 0.4340,
    "Hb": 0.4861,
    "OIII": 0.5007,
    "Ha": 0.6563,
}


def smooth(values: np.ndarray, width: int = 5) -> np.ndarray:
    if values.size < width:
        return values
    kernel = np.ones(width) / width
    return np.convolve(values, kernel, mode="same")


def plot_spectrum(path: Path, z: float, title: str, out: Path) -> None:
    with fits.open(path, memmap=True) as hdul:
        data = hdul["EXTRACT1D"].data
        wave = np.asarray(data["WAVELENGTH"], dtype=float)
        flux = np.asarray(data["FLUX"], dtype=float)
        err = np.asarray(data["FLUX_ERROR"], dtype=float)

    good = np.isfinite(wave) & np.isfinite(flux) & np.isfinite(err)
    wave, flux, err = wave[good], flux[good], err[good]
    order = np.argsort(wave)
    wave, flux, err = wave[order], flux[order], err[order]

    fig, ax = plt.subplots(figsize=(12, 4.8), constrained_layout=True)
    ax.plot(wave, flux, color="#1f2937", linewidth=0.7, alpha=0.75, label="flux")
    ax.plot(wave, smooth(flux, 7), color="#d97706", linewidth=1.1, label="smoothed")
    ax.fill_between(wave, flux - err, flux + err, color="#93c5fd", alpha=0.18, linewidth=0)

    ymax = np.nanpercentile(flux, 99.2)
    ymin = np.nanpercentile(flux, 1.0)
    for label, rest_um in LINES.items():
        obs = rest_um * (1.0 + z)
        if wave.min() <= obs <= wave.max():
            ax.axvline(obs, color="#be123c", linewidth=0.8, alpha=0.75)
            ax.text(obs, ymax, label, rotation=90, va="top", ha="right", fontsize=8, color="#be123c")

    ax.set_title(title)
    ax.set_xlabel("Observed wavelength (um)")
    ax.set_ylabel("Flux")
    ax.set_ylim(ymin, ymax * 1.08 if ymax > ymin else ymax)
    ax.grid(alpha=0.18)
    ax.legend(loc="upper right", fontsize=8)
    out.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out, dpi=150)
    plt.close(fig)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--manifest", type=Path, default=Path("data/raw/top-candidate-spectra/downloaded_top_candidate_spectra.csv"))
    parser.add_argument("--followup", type=Path, default=Path("data/index/followup_targets.csv"))
    parser.add_argument("--outdir", type=Path, default=Path("data/derived/top_candidate_spectrum_plots"))
    args = parser.parse_args()

    followup = {}
    if args.followup.exists():
        with args.followup.open(newline="", encoding="utf-8") as handle:
            for row in csv.DictReader(handle):
                followup[row["msa_id"]] = row

    rows = []
    with args.manifest.open(newline="", encoding="utf-8") as handle:
        for row in csv.DictReader(handle):
            msa = row["msa_id"]
            z = float(row["z_spec"])
            follow = followup.get(msa, {})
            title = (
                f"MSA {msa} / multiband {row['multiband_id']}  z={z:.4f}  "
                f"follow-up score={follow.get('followup_score', '?')}"
            )
            out = args.outdir / f"msa_{int(msa):06d}_z_{z:.4f}.png"
            plot_spectrum(Path(row["local_path"]), z, title, out)
            rows.append({"msa_id": msa, "z_spec": row["z_spec"], "plot": str(out)})
            print(out)

    index = args.outdir / "plot_index.csv"
    with index.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=["msa_id", "z_spec", "plot"])
        writer.writeheader()
        writer.writerows(rows)
    print(f"Wrote {index}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
