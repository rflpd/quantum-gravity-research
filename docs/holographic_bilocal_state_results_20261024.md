# Bilocal alternative results and state-family decision

Date: 2026-10-24. The previous goal turn made concrete progress by establishing
the positivity-restricted rank obstruction and retaining its controls.
This turn tested the smallest bilocal extension and obtained a stronger,
separately challenged continuum obstruction. The full reconstruction goal
remains active and incomplete.

## What has been established within the stated model

The ideal same-primary-mode pair preparation can match local FIELD
covariances of the affine primary/vacuum mixture, but gives the opposite
MOMENTUM covariance change. No complex amplitude fixes both.

More generally, smooth compact pure quadratic Euclidean preparations with
both source legs separated from the preparation slice cannot EXACTLY match
the affine global-primary tangent on all observables of an open bulk
region. This now covers complex and sign-changing bilocal sources, under
the analytic kernel and mode-domain assumptions completed in the review.
The previous positive-source theorem remains valid with its narrower proof.

The reason is analytic continuation of the field covariance, followed by
uniqueness of the real normal-mode coefficients. It forces the same
momentum-sign contradiction as the simple example. This statement is
about the fixed G=0 free scalar, not general quantum gravity or all possible
purifications. A boundary-interval conclusion needs the common leading
bulk-algebra identification. Approximate matching and singular limits are
not ruled out or quantified by this result.

## Evidence and review

- [Prospective argument](holographic_bilocal_state_argument_20261024.md).
- [Completed proof, review and explicit wording correction](holographic_bilocal_state_review_20261024.md).
- [Prospective numerical protocol](holographic_bilocal_state_protocol_20261024.md).
- [Primary-literature context and archive receipts](holographic_bilocal_prior_art_20261024.md).

The separate model reviewer found no fatal domain objection, supplied the
KG Hilbert-space justification, and confirmed the Schmidt formula. It
also corrected an overbroad statement about finite oscillators: finite
global mode truncations retain spatial analyticity. Our successful finite
example concerns an oscillator subsystem. The immutable draft and its
receipt are retained, with that correction documented in the review.

This is internal mathematical scrutiny, not human peer review. The
literature already contains restrictions on Euclidean state preparation;
no originality or new-physics claim has been established.

## Local field/momentum numerical control

A compact smooth bump lies wholly inside the saved interval's bulk region.
Its finest quadrature gives A=0.12149274763467649 and
B=0.08259118273285028. The occupation-basis calculation gives:

| First derivative of local variance | Affine primary mixture | Pair source matched to the field |
| --- | ---: | ---: |
| Field | 0.02952097545564639 | 0.029520975455646387 |
| Normal momentum | 0.013642606930422133 | -0.013642606930422135 |

Thus field-only matching would accept a wrong state identification. Two
oscillator cutoffs and three complex/sign amplitude choices agree with
the derived covariance formulas to the predeclared1e-12 tolerance. These
are exact free-mode response controls with numerical smearing integrals;
they do not prove the analytic continuation theorem by sampling.

## A positive finite-system control

The explicit two-Schmidt-oscillator pair construction reproduces the FULL
right reduced density-matrix tangent, including momentum correlations.
The pilot retained24 cases: q0.2/0.4/0.7, two excitations including complex
coefficients, and occupation cutoffs16/32/64/96. The worst finest-cutoff
full-tangent discrepancy is1.6573e-13. The direct sandwich identity has
maximum relative discrepancy1.9869e-16. A wrong-conjugation control differs
by at least0.6634 in the finest complex cases.

The q0.7 complex case exposes rather than hides cutoff effects:

| Cutoff | Relative full-tangent error of the explicit pair formula |
| --- | ---: |
| 16 | 0.0651612 |
| 32 | 0.000437080 |
| 64 | 9.65508e-9 |
| 96 | 1.60102e-13 |

For an excitation entirely in the right Unruh mode, its infinite-oscillator
purification tangent has norm squared1/(4q). It grows25,2500,250000 as q
falls through0.01,0.0001,0.000001. Finite-system feasibility therefore does
not provide a uniform infinite-mode norm bound or a realizable compact
boundary source.

## Receipts, replay and state of execution

All eight original numerical gates passed; run exit0. A saved-array replay
independently recomputed full partial-trace contractions with scalar complex
sums for all24 cases. It passed with maximum relative difference1.070e-16,
exit0. The distinction between the negative physical example and a failed
implementation gate is explicit: the momentum mismatch is expected evidence.

| Artifact | SHA256 |
| --- | --- |
| report.json | 96e234799fc9618875e8e0fb5b1b7457bb4c0f734eccb2bcd074dc4cb73a606d |
| replay.json | ea4fb007fb86059cdd12980f34fa595987d7d4bc597b71504261e4a9c79d42a8 |

Code: [holographic_bilocal_state.py](../scripts/holographic_bilocal_state.py).
Arrays/report: [holographic-bilocal-state-v1](../data/derived/holographic-bilocal-state-v1),
approximately348KiB. Input hashes were unchanged during execution.
Reproduce using the script with `--out FRESH_DIRECTORY`; replay with
`--replay --out THAT_DIRECTORY`. Both refuse overwriting their outputs.
Use one BLAS thread. All owned sessions are terminal; the reviewer is closed.
No dense production ran and its672 verified checkpoints remain preserved.

## Decision and next action

Close the exact compact/gapped PURE source-to-affine tangent-matching branch
under these free-field assumptions. This is a branch decision, not completion
of the state dictionary or the whole goal. Keep the published pure-source
benchmark in its own state. Do not launch more grid refinements to repair
this analytic identification failure.

The next admissible source-family alternative is a MIXED preparation with
insertions coupled across the bra/ket cut, as distinguished in Haehl et al.
section2.3. First write its normalized density-matrix derivative and identify
the diagrams/contours and same-order ledger entries that change. Do not
assume the pure-source modular-Witten coefficient transfers unchanged.
An approximate-pure-source alternative requires a specified error norm,
source cost and uniform perturbative control before optimization is useful.

The physical order-G reference/tangent terms, actual-state modular volume
AND surface reproduction, complete metric/gauge/regulator/entropy ledger,
challenged matter calculation and unfitted replica comparison remain open.
The approved broader strategy also still requires completing the explicit
string-model and relational-algebra comparison before sustained computation.
