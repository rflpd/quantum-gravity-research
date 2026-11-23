# Quantum extension requirement audit

September30,2026. Audit against the unchanged objective in
[the approved goal](holographic_quantum_extension_goal_20260930.md).
Previous turn classification: PROGRESS, because it completed a derived
moving-state prediction, independent numerical challenge and review decision.

## Verdict

NOT COMPLETE. The computational program and review assessment have advanced
substantially, but the explicit prior-art/open-question gate is not yet
qualified. Passing artifact checks must not change that verdict.
This is not a user-input blocker or a request to pause the goal.

The approved sequence allows candidate questions with uncertain novelty;
the objective also explicitly asks us to audit prior art for a precise
open question. We have audited several candidates and shown overlap, but
have not yet positively qualified a community-open target. The stricter
unresolved reading is retained, rather than silently replacing it with
"produce a tested coefficient". Equally, no requirement for a final theory,
full quantum gravity or guaranteed discovery is added to this bounded goal.

## Requirement evidence

| Requirement | Authoritative evidence inspected | Status and limit |
| --- | --- | --- |
|Audit prior art for a precise open question|Initial prior-art note; source receipts; quench/relative/moving next notes; review assessment; archived1705.01486v3 sections3.3-3.6 and1805.08782v3 section6.2|PARTIAL. Prior art audited; leading MI rejected; R^8 lies within known machinery. Community-open question unqualified.|
|Specify field, action, state, boundary conditions and approximation order|Static and quench frozen protocols; normalized Poincare mode; moving Fourier transformation and spectral normalization|ACHIEVED for a real scalar with Delta1.5, standard reflecting AdS3 quantization, stated vacuum subtraction and leadingG^0 correction. Not a microscopic string completion.|
|Independently reproduce known static quantum correction|Static report, contour integral, exact residue polynomials, bulk Green-function equation/flux and limiting kernel|ACHIEVED at the leading scalar MI coefficient1/280. Does not compute full finite-cross-ratio MI or prove replica continuation uniquely.|
|Written feasibility decision before dynamics|Feasibility note; quench protocol GO decision; preceding static report dependency|ACHIEVED. State-qualified local quench replaces the unqualified proposal to append static MI to a Vaidya shell. Old shell remains a separate model.|
|Time-dependent geometry and quantum terms at matched order|Quench area/boundary/bulk integrals; relative and moving D2 reports; fixed field/state/order contracts|ACHIEVED through the stated finite-order entropy expansion, not full finite-radius entropy. Area response is orderG divided byG, quantum terms order1.|
|Unfitted prediction frozen before comparison|Relative and moving protocols; exact replica polynomials; explicit R^8 coefficient; report protocol hashes|ACHIEVED within the model. No coefficient fitting. Hashes establish retained consistency, not by themselves the historical timing; execution chronology and protocol records provide that context.|
|Independent challenge|Bulk mode Fourier integrals, spectral D2 quadrature, oscillator matrix divided differences, wrong-factor/no-tilt controls|ACHIEVED by distinct mathematical routes. Same agent authored them; no independent human replication.|
|Assess novelty, uncertainty and review suitability|holographic_quantum_review_20260930.md; retained claim flags and source comparisons|ACHIEVED as an assessment: novelty unestablished, discovery publication not justified, narrow technical reproducibility discussion appropriate. External submission/review was not requested or performed.|
|Bounded batches and reproducible local failures|Exclusive-create reports, versioned sources, dependency hashes, original tuple/list failure, separate replay audit|ACHIEVED in the retained evidence. Original failure remains a failure.|
|No final theory, empirical confirmation or many-worlds claim|Report flags, protocols and result/review notes|ACHIEVED in these artifacts. No telescope evidence or experimental validation enters this study.|

## Coverage and command audit

`scripts/audit_holographic_quantum_goal.py` checks each report's code and
protocol hashes, all referenced numerical dependencies, source receipts,
expected case sets and prediction arithmetic. It executes fresh replays of
the static, original quench, separate quench replay audit, centered nonlinear,
moving nonlinear, previous classical audit, and all selected tests.

The original quench command is expected to exit1 with its preserved
tuple/list comparison failure. The separate audit must independently
reproduce serialized values exactly. An unrelated failure does not satisfy
the gate. Unit-test runtime alone is removed from the saved transcript;
no scientific numerical tolerance is used for report replay.

The expected regression coverage is65tests after three audit-specific
negative controls. Actual command exit codes, markers and outputs belong
in `data/derived/holographic-quantum-goal-audit-v1/report.json`. That receipt
separates `all_evidence_checks_pass` from `goal_complete=false`.

Coverage includes four static dimensions,33direct integer-replica sums,
24linear quench cases,3centered nonlinear radii, and9moving cases. One of
the three moving settings is a reflection control, not a new independent
geometry. A table of passing gates is not proof for all parameter values.

The numerical programs were inspected as well as their outputs. The bulk
area is not defined as the difference of target quantities; the moving
D2 is computed from transformed modes rather than its boundary prediction.
The final combination Sbulk=Kbulk-D2 inherits the previous modular identity;
it is correctly NOT counted as another independent full-FLM verification.

## Remaining uncertainty

The measured remainder is for D2, not for full D. The full leading-in-G
relative entropy can receive R^9 contributions from three-replica cycles
before the tested R^10 quadratic-sector remainder. Convergence refinements
do not bound those omitted physical terms. This is a more consequential
limitation than additional quadrature digits.

A [precise remainder candidate](holographic_entropy_remainder_candidate_20260930.md)
is now formulated and compared with known limitations and recent methods.
It is not yet asserted to be a new unsolved community problem. Next work
must qualify or reject it using information inequalities and the actual
non-Gaussian reduced-state structure. No automatic next coefficient scan.
