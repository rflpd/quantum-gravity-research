#!/usr/bin/env python3
"""Archive local methods and small evidence products, verifying every member."""

from datetime import datetime, timezone
import hashlib
import io
import json
from pathlib import Path
import tarfile

ROOT = Path(__file__).resolve().parents[1]


def main():
    files = set()
    for directory in ("docs", "scripts", "tests", "native", "data/derived/messenger_reference_residuals",
                      "data/derived/black_hole_ringdown_forecast", "data/derived/gw250114-pilot",
                      "data/derived/gw250114-reference", "data/derived/physics-bridge-v3",
                      "data/derived/geometry-bridge-v1",
                      "data/derived/discovery-audit-v1",
                      "data/derived/discovery-filter-v1",
                      "data/derived/discovery-mediation-v1",
                      "data/derived/mediation-prior-art-v1",
                      "data/derived/mediation-phase-budget-v1",
                      "data/derived/theory-discovery-batch1-v1",
                      "data/derived/dirac-batch1-v1",
                      "data/derived/dirac-response-audit-v1",
                      "data/derived/rn-response-pilot-v1",
                      "data/derived/rn-validity-v1",
                      "data/derived/heavy-curvature-v1",
                      "data/derived/retarded-response-v1",
                      "data/derived/curved-response-v1",
                      "data/derived/scalar-loop-v1",
                      "data/derived/plane-wave-vertex-v1",
                      "data/derived/quartic-matching-v1",
                      "data/derived/eikonal-hierarchy-v1",
                      "data/derived/quartic-sign-v1",
                      "data/derived/separated-response-v1",
                      "data/derived/stress-bitensor-v1",
                      "data/derived/lightfront-response-v1",
                      "data/derived/strong-field-love-v1",
                      "data/derived/nled-boundary-v1",
                      "data/derived/nled-static-v1",
                      "data/derived/nled-log-v1",
                      "data/derived/nled-finite-v1",
                      "data/derived/nled-scattering-v1",
                      "data/derived/nled-curvature-v1",
                      "data/derived/nled-jet-v1",
                      "data/derived/nled-mode-projection-v1",
                      "data/derived/nled-gravity-constraints-v1",
                      "data/raw/physics-bridge-references/nled-scattering-v1",
                      "data/raw/physics-bridge-references/nled-static-v1",
                      "data/raw/physics-bridge-references/strong-field-love-v1",
                      "data/raw/physics-bridge-references/separated-response-v1",
                      "data/raw/physics-bridge-references/quartic-sign-v1",
                      "data/raw/physics-bridge-references/eikonal-hierarchy-v1",
                      "data/raw/physics-bridge-references/quartic-matching-v1",
                      "data/raw/physics-bridge-references/curved-response-v1",
                      "data/raw/physics-bridge-references/retarded-response-v1",
                      "data/raw/physics-bridge-references/heavy-curvature-v1",
                      "data/raw/physics-bridge-references/rn-pilot-dependency-v1",
                      "data/raw/physics-bridge-references/dirac-response-audit-v1",
                      "data/raw/physics-bridge-references/dirac-batch1-v1",
                      "data/raw/physics-bridge-references/theory-discovery-batch1-v1",
                      "data/raw/physics-bridge-references/mediation-phase-budget-v1",
                      "data/raw/physics-bridge-references/mediation-prior-art-v1",
                      "data/raw/physics-bridge-references/discovery-audit-v1",
                      "data/raw/physics-bridge-references/geometry-bridge-v1",
                      "data/raw/physics-bridge-references/geometry-first-law-v1",
                      "data/raw/physics-bridge-references/geometry-nonuniqueness-v1",
                      "data/raw/physics-bridge-references/ringdown-source-dee4418",
                      "data/raw/physics-bridge-references/beyond-kerr-subset-v1"):
        files.update(path for path in (ROOT / directory).rglob("*") if path.is_file())
    for pattern in ("README.md", "AGENT_HANDOFF.md", "requirements*.txt", "config/beyond_kerr_subset*.json", "config/physics_bridge_protocol*.json", "config/gw250114_ringdown*.json", "config/gw250114_reference_sampler_audit*.json", "config/gw250114_sensitivity_audit*.json", "data/index/messenger*.json",
                    "data/index/physics_bridge*.json", "data/derived/gw250114-ringdown/*/*.json",
                    "data/derived/gw250114-ringdown/*/*.csv", "data/derived/gw250114-ringdown/*/*.png",
                    "data/raw/physics-bridge-references/*.json", "data/raw/physics-bridge-references/*.ti",
                    "data/raw/physics-bridge-references/O4b_16KHZ_R1_strain_hdf_md5.txt",
                    "data/raw/physics-bridge-references/reviewed_subset/*.ini",
                    "data/raw/physics-bridge-references/reviewed_subset/*.toml",
                    "data/raw/physics-bridge-references/reviewed_subset/*.md",
                    "data/verification/*20260914.log", "data/verification/research_environment_20260914_ringdown.txt",
                    "config/gw250114_multimode*.json", "data/raw/physics-bridge-references/multimode_configs_v1/*.ini",
                    "data/verification/*20260915.log",
                    "data/verification/geometry_nonuniqueness_*20260917.log",
                    "config/geometry_bridge*.json", "data/index/geometry_bridge*.json",
                    "config/discovery_*.json", "data/verification/discovery_*20260917.log",
                    "data/verification/discovery_*20260918.log", "data/index/mediation_phase_calibration_v1.json",
                    "data/verification/discovery_*20260919.log",
                    "data/verification/discovery_*20260920.log",
                    "data/index/gw250114*.json", "data/index/dilaton*.json",
                    "data/index/heavy_curvature*.json",
                    "data/index/retarded_response*.json",
                    "data/index/curved_response*.json",
                    "data/index/scalar_loop*.json",
                    "data/index/plane_wave_vertex*.json",
                    "data/index/quartic_matching*.json",
                    "data/index/eikonal_hierarchy*.json",
                    "data/index/quartic_sign*.json",
                    "data/index/separated_response*.json",
                    "data/index/stress_bitensor*.json",
                    "data/index/lightfront_response*.json",
                    "data/index/strong_field_love*.json",
                    "data/index/nled_boundary*.json",
                    "data/index/nled_static*.json",
                    "data/index/nled_log*.json",
                    "data/index/nled_finite*.json",
                    "data/index/nled_scattering*.json",
                    "data/index/nled_curvature*.json",
                    "data/index/nled_jet*.json",
                    "data/index/nled_mode_projection*.json",
                    "data/index/nled_gravity_constraints*.json",
                    "data/raw/gw250114-pilot/*.json", "data/raw/messenger-kernels/*.tf",
                    "data/raw/messenger-kernels/*.ti", "data/raw/messenger-kernels/*.tsc",
                    "data/raw/messenger-kernels/*.lbl", "data/verification/research_tests_20260914*.log",
                    "data/verification/research_environment_20260914*.txt"):
        files.update(ROOT.glob(pattern))
    files = sorted(path for path in files if path.is_file() and not path.is_symlink()
                   and "__pycache__" not in path.parts and path.suffix != ".pyc")
    if any(path.stat().st_size > 50_000_000 for path in files):
        raise ValueError("Unexpected large checkpoint member; review scope")
    created = datetime.now(timezone.utc)
    directory = ROOT / "data/verification"
    directory.mkdir(parents=True, exist_ok=True)
    path = directory / f"research_checkpoint_{created.strftime('%Y%m%dT%H%M%S%fZ')}.tar.gz"
    records = {}
    with tarfile.open(path, "x:gz") as archive:
        for member in files:
            name = str(member.relative_to(ROOT))
            payload = member.read_bytes()
            records[name] = {"bytes": len(payload), "sha256": hashlib.sha256(payload).hexdigest()}
            info = tarfile.TarInfo(name)
            info.size = len(payload)
            info.mtime = int(member.stat().st_mtime)
            archive.addfile(info, io.BytesIO(payload))
        manifest = json.dumps({"created_utc": created.isoformat(), "files": records,
            "scope": "Local methods, notes, tests, small evidence products and bulk-data recovery manifests",
            "excluded": "Large raw observations, environment binaries and unrelated private configuration",
            "limitation": "Local snapshot only; no off-machine backup or public archive"}, indent=2).encode() + b"\n"
        info = tarfile.TarInfo("CHECKPOINT_MANIFEST.json")
        info.size = len(manifest)
        archive.addfile(info, io.BytesIO(manifest))
    with tarfile.open(path, "r:gz") as archive:
        for name, entry in records.items():
            payload = archive.extractfile(name).read()
            if len(payload) != entry["bytes"] or hashlib.sha256(payload).hexdigest() != entry["sha256"]:
                raise ValueError(f"Archive member failed verification: {name}")
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    path.with_suffix(path.suffix + ".sha256").write_text(f"{digest}  {path.name}\n")
    print(json.dumps({"path": str(path), "verified_members": len(records), "bytes": path.stat().st_size,
                      "sha256": digest}, indent=2))


if __name__ == "__main__":
    main()
