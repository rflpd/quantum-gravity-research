# Dirac Response Audit: Inputs Recovered, Numerical Gate Still Open

Date: 2026-09-18. Approved scope: the independent normalization and published
response-supplement audit recommended by the previous batch. Execution is
governed by the [frozen contract](dirac_response_audit_contract_20260918.md)
and `config/discovery_dirac_response_audit_v1.json`.

**Decision: all three bounded audit tasks COMPLETE.** A separate published
coefficient table corroborates the charge-power discrepancy. The supplement
has the equations needed to attempt a controlled reproduction, but not a
numerical solver or certified response table. Input availability is no longer
the immediate obstacle. Numerical reproduction remains an open engineering
and scientific task; it was NOT performed under this approval.

This is not a new theory, a new loop calculation, an author-confirmed erratum,
or evidence against GR. No parameter scan or observational inference ran.

## 1. Independent Published Cross-check

New source: [Cheung-Remmen, arXiv:1407.7865v4](https://arxiv.org/abs/1407.7865v4),
Eq. (3.8), printed p. 17; conventions in Eq. (1.2) and footnote 1. It tabulates
both the charged fermion and minimally coupled charged scalar. This is a
separate author group, but shares underlying matching references with our
earlier source. It is corroboration, not an independent new loop derivation.

Its curvature-photon coefficients carry q^2 and its four-photon coefficients
carry q^4. Thus it supports the discrepancy with the printed q^4 curvature
terms in [Boyce-Santos](https://doi.org/10.1007/JHEP12(2025)017), Eq. (4.2),
already visually checked in the [previous report](dirac_batch1_results_20260918.md).

### Convention Dictionary And Our Conversion

| Quantity | Cheung-Remmen | Working Boyce-Santos basis |
| --- | --- | --- |
| Signature | (+---) | (-+++) |
| Metric dictionary | g_CR | g_BS = -g_CR |
| Maxwell term | -F^2/4 | -F^2/4 |
| Gravity normalization | -R_CR/4, with 4 pi G=1 | R_BS/(2 kappa4^2), with kappa4^2=2 in those units |
| Matter charge | q | e=q, the canonical covariant-derivative coupling |
| Black-hole charge | Not the particle coupling | Q; keep distinct from e and from the function q(y) |

For this constant metric-sign change the connection and mixed-index Riemann
tensor remain unchanged. Covariant Ricci is unchanged, whereas scalar
curvature changes sign. Counting inverse metrics shows that each RF^2
operator changes sign, but the two F^4 invariants do not. Consequently our
conversion of the displayed coefficient table is

```text
(c4,c5,c6) = (-b1,-b2,-b3)
c7 = a1 - 2 a2
c8 = 4 a2.
```

The quartic map uses the four-dimensional Lorentzian identity
`tr(F^4) = (F^2)^2/2 + (F dual(F))^2/4`. Restoring kappa4 after the conversion
is necessary; setting its numerical value to 2 is a unit choice, not an extra
physical assumption. Neither a signature change nor this unit conversion
changes the number of electromagnetic coupling insertions.

Exact rational arithmetic reproduces the prior coefficients:

| Model | (c4,c5,c6), units e^2/(pi^2 m^2) | (c7,c8), units e^4/(pi^2 m^4) |
| --- | --- | --- |
| Dirac | (1/576, -13/1440, 1/1440) | (-1/576, 7/1440) |
| Complex scalar, xi=0 | (-1/1152, -1/1440, -1/2880) | (1/4608, 1/5760) |

It also reproduces the invariant vectors, with the same definitions as before:

```text
A = e^2/(2880 pi^2 m^2)
B = e^4/(5760 pi^2 m^4 kappa4^2)
H_X = kappa4^2 (c2_X + 4 c3_X)

(d0,d6,d9)_D = (H_D - 24 A + 16 B,  2 A, H_D - 22 A + 28 B)
(d0,d6,d9)_S = (H_S -  3 A +  7 B,   -A, H_S -  4 A +    B).
```

These automated checks validate arithmetic on transcribed inputs, not the
original loop integral, tensor identities, or numerical mode calculation.
The independent pure-gravity contributions H_X remain unspecified, not zero.
The cross-check does not newly verify the redundant derivative operator cD.

**Assessment:** probable printed charge-power error under the stated canonical
conventions, not an author-confirmed correction. For example, doubling the
particle charge multiplies the two-photon contribution by 4, not 16. This is
not evidence that the paper's generic EFT response calculation is wrong.
The archive does not contain its fermion matching substitution, so it cannot
establish which charge powers were actually used for that benchmark.

No erratum was identified in the bounded journal/exact-identifier search on
this date. That is not proof none exists. Preserve the published expression
and the discrepancy side by side; do not silently edit the source.

## 2. Published Supplement Inventory

The journal's supplementary-information link successfully served the
[published ZIP](https://media.springernature.com/original/springer-static/esm/art%3A10.1007%2FJHEP12%282025%29017/MediaObjects/13130_2025_27719_MOESM1_ESM.zip).
The [Cambridge repository record](https://www.repository.cam.ac.uk/items/36455697-76bc-4220-a875-ff1e519d05d5)
also lists supporting information; no duplicate mirror payload was acquired.

Exactly two plain-text Mathematica source members were found:

| Member | Uncompressed bytes | Lines | Indexed function definitions |
| --- | --- | --- | --- |
| MoncriefEFTCorrections.m | 13,699,978 | 198,344 | 136 |
| RegMoncriefCoeffs.m | 67,365 | 1,075 | 12 |

The ZIP central directory, member sizes, CRCs and SHA-256 digests were checked.
No file was extracted into the workspace and no author expression was
evaluated. The definition index is lexical, not a full Wolfram parser or an
algebraic correctness proof. All member hashes and line locators are retained
in the offline ledger below.

The 136 correction definitions comprise exactly:

- 128 coefficient forcing functions: a0/b0, microcanonical/canonical,
  g=1/2, plus/minus parity, and c1 through c8.
- Eight frequency-shift forcing functions: aOmega/bOmega for each of the
  four sectors.

The generated expected-name set equals the observed set, with no missing or
unexpected definitions. The 12 unperturbed functions are p/q/r for those same
four sectors. This is equation coverage, not a validated implementation.

The correction file explicitly fixes M0=1. Its indexed right-hand-side symbols
are only `I`, `Q`, `Sqrt`, `\[Mu]`, `\[Omega]0`, and `y`. The unperturbed file
also uses `M`, and writes `\[Omega]` without the zero suffix. The supplement
has no solver driver, response table, matter-charge matching, or numerical
error/convergence outputs. This conclusion concerns this pinned archive, not
all material the authors might possess or publish elsewhere.

Useful member line locators for the gravitational-led g=2 sector:

| Functions | Minus parity, a0 / b0 | Plus parity, a0 / b0 |
| --- | --- | --- |
| microcan, c6 | 124733 / 125315 | 133951 / 140782 |
| microcan, c7 | 159299 / 159727 | 164447 / 168266 |
| microcan, c8 | 178859 / 179315 | 184035 / 187854 |
| aOmega / bOmega | 197975 / 198002 | 198178 / 198301 |

In `RegMoncriefCoeffs.m`, the g=2 minus p/q/r definitions start at lines
82/86/116, and the plus definitions at 620/640/796.

## 3. What A Reproduction Would Actually Require

Source anchors are Boyce-Santos Eqs. (2.11b), (2.14)-(2.16), (3.15)-(3.17),
and Secs. 3.1 and 4.1. The dictionary is

```text
mu = sqrt((ell-1)(ell+2))
y = 1-rplus/r
L0 = p(y) d_y^2 + q(y) d_y + r(y)
L0 Y0 = 0
f_i = a0_i Y0 + b0_i Y0'
h   = aOmega Y0 + bOmega Y0'
L0 zeta_i = f_i + delta_omega_i h,     zeta_i(0)=0.
```

Use M=M0=1 and omega=omega0 consistently across both files. Match the same
mode and asymptotic time, with the ingoing-horizon/outgoing-infinity factors
already removed. For our question choose `microcan`: fixed asymptotic M,Q,
not fixed surface gravity. A scalar matter loop is not the (+) perturbation
sector; both parities describe coupled gravitational/electromagnetic waves.

The paper specifies spectral collocation with n=300 and at least 100-digit
precision, horizon derivative conditions, an infinity Robin condition, and
field-redefinition/axion null checks. Those are method instructions, not a
machine-readable error certificate. Double precision cannot be assumed to
reproduce that calculation, especially near extremality.

Our finite-dimensional interpretation, once boundary rows and normalization
are correctly implemented, is the bordered solve

```text
[ L0  -h ] [ zeta_i       ] = [ f_i ]
[ n^T  0 ] [ delta_omega_i]   [  0  ].
```

Here n^T enforces zeta_i(0)=0. Equivalently, a left null vector w gives
`delta_omega_i = -(w^* f_i)/(w^* h)` when that denominator is nonzero.
This is standard solvability algebra, not a new bound or a computed answer.
Do not add another frequency-derivative forcing term: the published aOmega
and bOmega already play that role. Boundary discretization must be included
before using this finite-dimensional expression.

The raw forcing signs cannot determine the sign of a complex frequency shift.
For example, c4 forcing is present although the invariant observable has no
independent c4 response. The required cancellation is a solver control, not
permission to discard RF^2 terms by substituting the background R=0.

### Next Bounded Recommendation, Not Executed

1. Reproduce the uncorrected ell=2, g=2 fundamental mode at a small declared
   set of moderate Q/M values, continuing the Schwarzschild branch and
   checking plus/minus isospectrality. Avoid the near-extremal domain initially.
2. Only after baseline agreement, implement the fixed-M,Q c6/c7/c8 bordered
   response and vary grid size and working precision. Archive residuals and
   drift estimates; convergence estimates are not automatically rigorous bounds.
3. Require field-redefinition null directions and the even-parity axion
   combination d6=0, d8=-2d7 to vanish within the measured numerical error.
   Fix tolerances, budgets, reference values and stop rules before running.
4. Only after these controls pass, combine responses with the scalar/Dirac
   matching. Separate H_X assumptions and EFT truncation errors from numerical
   errors. A positive leading correction alone is not a resolvable violation
   of a lifetime conjecture, much less a theory of quantum gravity.

This is a specific route to a response calculation, not a recommendation for
another unrestricted literature survey. It requires a separately scoped
numerical pilot; no driver, scan or author-code execution was launched here.
The original proposal's step 4 and full benchmark-reproduction gate remain open.

## 4. Provenance, Limits And Verification

New acquisition, serial HTTP: **3,107,472 payload bytes + 1,053 receipt bytes
= 3,108,525 bytes**, within the 7,000,000-byte combined ceiling. Cumulative
counted acquisition: **2,168,950,961 bytes**, below the parent 10 GiB cap.
Free space after acquisition: 141,209,415,680 bytes, above the 100 GiB reserve.
The local checkpoint is additional storage, not counted as a source download.

| Source | Bytes | SHA-256 |
| --- | --- | --- |
| cheung_remmen_1407.7865v4.pdf | 1,046,714 | 2d60a61b3ce90ece1ed0dd1748be198d7e2979e2d9289ab5fc859f15c92df9cf |
| boyce_santos_13130_2025_27719_MOESM1_ESM.zip | 2,060,758 | 23bf4c2ba8705f3b2989f73ed5f3fd83b9791d587b5d8b4186b6d03eabc2e35b |

Raw sources and receipts:
`data/raw/physics-bridge-references/dirac-response-audit-v1/`.
The arXiv revision is pinned. The publisher ZIP URL is not version-immutable;
its receipt pins the first retrieved bytes, not publisher-attested integrity.
Do not replace it on a future mismatch or silently call changed bytes a resume.

Acquisition ledger:
`data/derived/dirac-response-audit-v1/sources_20260918T125603276970Z.json`.
Serial acquisition/validation took 4.186685 s. This first ledger predates the
expanded lexical and rational checks and is preserved unchanged.

Enhanced offline ledger:
`data/derived/dirac-response-audit-v1/sources_20260918T125845131685Z.json`.
Offline verification took 6.643275 s and includes member indexes, exact
coefficient checks, script hash, frozen dependencies and retained-byte totals.
Status: `STATIC_SOURCES_VERIFIED_NO_AUTHOR_CODE_EXECUTED`.

Commands, run from the workspace:

```bash
.venv/bin/python scripts/audit_dirac_response_inputs.py
.venv/bin/python -m unittest discover -s tests -v
```

The first command is offline unless `--fetch-sources` is explicitly supplied;
missing sources otherwise fail. It checks receipts rather than trusting that
an existing filename is complete. ZIP guards reject unsafe paths, symlinks,
encrypted members, oversized payloads, duplicate paths and CRC failures.
Unexpected cache files are preserved and cause a stop.

All **178 main software tests pass**, including 10 new audit tests, in
0.947 s. Separate ringdown/native suites were not rerun. Tests do not certify
the source equations or a new physical result. Verification logs are
`data/verification/discovery_dirac_response_*20260918.log`.

Checkpoint scope now includes this branch's raw and derived directories,
along with scripts, tests, contracts and notes. The post-report checkpoint
command verifies every archived member and writes an archive SHA-256 sidecar;
its result is in `discovery_dirac_response_checkpoint_20260918.log`.
This is a local snapshot, not an off-machine backup or public publication.

Parent protocol, validation register, prior proposals/results and frozen
contracts remain unchanged. No numerical science, fits, observations,
holdout access, installations, paid service, outreach or deletion occurred.
The audit's acquisition and verification jobs have finished; no background
search continues. The broader discovery programme remains unresolved.
