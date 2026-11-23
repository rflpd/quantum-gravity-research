#!/usr/bin/env python3
"""Build a local adapter against the installed, unchanged TudatPy 1.0.0 kernel."""

import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import sysconfig

import tudatpy

ROOT = Path(__file__).resolve().parents[1]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--module", choices=["messenger_media_time", "messenger_doppler_trace"], default="messenger_media_time")
    args = parser.parse_args()
    if tudatpy.__version__ != "1.0.0" or sys.version_info[:2] != (3, 10):
        raise RuntimeError("Build with .tools/tudat/bin/python and TudatPy 1.0.0")
    prefix = Path(sys.prefix)
    kernel = Path(tudatpy.__file__).parent / "kernel.so"
    source = ROOT / "native" / (args.module + ".cpp")
    pybind = ROOT / ".tools/native-build-deps/pybind11/include"
    if not pybind.is_dir():
        raise RuntimeError("Install pybind11==3.0.1 into .tools/native-build-deps first")
    output = ROOT / ".tools/native"
    output.mkdir(parents=True, exist_ok=True)
    extension = output / (args.module + sysconfig.get_config_var("EXT_SUFFIX"))
    cmd = ["g++", "-std=c++17", "-O2", "-shared", "-fPIC", "-fvisibility=hidden",
           "-I" + str(pybind), "-I" + sysconfig.get_paths()["include"],
           "-I" + str(prefix / "include"), "-I" + str(ROOT / ".tools/tudat-build/include/eigen3"),
           str(source), str(kernel), "-Wl,-rpath," + str(kernel.parent), "-o", str(extension)]
    subprocess.run(cmd, check=True)
    report = {"command": cmd, "tudatpy_version": tudatpy.__version__,
              "python": sys.executable, "source_sha256": hashlib.sha256(source.read_bytes()).hexdigest(),
              "kernel_path": str(kernel), "kernel_sha256": hashlib.sha256(kernel.read_bytes()).hexdigest(),
              "extension_path": str(extension.relative_to(ROOT)),
              "extension_sha256": hashlib.sha256(extension.read_bytes()).hexdigest(),
              "pybind11_build_version": "3.0.1", "scope": "Pilot timing adapter or read-only Doppler trace; installed kernel and raw tables unchanged"}
    (ROOT / "data/index" / (args.module + "_build.json")).write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
