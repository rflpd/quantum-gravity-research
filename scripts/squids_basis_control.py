"""Build only inspected conversion fragments and local exact-decay controls."""
import hashlib
import json
from pathlib import Path
import subprocess


def main():
    root = Path(__file__).resolve().parents[1]
    folder = root/'data/raw/squids-basis-v1'
    receipt = json.loads((folder/'receipts.json').read_text())
    for row in receipt['sources']:
        if hashlib.sha256((folder/Path(row['path']).name).read_bytes()).hexdigest()!=row['sha256']:
            raise ValueError('Source changed')
    out = root/'data/derived/squids-basis-control-v1'
    out.mkdir(exist_ok=False)
    binary = out/'control'
    command = ['g++', '-std=c++17', '-O2', '-Wall', '-Wextra', str(root/'native/squids_basis_control.cpp'), '-o', str(binary)]
    build = subprocess.run(command, capture_output=True, text=True)
    (out/'build.log').write_text(build.stdout+build.stderr)
    build.check_returncode()
    run = subprocess.run([str(binary)], capture_output=True, text=True, check=True)
    result = json.loads(run.stdout)
    paths = [root/'native/squids_basis_control.cpp', Path(__file__), folder/'receipts.json', binary,
             root/'data/derived/nusquids-basis-contract-v1/report.json']
    result.update(compiler=subprocess.check_output(['g++', '--version'], text=True).splitlines()[0],
        command=command, squids_commit=receipt['commit'],
        hashes={str(p.relative_to(root)):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths})
    (out/'report.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
