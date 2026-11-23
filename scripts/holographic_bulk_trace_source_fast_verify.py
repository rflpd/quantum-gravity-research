"""Bounded equivalence and under-load timing check for trace-only evaluation."""
import hashlib
import json
from pathlib import Path
from time import perf_counter
import numpy as np
from holographic_bulk_trace_source_fast import TraceSource


def main():
    root = Path(__file__).resolve().parents[1]
    out = root/'data/derived/holographic-bulk-trace-source-fast-v1'
    out.mkdir(parents=True, exist_ok=False)
    calc = TraceSource(source=8, size=129)
    z = .16
    start = perf_counter()
    tensor, scalar = calc.preparation_tensor(z)
    full_seconds = perf_counter()-start
    start = perf_counter()
    fast_scalar, fast_preparation = calc.traces(z)
    fast_seconds = perf_counter()-start
    errors = [float(np.max(abs(a-b))/max(np.max(abs(a)), 1e-14))
              for a, b in ((scalar, fast_scalar), (z*z*tensor[0], fast_preparation))]
    paths = ['scripts/holographic_bulk_trace_source_fast.py',
             'scripts/holographic_bulk_trace_source_fast_verify.py',
             'scripts/holographic_bulk_preparation_tail.py',
             'tests/test_holographic_bulk_trace_source_fast.py']
    report = dict(config=dict(source=8, size=129, z=z), relative_errors=errors,
                  full_seconds=full_seconds, fast_seconds=fast_seconds,
                  timing_scope='Single sequential comparison during other CPU work, not a controlled benchmark.',
                  threshold=1e-10, passed=bool(max(errors) < 1e-10),
                  sha256={p: hashlib.sha256((root/p).read_bytes()).hexdigest() for p in paths})
    with (out/'report.json').open('x') as stream:
        json.dump(report, stream, indent=2, allow_nan=False)
    print(json.dumps(report), flush=True)
    if not report['passed']:
        raise SystemExit('Trace-only equivalence failed; report retained.')


if __name__ == '__main__':
    main()
