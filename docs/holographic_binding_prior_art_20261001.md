# Bounded prior-art search: scalar ground-pair binding in AdS3

Date: 2026-10-01. Scope: primary-source search only; no independent
recalculation of the parent's radial or covariant exchange matrix element.

## Target and outcome

Read [the assumptions](holographic_radial_binding_argument_20261001.md):
identical real minimally coupled scalar, standard reflecting falloff,
Delta=2h>1, unit AdS radius, Einstein gravity, no added finite quartic or
nonminimal coupling. Target is the connected ground-pair spin-zero shift
E2-2E1+E0, with possible degeneracies treated separately.

```text
E2-2E1+E0 = G K(h) + O(G^2)
K_candidate = -8h^2(32h^2-4h-7)/(16h^2-1)
            = -2Delta^2(8Delta^2-2Delta-7)/(4Delta^2-1)
K_formal_VMFT = -16h^2 = -4Delta^2
c = 3/(2G): coefficient gamma in gamma/c equals (3/2)K
h=3/4: K_candidate=-9/2; gamma_candidate=-27/4
```

A complete single-channel exchange formula was located in lead 1 below.
This search did not evaluate its identical-real-scalar, all-channel
spin-zero projection. Therefore neither equality nor disagreement with
the candidate is established here. This is an inspection boundary, not
evidence that a matching published result does not exist or is new.

## Primary leads

### 1. Costa, Goncalves, Penedones: Spinning AdS Propagators

[Primary HTML, v1](https://arxiv.org/html/1404.5625),
[version record](https://arxiv.org/abs/1404.5625v1),
[journal](https://doi.org/10.1007/JHEP09(2014)064).

Inspection: rendered equations in sections 6.1-6.1.1, especially
(153)-(166), (170)-(174); PDF not inspected. The source's h=d/2 is
NOT the target's h=Delta/2. Equations (153)-(155) give conserved scalar
stress sources and spin-two plus spin-zero partial amplitudes. Equation
(164) supplies the complete single-channel Mellin amplitude, with residues
(165), normalization (166), and a regular polynomial from propagator
contact terms. This is not an optional added scalar quartic.

```text
Rename source h as H=d/2:
M(s,t) = C_11T C_33T sum_m Q_2,m(s)/(t-2H+2-2m) + R(s)
R(s) = 8pi G Gamma(Delta1+Delta3-H)
       * [H*s-Delta1*Delta3-s*(Delta1+Delta3)]
       / [4pi^H Gamma(Delta1)Gamma(Delta3)
          Gamma(Delta1+1-H)Gamma(Delta3+1-H)]
```

Algebraic specialization of that regular term, not a binding calculation:

```text
d=2, Delta1=Delta3=Delta:
R(s) = 2G Gamma(2Delta-1)/Gamma(Delta)^4
       * [(1-2Delta)*s-Delta^2]
```

Next decisive source: parent fetch/verify this PDF against (164)-(166)
and projection (172). Then assemble identical-field channels, retain the
regular term, control the d=2 limit, and extract n=l=0 with correct MFT
normalization. Equation (174) is only the large-spin limit.

### 2. Alday, Bissi, Perlmutter: Holographic Reconstruction of AdS Exchanges from Crossing Symmetry

[Primary HTML, v2](https://arxiv.org/html/1705.02318),
[version record](https://arxiv.org/abs/1705.02318v2).

Inspection: abstract, section 2.3 stress-tensor solution (54)-(57),
section 4 outlook. The explicit solution is CFT4, not CFT2. Crossing
requires finite-support corrections at spins zero and two in addition
to the asymptotic answer. Equation (57) permits an arbitrary spin-zero
truncated solution. The outlook explicitly leaves extension to two
dimensions as further work. This is substantive prior art for the
low-spin completion/contact-prescription issue, but its displayed
anomalous dimensions cannot directly confirm or refute the AdS3
candidate. Inspection did not map its chosen contact convention onto
the target action.

### 3. Collier, Gobeil, Maxfield, Perlmutter: Quantum Regge Trajectories and the Virasoro Analytic Bootstrap

[Primary HTML, v4, section 5.1](https://arxiv.org/html/1811.05710v4#S5.SS1),
[version record](https://arxiv.org/abs/1811.05710v4).

Inspection: section 5.1 including footnote 25, adjacent discussion,
and targeted search of the existing local text. Footnote 25 explicitly
distinguishes the vacuum block from the gravitational EFT four-point
function. At first order the latter contains double-trace exchange
beyond the stress-tensor block; the vacuum block alone lacks Euclidean
single-valuedness. The subsequent large-spin discussion does not fix
the complete identical-scalar spin-zero answer. This supports the
need for the comparison, not the candidate's numerical coefficient.

### 4. Belin, Colin-Ellerin: Bootstrapping Quantum Extremal Surfaces I: The Area Operator

[Primary HTML, v3](https://arxiv.org/html/2107.07516v3),
[version record](https://arxiv.org/abs/2107.07516v3).

Inspection: section 2.4, displayed gamma and attribution, plus existing
local PDF-extracted text. HTML equation (36), corresponding to local
PDF-text equation (2.33), states gamma_0,0=-24h^2 and attributes the
data to reference [61]. The coefficient enters the dimension shift
with 1/c. Thus its formal input is K=-16h^2 under the target convention.
The inspected passage imports this value; it does not independently
evaluate the complete real-scalar graviton exchange. Keep its
single-particle dimension correction separate from connected binding.

### 5. Hijano, Kraus, Perlmutter, Snively: Witten Diagrams Revisited

[Primary HTML](https://arxiv.org/html/1508.00501).

Inspection: Mellin-method discussion and bibliography entry [65],
not a full-paper read. It routes directly to section 6 of lead 1 for
the pairwise-identical scalar graviton amplitude in arbitrary spacetime
dimension. Its discussion distinguishes exchange poles from polynomial
contact contributions. It supplied the discovery path, not a checked
ground-pair anomalous dimension.

## Query record and limits

Web searches executed, in order (quoted strings are queries, not source
quotations):

1. `AdS3 graviton exchange scalar anomalous dimension spin zero double trace general dimension`
2. `"graviton exchange" "d = 2" anomalous dimensions`
3. `"Holographic Reconstruction of AdS Exchanges" "two" "graviton"`
4. `"Holography and Regge phases" arxiv`
5. `"graviton exchange" "AdS3" "scalar" anomalous`
6. `"graviton" "anomalous" "spin zero" "two dimensions"`
7. `"Witten" "exchange" "anomalous dimensions" "arbitrary" "spin" Sleight Taronna`
8. `"graviton exchange" "general" "1404.5625"`
9. `"graviton exchange" "AdS3" "Mellin"`
10. `"scalar" "gravity" "binding energies" "AdS3"`

Direct HTML opens and targeted finds supplemented those searches.
Search-result screening also surfaced
[Fardelli, Fitzpatrick, Li](https://arxiv.org/abs/2403.07079);
only its abstract-level scope was inspected: charged states in d>2.
It was not promoted to a substantive lead for this real-scalar CFT2
question. Secondary search hits were discovery aids only.

No new PDFs were downloaded, no external contacts were made, and no
parent calculation was repeated. Existing local text was read without
modification. All source-derived prose is bounded to 150 words per
source across this note; no extended quotations are reproduced.

The remaining comparison must use the specified action and all
identical-field exchange channels, distinguish induced propagator
contact terms from independently adjustable quartics, and compare the
connected coefficient after normalization. It must not infer the
ground-pair result by continuing a large-spin formula alone.
