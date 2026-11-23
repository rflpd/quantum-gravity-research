# Spinning AdS: Kernel and Domain Audit

October 4, 2026. Completed bounded internal AI review, not external peer
review or novelty certification. Only this new document is written.
Archived primary material and existing code were read without changing
or executing parent modules, tests or reports. Standalone symbolic
checks used one process and one BLAS/OpenMP thread.

## Decisive Findings

1. Reference 52 supplies massless propagators modulo derivative terms
   whose removal requires a conserved-source integration by parts with
   its boundary and contact conditions. It does not identify our raw TT
   inverse with an unmodified homogeneous Einstein-mode covariance.
   Its Euclidean split representation is a resolvent, not that mode cut.
2. There is a concrete d=2 massless-limit issue in equation (82).
   Substituting d=Delta=2 before evaluating the double primitive loses
   the finite term -1/(4pi) in its trace coefficient. The controlled
   limit gives H_core=H_naive-1/(4pi). Two independent limiting paths
   below give the same term; it is not fitted to a desired gauge bridge.
3. With that correction, the parent's proposed separated-point gauge
   bridge from the full Landau representative to the conserved core
   satisfies ALL five raw tensor coefficient identities. Independent
   exact algebra verifies the two nontrivial residual identities for
   every real Z>1. The naive H leaves exactly 1/(8pi Z^2).
4. This is a map of separated kernel representatives, not permission to
   discard a boundary current. On the actual cap and time-windowed vertex
   region the bridge gives the finite directed boundary identity (17).
   The current's exhaustion and its role in the physical field/state map
   remain unproved. The existing ordered compact zero is unchanged.

The massless propagator and conserved-source reductions reproduce known
primary formulas. The exceptional-limit and bridge checks here are a
bounded verification of their use in this model, not a claim of a new
gravitational interaction, a new physical polarization or a paper error.

## Primary Scope and Notation

Read sections 3.4 and 4.4 of the archived
[1404.5625v1 text](../data/derived/holographic-exchange-audit-v1/1404.5625v1.txt),
including (74)-(87), (91)-(94), (109)-(124), and the normalization (43).
Equations (80)-(83) were additionally checked directly in the
[archived PDF](../data/raw/holographic-exchange-audit-v1/1404.5625v1.pdf)
using read-only text extraction. No critical displayed formula is missing.
The unspecified derivative term in (124) is not itself a boundary
prescription; its reconstruction and its domain still matter.

Reference [52] in the archived
[2512.11754v2 text](../data/derived/holographic-model-audit-v1/2512.11754v2.txt)
is indeed Costa, Goncalves and Penedones, *Spinning AdS Propagators*.
It is cited near the statement about TT-gauge analytic cuts. A citation
there is not an explicit equality between every kernel discussed in
reference 52 and the h operator in the later homogeneous-mode cut.

Retain the conventions and limitations of the finalized
[covariance review](holographic_bulk_covariance_review_20261004.md),
[inverse review](holographic_bulk_inverse_projector_review_20261004.md),
[global review](holographic_bulk_global_review_20261004.md), and
[compact cancellation](holographic_bulk_compact_scalar_review_20261004.md).
Boundary dimension is d, h=d/2, bulk dimension d+1; our case is d=2,
h=1. Write ell for geodesic distance, Z=cosh ell and u=Z-1. Do not confuse
ell with the boundary dimension d. Radius is one. H[F]=nabla nabla F-gF
denotes the scalar descendant, whereas H_core below is a scalar coefficient
of a graviton bitensor. All comparisons use the same Green normalization,
before multiplying by the common canonical factor 32pi G.

## What the Massless Formulas Actually Identify

In (74)-(79), the traceless spin-J propagator is rewritten as a term
(W1.W2)^J G(u) plus a derivative in one leg, with primitive functions
L_k(u). The algebra gives G=h0, the normalized scalar seed (43).
The paper then removes the derivative terms in pairings with conserved
TRACELESS currents. It explicitly warns that the L_k diverge as
Delta approaches J+d-2. Conservation without tracelessness requires the
trace structures retained in the subsequent spin-two calculation.

For spin two, the first line of (80) is the conserved representative

```text
C_ab,c'd'=(M_ac' M_bd'+M_ad' M_bc') G(u)/2
             +gX_ab gY_c'd' H_core(u),
M_ac'=nabla_X,a nabla_Y,c' Z.                               (1)
```

The other lines of (80) are derivatives in X or Y. Omitting them is an
equivalence of source pairings only on a domain where their integration
by parts is valid. Neither (1) nor the polynomial (W1.W2)^J G is a
literal TT homogeneous Einstein bisolution by definition. The phrase
about a single physical function does not count physical polarizations,
and in particular does not introduce a local AdS3 graviton.

Sections 4.4 and 4.4.1 are similarly careful about the massive contact
terms. In (112)-(113) they have coefficients t(nu), q(nu), fixed by the
FULL field equation (114), not by separated transversality alone. At
fixed generic mass these polynomial-in-nu terms are contacts in the
specified harmonic resolution. They must be combined before taking the
massless limit. Their singular coefficients make it invalid to delete
them first merely because the eventual points will be separated.

In particular, (122)-(123) contain

```text
q(nu)=-(2h-1)/[2h(2h+1)Delta(Delta-1)(2h-Delta)(2h-Delta-1)],
t(nu)=q(nu)[(nu^2+h^2)/(2h+1)-Delta(2h-Delta)/(2h-1)],
a0(nu)=1/[2h(Delta-1)(2h-Delta-1)(nu^2+(h+1)^2)]
         -1/[2h Delta(2h-Delta)(nu^2+h^2)].
```

Exact simplification and the limit Delta->2h give

```text
lim [t+a0(nu^2+h^2)^2/(2h+1)^2]
 =-1/[2h(2h-1)(nu^2+(h+1)^2)].                             (2)
```

This independently reproduces (124), including its trace coefficient.
At h=1 it is -1/[2(nu^2+4)], not zero. Calling each pre-limit t term
a contact does not authorize deleting its role in this finite combination.
The derivative part left in (124) still diverges in the massless limit;
the paper explicitly says so.

## Split Representation Is Not a Physical Cut

Equation (86) says

```text
(Box+h^2+nu^2+J) Omega_nu,J=0.
```

For J=2 and L=-Box-2 this means

```text
L Omega_nu,2=(nu^2+h^2)Omega_nu,2,
S2:=integral_R dnu Omega_nu,2/(nu^2+h^2),
L S2=integral_R dnu Omega_nu,2.                             (3)
```

Real-nu harmonics are NOT homogeneous massless Einstein modes. Equations
(91)-(94) reconstruct the TT spectral projector, with derivative terms
in its position-space kernel; they do not make the last line of (3)
an unrestricted tensor delta at separated points. This is fully
consistent with the frozen equation L U=P2 and its nonzero tail.

If the h=1 harmonic resolution is defined with the same tensor domain,
normalization and boundary conditions, S2 is the natural spectral
candidate for U. Equality would then follow from equality of projector,
short-distance extension and inverse boundary domain, not from the word
split. These matching hypotheses must be checked before using uniqueness.
No complete h=1 spectral-domain identification is claimed here.

The scalar term in (124) at h=1 has resolvent denominator nu^2+4 and
corresponds to mass squared 3, hence to -gX gY G3/2. This agrees with
the full Landau decomposition in the covariance review. It is a useful
normalization and constraint-sector match, not a proof of a physical
Fock-space mode sum. The later paper's (4.31)-(4.33) instead requires
homogeneous Einstein evolution and a canonical symplectic completeness
statement. The raw U obstruction to that literal substitution survives
reading reference 52.

## Exceptional d=2 Primitive: Finite Term

The normalized scalar seed in H3 at general Delta is

```text
G_Delta(ell)=exp(-(Delta-1)ell)/(4pi sinh ell),
G0:=G_(Delta=2)=(Z/sqrt(Z^2-1)-1)/(4pi).
```

Here the label G0 means mass squared zero, not Delta=0. For Delta>2,
the two definite primitives appearing in (82) converge and are exactly

```text
I1(u)=integral_u^infinity G_Delta(v) dv
     =exp(-(Delta-1)ell)/[4pi(Delta-1)],
I2(u)=integral_u^infinity dv integral_v^infinity dw G_Delta(w)
     =[exp(-(Delta-2)ell)/(Delta-2)-exp(-Delta ell)/Delta]
       /[8pi(Delta-1)].                                    (4)
```

These follow using du=sinh ell d ell. Their differentiated primitive
identities and decaying endpoints were checked directly. At d=2, (82)
therefore reads

```text
H_Delta=-[2Delta(Delta-2)I2-2Z I1
            +(2+Delta(Delta-2))G_Delta]
           /[2(1+Delta(Delta-2))].                         (5)
```

Taking the regulated limit, rather than substituting before integration,

```text
lim_(Delta->2+) 2Delta(Delta-2)I2=1/(2pi),
H_core=Z exp(-ell)/(4pi)-G0-1/(4pi)
      =H_naive-1/(4pi).                                    (6)
```

Thus the double primitive is a genuine zero-times-infinity trap. This
calculation is at fixed separated ell; it is not uniform as ell->infinity.
The finite term cannot be obtained by assigning I2 its divergent
Delta=2 integral and then declaring its coefficient zero.

The independent dimensional route gives the same answer. Along the
massless family Delta=d, the seed at large u has

```text
G_d(u)=a_d u^-d+O(u^(-d-1)),
a_d=Gamma(d)/[2^(d+1) pi^(d/2) Gamma(1+d/2)],
a_2=1/(8pi),
I2,d(u)=a_d u^(2-d)/[(d-1)(d-2)]+O(1)  as d->2+.
                                                               (7)
```

For u in a fixed positive compact interval, the remainder in (7) is
uniformly bounded: subtract the leading large-u term, whose remainder
times the primitive weight is integrable uniformly near d=2. The
coefficient in (82) is now 2d(d-2), and its outer prefactor is
-1/[d(d-1)]. Their product with the pole in (7) tends to -2a_2=-1/(4pi).
This establishes the parent's proposed dimensional explanation as well
as the fixed-d mass regulator check. The retained term is in a TRACE
structure; it does not by itself alter a double TT contraction.

## Qualified Separated Gauge Bridge

Let p_a=nabla_X,a Z, q_c'=nabla_Y,c' Z, and M as in (1). Order the raw
basis as in the read-only
[raw tensor implementation](../scripts/holographic_bulk_global.py):

```text
S1=gX_ab gY_c'd',
S2=p_a p_b q_c' q_d',
S3=M_ac' M_bd'+M_ad' M_bc',
S4=gX_ab q_c' q_d'+p_a p_b gY_c'd',
S5=p_b(M_ac' q_d'+M_ad' q_c')
      +p_a(M_bc' q_d'+M_bd' q_c').
```

Write U=sum B_i S_i for the SAME complete trace-corrected TT inverse,
and U_full=U-gX gY G3/2, where
G3=exp(-2ell)/(4pi sinh ell). The candidate vector in its X leg is

```text
xi_X,b c'd'=A(M_bc' q_d'+M_bd' q_c')/2
             +B p_b q_c' q_d'+C p_b gY_c'd',                (8)
```

with the exchanged expression for xi_Y. Here A,B,C are functions of Z;
the B without an index is not a raw coefficient B_i. Symmetrization in
the following formulas has weight one half. The identities

```text
nabla_X,a p_b=Z gX_ab,
nabla_X,a q_c'=M_ac',
nabla_X,a M_bc'=gX_ab q_c'
```

give the five raw coefficients of
`nabla_X,(a xi_X,b)c'd' + nabla_Y,(c' xi_Y,d')ab` as

```text
(2ZC, 2B', A, A+ZB+C', A'/2+B),                            (9)
```

where primes mean d/dZ. This verifies the parent's normalization of the
ansatz. With a convention delta g=2nabla_(a v_b), its gauge generator
is v=xi/2; a second factor of two must not be inserted in the flux below.

For U_full minus the corrected core (1), the reconstruction is

```text
A=B3-G0/2,
B=B5-A'/2,
C=(B1-G3/2-H_core)/(2Z).                                   (10)
```

The remaining identities to test are 2B'=B2 and A+ZB+C'=B4. They were
independently verified EXACTLY for the complete kernel, not inferred
from the parent's numerical residual. For reproducibility, the generating
function used in that check is the closed form already present in the
frozen implementation:

```text
g(Z)=[3(Z-2)/((Z+1)^2 sqrt(Z^2-1))
       -3(Z^2+2)/(Z^2-1)^2
       +9Z acosh(Z)/(Z^2-1)^(5/2)]/(4pi).                  (11)
```

Insert g into the raw coefficient formulas, with g_x=2g_Z and
g_xx=4g_ZZ, x=(Z+1)/2. Rationalize by t=exp(ell)>1,
Z=(t+t^-1)/2, sqrt(Z^2-1)=(t-t^-1)/2 and acosh Z=log t.
Exact symbolic differentiation then gives

```text
2B'-B2=0,
A+ZB+C'-B4=0                    with H_core,
A+ZB+C_naive'-B4=1/(8pi Z^2)    with H_naive.               (12)
```

Indeed C=C_naive+1/(8pi Z), explaining the sign and size of the
correction without fitting it. The other three coefficients match by
(10). This proves, for separated Euclidean Z>1,

```text
U_full=C_core+nabla_X,(a xi_X,b)c'd'
                    +nabla_Y,(c' xi_Y,d')ab.               (13)
```

The same identity holds for analytic germs continued together with all
tensor Wick factors and the same branches. This does NOT establish its
distributional extension through coincidence, null cuts or caustics,
nor the integrability of its gauge vector at contour endpoints.

The missing constant is not harmless at the uncontracted metric level.
Two cores differing by a constant c gX gY have
`E_X E_Y(delta core)=c gX gY`, since E[g c]=-g c in AdS3. They cannot
both be related to the same U_full by ordinary pure-gauge terms in
both legs. The exact defect in (12) is therefore a substantive
representation check, although its direct contraction with TT sources
still vanishes. Equation (13) does not prove C_core is a raw TT or
homogeneous-mode Wightman covariance.

## h=1 Harmonic Normalization

There is a separate exceptional-dimension issue in (83)-(84): the
boundary Thomas contraction is divided by J!(h-1)_J. At J=2,h=1 this
denominator is zero. The numerator degenerates too. For a traceless
homogeneous quadratic f_AB Z^A Z^B, the contraction operator gives

```text
D_Z,A D_Z,B(f_CD Z^C Z^D)=2h(h-1)f_AB,
2!(h-1)_2=2h(h-1).                                        (14)
```

Thus literal substitution is 0/0, not proof that the harmonic function
vanishes or is infinite. The bulk tensor projector has no analogous
zero normalization at this dimension. A valid implementation must take
the normalized limit before the specialization, or use an explicit
two-dimensional helicity/component realization. Equation (85) provides
another possible definition, but its limits and spectral distributions
must still be controlled. At h=1 the spin-two boundary normalization
(67) also has a nu=0 pole at Delta=1+i nu; prefactors can cancel it,
but setting individual factors to their limits is insufficient.

None of this proves that the normalized h=1 harmonic resolution fails.
The paper itself separates d=2 multiplicities in (73). It does mean that
a generic-d split formula must not be converted directly into an AdS3
physical-mode completeness claim. Boundary gravitons and nontrivial
large-gauge charges are not removed by declaring that there are no
local propagating gravitons.

## Actual Cap and Time-Window Domain

The source is the actual smooth continuum preparation, with its strict
angular gap from the cut, and the external source is smooth, compact
and strictly positive in time as in the previous reviews. Those gaps
control the already specified kernels and scalar fields. They do not
automatically control the omitted L_k or the new xi in (8), particularly
in a massless-regulator or boundary-cutoff limit.

For any smooth conserved symmetric T on a finite domain E,

```text
integral_E T^ab nabla_(a V_b) dV
 =integral_boundary(E) n_a T^ab V_b dSigma.                 (15)
```

Conservation makes a bulk divergence, not a zero. There is a simple
counterexample to discarding it on finite cap domains: on a boundary
patch with nonzero traction, choose V_b equal to that traction covector
times a nonnegative smooth bump, extend smoothly into a collar and set
it to zero on the other faces. In Euclidean signature (15) is then a
strictly positive traction-norm integral. This is a counterexample to
the blanket domain inference, not a calculation of the particular xi
flux or a claim that reference 52 ignored its own hypotheses.

For a time window w, the equivalent local statement is

```text
nabla_a(w T^ab)=(partial_a w)T^ab.                          (16)
```

Sharp windows give directed endpoint distributions. Those terms, as
well as radial, horizon and transverse faces, must remain under the
specified complex contour prescription. The actual preparation is not
a compact interior L2 TT test. Its boundary-sourced tail was precisely
why the earlier inverse extension had a nonzero boundary pairing.

In particular let T_X=H[F] on a finite cap E and T_Y=H[q_A] on a finite
Lorentzian region D, with the separated contour and exact advanced q_A
already specified. Both are tracefree and conserved in the regulated
bulk. The trace completion in U_full drops out pointwise. Equation (13)
then gives the concrete finite bridge

```text
integral_E integral_D T_X:(U-C_core):T_Y
 = integral_boundary(E) dSigma_a integral_D dV_Y
         T_X^ab xi_X,b c'd' T_Y^c'd'
   +integral_E dV_X integral_boundary(D) dSigma_c'
         T_X^ab xi_Y,d' ab T_Y^c'd'.                        (17)
```

Each measure is directed; all indices and Wick factors must match its
signature. There is no factor two with the symmetrization in (9), and
there is no general reason for either displayed boundary integral to
vanish. Smooth windows give the equivalent terms from (16). Any
coincidence/contact extension beyond the separated regulated problem
must be supplied before using (17) there.

## Smallest Defensible Map and Next Discriminant

The bounded field map now justified is the separated representative
identity (13), and therefore the finite source-pairing identity (17).
It is stronger than a name-based identification of two propagators,
but weaker than a physical Hilbert-space identification. The explicit
finite gauge vector is determined by (8)-(11), with H_core in (6).
The relation to the TT spectral resolvent in (3) remains conditional on
its h=1 domain and contact normalization.

The smallest next discriminant for this route is to evaluate or bound
the ACTUAL directed xi flux in (17), first at fixed positive cap width
and finite cutoffs, then in a declared exhaustion order. The parent is
already implementing that test. Repeating raw L U tests or declaring
the sources conserved does not answer it. Specifically one needs the
xi flux's endpoint and overlapping-cutoff bounds, plus the chosen
contact extension, not a replacement of xi by bounds proved for U.

If the flux vanishes in the prescribed domain, the conserved-core and
TT-inverse pairings agree on that domain. If it survives, the legitimate
representative change carries that explicit boundary term. In neither
case does (13) alone establish the homogeneous Einstein cut of
2512.11754, the six-dimensional common limit, an infinite modular
integral, the physical surface term or a state map. Adding the trace
sector cannot change the old double TT integral, and a gauge change
with its boundary current retained cannot be used to evade its exact
ordered compact zero. No next task is started here.

## Checks and Provenance

The archived PDF and extracted text match their receipt, respectively:

```text
fb61b0c72ca1d57078fc5afc541d4e5e1a23bb21b4696b2c53f74748a473dca2
296d020f8be02a71f1ecf3cc04a8aab0d4ffdc3d4e116adfa3b5b2a9892b100d
```

Independent symbolic checks verified the trace-combination limit (2),
the primitives and fixed-d limit (4)-(6), and both full raw-coefficient
identities plus the failed naive-core identity in (12). The geometric
coefficient reconstruction (9) and dimensional residue (7) are derived
above. A first unreduced hyperbolic-expression assertion for the second
primitive did not simplify to zero; rewriting its hyperbolic functions
as exponentials verified the identity exactly. It was a symbolic
simplification issue, not discarded numerical evidence.

No parent numerical computation was repeated. The known massless
propagator formulas are reproduced and audited under explicit domains;
there is no external-review, originality or full-physical-result claim.
