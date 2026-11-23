# Spectral kernel of the trunk and internal preparation branches

2026-10-26. Bounded independent calculation. Only this new file is
owned; October25 files remain frozen. Core saved early. The live weekly
meter at 08:15 and 08:17 UTC reported 99% remaining, above the 35%
stop threshold. The original scalar, source, C0, endpoint ordering,
normal rows and interaction half vertex are unchanged.

**Core result.** For a static JOINT Hamiltonian perturbation, the complete
finite trunk-plus-internal derivative is an explicit divided difference
of the ORIGINAL three-exponential word. Its internal terms can cancel
the bare trunk's exponentially growing midpoint factor. They do not
generically cancel its inverse-frequency tail. A four-dimensional
Hermitian matrix control below leaves exactly a nonzero 1/M asymptote.
The Gaussian branch sum also admits the endpoint divided-difference
form IF14 and the uniform reduced UV bound IF15, with explicit Bose
IR factors. A homogeneous cap's time dependence follows from its
joint metric factor and is included mode by mode. A general sourced
cap profile still requires its actual oriented branch values. None
of these results proves the actual gravitational source integral
convergent, divergent or nonzero.

## 1. Convention and exact finite spectral word

Fix beta=2pi, theta=bar_theta, d=(theta_>-theta_<)/2>0, and
0<theta-d<theta+d<beta. With the original Fourier convention,

```text
F_theta(w)=int_R ds W_theta(s) exp(i w s)
         =-beta w exp(theta w)/expm1(beta w),  F_theta(0)=-1.
H_e=H+e V,  H|i>=h_i|i>,
Q_e=exp(d H_e) A exp(-2d H_e) B exp(d H_e)/sqrt(2),
O_e(s)=exp(is H_e)Q_e exp(-is H_e).
                                                               (IF1)
```

A and B are the original two endpoint operators, held fixed only
while computing the internal Hamiltonian derivative. Their declared
metric rows are added separately below. Fixed C0 contributes an
identity with zero derivative here; this does not discard normalized
state/reference responses in a larger metric calculation.

Define E(a,b;c)=exp[d(h_a+h_b-2h_c)]. The weighted unperturbed
word is

```text
int ds W_theta(s) O_0(s)_ij
 =F_theta(h_i-h_j) sum_k E(i,j;k) A_ik B_kj/sqrt(2).
                                                               (IF2)
```

Differentiating its THREE exponentials before doing the s integral
gives the finite exact coefficient

```text
sqrt(2) int ds W_theta(s) (partial_e O_e(s)|0)_ij
 =sum_(l,k) V_il A_lk B_kj
       [E(i,j;k)F_theta(h_i-h_j)
                  -E(l,j;k)F_theta(h_l-h_j)]/(h_i-h_l)
 +sum_(k,l) A_ik V_kl B_lj F_theta(h_i-h_j)
       [E(i,j;k)-E(i,j;l)]/(h_k-h_l)
 +sum_(k,l) A_ik B_kl V_lj
       [E(i,l;k)F_theta(h_i-h_l)
                  -E(i,j;k)F_theta(h_i-h_j)]/(h_l-h_j).
                                                               (IF3)
```

Repeated energies use the continuous divided-difference limits.
There is no pole at degeneracy. All three products retain the exact
VAB, AVB and ABV order. In particular the middle exponential has
length -2d; replacing that length by a positive one changes IF3.
This is a finite spectral identity, not a continuum operator bound.

## 2. Explicit failure of a general exponential-tail claim

Use four DISTINCT basis vectors i,l,k,j, with energies 0,M,0,0,
M>0. Let V connect only i and l, A only l and k, and B only k and j,
with each connection Hermitian and of unit amplitude. In the (i,j)
matrix element only the VAB term of IF3 survives. Consequently

```text
integral ds W_theta(s) (partial_e O_e(s)|0)_ij
       =[1+exp(d M)F_theta(M)]/(sqrt(2) M)
       =1/(sqrt(2) M)+O(exp[-(beta-theta-d)M]).
                                                               (IF4)
```

The original endpoint gap guarantees beta-theta-d>0. The real-trunk
piece alone is exp(dM)[1+F_theta(M)]/(sqrt(2)M); the internal piece
is [1-exp(dM)]/(sqrt(2)M). They cancel the exp(dM)/M growth exactly,
leaving IF4. Thus assembly improves the coefficient, but an
exponential bound in the large intermediate energy is false even
for finite Hermitian perturbations and the original ordered word.
This is an algebraic adverse control, not a replacement of the
physical scalar or introduction of a new source in the AdS model.

## 3. Branch-resolved kernel for the Gaussian scalar contraction

The next calculation is the selected Gaussian contraction of the
finite identity, using the original half interaction
V_m=-int N sqrt(gamma) h_ab T^ab/2. Let the metric mode in its
outer commutator be c_h,nu exp(i nu lambda). Take an ordered pair of
scalar normal modes p,q>0 with endpoint signs epsilon,eta=+1 or -1:
the plus sign is a creation operator. Set

```text
omega=epsilon p+eta q,   Delta=nu-omega,
E_d=exp[d(epsilon p-eta q)],
n_p=1/expm1(beta p),     n_q=1/expm1(beta q),
I_a(Delta)=(exp(a Delta)-1)/Delta,  I_a(0)=a.
                                                               (IF5)
```

Strip only the common scalar mode functions, stress differential
vertex and scalar covariance normalizations. For this one ordered
Wick assignment the partial commutator coefficients are

| epsilon,eta | c_A from [T,A]B | c_B from A[T,B] | c_A+c_B |
| --- | --- | --- | --- |
| +,+ | 1+n_q | n_p | 1+n_p+n_q |
| -,- | -n_q | -(1+n_p) | -(1+n_p+n_q) |
| +,- | n_q | -n_p | n_q-n_p |
| -,+ | -(1+n_q) | 1+n_p | n_p-n_q |

Equivalently c_A=epsilon[n_q+1_(eta=+)] and
c_B=eta[n_p+1_(epsilon=-)]. This follows directly from the single
endpoint commutator and the remaining ordered thermal contraction.
For example [a_p a_q,a_p^dagger]a_q^dagger gives 1+n_q, while
a_p^dagger[a_p a_q,a_q^dagger] gives n_p. Both Wick assignments,
spatial mode functions and the actual stress vertex are restored
in the physical sum. The table is not a choice of additional flavors.

Before applying the overall factor -c_h,nu/(2sqrt(2)), the three
vertex-labelled coefficients are

```text
K_real =E_d(c_A+c_B)[F_theta(nu)-F_theta(omega)]/Delta,
K_int,+ =E_d c_A F_theta(nu) I_d(Delta),
K_int,- =E_d c_B F_theta(nu) I_-d(Delta),
K_assembled
 =E_d/Delta {F_theta(nu)[c_A exp(d Delta)+c_B exp(-d Delta)]
                         -F_theta(omega)(c_A+c_B)}.
                                                               (IF6)
```

K_real contains the i in the real Hamiltonian derivative: i times
B5's L_theta is [F(nu)-F(omega)]/Delta. The two internal terms have
no such extra i and use oriented lengths d and -d. IF6 consequently
has the same relative signs as equations (3)--(4) of the internal-
preparation note. It contains the source's 1/sqrt(2) once. Contracting
the separate completed b-cap row supplies its original additional
half vertex once; the entropy's outer minus remains separate.

At the removable resonance nu=omega the assembled kernel is

```text
K_assembled|_(nu=omega)
 =E_d[(c_A+c_B)F'_theta(omega)
                    +d(c_A-c_B)F_theta(omega)].
                                                               (IF7)
```

It is not just the derivative of F multiplied by the total scalar
commutator. At d=0 the internal pieces vanish and IF6 returns the
bare trunk. The d=0 check does not replace the actual separated source.

## 4. Precisely which large-frequency improvement follows

The F_theta(nu) part of the assembled numerator can be written

```text
F_theta(nu) {c_A exp[d(nu-2 eta q)]
                         +c_B exp[d(2 epsilon p-nu)]}.
                                                               (IF8)
```

Thus its terms at the splitting junction cancel the bare midpoint
coefficient, but leave the two oriented branch endpoints. This is a
redistribution inside the derivative, not permission to delete the
real-trunk graph from its origin-labelled ledger.

For fixed nu,q,d with q>0 and p->infinity, IF8 and the thermal table
give the generic asymptotic

```text
K_assembled
 =-F_theta(nu)[n_q+1_(eta=+)] exp[d(nu-2 eta q)]/p
   +O(p^-2)+terms exponentially small in p.
                                                               (IF9)
```

The leading reduced coefficient is the same for the two epsilon
signs. It is nonzero for a finite thermal q. With p fixed and
q->infinity the analogous expression is

```text
K_assembled
 =-F_theta(nu)[n_p+1_(epsilon=-)] exp[d(2 epsilon p-nu)]/q
   +O(q^-2)+terms exponentially small in q.
                                                               (IF10)
```

These are exact asymptotic statements for the reduced frequency
kernel at fixed angular parameters, not for its complete mode sum.
Stress derivatives and mode functions can change powers and relative
signs; they have not been bounded or summed here. Neither their
cancellation nor an actual-source divergence is inferred.

There IS exponential improvement when both scalar frequencies grow
at fixed d strictly between 0 and beta/2. In IF8 the c_A term is
suppressed in q with rate 2d for eta=+ and beta-2d for eta=-;
the c_B term is suppressed in p with rate beta-2d for epsilon=+
and 2d for epsilon=-. The F_theta(omega) term has the previously
proved thermal endpoint-gap damping. This does not give a product
bound exp[-c(p+q)] for the first two terms: one term is suppressed
only in q and the other only in p. A bound exponential in EACH
independently high frequency is false by IF9--10.

Moreover, the actual endpoint integral includes arbitrarily small d.
The rate 2d has no positive uniform lower bound. The endpoint-to-cap
gap controls beta-2d, not 2d. Thus even a comparable-high-frequency
estimate at fixed separated d cannot be integrated as a uniform
exponential bound over the original two-angle source. Near resonance
use IF7 before estimating, rather than bounding the denominator
separately. The finite identities supply no infrared estimate.

The Bose table describes the finite spectral coefficient at fixed
mode frequencies using the free thermal contraction. It is not a
proof that an unbounded oscillator operator or the standalone Q0
exists on the continuum reference. Finite occupation cutoffs retain
their actual matrix commutators; IF3 remains exact without making a
canonical-commutator approximation at their highest level.

## 5. A continued time-dependent cap is a different input

First distinguish TWO meanings of static. The original interaction
V=-int h T/2 is time independent on the JOINT free metric/scalar
canonical realization, with H0=H_g+H_m. It is not a constant scalar-
only perturbation obtained by freezing the metric after contraction.
For a metric mode with [H_g,h_nu]=nu h_nu, the exact joint law is

```text
alpha_s(exp(u H0) h_nu exp(-u H0))
                          =exp(i nu s+nu u) h_nu.
                                                               (IF13)
```

Thus IF3 is potentially the exact finite JOINT canonical reference,
and IF6 follows directly after the homogeneous b-cap metric factor
is contracted mode by mode. Its apparent time dependence does not
invalidate that static joint-Hamiltonian derivation. No positivity
of the harmonic metric covariance or physical joint-cut factorization
is presumed. An indefinite canonical/Krein realization retains the
same algebra if its kernel, modes and current are matched.

For a prescribed metric profile h_b(t) contracted into the scalar
vertex, retain its value at the ACTUAL complex metric point. At a
common finite cutoff where the oriented integrals are defined, the
reduced kernel replacing IF6 is the linear functional

```text
K[h_b]=E_d {
 i(c_A+c_B) int ds W_theta(s) exp(i omega s)
                          int_0^s dlambda h_b(lambda)exp(-i omega lambda)
 +c_A int ds W_theta(s) int_0^d du h_b(s-i u)exp(-omega u)
 +c_B int ds W_theta(s) int_0^-d du h_b(s-i u)exp(-omega u) }.
                                                               (IF11)
```

For h_b(t)=exp(i nu t), this is exactly IF6. A finite sum of such
profiles can be handled termwise. For an actual integral over nu,
termwise use requires its own convergence or the retained common
spectral cutoff. The internal branches sample s-i d and s+i d,
including the original analytic sheet. Replacing those values by
h_b(s), or evolving them with a newly time-independent scalar
Hamiltonian, changes IF11.

IF11 presupposes that the profile on all three branches is the
one obtained from the original metric insertion/continuation. If
contour crossings add residues or source contacts, those belong
to the functional as well; holomorphy across them is not assumed.
The actual finite-collar b-cap mean is not known to have a uniform
complex strip for all s,d or an absolutely integrable frequency
decomposition of this kind. Its homogeneous cap-Cauchy component
and its sourced observation particular also have different metric-
vertex placements, as established in the October25 cap review.
Replacing one by their sum inside the selected E/L graph would not
be a harmless static approximation.

For smooth profiles, integration by parts in the real interval and
the two oriented internal intervals displays cancellation of their
shared junction value h_b(s). The remaining endpoint values are
h_b(0), h_b(s-i d), h_b(s+i d), together with derivative-profile
integrals. Hence junction cancellation alone is not an exponential
bound for IF11, even before possible branch contacts are included.

## 6. Rows, ordering and the scope of a Sobolev conclusion

Both endpoint metric rows stay explicit:

```text
Q1_rows=[(A1)_d B_-d+A_d(B1)_-d]/sqrt(2),
int ds W_theta(s) alpha_s(Q1_rows)
                         =F_theta(ad_H) Q1_rows.
                                                               (IF12)
```

Each A1/B1 is the original FULL ordered geodesic-row derivative,
with its metric point, measure and endpoint contact. IF12 is not
the derivative of a local endpoint substituted for that row. The
fixed C0 identity has zero derivative and zero commutator with H;
normalization or reference-state changes in the full influence
functional remain separately labelled. Neither row was used to
manufacture the cancellation in IF6, and possible further row
cancellations in the actual source coefficient remain unevaluated.

The VAB, AVB, ABV products of IF3 and the three branches in IF6/11
are the original ordered word. Independent angular wrapping or
geometric reordering across the b cap would add the LC26 partial
commutators. Those terms are not included by changing the sign of
an exponential rate. Internal branches remain preparation vertices;
the calculation does not relabel their sum as the selected real
spine or as the paper's local-source T2.

The residual polynomial high/low tails make finite Sobolev dual
estimates a possible subsequent test, but IF6 does not establish
the assembled spacetime cut norm. It lacks the actual stress and
spatial mode bounds, the metric-frequency/source continuation,
the d/midpoint integrations and the two row/contact contributions.
Conversely the finite Sobolev gains cannot bound the known
exponentially growing standalone Q0. The improved static combined
kernel and that standalone operator are different objects.

No actual Res_EL value, new physical source, continuum convergence,
physical entropy or exponential bound for the complete c fold is
claimed. The new explicit outputs are IF3, IF6--11 and the adverse
control IF4.

## 7. A uniform reduced UV bound, stronger than separate branch estimates

There is a useful exact reorganization of IF6. For any differentiable
f define `f^[1](a,b)=(f(a)-f(b))/(a-b)`, with f'(a) on the diagonal.
Because exp(+/- d x)F_theta(x)=F_(theta+/-d)(x),

```text
K_assembled
 =c_A exp(-2d eta q) F_(theta_>)^[1](nu,omega)
       +c_B exp(2d epsilon p) F_(theta_<)^[1](nu,omega).
                                                               (IF14)
```

The subtraction in EACH divided difference is needed: their two
subtracted terms together are precisely -E_d(c_A+c_B)F_theta(omega).
This identity is valid at resonance and keeps the original endpoints.
It does not independently wrap either endpoint around the cap word.

Let the actual endpoint margin be theta_g>0, so both theta_< and
theta_> lie in [theta_g,beta-theta_g]. Then

```text
C_g=sup_(a in [theta_g,beta-theta_g], x real)|F'_a(x)| < infinity,
|F_a^[1](nu,omega)|<=C_g,
|c_A exp(-2d eta q)|<=1/(1-exp(-beta q)),
|c_B exp(2d epsilon p)|<=1/(1-exp(-beta p)),
|K_assembled|<=C_g[(1-exp(-beta p))^-1
                              +(1-exp(-beta q))^-1].
                                                               (IF15)
```

The first bound follows from the smooth zero-frequency limit and
uniformly exponential tails of F'_a on that closed angular interval.
The divided difference is the average of F'_a along the real segment.
For example the eta=- prefactor is n_q exp(2dq)
=exp[-(beta-2d)q]/(1-exp(-beta q)), while eta=+ gives
(1+n_q)exp(-2dq). Both are bounded as stated because 0<=2d<beta.
The p prefactors work identically. These inequalities prove IF15
without dividing by a possibly small nu-omega.

Thus the REDUCED assembled frequency coefficient has a UV bound
uniform in nu,p,q and the actual d range, including d approaching
zero. Its explicit Bose infrared factors remain. This is compatible
with IF9--10: boundedness does not mean exponential decay. It is
strictly stronger than trying to bound the three original branches
separately, and does not require a uniform positive lower bound on d.

The parent's [assembled-cap domain](holographic_bulk_assembled_fold_domain_20261026.md)
AF1--5 is consistent with the old X2 estimate: recombining the two
metric banks BEFORE taking the trace gives H^(7/2) values and
H^(5/2) first jets. Its sufficient dual slots H^(-5/2) for j0 and
H^(-7/2) for j1 are in the correct order. Globally smooth X2
approximants followed by the bankwise inner limit avoid falsely
requiring an H2 approximation that deletes a shrinking seam collar.
No correction to that argument is identified here.

IF15 removes exponential growth from this reduced Gaussian coefficient
and makes a polynomial/Sobolev estimate plausible. It does NOT yet
bound the spatially reconstructed j0,j1 in AF4: field normalizations,
stress derivatives, mode multiplicities, metric-frequency contraction,
endpoint smearing, IR behavior and the separate ordered rows/contact
terms must still be included. In particular it cannot be substituted
for the norm of the assembled physical two-angle cut functional.

## 8. Verification and closeout

The three-exponential differentiation, oriented branch sum, resonance,
four-state control, IF14 reorganization and IF15 bound were derived
analytically. The parent independently reports seven checks of IF3,
including matrix Frechet tests, direct real-s integration and the
four-state control. Those tests were not rerun here. Their reported
numbers concern finite algebra, not the actual source or continuum.
No numerical source data or new agents were generated.

Input SHA256 receipts:

```text
holographic_bulk_labelled_contour_reduction_review_20261025.md
e45915b05d830602e3b57716faa2eaf74be8a72ada34fd5fdc00126f5072ec91
holographic_bulk_original_modular_assignment_review_20261025.md
0df3a2bea9c40c6c9068642424ff51eb4d13704e11b2978559fa9a44a594de3e
holographic_bulk_internal_preparation_derivative_20261025.md
320c3c035848cb7257c3b135d68aec73225413c3f6b50a8065bbe424a87687a6
holographic_bulk_assembled_fold_domain_20261026.md
979889a74acdcb4e540bd82da446273863afad521c2a032820b86302304a1882
scripts/holographic_bulk_internal_fold_checks.py
b7cc6493922308d44d417a90f9cfcaf472ef86a8dcf153516818c4f5776d1560
```

The script hash identifies the parent's independently reported finite
control; it was not used to define or fit any coefficient. The only
edited file is this review. The final live weekly check before
completion reported 96% remaining, above the 35% stop threshold.
The full goal and actual assembled-fold norm remain incomplete.
