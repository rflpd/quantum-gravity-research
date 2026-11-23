# Two-angle preparation: explicit first interaction derivative

2026-10-25. Parent construction within the current physical-cut cycle.
This makes the internal angular-preparation term of the original source
explicit at a common finite cut regulator. It is not a new source, an
unregulated operator theorem, or a completed physical gravitational cut.

Inputs are the accepted [same-source modular assignment](holographic_bulk_original_modular_assignment_review_20261025.md),
especially (A7), (A10)--(A16), and the canonical half interaction in
[the action review](holographic_bulk_physical_action_review_20261004.md).
Keep both endpoint densities with the SAME source label, fixed C0, the
actual endpoint midpoint, and the reflected source's original weights.

## A finite operator identity before selecting any diagram

Let H_e=H0+e V+O(e^2) on a common finite regulated cut realization.
Here e is a bookkeeping parameter for the interaction, not a source
strength, radial width or modular time. For one endpoint pair put

```
d=(theta_>-theta_<)/2,
A_a=exp(a H0) A exp(-a H0),
B_a=exp(a H0) B exp(-a H0),
I_a(V)=integral_0^a du exp(u H0) V exp(-u H0),
Q0=A_d B_-d/sqrt(2),
alpha_s(X)=exp(is H0) X exp(-is H0).
```

Every integral with a negative upper limit is oriented. If the endpoint
operators also have derivatives A1 and B1, differentiating the two
conjugations gives exactly

```
Q1=Q1_internal+Q1_rows,
Q1_internal=([I_d(V),A_d] B_-d
                         +A_d [I_-d(V),B_-d])/sqrt(2),
Q1_rows=((A1)_d B_-d+A_d (B1)_-d)/sqrt(2).                (1)
```

Differentiating the subsequent real modular evolution gives

```
d_e [exp(is H_e) Q_e exp(-is H_e)]|0
 =alpha_s(Q1)+i integral_0^s dlambda
                         [alpha_lambda(V),alpha_s(Q0)]. (2)
```

For example, the derivative of exp(a H_e) times exp(-a H0) is I_a(V);
this proves (1), including the minus-oriented internal segment. The
same identity at a=is proves (2). At s=0 the real-fold term vanishes,
whereas (1) is still present for separated endpoint angles. At d=0 the
internal term vanishes, but the row and constrained-cut terms need not.
No small-d approximation or point-primary substitution is made.

## The selected mixed bracket and its canonical coefficient

For the following decomposition ONLY, use a free cut realization in
which the unperturbed metric field commutes with the scalar endpoints.
If eliminating gravitational constraints changes that initial algebra,
its contribution must instead be derived in that realization; it cannot
be assumed absent or added twice to a kernel which already includes it.
The matter part of the interaction in the fixed canonical convention is

```
V_m=-1/2 integral dq N sqrt(gamma) h_ab(q) T_m^ab(q).
```

The Legendre transform and the retained constraint/boundary parts of the
full Hamiltonian still have to be matched to the physical cut. This is
the same half vertex that generates the accepted real-fold contribution,
not a proposed independent physical Hamiltonian.

Define C_h(sigma;u,s,q)=i<[h(sigma),alpha_s(h_E(u,q))]>_g,
where h_E(u)=exp(u H0)h exp(-u H0), and write A_ds=alpha_s(A_d),
B_-ds=alpha_s(B_-d), T_E(u;s)=alpha_s(exp(u H0)T exp(-u H0)).
The metric covariance is a c-number at this Gaussian order. Then (1)
gives the following definite internal matter-vertex contribution:

```
R_internal(sigma;12,s)
 =-1/(2 sqrt(2)) integral dq N sqrt(gamma) {
    integral_0^d du C_h(sigma;u,s,q)
                    <[T_E(u;s,q),A_ds] B_-ds>_m
   +integral_0^-d du C_h(sigma;u,s,q)
                    <A_ds [T_E(u;s,q),B_-ds]>_m } .       (3)
```

This is i<[h,alpha_s(Q1_internal)]>. In particular the scalar factors
in (3) contain a commutator with ONE endpoint, with the other endpoint
in its original order. Replacing either by [T,Q0] or by a product of
commutators is incorrect. The other part is the explicitly ordered
row contribution i<[h,alpha_s(Q1_rows)]>.

Applying the same outer bracket to the real term in (2) gives

```
R_fold=-1/2 integral_0^s dlambda integral dq N sqrt(gamma)
             C_h(sigma;0,lambda,q) K_C,12(q,lambda;s),
K_C,12=i<[T_m(q,lambda),alpha_s(Q0)]>_m.                 (4)
```

Thus the sign and half factor agree with (A14) of the accepted assignment.
Equations (3)--(4) isolate the extra internal preparation instead of
setting the initial mixed bracket to zero on the strength of the
real-fold calculation. They do not establish that (3) is the entire
constraint/dressing response. The finite source is integrated over d
and its actual midpoint; there is no freely chosen internal segment.

## Source rows, contacts and contour placement

The original scalar normal operator is defined in boundary-anchored
geodesic coordinates. Its previously derived fixed-field row variation
is the inverse-embedding variation, not a new counterterm. In Poincare
coordinates put H_MN=z^2 h_MN. With the declared fixed boundary metric,

```
xi^z=z/2 integral_0^z H_zz(r)/r dr,
xi^i=integral_0^z [H_zi(r)
             -(z^2-r^2) partial_i H_zz(r)/(4r)] dr,
delta_g phi|_(fixed geodesic label)=-xi^a partial_a phi.
```

For psi=phi/sqrt(z) this is exactly the established
`delta psi=-xi^z(psi_z+psi/(2z))-xi^i partial_i psi`.
The compact radial weight and the boundary heat/cap data are fixed in
their declared coordinates. The full row, its measure and the embedding
must be pushed to the background angular chart together. A displacement
in angular position is already part of this row derivative; changing
the modular midpoint as well without the corresponding change of
integration variables would count it again.

The metric in xi can occupy a different contour position from its scalar
endpoint. Consequently (1)'s notation A1,B1 is a derivative of the FULL
ordered cut insertion. It is not permission to multiply unprocessed
geodesic dressings in an arbitrary operator order. Use the existing
finite contour-matrix derivative (A16), including endpoint/ordering
contacts, to realize these rows. No continuum product at displaced
complex times is defined by this notation alone.

The cap leg M0 ALREADY contains its full preparation tensor P. Do not
add the cap row variation again. The new internal term (3) concerns the
second, two-angle insertion; its imaginary segments are preparation
placements, not the real interval0<lambda<s. Their corresponding metric
contractions belong to the appropriate angular/E/E or source-contact
entries of the full contour ledger. They must not simply be added to
the selected real-fold D0 and renamed an E/L result.

If a same-cutoff contour split transfers any of those terms between
placements, derive that transfer from (A7) and its ordered derivative,
retaining normalization and all joins. The residual (A15) still contains
the resulting d_add, r_add and physical cut correction; none is inferred
from a desired cancellation. Fixed C0 has zero interior derivative,
while normalized-state centering remains explicit.

## Scope and next discriminating step

Equations (1)--(4) are exact finite-regulator operator algebra and a
conditional Gaussian half-vertex placement for the ACTUAL two-angle
expansion. They are not a bound permitting its continuum limit. In
particular the bare-fold divided difference still has its previously
identified inverse-frequency tail. Internal preparation is now specified
with an independently fixed coefficient, but no cancellation of that tail
or of the selected physical E/L remainder has been established.

Match these segments and the full ordered row derivative to the same
gravitational cut realization, then evaluate the actual cap/fold residual
including the complementary slice, gauge/constraint terms and RT charge.
No numerical campaign or new state/dimension/parameter was introduced.
