# Physical Source and Fixed-Baseline Fits

## Question and Scope

Can the retained numerical method solve the leading rotating scalar-Gauss-Bonnet
metric correction for its actual model source, rather than a manufactured
known-answer source? Fixed exact-binary64 spin 0.85, n26/L30, unchanged scalar
degree128/angular64 coefficients, weights and QR cutoff. Coupling is factored
out. This is a model calculation, not telescope data or a new theory.

Previous turn classification: progress. The terminal source reconstruction and
weight replay were observed successfully, supplying evidence required before fits.
The previously closed heavy-field reach route remains closed under its stated
assumptions; no new evidence here warrants reopening it.

## Source Checks

Protocol: [frozen pilot](sgb_physical_pilot_protocol.json).
All 2313 source points pass; the full fresh same-code reconstruction exited 0
(session 61391). Its receipt is
`data/derived/sgb-physical-source-cache-v1/replay.json`.
All six pilot point hashes are exactly retained in the full report.

- Full 4x4 source matrices agree at 60 serialized digits at 100/120 digits.
- Binary64 conversions agree across precisions and the decimal cache.
- Maximum sampled background vacuum residual: 2.6046019504989157e-90.
- Maximum sampled scalar PDE residual: 3.4906428614117985e-15.
- No failed indices. These are sampled checks, not a global truncation bound.
- Conversion agreement is not exact midpoint rounding certification.

The weight audit and its replay exited 0 (sessions 3796 and 35206).
Inherited weights are unchanged. The new weighted RHS is explicitly different
from the manufactured RHS; maximum absolute difference 0.0009614443999552951.
Weighting is not an invariant error norm or a noise model.

## Four Fits

New wrapper `scripts/sgb_physical_qr.py` reuses only the retained QR worker,
with explicit actual-source RHS and baseline-design routing. It checks source,
weight, design replay, structure/action and dependency hashes before solving,
and rechecks inputs afterwards. No older hashed research script was modified.

All four fits exited 0 in session 14256. Four worker processes were observed
running with one numerical thread each; not 32 active solve threads. Two arms,
two repetitions each, gelsy cutoff 1e-11, full rank 1543 in every fit.

| Arm | Weighted training max | Training L2 | Stationarity max |
| --- | --- | --- | --- |
| Raw | 8.198269578516053e-11 | 3.3813594809217826e-10 | 2.6319125291374656e-14 |
| Corrected | 1.417259275466687e-14 | 1.3319484540894819e-13 | 1.5304779931374257e-14 |

Both solution repetition pairs are exactly equal. Audit and audit replay exited
0 (sessions 61396 and 95418). These audits reconstruct inputs, validate hashes
and compare repeats; they are not additional fresh solves or independent
physical validation. No fit acceptance threshold was retrospectively imposed.

## Reproduction

Run from `/home/rfl/jwst`, with `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1`:

```bash
python3 scripts/sgb_physical_source_cache.py --verify
python3 scripts/sgb_physical_weight_audit.py --verify
python3 scripts/sgb_physical_qr.py --audit --verify
```

Original fit command: `python3 scripts/sgb_physical_qr.py` with the same environment.
Its output directory is create-only; do not rerun over existing results.

SHA256 records:

```text
source script e67a0b6c9496766b5b4b8b0e7d866a07e1da43396fc40937a42c9dad50a44691
source report 182549f7d3fea45896b0b5db60a61649cf0406d17b304baa7abaf891f544e548
source archive 5b73df1178b54219f0b8e331878578be1cd075a9e73ace02fd1752f44dd99df5
pilot protocol bdc7b095dbc7296384ab576ae639e9b2fc7439d231d09a3e22a2f2d334bbc789
weight report 1122b3eea82ebe63a276cb495f369bbab01fdd4e291a12e99cb1c4ba2b9b620b
QR wrapper ed55414f7a72490fcfef3d6437091b87ff198d7f88aec56f578e4245b38f5c0f
fit comparison c96b55f5d5311ed283b0360bc6134b3bf3c6136a800e3fd9af4c685da6163c1f
```

## Next Decision Gate

Recover all four coefficient vectors at 100/120 digits with 70-digit agreement,
retaining 80-digit disagreements. The old multi-resolution recovery engine
expects structured `levels` and `recovery` protocol entries; the current frozen
physical protocol has different structure. Add an explicit compatible wrapper
or new recovery script, not an implicit old-dataset route or protocol rewrite.

Then use original18 plus frozen30 diagnostic coordinates and freshly evaluated
physical sources. Evaluate full L[h]-S_R; there is no known physical target
metric to subtract. Fit Ricci source without trace reversal. For ingoing
diagnostics trace-reverse the residual before lowering its second index and
transforming coordinates, as specified in the protocol's field_checks entry.
The source entry's wording 'trace reversal only for divergence checks' is
overbroad: it must not override that explicit diagnostic requirement.

Check true-horizon null condition, kappa/omega variation and own-reference
preservation. Their constants are outputs, not imposed synthetic target values
or established physical charges. Reserved24 remain untouched. Do not expand
resolution, retune weights or claim a physical metric before these gates.

No new physics, observational finding, QNM/waveform prediction, independent
physical validation or GR/quantum bridge is established by this batch.
