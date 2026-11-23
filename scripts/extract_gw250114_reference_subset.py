#!/usr/bin/env python3
"""Extract a small explicit allowlist of data and configuration, never archive code."""

import configparser
import hashlib
import json
from pathlib import Path
import tarfile

from gw_ringdown_inputs import sha256

ROOT = Path(__file__).resolve().parents[1]


def main():
    archive_path = ROOT / "data/raw/physics-bridge-references/TGR_companion_S250114ax_results.tar.gz"
    receipt = json.loads(archive_path.with_suffix(".gz.receipt.json").read_text())
    if sha256(archive_path) != receipt["sha256"]:
        raise ValueError("Companion archive integrity mismatch")
    prefix = "TGR_companion_S250114ax_results/"
    fit_path = "gw250114_ringdown_results/results/220/start0M_stop30M_step1M_T0.6s_ds4_PSDsrate4kHz/"
    wanted = {
        prefix + "README.md": "README_source.md",
        prefix + "pyproject.toml": "pyproject_source.toml",
        prefix + fit_path + "config.ini": "ringdown_220_series_source.ini",
        prefix + fit_path + "engine/1420878141.239302/config.ini": "ringdown_220_10M_source.ini",
        prefix + fit_path + "engine/1420878141.239302/result.nc": "ringdown_220_10M_source.nc",
        prefix + "gw250114_bilby/bilby-NRSur7dq4_prod/pesummary/psds/bilby-NRSur7dq4_prod_H1_psd.dat": "bilby_prod_H1_psd.dat",
        prefix + "gw250114_bilby/bilby-NRSur7dq4_prod/pesummary/psds/bilby-NRSur7dq4_prod_L1_psd.dat": "bilby_prod_L1_psd.dat"}
    output = ROOT / "data/raw/physics-bridge-references/reviewed_subset"
    output.mkdir(parents=True, exist_ok=True)
    extracted, members = [], []
    with tarfile.open(archive_path, "r|gz") as archive:
        for item in archive:
            members.append({"name": item.name, "bytes": item.size, "type": item.type.decode("ascii", "replace")})
            if item.name not in wanted:
                continue
            if not item.isfile() or item.size > 5_000_000:
                raise ValueError("Allowlisted input is not a bounded regular file")
            payload = archive.extractfile(item).read()
            path = output / wanted[item.name]
            if path.exists() and path.read_bytes() != payload:
                raise ValueError("Refusing to change an existing reference subset")
            path.write_bytes(payload)
            extracted.append({"archive_member": item.name, "path": str(path.relative_to(ROOT)), "bytes": len(payload),
                              "sha256": hashlib.sha256(payload).hexdigest()})
    if len(extracted) != len(wanted):
        raise ValueError("Missing required reference member")
    config = configparser.ConfigParser(interpolation=None)
    config.read(output / "ringdown_220_10M_source.ini")
    result = {"archive_sha256": receipt["sha256"], "products": extracted, "archive_members": members,
              "selected_configuration": {section: dict(config[section]) for section in config.sections()},
              "interpretation": "Published 10M companion fit is NOT the 10.5M discovery reference. Review all differences before using as benchmark.",
              "unresolved": ["Released configuration refers to high_f_cal ACF files at private machine paths",
                             "Extracted bilby_prod PSDs are NOT assumed identical to those high_f_cal ACFs",
                             "No archive scripts, shell commands or pickles were executed"],
              "script_sha256": sha256(Path(__file__))}
    (ROOT / "data/index/gw250114_reference_subset_manifest.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"extracted": extracted, "selected_configuration": result["selected_configuration"], "unresolved": result["unresolved"]}, indent=2), flush=True)


if __name__ == "__main__":
    main()
