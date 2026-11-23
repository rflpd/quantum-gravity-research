# Geometry Bridge: Source And Assumption Ledger

Date: 2026-09-15. Step 2: COMPLETE for the first benchmark, not an exhaustive
audit of all quantum-gravity proposals. The broader reading queue remains in
the [ten-step plan](geometry_bridge_research_plan_20260915.md).

## Pinned Primary Sources

All four PDFs were retrieved from versioned arXiv URLs on 2026-09-15 UTC.
Local directory: `data/raw/physics-bridge-references/geometry-bridge-v1/`.
Each PDF has a `.pdf.receipt.json` containing URL, resolved URL, version, bytes,
SHA-256 and retrieval time. These are first-retrieval integrity hashes, not
publisher signatures or independent verification of the papers' conclusions.
The runner validates the receipt and content on every offline run. PDF headers
were checked and the relevant pages were read with `pdftotext`.

| ID | Pinned source | Local PDF | Relevant locations checked |
| --- | --- | --- | --- |
| RT | [Ryu and Takayanagi, hep-th/0603001v2](https://arxiv.org/pdf/hep-th/0603001v2) | `rt_2006_v2.pdf` | Equations 1.5 and 2.1; Poincare semicircle and entropy integral, equations 2.10-2.11, printed page 3 |
| CC | [Calabrese and Cardy, hep-th/0405152v3](https://arxiv.org/pdf/hep-th/0405152v3) | `calabrese_cardy_2008_v3.pdf` | Section III A, especially equation 16 and its undetermined normalization, printed pages 8-9; section VII correction, page 29 |
| AS | [Ashtekar and Schilling, gr-qc/9706069v1](https://arxiv.org/pdf/gr-qc/9706069v1) | `quantum_geometry_1997_v1.pdf` | Introduction and section II: projective states, compatible structures and Hamiltonian flows |
| HW | [Harlow and Wu, 1906.08616v4](https://arxiv.org/pdf/1906.08616v4) | `phase_space_2020_v4.pdf` | Sections 2-3: presymplectic reduction, boundary conditions and nontrivial boundary charges |

The CC version-3 correction is important: the general multiple-interval
expression is invalid, because the replica surface need not be a sphere;
already two intervals at replica number two give a torus, with dependence on
operator content. This batch uses only the single-interval result. Extending
the benchmark by substituting the old multiple-interval expression is forbidden
without a separate source and topology audit. This is a published correction,
not a problem newly discovered by this project. [CC, section VII](https://arxiv.org/pdf/hep-th/0405152v3).

## Claim Classification

| ID | Proposition or choice | Classification | What was actually verified |
| --- | --- | --- | --- |
| A1 | Fixed Poincare AdS3 metric, vacuum CFT on an infinite line, one equal-time interval | Assumed setting | Configuration, domain checks and documentation; not inferred from astronomy |
| A2 | Classical bulk Einstein setting in which the leading RT prescription is applicable | Assumed regime | RT source reviewed; finite-c quantum corrections and a microscopic holographic CFT are not constructed |
| A3 | c_CFT = 3L/(2G3) and S_bulk = D/(4G3) | Assumed dictionary | Algebraic coefficient check plus a deliberately wrong factor-four control; not an independent derivation of either relation |
| A4 | CFT cutoff a identified with bulk epsilon for the leading comparison | Assumed matching convention | Exact finite-cutoff schemes kept distinct; no claim of a universal finite-cutoff CFT answer |
| A5 | Universal replica moment proportional to (ell/a)^[-c_CFT(n - 1/n)/6] | Published analytic input | Single-interval source and normalization caveat checked; complex-step derivative checked numerically |
| A6 | Replica continuation is differentiable at n = 1; C_1 = 1 | Assumption of the replica method | Used on the universal expression only; arbitrary full replica continuations are not established |
| A7 | Nonuniversal contribution -d(log C_n)/dn at n = 1 | Unknown and explicitly excluded from comparison | Neither set to zero as a physical claim nor inferred from the data |
| D1 | The equal-time extremal path is a semicircle | Derived within A1 | Beltrami first integral in milestone; its metric line element independently integrated numerically |
| D2 | Two exact regulated lengths, logarithmic limits and signed cutoff corrections | Derived geometry | 48 cases, endpoint identity, stable small-cutoff evaluation and scaling controls |
| D3 | Leading universal entropy coefficients agree | Derived conditional consequence of A1-A5 | Analytic substitution and numerical checks; a consistency benchmark, not confirmation of the assumptions |
| N1 | Quadrature and complex-step arithmetic | Numerical controls | Frozen tolerances, negative controls, regression tests; floating-point agreement is not experimental precision |
| O1 | Astronomical evidence for this correspondence | Not measured | No new observation, holdout, MCMC or alternative-theory fit in this batch |
| U1 | Unique quantum dynamics, nonlinear gravity and Lorentzian reconstruction | Open / not tested | Later steps; shared static shapes do not establish them |

The central charges 60 and 600 are numerical scale checks. Choosing those
numbers does not demonstrate that a particular CFT has a weakly curved
Einstein-gravity dual. Likewise a large cutoff ratio, such as 0.4, is a
stress test of the exact geometric formulas, not a controlled leading-log
field-theory approximation at that cutoff.

## Integrity And Resources

The frozen benchmark configuration is
`config/geometry_bridge_benchmark_v1.json`, SHA-256
`82d5d39b6e97d9d330ce24090206cb393edc1a05fd1538e2e6a38d9fdd743e28`.
Its source acquisition ceiling is 8,000,000 PDF bytes; exactly 1,670,641 were
stored. Receipts add 1,533 bytes, for 1,672,174 bytes in the source directory.
Adding that retained subset to the previous counted acquisition total of
2,109,997,135 gives 2,111,669,309 bytes. This is stored-source accounting, not a
measurement of all HTTP traffic or total workspace size. Derived runs and local
checkpoint duplication are separate disk costs. A conservative 10,000,000-byte
metadata reserve also remains in the budget check.

Only one HTTP request and one numerical worker run at a time. No automatic
deletion, paid access, external submission or new astronomical download took
place. The original 10 GiB cumulative acquisition ceiling, 100 GiB free-space
floor, two-family cap and held-out evidence rules remain unchanged.

Full source hashes are present in the receipts and both run summaries. The
checkpoint includes these PDFs, receipts, frozen configuration, executable
code, tests, reports, logs, CSV rows and plots. It is a verified local snapshot,
not an off-machine backup or permanent public archive.
