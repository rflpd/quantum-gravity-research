# Isolated native-arithmetic compatibility pilot

## Reason and Isolation

During the higher-resolution assembly, inspection showed the production
interpreter uses mpmath 1.2.1 with its `python` backend; gmpy2 was absent.
The installed `mpmath.libmp.backend` source explicitly supports gmpy2 and the
`MPMATH_NOGMPY` opt-out. No production package, code, precision, or protocol
was changed. The high assembly continued in its original Python-backend
process and subsequently completed; see the separate assembly batch record.

A separate environment `.venv-mp-native-2.3.1` was created with
`python3 -m venv --system-site-packages`. It inherits the same system Python
3.12.3, mpmath 1.2.1, NumPy 1.26.4, SciPy 1.11.4, and SymPy 1.12. Only
gmpy2 2.3.1 was added inside that environment, using a binary wheel and
`--no-deps`. The production interpreter was subsequently checked again:
backend remains `python` and gmpy2 remains unavailable there.

The maintained package describes a C extension for multiple-precision
arithmetic: https://pypi.org/project/gmpy2/ (inspected 2026-09-27). This
description is motivation for testing, not evidence of a speedup here.
The attempted mpmath online setup page returned HTTP 403; backend behavior
was inspected in the locally installed source instead.

## Installation Provenance

- Pin: `data/software/gmpy2-2.3.1/requirements.txt`.
- pip receipt: `data/software/gmpy2-2.3.1/install-report.json`.
- Download: `https://files.pythonhosted.org/packages/e1/10/85f4057c13f8bb04daa44b88b1d9adee109791ad69b98135f8a07e65036d/gmpy2-2.3.1-cp312-cp312-manylinux2014_x86_64.manylinux_2_17_x86_64.manylinux_2_28_x86_64.whl`.
- Wheel SHA256: `9e9cc3703df3bf740f87744cd9816c3bb65da68a605d31d38173c38414dfb516`.
- Observed native backend: `gmpy`; gmpy2 2.3.1, GMP 6.3.0,
  MPFR 4.2.2, MPC 1.4.0.

Installation command, run once after the environment was created:

```sh
.venv-mp-native-2.3.1/bin/python -m pip install --only-binary=:all: --no-deps --report data/software/gmpy2-2.3.1/install-report.json -r data/software/gmpy2-2.3.1/requirements.txt
```

## Retained Probes

`scripts/sgb_backend_probe_run.py` executes fixed read-only compatibility
cases and retains commands, versions, environment settings, elapsed time,
return code, output, and hashes in unique directories under
`data/derived/sgb-backend-probe-v1/<backend>/<case>`. It does not overwrite an
earlier case or select a retry. All four recorded probe processes exited 0:

| Backend | Case | Session | Wall seconds |
| --- | --- | ---: | ---: |
| gmpy | high-pilot | 61018 | 45.06543795199832 |
| python | high-pilot | 82337 | 58.350551893003285 |
| gmpy | baseline-probes | 55175 | 23.238576637988444 |
| gmpy | reference | 19263 | 8.830581207002979 |

Commands (each has already run; output directories are exclusive):

```sh
python3 scripts/sgb_backend_probe_run.py --backend gmpy --case high-pilot
python3 scripts/sgb_backend_probe_run.py --backend python --case high-pilot
python3 scripts/sgb_backend_probe_run.py --backend gmpy --case baseline-probes
python3 scripts/sgb_backend_probe_run.py --backend gmpy --case reference
```

High-pilot runs invoke the unchanged design runner with
`--level high --pilot --verify`. All six frozen columns (0,1011,2019-2022),
raw and corrected products, exactly match the saved longdouble arrays over
all 2313 points. Both runs have identical stdout hashes and empty stderr.
This is NOT full 2023-column replay; no final normalized matrix is rebuilt
by the pilot branch.

The native baseline probe case reproduces all 30 saved v2 point records for
all four fits, both 100/120-digit calculations, and geometry checks exactly.
The reference case passes both degree-layout zero-error controls and the
selected coefficient unscaling controls. An earlier unwrapped native
reference invocation also passed (78977); it is not used for timing.

## Limits and Decision

The high-pilot timing ratio is about 1.29, but these are single sequential
measurements under a competing 32-worker assembly. They are not an isolated,
repeated benchmark, a whole-workflow speed estimate, or grounds to promise
faster research. Do not attribute every timing difference to the backend.

The isolated native environment is a candidate for further exact replay,
not an implicitly changed default. Full high-resolution numerical replay is
still mandatory before fits, with the actual interpreter/backend recorded.
Passing six columns and 30 geometry points does not qualify every column,
source, recovery, or future parameter regime. Any mismatch must be retained
and investigated without weakening gates or overwriting old evidence.

Cross-backend numerical agreement is not independent physical validation,
new physics, or evidence that the candidate gravity theory is correct.
