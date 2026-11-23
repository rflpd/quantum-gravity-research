"""Load the narrowly version-pinned native ionosphere time adapter."""

import hashlib
import json
from pathlib import Path
import sys

import tudatpy

ROOT = Path(__file__).resolve().parents[1]


def load_adapter():
    if tudatpy.__version__ != "1.0.0":
        raise RuntimeError("Timing adapter requires the reviewed TudatPy 1.0.0 conversion path")
    manifest = json.loads((ROOT / "data/index/messenger_media_time_build.json").read_text())
    paths = [(ROOT / "native/messenger_media_time.cpp", "source_sha256"),
             (ROOT / manifest["extension_path"], "extension_sha256"),
             (Path(tudatpy.__file__).parent / "kernel.so", "kernel_sha256")]
    for path, key in paths:
        if hashlib.sha256(path.read_bytes()).hexdigest() != manifest[key]:
            raise RuntimeError(f"Timing adapter build mismatch: {path}")
    sys.path.insert(0, str(ROOT / ".tools/native"))
    import messenger_media_time
    return messenger_media_time, manifest
