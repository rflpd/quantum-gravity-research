# First fixed-parameter residual evaluation

Previous turn: progress (serial libraries verified). This batch compiled
12unmodified Nutimo core translation units plus scripts/pulsar_sep_evaluator.cpp
against the serial libraries, without Minuit/acor/MCMC. Up to8compile workers;
no source compatibility patches. Build session56854terminal0; receipt in
data/derived/pulsar-sep-nutimo-build-v1. Compiler warnings retained, including
Parameter_scale missing return outside its enumerated cases, diagnostic
format mismatches and a valarray size warning. Their scientific impact is
not established by successful compilation.

Staging script scripts/pulsar_sep_stage.py verified source hashes, copied129
files into .tools/pulsar-baseline-v1 and recorded every staged file hash in
data/derived/pulsar-sep-stage-v1/checks.json. Runtime includes only the5qualified
clock links, qualified14C04 EOP, and pinned source runtime/DE430. Published
model and Tempo2 parfiles extracted unchanged; relative paths work without
rewriting parameters.12474source rows sorted, identity sequence hashed.
Staging2297terminal0. Raw sources and existing pinned builds remain untouched.

One evaluation (scripts/pulsar_sep_baseline_run.py) finished in16.008s,
session68675terminal0. Reconstruct initializes turns through a fractional
evaluation, then driver calls Compute_lnposterior(0). No parameter shifts,
optimizer, clipping or clock fitting. Log confirms selected DE430 path and
ncyobs. There is no per-observation clock-path trace yet; do not claim that
runtime file selection alone proves actual route use. Troposphere defaults
and quadrupole/integrator warnings retained in run.log. The latter comes from
Parameters.cpp:1828 for quadrupole entries with integrator!=2; RN_PL uses
these slots. Do not dismiss it or infer model failure without tracing the
special-case branch. All runtime/calibration identities remain reconstructed,
not authenticated original-author inputs.

## Reproduction fails the frozen gate

Comparison receipt:data/derived/pulsar-sep-baseline-v1/comparison.json.
Reconstructed chi2=15511.792842967905; released=15511.886257994684.
Difference=-0.09341502677852986, outside allowed absolute0.02.
Whitened residual difference norm=0.2346267858322313, versus allowed
0.00008029112705927762. Maximum residual difference=0.018940252399846536us
(18.94ns). Maximum saved BAT coordinate difference=78.58ns.
Removing the weighted phase difference leaves norm0.23462678583222155:
a constant phase offset does not explain the discrepancy.

All12474reported error values equal the released errors exactly. Row indices,
frequencies and site-time order agree; maximum site-time roundtrip5e-16days.
Full external row identity is not proven by the saved NPZ (it lacks source
names/flags), so the receipt keeps complete_external_identity_proven=false.
This is a failed reproduction, not a GR violation, improved physical fit or
new gravity constraint. The slightly lower chi2 must NOT be promoted as an
improvement. Preserve failed result and do not loosen tolerance to pass it.

Next bounded diagnosis: instrument actual clock corrections/route and emitted
row identities; trace RN_PL branch; separate barycentering/calibration changes
from integrator/compiler sensitivity using one-variable controls. EOP overlap
differences are known but have not been propagated. Do not launch parameter
fitting or new physics search on this unreproduced baseline.
Full goal active; no live jobs at batch completion.

Verification:33pulsar tests pass in9.789s (session9826terminal0), including
exact offline replay of the failed comparison. Passing audit tests establish
that the failure is reproducibly recorded, not that the model passed.
