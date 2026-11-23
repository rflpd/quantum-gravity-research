# Dirac-Inspired Batch 1: Matching And Decision

Date: 2026-09-18. Scope: approved steps 1-3 of the
[proposal](dirac_inspired_next_steps_20260918.md), under the
[frozen contract](dirac_batch1_contract_20260918.md).

**Decision: bounded paper-level attempt complete; STOP before step 4.**
The two matter contributions can be mapped explicitly into the same invariant
basis and lifetime expression. These substitutions are consequences of known
matching and response equations, not a new theory or independently established
bound. The full scalar-loop lifetime question is NOT answered. We identified
a possible charge-power error in the published fermion benchmark and exact
missing response/error inputs. No numerical science or observational fit ran.

## Status Against The Three Steps

| Step | Delivered | Remaining scientific gate |
| --- | --- | --- |
| 1. Prior work | Three pinned primary PDFs, local Melville reuse, targeted follow-up metadata, precise claim card | Exact full scalar-loop test not identified in this bounded set; novelty NOT certified. Generic matching, mode parametrization and the leading electromagnetic result already exist. |
| 2. Matter matching | Two actions, charge/curvature conventions, explicit photon-containing coefficients and invariant vectors | Independent gravitational coefficients remain inputs; published Eq. (4.2) does not reproduce with canonical charge normalization. |
| 3. Worked lifetime | Explicit scalar/spinor comparison and conditional sign inequalities; known leading-electromagnetic comparison | Benchmark reproduction gate NOT passed in full. No evaluated general response functions, certified all-domain sign, resolvable violation or new bound. |

Steps 4-7 are not executed. The completed attempt must not be recorded as a
successful reproduction of the paper's numerical results or discovery.

## 1. Claim Card And Prior Work

**Question:** for the same nonrotating, electrically charged black-hole
background at fixed asymptotic mass and charge, do matter-induced corrections
from a massive charged complex scalar satisfy the same proposed finite-
resolvability lifetime condition tested with a charged Dirac loop?

The waves are the coupled gravitational/electromagnetic modes. A scalar in a
quantum loop is not a test scalar wave on the black hole. The chosen two matter
models have equal renormalized mass and charge when directly compared.

Sources inspected at relevant-section/equation level, not fully rederived:

| Source | Locations used | What is already established |
| --- | --- | --- |
| [Boyce-Santos, published JHEP12(2025)017](https://doi.org/10.1007/JHEP12(2025)017) | Eqs. (2.1), (3.1), (3.5)-(3.9), (3.14)-(3.17), (4.1)-(4.2); Secs. 3.1, 4.1, 4.3; footnotes 5, 7; Fig. 6 | General four-derivative Einstein-Maxwell response, invariant basis, ensemble distinction and electron/charged-fermion benchmark. It already cites the matching paper below. |
| [Bastianelli-Davila-Schubert 0812.4849v1](https://arxiv.org/abs/0812.4849v1) | Eqs. (1.1)-(1.2), (1.6), (2.1), (2.20), (2.24), (5.5); Appendix A | Scalar/spinor loop effective actions, curvature-photon matching and total-derivative conventions. These are not new coefficients. |
| [Nomura-Yoshida 2111.06273v2](https://arxiv.org/abs/2111.06273v2) | Eqs. (22), (27)-(34), (85)-(90), Tables I-II, Appendix A.4 | Generic two-parameter nonlinear-electrodynamics response for physical coupled modes, with curvature-photon terms explicitly omitted. Electric/magnetic correspondence is a leading-order statement in this restricted action, not a license to replace the full electric problem. |
| [Melville 2401.05524v1](https://arxiv.org/abs/2401.05524v1), reused locally | Eqs. (1.9)-(1.10), Sec. 3.2 | Proposed finite-resolvability condition; not a theorem following just from causal boundary conditions. See the previous local batch for its implication control. |

Targeted searches on 2026-09-18 included `"quasinormal mode causality" scalar
spinor`, `"quasinormal" "scalar QED" lifetime`, `"quasinormal" "scalar loop"
"causality"`, the Boyce/Santos author-follow-up query and an exact
`"2506.10074" "erratum"` query. No exact scalar-loop lifetime result or
matching erratum was identified in those results. This is neither a complete
citation search nor evidence that no such result/correction exists.

Primary abstract/metadata-only follow-up checks, not additional retained PDFs:

- [Di Russo-Tokareva 2510.06813v2](https://arxiv.org/abs/2510.06813v2),
  [published 2026-07-22](https://doi.org/10.1007/JHEP07(2026)202): explicitly
  scalar wave probes, not a replacement for physical coupled-mode matching.
- [Boyce-Santos 2603.10102](https://arxiv.org/abs/2603.10102): current Kerr
  EFT ringdown lead. Its abstract describes arbitrary-spin Kerr modes. This
  updates the older broad statement that such calculations are unavailable;
  it does not supply the charged scalar-loop input here. No full-text audit,
  download or Kerr branch was undertaken.
- [De Amicis et al. 2506.21668](https://arxiv.org/abs/2506.21668): its QNM
  causality condition concerns source excitation, not the lifetime conjecture.

The precise full question was not shown already settled, so the bounded
matching attempt proceeded. Its simpler F^4-only part and the formal linear
substitution are known-method consequences. Those cannot be promoted as a
new result even if this particular combination is absent from a paper's text.

## 2. Models, Conventions And Counterterms

Use hbar=c=1, Lorentzian signature (-,+,+,+), canonical Maxwell kinetic term
`-F_ab F^ab/4`, and gravitational coefficient `R/(2 kappa4^2)`, with
`kappa4^2=8 pi G` and `mP=sqrt(8 pi)/kappa4`. Distinguish the gravitational
coupling kappa4 from the surface gravity kappa_H. In the matching source,
positive-curvature spheres have R>0; use Appendix A's curvature contractions.

To specify the matter determinants without an implicit spinor Wick-rotation
convention, write their covariant Euclidean actions with weight exp(-S_E):

```text
S_E,Dirac  = integral sqrt(g) bar(psi) [gamma^a D_a + m] psi
S_E,scalar = integral sqrt(g) [(D_a phi)* D^a phi + (m^2 + xi R)|phi|^2]
D_a = nabla_a + i e A_a.
```

Use the analytic continuation and curvature convention of Bastianelli et al.
Their Euclidean action has the opposite overall sign because their path
integral uses exp(S); this is only a convention. The scalar is complex (two
real degrees of freedom), and the fermion is one vectorlike Dirac field.
Set the renormalized nonminimal scalar coupling `xi(mu=m)=0`. The source's
worldline parameter is `xi_bar=xi-1/4`, not xi: Eq. (5.5) contains
`xi_bar+1/12=xi-1/6`. Missing this distinction changes the RF^2 coefficient.

Fix the same renormalized low-energy charge e and mass m for the comparison.
At the displayed one-loop order, scheme changes in these inputs affect
higher-loop terms; we do not calculate their running. Pure-gravity and scalar
self-interaction counterterms are still required by the matter theory.
A renormalized scalar quartic interaction does not change the one-loop
photon/gravity determinant about phi=0. We do not assume xi stays zero at
other scales, nor compute scale evolution in this batch.

### Photon-containing Operator Map

Use the Boyce-Santos operators

```text
c4 R F_ab F^ab
c5 R^ab F_a^c F_bc
c6 R^abcd F_ab F_cd
c7 (F_ab F^ab)^2
c8 F_ab F^bc F_cd F^da
cD (nabla_a F^ab)(nabla^c F_cb).
```

The coefficients below are the leading photon-containing matter-loop
contributions, not every term in the gravitational effective action.

| Coefficient | Charged Dirac | Charged complex scalar, xi=0 |
| --- | --- | --- |
| c4, units e^2/(pi^2 m^2) | 1/576 | -1/1152 |
| c5, same units | -13/1440 | -1/1440 |
| c6, same units | 1/1440 | -1/2880 |
| cD, same units | 1/120 | 1/960 |
| c7, units e^4/(pi^2 m^4) | -1/576 | 1/4608 |
| c8, same units | 7/1440 | 1/5760 |

The first four rows follow from Bastianelli Eqs. (1.6), (5.5), restoring one
power of e for each field strength. cD is proportional to the leading Maxwell
equation squared. Remove it by a perturbative photon field redefinition at
this order, keeping induced higher-order terms in the remainder. It is not
a freely omitted physical contribution. The RF^2 coefficient also must not
be discarded merely because the background R vanishes; use the invariant
reduction below to establish its absence from the retained observable.

For a check on the quartic rows, expanding the proper-time formulas (1.1),
(1.2) gives, with X=F_ab F^ab and Y=F_ab dual(F)^ab:

```text
L_D,F4 = e^4/(5760 pi^2 m^4) [4 X^2 + 7 Y^2]
L_S,F4 = e^4/(23040 pi^2 m^4) [7 X^2 + Y^2].
```

The expansion uses `z coth(z)=1+z^2/3-z^4/45+...` and
`z/sinh(z)=1-z^2/6+7z^4/360+...`, together with their trigonometric versions.
The proper-time integral of `T exp(-m^2 T)` is `1/m^4`. In four Lorentzian
dimensions `F_ab F^bc F_cd F^da = X^2/2 + Y^2/4`, so `c8=4 b` and
`c7=a-2 b` if the quartic action is `a X^2+b Y^2`. This produces the table.
These are established Euler-Heisenberg coefficients, reproduced on paper.

### Field-redefinition Invariants

Retain the definitions of Boyce-Santos Eqs. (3.5), (3.9):

```text
d1,2,3 = kappa4^2 c1,2,3
d4,5,6 = c4,5,6
d7,8   = c7,8/kappa4^2
d0 = d2+4d3+d5+d6+4d7+2d8
d9 = d2+4d3+d5+2d6+d8.
```

Every d has dimension length squared. Let

```text
A = e^2/(2880 pi^2 m^2)
B = e^4/(5760 pi^2 m^4 kappa4^2)
H_X = kappa4^2 (c2_X + 4 c3_X),   X = D or S.
```

H_X retains the renormalized pure-gravity combination, including any matter
threshold contribution and the independent matching condition. The three
source papers do not fix it as a universal prediction of quantum gravity.
Additional ultraviolet contributions to mixed/photon coefficients would also
have to be added; the following vectors isolate the specified matter terms:

```text
(d0,d6,d9)_D = (H_D - 24 A + 16 B,   2 A,   H_D - 22 A + 28 B)
(d0,d6,d9)_S = (H_S -  3 A +  7 B,    -A,   H_S -  4 A +    B).
```

No H has been assigned the numerical value zero. One may explicitly hold the
renormalized gravity coefficients equal between the two theory examples;
then H_S-H_D cancels from the difference, but the common H still matters for
an absolute lifetime test. No claim about an arbitrary UV completion follows.

## 3. Benchmark Normalization Discrepancy

The published Boyce-Santos Eq. (4.2), printed p. 17 / PDF page 18, has q^4
in BOTH its curvature-photon and quartic-photon contributions. The PDF page
was rendered and visually inspected; this is not merely pdftotext damage.
The surrounding sentence calls q the fermion's charge and Eq. (2.1) uses a
canonical Maxwell term.

With e the charge in D_a above, direct substitution of the cited matching
formula gives the matter-only pieces

```text
d0_D - H_D = -e^2/(120 pi^2 m^2) + e^4 mP^2/(2880 pi^3 m^4)
d6_D       =  e^2/(1440 pi^2 m^2)
d9_D - H_D = -11 e^2/(1440 pi^2 m^2) + 7 e^4 mP^2/(11520 pi^3 m^4).
```

The displayed numerical factors and signs agree, but the first charge powers
do not. Two-photon one-loop terms carry e^2; four-photon terms carry e^4.
A single charge replacement cannot simultaneously keep the quartic powers
and turn the quadratic powers into fourth powers for arbitrary charge.

**Assessment:** a specific possible typographical or undocumented convention
error, not an author-confirmed correction, not a new physical effect. No
erratum was identified in the bounded search. Do not rewrite the source or
claim the published numerical solver is wrong. The underlying response
calculation need not depend on this matching typo. It prevents marking a
literal arbitrary-charge benchmark reproduction as passed.

An important consequence for interpretation is

```text
B/A = e^2/(2 kappa4^2 m^2) = e^2 mP^2/(16 pi m^2).
```

Thus dominance of F^4 over RF^2 matching terms depends on charge-to-mass
ratio, not just m << mP for arbitrary e. This alone does NOT disprove the
paper's electron result or the lifetime conjecture, and does NOT establish
that every small-charge case has a positive or resolvable shift. Neutral
limits also require the independent gravity terms which this subset omits.

## 4. Worked Lifetime Comparison

Use fixed asymptotic mass M and physical charge Q (microcanonical comparison),
fixed kappa4, the same harmonic/branch labels and the same asymptotic time.
Surface gravity and horizon radius may shift. Boundary conditions are ingoing
at the future horizon and outgoing at infinity. Both physical parity sectors
are relevant; a test scalar is not substituted for either.

For a total first-order shift delta omega and exp(-i omega t):

```text
tau = -1/Im(omega), Im(omega)<0
delta tau = Im(delta omega)/[Im(omega0)]^2
rho = |Re(omega0)| delta tau
rho = (rho0 d0 + rho6 d6 + rho9 d9)/kappa4^2.
```

The last line is Boyce-Santos Eq. (4.1). rho_i are their response functions
at the specified background and mode; they are not universal constants.
Restoring scale matters: their supplemental equations use M0=1. Equivalently
define `R_i=M^2 rho_i/kappa4^2`, where M is the geometrical mass length;
then `rho=sum_i d_i R_i/M^2`. Do not transport a plot made in M0=1 units
unchanged to arbitrary physical masses.

Substituting the matched vectors gives an explicit paper-level comparison:

```text
kappa4^2 rho_D = H_D (rho0+rho9)
              + A (-24 rho0 + 2 rho6 - 22 rho9)
              + B ( 16 rho0          + 28 rho9)

kappa4^2 rho_S = H_S (rho0+rho9)
              + A ( -3 rho0 -   rho6 -  4 rho9)
              + B (  7 rho0          +    rho9)

kappa4^2 (rho_S-rho_D) = (H_S-H_D)(rho0+rho9)
              + A (21 rho0 - 3 rho6 + 18 rho9)
              - B ( 9 rho0          + 27 rho9).
```

These are not a computation of the response functions. In particular, the
opposite signs of d6 for the two loops show why one cannot simply rescale
the entire fermion result by a scalar multiplicity factor.

For clarity, conditionally set aside the H contribution by defining
`rho_X,matter = rho_X - H_X(rho0+rho9)/kappa4^2`; this is a separation of
contributions, NOT setting unknown coefficients to zero. In a mode/region
where `a=-rho0>=0`, `b=-rho9>=0`, put `t=rho6` and `r=B/A`, for e!=0.
The exact leading-order sign conditions are

```text
rho_S,matter <= 0  iff  r(7a+b)   >= 3a+4b-t
rho_D,matter <= 0  iff  r(16a+28b)>= 24a+22b+2t.
```

When a denominator is positive these can be divided to give conditional
thresholds; if it is zero, use the undivided inequality. Boyce-Santos Fig. 6
supports the signs of rho0 and rho9 for the plotted fundamental branches,
but plots are not a certified bound for every charge and overtone. The
conditions do not establish any universal numerical threshold or novelty.
For full rho include H and other contributions. A positive rho is not enough
to violate the proposed condition `rho <= O(1)`; truncation, numerical and
resolvability uncertainty remain essential.

### Known Leading-electromagnetic Limit

Nomura-Yoshida use an action containing `-L(Fcal,Gcal)` with
`L=Fcal-alpha Fcal^2-beta Gcal^2`, `Fcal=X/4`, `Gcal=Y/4`.
Hence `alpha=16a_F4`, `beta=16b_F4` in the preceding quartic notation.
At the same matter e,m and black-hole M,Q,

```text
alpha_D = e^4/(90 pi^2 m^4), beta_D = (7/4) alpha_D
alpha_S = (7/16) alpha_D,    beta_S = (1/16) alpha_D

delta omega_D,F4 = alpha_bar_D [k_alpha + (7/4) k_beta]
delta omega_S,F4 = alpha_bar_D [(7/16) k_alpha + (1/16) k_beta].
```

The same relations hold for the barred parameters because their conversion
factor depends only on the shared background. This is an immediate
application of published Eq. (85), not a new prediction framework. For the
displayed l=2,3 gravitational-led Z2 table rows with nonzero charge, both
imaginary response coefficients are nonpositive (type II k_beta=0), so both
positive matched quartic combinations shorten rather than lengthen the
lifetime at this retained order. The Q=0 Z2 corrections vanish in these
tables. No new calculation of a numerical frequency was performed.

Do not extrapolate this table statement to all modes, the neutral limit of
the full RF^2 theory, or all charge-to-mass ratios. Nomura-Yoshida explicitly
exclude RF^2 terms and discuss their relative importance in Eqs. (32)-(34).
Their Appendix A.4 supports leading-order electric/magnetic correspondence
for that restricted F^4 theory only; parity labels must be translated before
comparing sectors. This known leading limit is not the full proposed test.

### Ensemble And Zero-frequency Controls

At fixed Q the formal conversion is

```text
delta M|kappa_H = -delta kappa_H|M / (partial_M kappa_H,0)|Q
delta omega|kappa_H = delta omega|M + (partial_M omega0)|Q delta M|kappa_H.
```

The denominator vanishes at |Q|/M=sqrt(3)/2 for uncorrected RN. A divergent
fixed-temperature correction there cannot be imported as a fixed-M,Q
counterexample. Purely imaginary unperturbed modes have rho=0 by the
displayed definition, so those modes cannot on their own supply the
finite-real-frequency test sought here. This is a limitation of the chosen
diagnostic, not evidence that every such mode is healthy.

## 5. Exact Missing Inputs And Stop Decision

1. Resolve the charge-power discrepancy against the underlying matching,
   including an independently checked convention dictionary. This report's
   reconstruction is not expert validation and no author was contacted.
2. Supply the renormalized gravitational coefficients/matching conditions,
   or explicitly limit the claim to the matter contribution. H_X is unknown,
   not zero, and other UV corrections cannot be silently discarded.
3. Obtain error-controlled, fixed-M,Q rho0,rho6,rho9 for specified physical
   modes. Boyce-Santos footnote 5 puts the explicit forcing functions in
   supplemental Mathematica material; the article has no associated deposited
   numerical data. We have not fetched or run that code. Generic schematic
   equations and plotted curves do not certify a sign margin over a continuum.
4. Establish the applicable heavy-mass/weak-field/derivative/loop domain and
   background stationarity before interpreting a positive shift as resolvable.
   Pair production, omitted R^3/R^2F^2 terms, independent gravity matching,
   near-extremal limits and numerical remainders remain unbounded here.

These are prerequisites for the later plan, not newly authorized work.
No new Wilson-coefficient scan, solver derivation, magnetic/rotating branch,
fourth-paper acquisition or observation search follows automatically.

**Recommended next proposal, not executed:** a bounded independent audit of
the charge-normalization discrepancy and the available response supplement,
with a concrete decision about whether a controlled scalar test is feasible.
Do not spend compute on a parameter scan until that input is secure.

No claim that GR is broken, a particle discovered, the QNM conjecture refuted,
or quantum gravity solved. Dirac supplied methodological inspiration; his
historical success is not evidence for this candidate.

## 6. Provenance And Verification

Three PDF/receipt pairs were fetched serially and locally hash-verified under
`config/discovery_dirac_batch1_v1.json`. The fourth source slot was not used.
Source directory: `data/raw/physics-bridge-references/dirac-batch1-v1/`.
Acquisition ledger:
`data/derived/dirac-batch1-v1/sources_20260918T111707543154Z.json`.
Retained source/receipt bytes: **2,592,089**; cumulative counted acquisition:
**2,165,842,436**. Source hashes establish local byte identity, not scientific
correctness or independent publisher attestation. The original approved
proposal, parent protocol and holdout register remain unchanged.

Serial retrieval took 4.883864 s. Offline verification passed in
`sources_20260918T112807539421Z.json` in the same ledger directory. All
**168 main software tests passed in 0.977 s**, including four new scope/hash/
reserve tests. Separate ringdown/native suites were not rerun. Logs:
`data/verification/discovery_dirac_batch1_{acquisition,offline,tests}_20260918.log`.

The Bastianelli PDF identifies arXiv:0812.4849v1 on its margin but has a
2018-10-22 typesetting date on its title page. The arXiv record identifies
submission as 2008-12-28 and the journal paper as 2009. We pin the returned
v1 bytes and record this discrepancy rather than relabel the science as 2018.
The Boyce source is the published 2025-12-02 PDF, not arXiv v1.

Reproduce the source check without network:

```bash
.venv/bin/python scripts/audit_dirac_batch1.py
```

To recover absent source files explicitly within the frozen limits:

```bash
.venv/bin/python scripts/audit_dirac_batch1.py --fetch-sources
```

Existing files are never overwritten; a receipt mismatch stops recovery.
Inspect the disputed printed equation without modifying the source:

```bash
pdftotext -f 18 -l 18 -layout data/raw/physics-bridge-references/dirac-batch1-v1/boyce_santos_jhep12_2025_017.pdf -
pdftoppm -f 18 -l 18 -scale-to 1600 -singlefile -png data/raw/physics-bridge-references/dirac-batch1-v1/boyce_santos_jhep12_2025_017.pdf /tmp/dirac_boyce_eq42
```

Algebra was checked on paper, not by a computer algebra system or independent
researcher. Source-acquisition tests do not validate the physics. Infrastructure
test/offline results and the local checkpoint are recorded in the verification
logs and current handoff. No paid services, installations, observations,
holdouts, fitting, author-code execution, deletion or numerical science runs.
