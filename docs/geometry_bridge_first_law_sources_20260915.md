# Geometry Bridge: First-Law Source And Assumption Audit

Date: 2026-09-15. Scope: the bounded step-4 audit following the completed
[steps 1-3](geometry_bridge_milestone_20260915.md). See the
[calculation report](geometry_bridge_first_law_20260915.md) for our actual
derivations, numerical controls and limitations.

## Primary Source Receipts

Two versioned PDFs are local in
`data/raw/physics-bridge-references/geometry-first-law-v1/`.

| Source | Checked locations | Bytes | SHA-256 |
| --- | --- | --- | --- |
| [Faulkner, Guica, Hartman, Myers and Van Raamsdonk, 1312.7856v2](https://arxiv.org/pdf/1312.7856v2) | Sections 2.1-2.3, 4.1-4.3, 5.1-5.2, discussion and appendix A; detailed PDF check of printed pages 14-18 | 468228 | `0048d573ffb2efd0e1d335c89b54acb24e00787a82f60acc888835fe5f17a577` |
| [Lashkari, McDermott and Van Raamsdonk, 1308.3716v2](https://arxiv.org/pdf/1308.3716v2) | Introduction, section 2 and opening of section 3; distinction between one Lorentz frame and all frames | 167919 | `65a748a8659f05a9e612c959fd313b797198913f416626a69847809ad40869c1` |

Retrieval times are 2026-09-15T17:18:31.740828+00:00 and
2026-09-15T17:18:32.369379+00:00. Receipt JSON files record original and resolved
URLs and versions. Their hashes establish local first-retrieval integrity, not
publisher attestation. The runner checks them before an offline run.

Version warning: the Lashkari paper's version-2 submission comments state that
a problematic Radon-transform section was removed. Do not revive the version-1
argument. The later Faulkner paper's section 4.3 and appendix A are the
source for the integral-to-local-equation audit; this project has not supplied
an independent proof of that general inversion theorem.
[Version history](https://arxiv.org/abs/1308.3716v2).

## What Enters The Inference

| ID | Ingredient | Classification in this batch | Removing it would mean |
| --- | --- | --- | --- |
| F1 | Normalized differentiable quantum state family; fixed reference modular operator K0 | Mathematical setting | Singular states or changing K0 require different handling; finite changes are not the same as a first variation |
| F2 | Vacuum CFT and ball-shaped regions in flat boundary spacetime | Restricted quantum setting | A simple local integral for K0 cannot be assumed for arbitrary states or regions |
| F3 | Semiclassical asymptotically AdS bulk description around the vacuum | Holographic assumption | The quantum identity has no supplied geometric interpretation |
| F4 | A specified entropy functional and boundary dictionary | Physical input | The first law alone does not select an Einstein area functional or a unique gravitational theory |
| F5 | Arbitrary ball sizes, centers and Lorentz frames | Required scope of the general implication | A few fixed-time scalar constraints cannot determine a general tensor field |
| F6 | Boundary stress-tensor Ward identities and appropriate falloffs | Boundary constraints | Radial components of the bulk equations do not follow from a single tt equation alone |
| F7 | Regularity, finite integrals and the relevant integral transform's injectivity | Mathematical conditions in the source argument | A finite rank calculation cannot substitute for a general functional inversion proof |
| F8 | First order in the state/metric perturbation | Perturbative order | No full nonlinear equations or finite-change entropy equality follow automatically |
| L1 | Static homogeneous three-dimensional metric with one function f(z) | Additional local restriction | Our code does not handle time dependence, arbitrary metric components or boosted intervals |
| L2 | q(z) restricted to z^2, z^4, z^6, in fixed coordinate units | Finite-dimensional test family | Three radii constrain only this specified family, not arbitrary functions |
| L3 | c_CFT = 3L/(2G3), area/4G3 and the leading boundary stress coefficient | Explicit local dictionary | The code checks conditional consistency, not a microscopic derivation of this map |
| L4 | Vacuum Einstein equations with cosmological constant -1/L^2 | Chosen comparison equations | An off-shell metric here might be supported by extra matter or another action, neither of which is fitted or validated |

The source-level conclusion is linearized bulk equations under these
holographic conditions. The entropy functional matters; the argument also
applies to suitable higher-curvature choices, rather than uniquely selecting
Einstein gravity from the quantum identity alone.
[Faulkner et al., sections 4-5](https://arxiv.org/pdf/1312.7856v2).

In our code, the stress coefficient is an explicit input. It can also be
recovered conditionally from the small-interval limit once the area rule,
normalization and assumed family are supplied. That algebra does not remove
the entropy dictionary's physical assumptions.

## Scope And Accounting

The two PDFs total 636,147 bytes; receipts add 744 bytes. Adding 636,891 retained
source bytes to the previously counted 2,111,669,309 gives 2,112,306,200 bytes.
This is source-storage accounting, not all network traffic or total workspace
usage. Derived files and local archive duplication are separate disk costs.
The new PDF ceiling is 4,000,000 bytes, with the prior conservative 10,000,000-
byte metadata allowance retained. Free space was about 135 GiB after the run.

No observation, posterior, sampler, holdout, theory fit, paid service or
automatic deletion was used. One worker and one HTTP request at a time suffice.
The existing 10 GiB acquisition cap, 100 GiB free-space floor and two fitted-
theory-family limit remain unchanged. The polynomial metric profiles are
fixed synthetic controls, not new fitted theory families.

The checkpoint includes both PDFs and receipts, frozen configuration, source
and dependency snapshots, CSV rows, plots, tests, logs and documentation.
It remains a local snapshot, not an off-machine backup or public archive.
