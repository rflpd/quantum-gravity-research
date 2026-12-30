"""Replay named declarations in a trusted standalone Lean source file."""
import argparse
import hashlib
from pathlib import Path
import re
import shutil
import subprocess
import sys

FOUNDATIONS = {"propext", "Classical.choice", "Quot.sound"}


def verify(path, names, compiler=None):
    source = path.resolve()
    pin = (source.parent / "lean-toolchain").read_text().strip()
    version = re.fullmatch(r"leanprover/lean4:v(\d+\.\d+\.\d+)", pin)
    if not version:
        raise ValueError(f"unsupported toolchain pin {pin!r}")
    for name in names:
        if not all(part.isidentifier() for part in name.split(".")):
            raise ValueError(f"expected a qualified declaration name, got {name!r}")
    tool = Path(".local/einstein/tools") / f"lean-{version[1]}-linux/bin/lean"
    executable = compiler or (str(tool.resolve()) if tool.is_file() else shutil.which("lean"))
    if not executable:
        raise ValueError(f"install {pin} or specify --lean")
    command = [str(Path(executable).absolute())]
    found = subprocess.check_output(command + ["--short-version"], cwd=source.parent,
                                    text=True, timeout=30).strip()
    if found != version[1]:
        raise ValueError(f"expected Lean {version[1]}, found {found}")
    blob = source.read_bytes()
    print(path, hashlib.sha256(blob).hexdigest(), "Lean", found, flush=True)
    queries = "".join(f"\n#check {name}\n#print axioms {name}\n" for name in names)
    check = subprocess.run(command + ["--trust=0", "-DwarningAsError=true", "--stdin"],
                           cwd=source.parent, input=blob.decode() + queries,
                           text=True, capture_output=True, timeout=180)
    print(check.stdout, end="")
    if check.stderr:
        print(check.stderr, file=sys.stderr, end="")
    check.check_returncode()
    for name in names:
        pattern = rf"^'{re.escape(name)}' (?:does not depend on any axioms|depends on axioms: \[([^\]]*)\])$"
        reports = re.findall(pattern, check.stdout, flags=re.MULTILINE)
        if not reports:
            raise ValueError(f"no recognized axiom report for {name}")
        for report in reports:
            unexpected = set(filter(None, map(str.strip, report.split(",")))) - FOUNDATIONS
            if unexpected:
                raise ValueError(f"review additional dependencies of {name}: {sorted(unexpected)}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("names", nargs="+")
    parser.add_argument("--lean", type=Path)
    args = parser.parse_args()
    try:
        verify(args.source, args.names, args.lean)
    except (OSError, ValueError, subprocess.SubprocessError) as error:
        parser.exit(1, f"{error}\n")
