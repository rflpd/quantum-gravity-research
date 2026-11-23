# Replica source chart: finite-family domain decision

FINAL independent review, 2026-10-28. Only this new file owned; no agents.
Clock/start20:15:01UTC; parent checkpoint20:22, physics stop20:27.
Read the421-checkpoint handoff/state and transported-mean results.
Scope: scalar source class under the common target isometry, before any
derivative of the prepared gravitational cap. Fixed original labels/C0.

## SC1. Exact source transformation and the finite isometry

Use the already reviewed normalized embedding Psi_n and source
F_n(Psi_n p)=F(p)sqrt(U/z)/Jac(Psi_n), F=tau(z)f_c(X).
Its target metric is g1, interval radius a/n and cut delta=pi(1-1/n).
The common old-radius/cut map is B_n=I_n^-1 Psi_n with
I_n=D_(1/n) R_delta^a. Write J_n=I_n^-1=R_(-delta)^a D_n.
This B_n denotes a bulk map, not the relative frame matrix in TM1.

For an H3 isometry J:Y=(U,X,Y_2)->bar Y=(bar U,bar X,bar Y_2),
invariance of U^-3 d^3Y gives Jac J=(bar U/U)^3. Since phi is scalar
and psi=phi/sqrt(U), the original flat source transforms exactly as

```text
bar F_n(JY)=F_n(Y) sqrt(bar U/U)/Jac J
          =F_n(Y)(bar U/U)^(-5/2).                    (SC1)
```

No scalar source-volume or extra endpoint factor is added. The exponent
5/2 concerns F, not the propagated scalar leg or a gravitational tensor.

For n!=1 sufficiently near1, put s=sin(delta/2), c=cos(delta/2),
t=a c/s, y_*=-t/n, lambda=a^2/(n s^2)>0, and
rho^2=U^2+X^2+(Y_2-y_*)^2. The explicit bulk isometry is

```text
bar U=lambda U/rho^2,
bar X=lambda X/rho^2,
bar Y_2=t-lambda(Y_2-y_*)/rho^2.                      (SC2)
```

Thus, writing r^2=bar U^2+bar X^2+(bar Y_2-t)^2, r=lambda/rho,

```text
bar F_n(bar Y)=lambda^(5/2) r^-5 F_n(
 lambda bar U/r^2, lambda bar X/r^2,
 y_*-lambda(bar Y_2-t)/r^2).                          (SC3)
```

These formulas include the horizontal reflection required by the
orientation-preserving bulk extension; no independent bank map is chosen.

## SC2. Original pole, bank and nonzero coefficient

The original unwrapped boundary map f_n(zeta)=a tanh(w(zeta)/(2n))
has its relevant pole at w=i pi n, hence
zeta_p=i a tan(pi n/2). It lies on the LOWER original bank for n>1
and the UPPER bank for n<1. Near1, |Im zeta_p| is larger than g.
The normalized map h_n sends this point to i y_*; h_n is regular there.
Put d_p=|h_n'(zeta_p)|. At the boundary Jac Psi_n=d_p^3 and U/z=d_p,
so the actual positive-side source trace is

```text
F_n(0,0,y_*)=tau(0) f_c(zeta_p) d_p^(-5/2).
lambda/d_p=mu_n=n(a^2+|zeta_p|^2).
A_n=mu_n^(5/2) tau(0) f_c(zeta_p).                    (SC4)
```

Here tau(0)>0 for the ORIGINAL radial profile. The capped Gaussian f_c
is positive in the interior of its own bank; thus A_n>0 when that bank
contains zeta_p. Local C1 continuity at the normalized boundary point
and SC3 give, uniformly over target upper-hemisphere directions,

```text
bar F_n(bar Y)=A_n r^-5+O_n(r^-6), r->infinity.        (SC5)
```

The constants are for each fixed n!=1. The entire small preimage
neighborhood is inside the original supported bank and near z=0.
This is a genuine source tail, not merely a formal boundary-map pole.
For compact original centers, A_n is of order a polynomial |n-1|^-5
times exp[-c0/(n-1)^2+O(1/|n-1|)], with c0>0. It is nonzero despite
being smaller than every fixed power of |n-1| near1.

The OPPOSITE bank's source vanishes on a neighborhood of the pole,
so SC5's nonzero leading coefficient is not claimed for it. A single
bank's two-sided n neighborhood contains the bad side; the original
two-bank family has an affected bank for either sign of n-1. Signed
center combinations can cancel a leading coefficient and must be
examined separately; no cancellation of individual positive rows is assumed.

## SC3. Exactly which source norms fail

Fix any target radial slab 0<U_0<=bar U<=U_1<infinity. Along its
horizontal infinity r is comparable to |bar X_parallel|, and SC5 gives
bar F_n>=c_n r^-5 for sufficiently large r on the affected positive row.
Therefore for EVERY b>0,

```text
ess sup exp(b|bar X_parallel|^2)|bar F_n|=infinity,
||exp(b|bar X_parallel|^2)bar F_n||_L2= infinity.       (SC6)
```

This already fails in derivative order ZERO; it refutes the old K_b
claim without examining horizontal second derivatives. The radial slab
can be chosen inside0<bar U<2R, so arbitrarily large radial support is
not the only problem. Separately, taking bar X=0,bar Y_2=t and
bar U->infinity in SC3 gives A_n bar U^-5. Thus no finite target radial
support bound survives either. The tiny nonzero A_n cannot repair an
infinite Gaussian norm. A source that vanished to finite normal order k
at the pole would instead have cone tail r^(-5-k); the actual tau(0)>0
fixes k=0. Removing that trace would change the original preparation.

The normalized family F_n RETAINS the accepted Gaussian-weighted L2
derivative and horizontal K_b directional secant on0<U<2R. Those theorems
are not invalidated; SC6 applies after the different target isometry.
In the old chart the first variation at1 on compactly supported tests is

```text
dot bar F=-div(F W_old)+(W_old^z/(2z))F,
W_old^z=z sigma, W_old^i=v^i-(z^2/2)partial_i sigma,
v^zeta=(zeta^2-a^2)w/(2a), sigma=Re(partial_zeta v^zeta). (SC7)
```

On the gapped source banks these coefficients and the necessary finite
derivatives have polynomial growth. The original tau,tau' and Gaussian
therefore give a Gaussian tangent. But the affected finite bar F_n do
not belong to that normed space at all. Its Gaussian-valued formal tangent
cannot be promoted to a strong derivative there, nor to a Gaussian
bound for the finite secants. This is a finite-family domain obstruction,
not a contradiction between the two first-variation formulas.

## SC4. What this does NOT obstruct

Put L_n(Y)=rho^2/lambda. Explicitly

```text
L_n=c^2/n+(2sc/a)Y_2+(n s^2/a^2)(U^2+X^2+Y_2^2),
int |bar F_n|^2 dbar Y=int |F_n(Y)|^2 L_n(Y)^2 dY.    (SC8)
```

The right side is finite, uniformly for small |n-1|, by the NORMALIZED
Gaussian/slab bounds and polynomial coefficients. Thus unweighted L2
membership does not fail. The r^-5 tail also has finite exterior L1
and L2 norms; its exterior norm ||r^m bar F_n||_L2 is finite iff m<7/2.
No strong unweighted derivative theorem is inferred merely from this bound.

The exact common-isometry scalar covariance is unchanged:
B_D(bar F_n,bar G_n)=B_D(F_n,G_n). Indeed the Dirichlet kernel transforms
by (bar U/U)^(-1/2)(bar U'/U')^(-1/2), canceling both source/Jacobian
factors. The known normalized covariance form therefore remains finite.
This is the same physical source, labels and fixed C0, represented in
a different flat-source class. Neither scalar divergence nor failure of
the actual finite geodesic family follows from SC6.

## SC5. Precise next gate for a prepared metric cap

The existing prepared-domain theorem is NOT a Gaussian source theorem.
For the COMPLETE tensor K_E=sqrt(2)S(L,L)-P it establishes a weighted
geometric H2 bound; after the specified metric-bank restriction its input is

```text
J_E=1_E K_E in X_s=H^s(H3) intersect w^(-1)H^s(H3),
||J||_X_s=||J||_H^s+||w J||_H^s,
w=U^(-alpha)(cosh r_o)^eta,
0<s<1/2, alpha>=0, eta>=0, alpha+eta<1, eta<1/2.       (SC9)
```

The unweighted term is part of the norm. One allowed useful choice is
alpha=1/2 and0<eta<1/2. The FULL Euclidean harmonic inverse maps this
to weighted H^(s+2), with the corresponding value/normal initial traces
in H^(s+3/2) and H^(s+1/2), respectively. All tensor slots are included.
The minimal scalar stress and preparation tensor must be assembled once;
their generally nonconserved pieces are not separately inverted.

For differentiating that prepared cap, a sufficient next input on a
DECLARED fixed reference geometry/bank is a strong secant
||[J_E,n-J_E,1]/(n-1)-dot J_E||_X_s->0. Together with the already bounded
fixed inverse and trace maps this would differentiate its Euclidean value
and initial data. If instead the inverse/domain/cut moves, its transport
and derivative must be included explicitly; no such theorem follows from
the scalar Gaussian tangent alone. A moving sharp bank with nonzero trace
also has an interface term. Either transport that bank to a common cut
before stating SC9's secant, or retain the interface derivative in a
suitable distributional trace formulation; do not silently omit it.

Scalar F_n estimates do not alone prove SC9 for the NONLINEAR complete
K_E,n or its derivative. Conversely, the failure SC6 does not refute SC9:
polynomial scalar-source tails and complete geometric tensor norms are
different assertions. Unweighted geometric Sobolev norms are invariant
under a common H3 isometry, but the displayed U^(-alpha) weight is not;
transporting the old weighted cap theorem requires its own comparison.
A further bounded continuation/pairing statement is needed if a desired
Lorentzian cap or N_EP derivative is claimed from these initial traces.

The parent's final scope clarification was checked against PT1--8 and
LC4. PT proves a Gaussian FOURIER multiplier norm for the FULL tensor,
||exp(sigma D_x^2)K_E||_X(2,alpha), 0<sigma<ell^2/4. It uses imaginary
x translations of the original separable preparation and an x-commuting
inverse. This is distinct from SC6's Gaussian SPATIAL weight on scalar F.
An algebraic spatial tail alone does not disprove that Fourier norm,
the weighted D2 bound, or a cap inverse. PT's old proof/certificate cannot
simply be transferred through the nontranslation-invariant Mobius map;
the actual complete tensor would require a separate estimate.

LC4's actual cap assembly needs MORE than SC9's Euclidean inverse norm:
strong control of the finite extracted coefficient/ordinary initial-jet
collection, including gamma in H_x^8, a in H_x^1, full trace in
H_nu^(9/2), the inherited integer-family norms, and both remaining jets
in the finite z^(4+eta) conormal topology, with0<sigma<eta<nu-2,
nu=sqrt(5), fixed descendant number10. Retain the original normal Ward
root, scalar-Hessian contact Z and upper/lateral commutators; U+c already
contains c. LC4 proves continuity for source-preserving center quadratures,
not a replica secant theorem. A prepared-cap derivative must establish
its own strong secants in that whole finite topology (or another proved
continuous response domain), and any required compact pairing norm.
SC6 neither establishes nor refutes those conditions. No cap divergence
or full prepared-cap derivative is concluded in this review.

Exact additional reads: complete PT argument SHA256
`6ad6a4f70c9f3c4bab8cae7120660107ae5a6590242dd481540d65bca4a10fe7`,
`holographic_bulk_prepared_tracefree_argument_20261026.md`; LC4 section4
at SHA256 `2e4a39583a555d664872ae9e452aeb2d9bf9b727137d87d7ce958549a0a23b36`,
`holographic_bulk_lift_closure_argument_20261028.md`.

The safe established scalar chart remains the normalized Psi_n target:
retain its Gaussian/slab estimates and state its moving interval a/n,
Euclidean cut delta and actual relative-angle/flow transport explicitly.
Alternatively an old-radius/cut proof must admit and control SC5's tails
in a suitable source class. Neither choice changes the physical source,
fixed C0, original branches or relative metric ordering. This review does
not construct the conserved Ward response, a physical graviton cut, or
the full gravitational/entropy derivative.

## SC6. Exact read scope and verdict

Read/reused frozen inputs (SHA256):

- 421-checkpoint results, complete:
`holographic_bulk_transport_mean_row_results_20261028.md`
`39f7bed0e6e9beca69775691e23ad31c65414d79895028b285855a0fed6b4eb8`.
- Finite source/geometry argument FN1--5, complete:
`holographic_bulk_finite_replica_family_argument_20261028.md`
`3fa403fa688ac516d51322cff5ffde4e0047ea8804b14c93fe3f737d74ab63e0`.
- Normalized chart NC1--4, reused exact isometry/cut identification:
`holographic_bulk_normalized_replica_modular_chart_review_20261028.md`
`4a4d3c335414dc215432436da3c6c2e083fbc6ba3837b8f4a062699b728bc76a`.
- Scalar-leg ML1 and start of ML2, source norm only:
`holographic_bulk_metric_mixed_leg_argument_20261028.md`
`34b467e0989f8504dfa78ef7646eb787cd4d250fffff295e3bdbc31cd744322f`.
- Prepared-domain D1--D11, existing theorem scope, not a new cap proof:
`holographic_bulk_actual_prepared_domain_review_20261025.md`
`8274ea4f937b15b6d889e7561e7b5236a87e945ea467e1280bab4a54f50ab377`.
- Continued-cap sections1--2 through CD4, source/trace domain:
`holographic_bulk_continued_cap_domain_review_20261025.md`
`e1ba2c8d6764ddcb65e726417110dacb4ef90148a3439b4729dc57e1b24ed089`.
- Optical-source OS1--7, in particular original nonzero bottom trace:
`holographic_bulk_optical_source_domain_20261026.md`
`22d37445b60190322bcc8cd29f65ff65cc1f1dedbaf8ee4e229fe37ce92c26df`.

The actual cap_filter and CollarWeight implementations were also read:
their original gap positivity and tau(0)>0, not a replacement profile,
are used in SC4. Two exact in-memory symbolic controls passed: the
Jacobian of SC2 equals lambda^3/rho^6 and its centered squared target
radius equals lambda^2/rho^2. These support the exact coordinate identities;
the tail/norm conclusions use the analytic argument above. No test or
data file was written, and no external factual claim was needed.

VERDICT: the proposed r^-5 finite-source obstruction is CORRECT on the
bank containing the original pole. A Gaussian tangent does not place
the fixed-radius/cut finite family in the old Gaussian source domain.
Use the normalized chart with its explicit moving interval/cut, or prove
a larger source-class theorem. The next prepared-cap gate combines SC9
for the complete tensor with LC4's finite coefficient/jet and conormal
remainder topology and actual bank/geometry transport. A Gaussian scalar
tangent is insufficient. That combined gate remains unproved here.

## Resource and closure record

SC1--2 saved20:18:34 and SC3--4 saved20:20:52, before the parent-assigned
20:22 partial checkpoint. Initial physics/watch stopped20:24:34.
Direct guards20:15:02,20:16:00,20:16:32,20:18:34,20:19:28,20:20:52,
20:21:26,20:22:53,20:23:29,20:24:34UTC. The16:32.821--18:34.472
interval was121.651seconds (122 rounded): a cadence LAPSE, not excused
by the watcher. It was reported explicitly; all other gaps were below90s.
Quota60% initially and58% finally, always above35% with an identified
weekly window. Own45s watcher61325 confirmed live15:03, inspected during
work through24:16 at58%, then stopped24:34, exit130. The in-memory check
session also completed. No agents or calculation sessions remain; only
this file was written and all previously frozen files remain unchanged.

The parent then requested the PT/LC4 scope clarification, which was
added before the unchanged20:27 deadline. Fresh guard20:25:25 at58%;
own45s watcher71406 confirmed live25:26 and inspected through26:12.
Final direct guard20:26:18 at58%; final physics/monitor stop20:26:18,
exit130. This53second resumed interval complied with the direct cadence.
The final receipt supersedes the intermediate hash; no further work is
pending in this bounded source-class review.
