# Corrected factorized probe evidence protocol

The original waiting probe was interrupted intentionally after static review,
while blocked on the production lock and before its output directory existed.
Retain its source/protocol and review; do not describe that interruption as a
numerical failure or a production restart. Dense production is unaffected.

Use the same eight physical comparisons and three timing triples as the
original protocol, with unchanged rank64 and state parameters. This version
adds immutable per-evaluation start, raw-array, comparison and result artifacts.
Every successful timed output and comparison is retained. On an exception,
save a failure receipt with the current phase, trace and completed measurements.
Raw NPZ arrays retain malformed or nonfinite outputs without invalid JSON.
If field evaluation raises before returning arrays, record the start/exception;
there is no output array to save. No partial experiment can claim completion.

Save the exact P/Pz and both factors for every factorized evaluation, including
timed cases. Require finite residual certificates with relative upper<1e-12,
independently of empirical physical checks at rtol2e-12/atol2e-14. The matrix
gate does not certify rounded field evaluation or physical response accuracy.
Residual certification, source constructors and evidence I/O are excluded
from field timings; certificate time is separately recorded.

Verify progress/manifest identity before reading references, and rehash the
four consumed checkpoint files against their sealed hashes at completion.
Store selected reference hashes and before/after loaded-file inventories.
Hold shared guard/run locks in production's lock order throughout. Do not
edit or rerun completed production, bypass locks, or overwrite prior evidence.

The new output is data/derived/holographic-bulk-factorized-probe-v2.
This is exploratory evidence, not adoption. Timing triples do not control
all CPU/cache/thermal effects or establish parallel throughput. Full rounded
reassociation/jet/stress and Green-response error controls, broader physical
coverage and explicit reviewed migration remain necessary.
