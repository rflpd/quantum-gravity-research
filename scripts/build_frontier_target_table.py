#!/usr/bin/env python3
"""Build a compact frontier-target table from the current local evidence."""

from __future__ import annotations

import argparse
import csv
from pathlib import Path


def read_by_key(path: Path, key: str) -> dict[str, dict[str, str]]:
    if not path.exists():
        return {}
    with path.open(newline="", encoding="utf-8") as handle:
        return {str(int(row[key])): row for row in csv.DictReader(handle) if row.get(key)}


def evidence_score(
    z: float,
    image_score: float | None,
    line_delta_chi2: float | None,
    external_anchor: bool,
    xray_match: str,
) -> float:
    score = 0.0
    if external_anchor:
        score += 160.0
    if z >= 7.0:
        score += 80.0
    elif z >= 5.0:
        score += 45.0
    elif z >= 3.0:
        score += 20.0
    if image_score is not None:
        score += min(80.0, image_score * 0.45)
    if line_delta_chi2 is not None:
        score += min(80.0, line_delta_chi2 / 35.0)
    if xray_match.lower() == "yes":
        score += 35.0
    return round(score, 3)


def science_read(
    z: float,
    image_read: str,
    line_delta: float | None,
    external_anchor: bool,
    black_hole_status: str = "",
) -> str:
    if external_anchor:
        if "candidate" in black_hole_status.lower():
            return "external-xray-black-hole-candidate-anchor"
        return "published-dynamical-black-hole-anchor"
    tags = []
    if z >= 7.0:
        tags.append("frontier-epoch")
    elif z >= 5.0:
        tags.append("high-redshift")
    if "red-longwave-counterpart" in image_read:
        tags.append("red-compact-ir-source")
    if line_delta is not None and line_delta >= 500:
        tags.append("strong-continuum-tested-line-complex")
    elif line_delta is not None and line_delta >= 100:
        tags.append("moderate-line-complex")
    return ";".join(tags) if tags else "comparison-source"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--external-anchors", type=Path, default=Path("data/index/external_black_hole_anchors.csv"))
    parser.add_argument("--followup", type=Path, default=Path("data/index/followup_targets.csv"))
    parser.add_argument("--image-scores", type=Path, default=Path("data/index/candidate_image_feature_scores.csv"))
    parser.add_argument("--line-fits", type=Path, default=Path("data/index/candidate_line_complex_fits.csv"))
    parser.add_argument("--out", type=Path, default=Path("data/index/frontier_targets.csv"))
    args = parser.parse_args()

    followup = read_by_key(args.followup, "msa_id")
    image_scores = read_by_key(args.image_scores, "msa_id")
    line_fits = read_by_key(args.line_fits, "msa_id")

    rows: list[dict[str, str]] = []
    for anchor in read_external_anchors(args.external_anchors):
        z = float(anchor["z"])
        rows.append(
            {
                "target_name": anchor["target_name"],
                "target_kind": anchor["anchor_type"],
                "msa_id": "",
                "multiband_id": "5156" if anchor["target_name"] == "Abell2744-QSO1a" else "",
                "ra": anchor["ra"],
                "dec": anchor["dec"],
                "z_spec": f"{z:.6f}",
                "frontier_target_score": str(evidence_score(z, None, None, True, "yes" if "xray" in anchor["black_hole_status"] else "no")),
                "xray_match": "yes" if "xray" in anchor["black_hole_status"] else "not_checked_for_this_table",
                "image_priority_score": "",
                "line_delta_chi2": "",
                "top_line": "external_anchor",
                "rgb_png": "",
                "line_fit_plot": "",
                "science_read": science_read(z, "", None, True, anchor["black_hole_status"]),
                "status": anchor["black_hole_status"],
                "next_action": anchor_next_action(anchor),
            }
        )

    for msa_id, follow in followup.items():
        image = image_scores.get(msa_id, {})
        fit = line_fits.get(msa_id, {})
        z = float(follow["z_spec"])
        image_score = float(image["image_priority_score"]) if image.get("image_priority_score") else None
        line_delta = float(fit["delta_chi2_vs_continuum"]) if fit.get("delta_chi2_vs_continuum") else None
        score = evidence_score(z, image_score, line_delta, False, follow.get("xray_match", "no"))
        rows.append(
            {
                "target_name": f"MSA {int(msa_id)}",
                "target_kind": "candidate",
                "msa_id": str(int(msa_id)),
                "multiband_id": follow["multiband_id"],
                "ra": follow["ra"],
                "dec": follow["dec"],
                "z_spec": follow["z_spec"],
                "frontier_target_score": str(score),
                "xray_match": follow.get("xray_match", ""),
                "image_priority_score": image.get("image_priority_score", ""),
                "line_delta_chi2": fit.get("delta_chi2_vs_continuum", ""),
                "top_line": follow.get("top_line", ""),
                "rgb_png": image.get("rgb_png", ""),
                "line_fit_plot": fit.get("plot_path", ""),
                "science_read": science_read(z, image.get("read", ""), line_delta, False),
                "status": "candidate; not a confirmed black hole",
                "next_action": next_action(z, image.get("read", ""), line_delta, image.get("has_full_rgb_cutout", "")),
            }
        )

    rows.sort(key=lambda row: float(row["frontier_target_score"]), reverse=True)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    with args.out.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)

    print(f"Wrote {args.out}")
    for row in rows[:10]:
        print(
            f"{row['target_name']:>16} score={float(row['frontier_target_score']):7.2f} "
            f"z={float(row['z_spec']):.3f} {row['science_read']}"
        )
    return 0


def next_action(z: float, image_read: str, line_delta: float | None, has_rgb: str) -> str:
    if z >= 7.0 and line_delta is not None and line_delta >= 500 and "red-longwave-counterpart" in image_read:
        return "SED fit, line-ratio constraints, and little-red-dot/AGN comparison"
    if has_rgb != "true":
        return "find broader/deeper image coverage"
    if line_delta is not None and line_delta >= 500:
        return "use as strong lower-redshift emission-line comparison"
    if z >= 7.0:
        return "verify spectrum and photometric red color"
    return "keep as comparison source"


def read_external_anchors(path: Path) -> list[dict[str, str]]:
    if not path.exists():
        return []
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def anchor_next_action(anchor: dict[str, str]) -> str:
    if anchor["target_name"] == "UHZ1":
        return "download/check public JWST and Chandra products; add as heavy-seed anchor"
    if anchor["target_name"] == "Abell2744-QSO1a":
        return "proper IFU velocity model and literature-aligned reproduction"
    return "maintain as external anchor"


if __name__ == "__main__":
    raise SystemExit(main())
