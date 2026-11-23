#!/usr/bin/env python3
"""Acquire and statically inventory approved response sources; never evaluate code."""

import argparse
from datetime import datetime, timezone
import fcntl
from fractions import Fraction
import io
import json
from pathlib import Path, PurePosixPath
import re
import shutil
import stat
import time
from urllib.request import Request, urlopen
import zipfile

from geometry_bridge_benchmark import ROOT, check_budget, digest, validate_pdf

CONFIG = ROOT / "config/discovery_dirac_response_audit_v1.json"
CONTRACT = ROOT / "docs/dirac_response_audit_contract_20260918.md"
MANIFEST_HASH = "7c06eee14d8a84e2cd58c4b43400521f8304d6271b1a38ee6610fe94d3df2e26"
CONTRACT_HASH = "f0e7aa9fb9478016e139394a651e8bec7c0d6c06cfaf9dfc161b6f7a705b3534"
RAW = ROOT / "data/raw/physics-bridge-references/dirac-response-audit-v1"
OUTPUT = ROOT / "data/derived/dirac-response-audit-v1"


def lexical_inventory(payload):
    """Index source definitions without parsing or evaluating Wolfram expressions."""
    text = payload.decode("ascii")
    symbol = r"(?:\\\[[A-Za-z]+\]|[A-Za-z$])(?:\\\[[A-Za-z]+\]|[A-Za-z0-9$])*"
    headers = re.compile(r"^(" + symbol + r")\[y_\]\s*=", re.MULTILINE)
    definitions = [{"name": m.group(1), "line": text.count("\n", 0, m.start()) + 1}
                   for m in headers.finditer(text)]
    without_comments = re.sub(r"\(\*.*?\*\)", "", text, flags=re.DOTALL)
    bodies = headers.sub("", without_comments)
    symbols = sorted(set(re.findall(symbol, bodies)))
    terms = ("Precision", "Chebyshev", "Convergence", "Eigenvalues", "FindRoot",
             "NDSolve", "NSolve", "LinearSolve", "Import", "Export", "Run", "rho",
             "q", "electron", "fermion", "error")
    return {"lines": len(text.splitlines()), "definitions": definitions,
            "definition_count": len(definitions), "rhs_symbols_lexical": symbols,
            "exact_case_token_counts": {term: len(re.findall(r"\b" + term + r"\b", bodies))
                                        for term in terms},
            "comments": re.findall(r"\(\*(.*?)\*\)", text, flags=re.DOTALL),
            "limitation": "Lexical index only, not full Wolfram parsing, algebra validation or execution"}


def matching_checks():
    # Cheung-Remmen (3.8): a1,a2 in e^4/(pi^2 m^4), b1,b2,b3 in e^2/(pi^2 m^2).
    F = Fraction
    source = {"dirac": (F(1, 1440), F(7, 5760), -F(1, 576), F(13, 1440), -F(1, 1440)),
              "scalar": (F(7, 23040), F(1, 23040), F(1, 1152), F(1, 1440), F(1, 2880))}
    expected = {"dirac": (F(1, 576), -F(13, 1440), F(1, 1440), -F(1, 576), F(7, 1440)),
                "scalar": (-F(1, 1152), -F(1, 1440), -F(1, 2880), F(1, 4608), F(1, 5760))}
    expected_invariants = {"dirac": (-24, 16, 2, -22, 28), "scalar": (-3, 7, -1, -4, 1)}
    results = {}
    for name, (a1, a2, b1, b2, b3) in source.items():
        coefficients = (-b1, -b2, -b3, a1 - 2*a2, 4*a2)
        c4, c5, c6, c7, c8 = coefficients
        invariants = (2880*(c5+c6), 5760*(4*c7+2*c8), 2880*c6,
                      2880*(c5+2*c6), 5760*c8)
        results[name] = {"c4_c5_c6_c7_c8": [str(v) for v in coefficients],
            "d0A_d0B_d6A_d9A_d9B": [str(v) for v in invariants],
            "coefficient_map_pass": coefficients == expected[name],
            "invariant_map_pass": invariants == expected_invariants[name]}
    return {"models": results, "all_pass": all(r["coefficient_map_pass"] and r["invariant_map_pass"]
                                                for r in results.values()),
            "limitation": "Exact rational bookkeeping of transcribed published coefficients, not a new loop or QNM calculation"}


def validate_inputs(payload, free_bytes):
    if digest(payload) != MANIFEST_HASH or digest(CONTRACT.read_bytes()) != CONTRACT_HASH:
        raise ValueError("Frozen manifest or execution contract changed")
    config = json.loads(payload)
    check_budget(config, free_bytes - config["resources"]["additional_metadata_reserve_bytes"])
    for name, expected in config["dependencies"].items():
        if digest((ROOT / name).read_bytes()) != expected:
            raise ValueError(f"Frozen dependency changed: {name}")
    return config


def inventory_zip(payload, limits):
    records = []
    with zipfile.ZipFile(io.BytesIO(payload)) as archive:
        members = archive.infolist()
        if len(members) > limits["archive_members_max"]:
            raise ValueError("Archive member count exceeds ceiling")
        names, total = set(), 0
        for info in members:
            name = info.filename
            path = PurePosixPath(name)
            if (not name or path.is_absolute() or ".." in path.parts or "\\" in name
                    or ":" in name or "\x00" in name or str(path) in names):
                raise ValueError("Unsafe or duplicate archive member path")
            names.add(str(path))
            mode = info.external_attr >> 16
            if stat.S_ISLNK(mode) or info.flag_bits & 1:
                raise ValueError("Archive symlink or encryption is not allowed")
            if stat.S_IFMT(mode) not in (0, stat.S_IFREG, stat.S_IFDIR):
                raise ValueError("Unsupported archive member type")
            total += info.file_size
            if (info.file_size > limits["archive_member_bytes_max"]
                    or total > limits["archive_uncompressed_bytes_max"]):
                raise ValueError("Archive uncompressed size exceeds ceiling")
        for info in members:
            with archive.open(info) as stream:
                member = stream.read(limits["archive_member_bytes_max"] + 1)
            if len(member) != info.file_size:
                raise ValueError("Archive member size mismatch")
            record = {"name": info.filename, "directory": info.is_dir(),
                "bytes": len(member), "compressed_bytes": info.compress_size,
                "crc32": f"{info.CRC:08x}", "sha256": digest(member)}
            if info.filename in ("RegMoncriefCoeffs.m", "MoncriefEFTCorrections.m"):
                record["static_index"] = lexical_inventory(member)
            records.append(record)
    return records


def retained_bytes(config, raw=RAW):
    raw = Path(raw)
    expected = {s["name"] for s in config["sources"]}
    expected |= {name + ".receipt.json" for name in list(expected)}
    if raw.exists() and any(p.name not in expected or not p.is_file() or p.is_symlink()
                            for p in raw.iterdir()):
        raise ValueError("Unexpected cache member; inspect without deleting")
    source_bytes = sum(p.stat().st_size for p in raw.glob("*")
                       if not p.name.endswith(".receipt.json"))
    receipt_bytes = sum(p.stat().st_size for p in raw.glob("*.receipt.json"))
    r = config["resources"]
    if (source_bytes > r["new_stored_source_bytes_max"]
            or receipt_bytes > r["additional_metadata_reserve_bytes"]
            or source_bytes + receipt_bytes > r["source_bytes_including_receipts_max"]):
        raise ValueError("Source or receipt ceiling exceeded")
    return source_bytes, receipt_bytes


def validate_asset(payload, item, limits):
    if len(payload) > item["maximum_bytes"]:
        raise ValueError("Source exceeds its byte ceiling")
    if item["kind"] == "pdf":
        validate_pdf(payload, item["maximum_bytes"])
        return None
    if item["kind"] == "zip":
        return inventory_zip(payload, limits)
    raise ValueError("Unsupported source kind")


def acquire(config, fetch=False, raw=RAW):
    records = []
    raw = Path(raw)
    for item in config["sources"]:
        path = raw / item["name"]
        receipt_path = path.with_suffix(path.suffix + ".receipt.json")
        if not path.exists():
            if not fetch:
                raise FileNotFoundError(f"Missing source: {path}; use --fetch-sources")
            if receipt_path.exists():
                raise ValueError("Orphaned receipt; explicitly restore matching payload")
            with urlopen(Request(item["url"], headers={"User-Agent": "local-physics-source-audit"}),
                         timeout=30) as response:
                payload = response.read(item["maximum_bytes"] + 1)
                resolved_url = response.geturl()
            validate_asset(payload, item, config["resources"])
            receipt = {"url": item["url"], "resolved_url": resolved_url,
                "version": item["version"], "bytes": len(payload), "sha256": digest(payload),
                "retrieved_utc": datetime.now(timezone.utc).isoformat(),
                "integrity": "First-retrieval hash, not publisher attestation"}
            raw.mkdir(parents=True, exist_ok=True)
            with path.open("xb") as stream:
                stream.write(payload)
            with receipt_path.open("x") as stream:
                json.dump(receipt, stream, indent=2)
                stream.write("\n")
        payload = path.read_bytes()
        members = validate_asset(payload, item, config["resources"])
        receipt = json.loads(receipt_path.read_text())
        if (receipt["url"] != item["url"] or receipt["version"] != item["version"]
                or receipt["bytes"] != len(payload) or receipt["sha256"] != digest(payload)):
            raise ValueError("Pinned source receipt mismatch")
        retained_bytes(config, raw)
        records.append({"path": str(path.relative_to(ROOT)) if path.is_relative_to(ROOT)
                        else str(path), **receipt, "archive_members": members})
    return records


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--fetch-sources", action="store_true")
    args = parser.parse_args()
    config = validate_inputs(CONFIG.read_bytes(), shutil.disk_usage(ROOT).free)
    OUTPUT.mkdir(parents=True, exist_ok=True)
    with (OUTPUT / ".acquisition.lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        retained_bytes(config)
        created = datetime.now(timezone.utc)
        report = {"created_utc": created.isoformat(), "fetch_requested": args.fetch_sources,
            "manifest_sha256": MANIFEST_HASH, "contract_sha256": CONTRACT_HASH,
            "script_sha256": digest(Path(__file__).read_bytes()),
            "verified_dependencies": config["dependencies"], "status": "STARTED"}
        started, failure = time.monotonic(), None
        try:
            report["sources"] = acquire(config, args.fetch_sources)
            report["matching_checks"] = matching_checks()
            if not report["matching_checks"]["all_pass"]:
                raise ValueError("Transcribed matching bookkeeping check failed")
            report["status"] = "STATIC_SOURCES_VERIFIED_NO_AUTHOR_CODE_EXECUTED"
        except Exception as error:
            failure = error
            report.update(status="FAILED_PRESERVED", error=f"{type(error).__name__}: {error}")
        finally:
            payload_bytes, receipt_bytes = retained_bytes(config)
            report.update(payload_bytes=payload_bytes, receipt_bytes=receipt_bytes,
                source_bytes_including_receipts=payload_bytes + receipt_bytes,
                cumulative_counted_acquisition_bytes=(
                    config["resources"]["previous_counted_acquisition_bytes"] + payload_bytes + receipt_bytes),
                acquisition_or_verification_seconds=time.monotonic() - started,
                free_bytes_after=shutil.disk_usage(ROOT).free,
                limitation="ZIP parsed and CRC checked, not extracted or executed; no numerical science")
            path = OUTPUT / f"sources_{created.strftime('%Y%m%dT%H%M%S%fZ')}.json"
            with path.open("x") as stream:
                json.dump(report, stream, indent=2)
                stream.write("\n")
            print(json.dumps({"report": str(path), "status": report["status"],
                "retained_source_bytes": payload_bytes + receipt_bytes,
                "cumulative_counted_acquisition_bytes": report["cumulative_counted_acquisition_bytes"]}, indent=2))
        if failure:
            raise failure


if __name__ == "__main__":
    main()
