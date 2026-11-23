# Direct ISEM Near-Horizon Control

## Purpose and status

Replace the ill-conditioned GSN-to-Teukolsky conversion in the independent
near-horizon control, without changing the physical model or acceptance gates.
This is a known-GR numerical validation, not new physics. The broader research
goal remains incomplete. The preceding status-only turn made no experimental
progress; this batch completed the pending comparisons and aggregation.

## Runtime route and retained failures

The public ISEM smoke route failed before solving because its serialized
selector requires a newer Julia serialization version (30 versus installed 24).
See `data/derived/direct-wave-isem-smoke-v1/report.json` and case logs.
No package, model, manifest or runtime was modified to conceal this failure.

The pinned low-level `ISEM._build_teukolsky_function` accepts explicit controls
without loading the selector. Both signs of omega use IN solutions, negative
omega via the package conjugation helper. Controls: xm=-1, rhom=1, tolerance
1e-12, N=32 or 48; all expansion/transformation flags false. The producer
asserts direct P present, GSN missing and selector payload unloaded, and captures
warnings. All four explicit smoke cases passed; all four dense jobs completed.
This validates this low-level route, not the unusable public selector API.

The first dense comparator failed with `KeyError: bc`, because its inherited
reader expected a field absent from these TOML files. Failure recorded in
`direct-wave-nearhorizon-isem-n32-v1/failure.json`. The v2 reader checks the
hash-verified producer's explicit IN call. Original scripts/results remain
unchanged; all physical thresholds remain 1e-6. The dense producer report's
inherited scope string says smoke: the actual job arguments and node checks
establish that these are the 1008-node dense runs.

## Dense results

Same 21 log-gap panels, Gauss16/32, gap 1e-5 through r=1.8, omega +/-0.5.
Independent trajectory and radial implementations, separately transcribed
unreduced source; shared GR equations and angular inputs. No fit to the local
answer. Original failed linear-GSN controls remain retained.

| Quantity | Largest across four cases |
| --- | ---: |
| Pointwise relative source-integrand difference | 8.212e-9 |
| Relative integral difference | 2.804e-10 |
| Independent quadrature change | 5.550e-13 |
| Wronskian relative difference | 2.525e-10 |
| N32/N48 pointwise change | 1.882e-10 |

All individual and resolution-refinement gates pass. These are observed
agreements, not rigorous error bounds. Near-horizon series may be unchanged
by N; N refinement also checks matching and normalization, not wholly new
physics or every source of error.

## Combined finite plunge portion

`direct-wave-prefix-isem-audit-v1/report.json` combines startup, refined exterior,
and N48 near-horizon results. Endpoint rounding differences remain disclosed.
The region below gap 1e-5 is excluded.

- omega +0.5: absolute difference 3.742e-11, relative difference 4.839e-11.
- omega -0.5: absolute difference 2.128e-12, relative difference 1.373e-6.
- Negative-frequency summed absolute segment differences: 2.740e-12.
- Against the local full-source reference, the inferred missing tail is
  approximately -2.44678e-7 - 2.13134e-8 i, magnitude 17.759% of that reference.

Cancellation amplifies small component discrepancies: the negative-frequency
combined relative agreement is worse than 1e-6 even though each segment passes.
The aggregation does NOT assert an overall gate pass or full-source validation.
The inferred tail is a difference of local calculations, not an independent
tail measurement or a rigorous bound. Do not confuse this signed estimate with
the earlier approximately 78% sampled absolute-norm planning estimate.

## Reproduction and next batch

Completed commands (outputs are immutable; scripts refuse overwrite):

```bash
.venv/bin/python scripts/direct_wave_isem_grid_compare_v2.py --N 32
.venv/bin/python scripts/direct_wave_isem_grid_compare_v2.py --N 48
.venv/bin/python scripts/direct_wave_isem_refinement_audit.py
.venv/bin/python scripts/direct_wave_prefix_isem_audit.py
```

Reports contain input/output hashes. No required process remains live.

Next: inspect finite support of the late window in explicit gap coordinates,
then build a bounded independent smaller-gap trajectory/radial/source pilot
before dense tail integration. Avoid subtracting nearly equal binary64 radii
where explicit gaps are necessary. Preserve failed checks. Separately quantify
the combined cancellation-aware error budget; component-relative gates alone
cannot certify the weak total. Do not reopen closed heavy-field or frequency
refinement experiments without new evidence. No full waveform or new-theory
claim is warranted.
