# Prospective provenance replay after the occupied-bank review

2026-10-25. The first B campaign is terminal and all scientific gates
passed. Its internal review found one omitted directly used helper hash
and a deadline that did not interrupt the initial synchronous symbol
stage. The original code, protocol, report and their limitations remain
frozen. A current helper hash alone cannot retroactively complete that
campaign's input freeze.

This narrowly supersedes the earlier no-follow-on-execution rule only
to reproduce the SAME eight tasks under a complete pre-execution direct
dependency receipt and an external whole-process deadline. No algorithm,
source, physical case, quadrature, gate or acceptance threshold changes.
It is a reproducibility check, not additional scientific progress or a
wider numerical search. The omitted helper is
scripts/holographic_bulk_radial_source_contraction.py, whose grid is
called by the original cap_transform.

Before execution, save the original twelve inputs plus that helper,
this protocol, the original report, and Python/NumPy/SciPy versions in
a separate manifest. Copy the helper and this protocol to the audit
directory. Run the unchanged script into the new output directory
data/derived/holographic-bulk-occupied-bank-replay-v1 using

```
timeout --signal=TERM --kill-after=5s 580s python3 -u \
  scripts/holographic_bulk_occupied_bank.py \
  --output data/derived/holographic-bulk-occupied-bank-replay-v1
```

The external timeout covers symbol preparation, workers and report
creation. Its process-group signal covers worker descendants too.
Preserve the external exit status even if timeout prevents a normal
scientific report; do not retry. Both executions' recorded computation
times must total less than600seconds and their artifacts less than1GB.
The original took2.955264seconds, leaving ample room under this stricter
whole-process bound.

Acceptance requires all ten unchanged scientific gates, exact equality
of saved numeric arrays for every original/replay task and both radial
tables, unchanged pre-execution input hashes, and the resource bounds.
Timing and JSON provenance metadata naturally differ; never compare
those as scientific values. A discrepancy is retained as a failed
reproducibility result, not repaired by widening tolerances.

This replay does not provide a global numerical error certificate or
alter the original run's incomplete manifest. It supplies a separate
reproduced result with the missing helper covered from before execution.
