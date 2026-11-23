# Single-variable baseline controls

Previous turn: progress (actual clock/row trace and rounding limit verified).
This batch ran three independent controls concurrently, each native-thread1,
using the same verified executable and runtime. Fixed physical parameters;
no fitting, calibration changes, source patch or download. Scripts and inputs
are pinned by data/derived/pulsar-sep-controls-v1/checks.json. Original
baseline unchanged. Session87591terminal0; no active jobs.

Controls declared before execution:
1. Replace only observation filename tokens with non-hyphenated source IDs,
   preserving their grouping and every remaining active-row field exactly.
2. Change only integration_tolerance from about1e-16 to1e-17.
3. Change only interpsteps from250 to500.

Filename control: residual TSV byte-identical, chi2 unchanged. No explicit
-NewPAR4ft1200s consumer found by literal search of local model/Tempo2 C/C++
sources. The paired execution is stronger evidence: this input renaming has
no numerical effect on this particular evaluation. Not a universal parser
correctness claim; original labels/flags remain preserved. Close this as an
explanation of the current baseline residual mismatch.

Tolerance control: chi2=15511.78329493997, difference from released=-0.1029631;
whitened reference difference0.2333312. Change from our baseline norm0.0187562,
maximum0.7543733ns. Interpolation control: chi2=15511.767608194095,
released difference=-0.1186498; reference norm0.2379699. Change from our
baseline norm0.0358393, maximum1.2802242ns. All row indices, site times,
frequencies, pulse turns and errors match exactly; saved BAT coordinates
unchanged. These changes therefore arise downstream of the unchanged saved
barycentric coordinates, not from different selected data or error weights.

All three fail the original reproduction gate. Do not select the lower chi2
as a better physical model. The numerical changes exceed the frozen norm
budget8.0291e-5, so this is NOT a convergence certificate or bound on remaining
error. Smaller per-row shifts than the original18.94ns maximum do not rule out
larger cumulative/calibration/compiler effects or establish their cause.

Next bounded task: a predeclared numerical convergence ladder (at most two
additional integration tolerances and two interpolation densities, with
separate and joint controls). Stop ladder expansion if changes plateau above
budget, fail to shrink, or hit available arithmetic precision. Preserve all
levels, report estimated limits cautiously, do not tune physical parameters.
If unresolved, explicitly classify baseline numerical accuracy as unqualified
and assess higher-precision/reference implementation cost before further
scientific inference. Do not endlessly tighten until one run matches the
published result by accident. Calibration uncertainty remains separate.
No discovery, quantum-gravity constraint or completed ultimate goal.

Verification:36pulsar tests pass in11.615s (65714terminal0). New tests verify
single-key numerical edits, all retained control-output hashes and independent
replay of comparison metrics. Audit success does not imply convergence.
