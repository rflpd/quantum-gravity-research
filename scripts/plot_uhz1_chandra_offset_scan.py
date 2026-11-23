#!/usr/bin/env python3
"""Plot UHZ1 Chandra offset-scan diagnostics."""

from __future__ import annotations

import argparse
import csv
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--scan", type=Path, default=Path("data/index/uhz1_chandra_offset_scan.csv"))
    parser.add_argument("--outdir", type=Path, default=Path("data/derived/uhz1_chandra_offset_scan"))
    args = parser.parse_args()

    rows = list(csv.DictReader(args.scan.open()))
    if not rows:
        raise SystemExit(f"no rows in {args.scan}")

    args.outdir.mkdir(parents=True, exist_ok=True)
    bands = sorted({row["energy_band"] for row in rows})
    for band in bands:
        band_rows = [row for row in rows if row["energy_band"] == band]
        xs = sorted({float(row["dx_arcsec"]) for row in band_rows})
        ys = sorted({float(row["dy_arcsec"]) for row in band_rows})
        grid = np.full((len(ys), len(xs)), np.nan)
        for row in band_rows:
            ix = xs.index(float(row["dx_arcsec"]))
            iy = ys.index(float(row["dy_arcsec"]))
            grid[iy, ix] = float(row["simple_snr"])
        best = max(band_rows, key=lambda row: float(row["simple_snr"]))

        fig, ax = plt.subplots(figsize=(6, 5), constrained_layout=True)
        image = ax.imshow(
            grid,
            origin="lower",
            extent=(min(xs), max(xs), min(ys), max(ys)),
            cmap="magma",
            aspect="equal",
        )
        ax.scatter([0], [0], marker="+", color="cyan", s=120, linewidths=2, label="JWST UHZ1")
        ax.scatter(
            [float(best["dx_arcsec"])],
            [float(best["dy_arcsec"])],
            marker="x",
            color="white",
            s=80,
            linewidths=2,
            label="best aperture",
        )
        ax.set_title(f"UHZ1 Chandra offset scan: {band}")
        ax.set_xlabel("dx from JWST coordinate (arcsec)")
        ax.set_ylabel("dy from JWST coordinate (arcsec)")
        ax.legend(loc="upper right", fontsize=8)
        fig.colorbar(image, ax=ax, label="simple aperture SNR")
        outfile = args.outdir / f"{band}_offset_snr.png"
        fig.savefig(outfile, dpi=160)
        plt.close(fig)
        print(f"wrote {outfile}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
