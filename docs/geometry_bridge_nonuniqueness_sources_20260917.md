# Nonuniqueness: Source And Assumption Ledger

Date: 2026-09-17. Companion to the
[bounded step-5 report](geometry_bridge_nonuniqueness_20260917.md).
These are foundational sources for a known comparison, not a claim to have
surveyed all work through this date. Previously indexed 2026 preprints remain
reading candidates, not validated extensions.

## Pinned Sources

Local directory: `data/raw/physics-bridge-references/geometry-nonuniqueness-v1/`.
All four were acquired 2026-09-17 around 08:42:56 UTC. Receipts retain exact
request/resolved URLs, times, byte counts and SHA256. PDF magic and cached
hashes are checked by the shared source helper. First-retrieval hashes provide
subsequent local integrity, not independent publisher authentication.

| File | Versioned source | PDF bytes | SHA256 |
| --- | --- | ---: | --- |
| buchel_2010_v2.pdf | [0911.4257v2](https://arxiv.org/pdf/0911.4257v2) | 747236 | `8fe8b77e92f3edea97dcbadbe1103eb0c58f62ba77bf44126ce3b0b0152baee8` |
| myers_sinha_2011_v2.pdf | [1011.5819v2](https://arxiv.org/pdf/1011.5819v2) | 941132 | `02c6f04ab5d0a7ab53358d948fb76b7cc9b4db905844d0e88e3939abae129320` |
| fan_2020_v2.pdf | [1912.01013v2](https://arxiv.org/pdf/1912.01013v2) | 278142 | `ecc0cecc6f5f44cb4e5afc550cec279bf114a3d30a45445ce6b19d8e261b8ced` |
| camanho_2014_v1.pdf | [1407.5597v1](https://arxiv.org/pdf/1407.5597v1) | 723614 | `438de2669b885155f1c6ceeaaae0ed0e97845f848b1309b1b71ee143c2e13724` |

## Claim Mapping

**Buchel et al.** Section 2 fixes the action and branch. PDF equations
(3.11)-(3.15) give the quadratic normalization and C_T; (3.31) gives t2.
Section 3.3 supplies energy-flux screens. HTML equation numbering differs from
the pinned PDF. We read these formulas and check their D=5 specialization;
we do not independently derive every polarization's quadratic action or
shock-wave propagation. The D-dependent action factor specializes to our
`lambda L_bare^2 X4/2`. Later black-brane stability conditions are not exhausted
by our vacuum/flux tests. [Source](https://arxiv.org/abs/0911.4257v2)

**Myers and Sinha.** PDF equations (2.10)-(2.11), with cubic coupling mu set to
zero, give c and a. Section 4's hyperbolic entropy construction identifies the
universal coefficient. We independently integrate the round Poincare
hemisphere and check the cutoff-log slope. The saddle/dictionary and entropy
prescription are assumptions, not reconstructed microscopic quantum states.
[Source](https://arxiv.org/abs/1011.5819v2)

**Fan, La Nave and Phillips.** Read the linear/second-order argument and
normalization qualifications, particularly equations (49), (52) and (53),
printed pages 9-10. The paper imposes C0=C1 as an additional coupling constraint
when matching the zeroth- and first-order area coefficients. Our family fixes
c while allowing a to differ, so it is NOT a replication of that stronger
second-order/area-law construction. Generic nonlinear Lovelock dynamics are
not inferred from our constant-curvature checks. The full proof has not been
independently verified. The cached December 2020 preprint is versioned but not
established byte-identical to the [2021 journal article](https://journals.aps.org/prd/abstract/10.1103/PhysRevD.104.126018).
[Pinned source](https://arxiv.org/abs/1912.01013v2)

**Camanho et al.** Read abstract/introduction and section 5.4, printed page 41
(PDF page 42), including equations (5.19)-(5.20); also adjacent section 5.5.
In their large-N, large higher-spin-gap setting, causality restricts
higher-derivative interactions. Their stated superconformal specialization
relates a-c to the gap parametrically, with an undetermined numerical factor.
We do not impose an invented precise bound or construct a higher-spin tower.
This reading prevents treating positive kinetic/flux coefficients as proof of
a complete quantum theory. No full scattering or causality reproduction was
performed. [Pinned source](https://arxiv.org/abs/1407.5597v1)

## Assumption Status

| Item | Status in this batch |
| --- | --- |
| Five-dimensional GB effective action and AdS background | Explicit model choice, not a measured spacetime |
| c, a and C_T dictionary | Sourced input |
| Linearized Einstein operator times kappa | Sourced input; coefficient checked |
| Constant-curvature field tensors | Direct contraction versus analytic form |
| Equal ell and c across theories | Constructed algebraic matching |
| Sphere-log coefficient | Stable quadrature and analytic asymptotics |
| Local identifiability from c and a | Analytic Jacobian plus numerical derivative |
| Necessary energy-flux bounds | Sourced inequalities, numerically checked |
| UV completion and all-background stability | Not established |
| Fan et al. stronger second-order result | Assumption-audited, not replicated |
| Independent astronomical prediction | No physical mapping; not available |
| GR plus quantum unification | Not established |

This distinction must survive future summaries: selecting two actions that
share limited information demonstrates that those data are insufficient. It
does not show nature realizes both actions, nor that either is a final theory.
