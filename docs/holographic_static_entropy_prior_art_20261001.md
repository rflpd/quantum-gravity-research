# Static affine-mixture entropy: bounded primary-literature audit

Cutoff: **2026-10-01**, retrieval session through 09:01 UTC. Literature
comparison only; no independent rerun of the parent calculation, novelty
certification, or external contact. Numerical error bounds belong to the
parent's concurrent work and are not assessed here.

**Finding:** the entropy kernel and gravitational exchange amplitude are
established prior art. The reported specialization supplies a concrete
comparison problem: does the complete minimal Einstein-real-scalar
four-point function give the same lowest scalar binding coefficient as the
formal VMFT input used in 2107.07516? The inspected sources distinguish
those constructions. Neither a published matching computation nor an
error in that paper is established by this audit.

## Observable and coefficient comparison

Read the current [results](holographic_mellin_inverse_results_20261001.md),
[argument](holographic_mellin_inverse_argument_20261001.md), earlier
[binding audit](holographic_binding_prior_art_20261001.md), and
[four-point interface](holographic_fourpoint_entropy_argument_20261001.md).
The target has unit AdS radius, Einstein gravity, a real minimally coupled
scalar, standard reflecting quantization, physical external dimension
`D=2h=3/2`, unit two-point normalization, and zero independent finite
quartic. In a canonical field basis its scalar action is quadratic,
`-1/2 integral sqrt(-g)[(partial phi)^2+m^2 phi^2]`, with no `xi R phi^2`;
the mass counterterm enforces physical D, not fixed bare mass.

```text
rho_epsilon=(1-epsilon)sigma+epsilon tau,  theta=2a,  0<a<pi/2,
D_rel(rho_epsilon||sigma)=epsilon^2[Q0(a)+G Q1(a)+...]+o(epsilon^2),
Q1(a)=(1/2) integral_0^1 F1(z,z) dx,  z=sin^2(a)(1-x^2),
F=F_GFF+G F1+...,  c=3/(2G),  D_rel''(0)=2Q.
DeltaS|_(G epsilon^2)=-G epsilon^2 Q1,
Q1(theta/2)=theta^4/40-(9/140)theta^6 log(theta)+C theta^6+... .
```

For comparison use the **connected** shift and leading real-scalar OPE
coefficient `C_OO[OO]^2=2`:

```text
E2-2E1+E0=G K+O(G^2)=gamma_00/c+O(c^-2),  gamma_00=(3/2)K,
Delta_[OO]=2D+gamma_00/c+...,  [z^(2D)log(z)]F1=2K.
```

| At h=3/4, fixed physical D | Parent full exchange | Formal VMFT substitution |
| --- | ---: | ---: |
| gamma_00 | -27/4 | -24h^2=-27/2 |
| K | -9/2 | -9 |
| coefficient of z^3 log(z) in F1 | -9 | -18 |
| coefficient of G epsilon^2 theta^6 log(theta) in DeltaS | +9/140 | +9/70 |

The last row is this audit's algebraic implication for the same mixture,
not a claim that the source evaluated that mixture. Indeed
`J(3)=(1/2)integral_0^1(1-x^2)^3 dx=8/35`, so a term
`b z^3 log(z)` gives `Q1=(b/140)theta^6 log(theta)+...`.
The formal fixed-D `9/70` is not the justification for the older local
fixed-bare-mass branch that happens to have the same number.

## Decisive source chain

**Belin--Colin-Ellerin, [2107.07516v3](https://arxiv.org/abs/2107.07516v3).**
Inspection: archived PDF text, sections 2.3-2.4, 3.1, 3.3, 5.1-5.2;
references [41], [61], [64]; current arXiv record and rendered HTML.
Equation numbers below are PDF numbers. Its Hermitian mode expansion
(3.4), minimal normal-ordered stress tensor (3.9), and `sqrt(2)` OPE
coefficient (2.20) identify a real scalar. Section 2.4 excludes scalar
quartics and other single-trace exchanges besides stress; (3.9) has no
nonminimal improvement. Equations (2.23), (2.33) state

```text
Delta_[OO]n,l=4h+2n+l+(gamma_n,l+4 delta_h)/c+...,
gamma_00=-24h^2 [imported from reference 61].
```

Equations (3.32),(3.36)-(3.40) distinguish matter frequency, ADM energy,
and an adjustable mass renormalization:

```text
delta_h=-12h^2(2h-1)/(4h-1),
E_ADM-E_vac=2h+2 delta_h/c;  Omega=2h+4 delta_h/c.
```

The paper chooses zero additional mass shift but permits fixing the
physical dimension. Its CFT result (2.31)-(2.37) is a pure-primary
small-interval entropy expansion with imported OPE data. Its bulk result
is the area contribution, excluding the entropy-induced displacement;
section 5.1 leaves metric-dependent, displacement, and interacting-matter
entropy terms unevaluated. Thus neither "only area was computed anywhere"
nor "complete bulk entropy was checked" describes it accurately.

**Collier--Gobeil--Maxfield--Perlmutter,
[1811.05710v4](https://arxiv.org/abs/1811.05710v4), reference [61].**
Inspection: archived PDF text, introduction (1.7)-(1.8), section 3.1
(3.1)-(3.6), section 5.1 including footnote 25, appendix B.1 residue;
current version record. VMFT is defined by inversion of the factorized
Virasoro vacuum block, not a single-valued physical four-point function.
For the lowest formal pole,

```text
alpha_pair=2alpha,  h=alpha(Q-alpha),  c=1+6Q^2,
delta h_pair=-2alpha^2=-12h^2/c+O(c^-2),
delta Delta_pair=2 delta h_pair=-24h^2/c+O(c^-2).
```

Both chiralities are already included. Footnote 25 explicitly says the
gravitational EFT Witten diagram also contains double-trace contributions
absent from the vacuum block. Its universal large-spin result does not
identify the complete spin-zero EFT coefficient. **Inference:** using its
formal pole for an overlapping lowest two-particle state requires an
additional model-matching argument; that is the principal unresolved step.

**Costa--Goncalves--Penedones,
[1404.5625v1](https://arxiv.org/abs/1404.5625v1).** Inspection: archived PDF
text, section 6.1, (153)-(154),(157),(164)-(166),(170)-(174), footnote 6;
current version record. This is the parent's published input: a complete
single graviton-exchange diagram between minimally coupled scalar sources,
with unit external two-point normalization. The pairwise-identical setup
does not by itself sum the three identical-real-field pairings. The regular
term in (164) is required by propagator contact terms, not an independently
chosen scalar quartic. Renaming its `h=d/2` as `H`, at boundary d=2:

```text
R(s)=2G Gamma(2D-1)/Gamma(D)^4 * [(1-2D)s-D^2].
```

Equation (172) is a crossed-channel projection; (174) is explicitly
large-spin. Neither inspected display directly supplies the parent's
all-pairing spin-zero answer or an entropy integral. Retaining R and the
pinching pole in H->1 is part of reproducing this amplitude.

## Convention checks and remaining ambiguity

The real/complex explanation fails for the closest entropy paper: both
sides use a real scalar. There is also no unaccounted chiral factor in
the VMFT derivation above. Independently of any source, a one-body shift
`delta E_N=N delta e+delta E_vac` cancels from `E2-2E1+E0`. At fixed
physical D, external mass/residue renormalization cannot supply a missing
connected tree shift. A bare-mass path instead adds
`D1 partial_D Q0` to the entropy coefficient and compares another family.

The useful Hamiltonian precedent
[Fitzpatrick--Shih, 1104.5013v2](https://arxiv.org/abs/1104.5013v2)
was checked in archived PDF text, section 2.2 (2.2)-(2.3), section 3.3
(3.15)-(3.16), footnote 4, and current abstract/version record. It uses a
charged **complex** scalar in AdS5 with a graviphoton and quartics
`a(phi^dagger phi)^2+b(phi^dagger phi)|partial phi|^2`.
Footnote 4 excludes self-contractions because their single-particle mass
shifts cancel from binding. This supports the connected subtraction;
its numerical binding coefficients apply to a different model.

Crossing and the stress Ward identity alone leave contact freedom.
[Alday--Bissi--Perlmutter, 1705.02318v2](https://arxiv.org/abs/1705.02318v2),
rendered section 2.3 (54)-(57) and outlook inspected, demonstrates required
finite-spin corrections and an additional arbitrary spin-zero solution
in CFT4; its outlook leaves d=2 extension for later work. It is evidence
for the matching issue, not an AdS3 numerical answer. For this target,
an independent quartic or nonminimal coupling would change the stipulated
EFT. Field redefinitions must carry their induced contact terms with them.
No such coupling has been identified in the closest source that resolves
the discrepancy. A fitted contact shift `delta K=-9/2` at D=3/2 would
merely enforce agreement; it would not establish model equivalence.

One particularly useful parent diagnostic is

```text
K_pair=-2D^2(2D-3)/(4D^2-1),
K_number=-8D^2(D-1)/(2D-1),
D=3/2: K_pair=0, K_number=-9/2.
```

These are reported local results, not independently rederived here.
Consequently an omitted annihilation pairing alone cannot explain this
specific numerical gap, although all pairings matter to the full Q1.

## Precise entropy prior art and recent follow-up

| Primary source and inspection level | What is established / mismatch with target |
| --- | --- |
| [Sarosi--Ugajin, 1705.01486v3](https://arxiv.org/abs/1705.01486v3): archived PDF text (3.19)-(3.21),(3.36)-(3.37), discussion; current record | Explicit affine vacuum/excited-state mixture and modular four-point/block integral are prior art. The parent specializes this known framework. Keep Q versus D_rel''=2Q explicit: (3.37)'s final prefactor differs from the second derivative implied by (3.21); no new erratum determination is made here. |
| [Belin--Iqbal--Lokhande, 1805.08782v3](https://arxiv.org/abs/1805.08782v3): archived abstract only this pass | Direct one-particle bulk entropy plus backreacted area benchmark, already covered by the earlier audit; no new equation-level exclusion claimed here. |
| [Chowdhury et al., 2404.03252v2](https://arxiv.org/abs/2404.03252v2): rendered abstract/introduction; archived section 3.3 (3.52)-(3.53) | Pure superpositions/descendants and FLM comparison. Metric response is first order in G, giving order G^0 entropy after division by 4G; not the target G epsilon^2 correction. |
| [Bohra--Kakkar--Sivaramakrishnan, 2110.15359v2](https://arxiv.org/abs/2110.15359v2): rendered introduction (1.1)-(1.3), section 2.1 and 4.2 (4.10)-(4.12) | Tree Witten-diagram information geometry is known. Their explicit example uses a quartic contact, two distinct D=1 scalars in d=2, and the Bures metric of global pure states, not this reduced-state relative-entropy Hessian. |
| [Bhattacharya--Parrikar, 2512.11754v2](https://arxiv.org/abs/2512.11754v2): current abstract/version; archived introduction and (3.39)-(3.44) with following paragraph | Closest recent method: double-trace Euclidean source states, modular Witten diagrams and quantum-extremal displacement at lambda^2 G. Graviton fluctuations are neglected; matter terms in (3.40) are deferred after (3.44). No demonstrated specialization to this affine mixture or complete Q1. |
| [Dey--Dutta--Ezhuthachan, 2606.17625v1](https://arxiv.org/abs/2606.17625v1): archived abstract and section 4 final discussion; current record | Driven scalar states at G^0. Their statement that the higher-order bulk entropy remains unavailable is a dated author assessment, not proof of a current literature-wide gap. |

## Search record and review recommendation

Fresh [INSPIRE incoming-citation query](https://inspirehep.net/api/literature?q=refersto%3Arecid%3A1886543&sort=mostrecent&size=100&fields=titles,abstracts,arxiv_eprints,preprint_date)
returned 23 records in one page, agreeing with the existing snapshot's
record list. This pass inspected all 23 titles/identifiers/dates, not all
abstracts or full texts; selected primary follow-ups are listed above.
Existing broader screening is documented in
[the screening note](holographic_screening_results_20261001.md), not repeated
or promoted here to full-text coverage. The current records still show
2107.07516v3 and 2512.11754v2. No separately identifiable Part II or erratum
resolving this coefficient was located in the bounded search. Absence from
these results does not establish nonexistence.

Exact new web query strings, in execution order:

```text
"2107.07516" "II"
"entanglement" "mixture" "graviton" AdS3
"2107.07516" "anomalous"
"Bootstrapping Quantum Extremal Surfaces II"
"2107.07516" correction gamma
"vacuum" "mixture" "1705.01486"
"AdS3" "scalar" "entropy" "1/c" gravity
"Bootstrapping Quantum Extremal Surfaces II" site:arxiv.org
"2107.07516" "erratum"
"AdS3" "mixture" "entropy" scalar gravity
"Bootstrapping Quantum Extremal Surfaces II: Bulk Entanglement Entropy"
"AdS3" "entropy" "9/140"
"graviton" "8" "2Delta" "anomalous" "AdS3"
"2107.07516" "gamma" "24"
"AdS3" "binding" "quartic" scalar
```

Direct version-record/HTML/PDF opens and targeted text searches supplemented
these queries. Secondary hits were discovery aids only. The two attempted
1104.5013 HTML routes failed; its existing PDF text supplied the substantive
inspection. This was selected-equation text inspection, not a full visual,
TeX-source, derivation, or supplementary-code audit. No new source archive
or authoritative handoff was written.

**Recommendation: suitable for a narrow external technical review, not
an error announcement or novelty submission.** Supply the action, fixed-D
renormalization conditions, full three-pairing amplitude with R(s), H->1
contour prescription, independent binding comparison, and entropy kernel.
Ask a reviewer to independently project the lowest scalar coefficient and
determine which finite-spin completion relates it to the formal VMFT pole.
Stress normalization, identical-field multiplicities, and induced/boundary
contact terms deserve explicit checks. Compare the logarithm first; its
analytic rational discrepancy does not depend on numerical quadrature
precision. A separate termwise generalized-entropy reconstruction remains
a useful review target, but the combined correlator result already includes
the observable and should not have additional area/matter terms appended.
The full Q1 specialization and the coefficient reconciliation are candidates
for review; the method, kernel, and underlying exchange are reproductions.
