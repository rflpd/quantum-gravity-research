# Independent regulated-coincidence review — 2026-10-24

**Accept the polarized actual-source tensor, global fixed-regulator Taylor
expansion, selected response bound, and exact reciprocal Euclidean form.**
The result uses the already established October 15 inverse and corollary;
the new content is strong continuity of the centered split in its source
space. No sign, polarization factor, or factor in the bound 16 pi |G|
needs correction. **This determines no unregulated point-source subtraction
and does not identify a physical Lorentzian covariance or entropy.**

The initial numerical pilot remains failed on its source-reconstruction
gate. That failure is distinct from the analytic conclusion for the ideal
continuous source. The separately recorded v2 passes all eight original
gates, including source reconstruction. Its finite-point agreement and
amplitude refinement still do not certify global numerical precision.

Reviewed inputs are the frozen [argument](holographic_bulk_regulated_coincidence_argument_20261024.md)
and [protocol](holographic_bulk_regulated_coincidence_protocol_20261024.md),
the [October 15 theorem, including its corollary](holographic_bulk_finite_regulator_tt_domain_review_20261015.md),
the [preparation-tail derivation](holographic_bulk_preparation_tail_argument_20261015.md),
the [interior normal-operator results](holographic_bulk_interior_normal_results_20261015.md),
and the [trace-domain argument](holographic_bulk_trace_domain_argument_20261015.md).
Only this new review is written. Independent checks used analytic estimates
and small in-memory symbolic identities; no parent module was imported or
production rerun. Relevant center-derivative code and the failed receipt
were read only. No external contact or goal change was made.

The H3 gauge-domain, noncompact geodesic variation, and separate
bulk/preparation gauge compensation are assigned to the separate Sagan
review. They are not rederived or independently certified here. In
particular, the source estimates below stop at H2, as required for the
present continuity and response claims. The separate proposed general FG
constraint construction is also outside this review.

**1. Functional polarization and complete stress**

Keep the same fixed-g0 normal operator, heat width, spatial cap and radial
profile on both legs. For real test functions f,g, O_w is linear at each
fixed metric, so

```text
O_w(f) O_w(g) = [O_w(f+g)^2-O_w(f-g)^2]/4.
```

The same identity applies to its metric variation. Equivalently,
delta[O_w(f)O_w(g)] has one varied operator on each leg. Thus polarizing
the already derived quadratic functional and its tensor is exact, not
an inference from conservation alone. There is no additional factor 1/2
in the source A_a itself.

With c=-sqrt(2), N=sqrt(2 pi), the resulting tensor is precisely

```text
mathcal T(f,g)=c S(L_f,L_g)+mathcal P(f,g),
P_zz=(cN/2){f Ug+g Uf
             +(1/2)div[f grad(Wg)+g grad(Wf)]},
P_zi=(cNz/2){f partial_i(Vg)+g partial_i(Vf)},
P_ij=0.
```

Putting f=g recovers the old preparation tensor, including its mixed-index
normalization. U,V,W are operators on the indicated leg, not scalar
coefficients to be pulled through multiplication by f or g. The constant
c agrees with the original normalized source vertex: the connected
contraction of the scalar stress with O_w(f)O_w(g) has two cross Wick
attachments, giving -2/sqrt(2)=-sqrt(2).

At fixed g0, a reference that is only a c-number in the prescribed
background has zero interior metric variation, even if its value depends
on the auxiliary split. This conclusion does not cover a reference
defined from varying bulk induced geometry. The old normalizable
variation/endpoint prescription is retained on each operator leg.
“Compact radial profile” must be read as the existing upper cutoff;
the old profile may have nonzero w(0). No step here sets that endpoint
value to zero or removes the original endpoint conditions.

Since (Box-m2)L_f=j_f, the polarized canonical identity is

```text
div S(L_f,L_g)_nu
 = [j_f partial_nu L_g+j_g partial_nu L_f]/2.
```

Polarization of the old functional Ward identity gives the opposite
preparation divergence. Hence each mathcal T(f,g), its center-integrated
version, and the Taylor coefficients below are conserved distributionally
on the original full-space domain. Mixed legs require both terms; one
inhomogeneous leg cannot be treated as a homogeneous KG solution.

For F=L_f L_g,

```text
Box F=2 grad L_f.grad L_g-(3/2)F+L_f j_g+L_g j_f,
tr S(L_f,L_g)=-(Box-3)F/4+(L_f j_g+L_g j_f)/4.
```

Thus, with S_a and C_a as defined in the argument,

```text
tau_a=-(Box-3)S_a/4+C_a/2+z2 P_zz,a.
```

The factor C_a/2 is correct. Both that term and the preparation trace
remain present at a=0. The old homogeneous-leg formula alone is not the
trace equation for this regulated source.

**2. Center differentiation and the fixed mask**

For each cap separately write f_b(X)=chi(X)H_ell(X-b). At fixed ell>0,
with the original smooth bounded mask and compact centers K,

```text
partial_b^alpha f_b(X)=chi(X) partial_b^alpha H_ell(X-b)
```

is smooth into the Schwartz space, uniformly for b in any fixed compact
enlargement of K. Gaussian derivatives are polynomials times a Gaussian;
Leibniz differentiation in X adds only fixed mask derivatives. This
proves the required uniform spatial seminorm bounds. The two caps use
their respective fixed masks; the cap label is not differentiated.

For a general direction n, center differentiation is not minus spatial
differentiation of the entire capped source. In the Fourier convention
with exp(-ik.X),

```text
partial_(b,n) fhat_b(k)
 = -i(k.n) fhat_b(k) + Fourier[(partial_n chi)H_ell(. - b)](k).
```

Therefore bare -ik factors are valid on the translated Gaussian before
the cap, or in a direction along which the cap is constant. The present
protocol splits horizontally. The inspected source implementation has
chi=chi(y), while the translated factor is exp[i k_x(x-b_x)]. Its
-ik_x and -k_x^2 center factors are therefore consistent with the frozen
mask. The explicit Gaussian derivative and its spatial product rule are
also consistent. This is a narrow read-only check, not a full code audit
or a numerical source-reconstruction certificate.

**3. Continuous mixed-leg maps into the global norms**

The October 15 endpoint estimates extend to mixed legs with a genuine
bilinear bound. Here is the needed extension, without re-proving its
inverse/domain theorem. One may use a sufficiently large finite Schwartz
seminorm; concretely the norm

```text
q(f)=||f||_(H6(R2))+||f||_(L1(R2))
```

suffices for the estimates through two geometric derivatives below.
All constants may depend on the fixed radial profile, its width and
upper support R_c. Let q_f=P(z,D)f and L_f=sqrt(z)q_f.

The existing bounds |P|<=Cz and |P_z|<=C give uniform spatial Sobolev
bounds near z=0. For second radial derivatives use the actual equation

```text
partial_z^2 q_f=-Delta_X q_f+N w'(z)f.
```

Consequently, for j=0,1,2, the L2_X and supremum norms of the geometric
derivative nabla^j L_f are bounded by C q(f) z^(3/2) near zero. The
connection terms in geometric Hessians have the same order. Finite
middle radial intervals are controlled by the same Sobolev bounds.

At the other endpoint use the actual continuous exterior formula

```text
qhat_f(z,k)=exp[-|k|(z-R_c)] a_f(k),
a_f(k)=P(R_c,|k|) fhat(k),      z>=R_c.
```

The amplitude satisfies ||a_f||_infinity<=C||f||_1. Fourier integration
and Plancherel therefore give, for z>=2R_c and each needed ordinary
derivative of order m,

```text
||partial^m q_f||_infinity <= C q(f) z^(-2-m),
||partial^m q_f||_(L2_X)  <= C q(f) z^(-1-m).
```

For nabla^j L_f, j<=2, this becomes Cq(f)z^(-3/2) in supremum norm
and Cq(f)z^(-1/2) in L2_X. These estimates control joint radial/spatial
infinity, rather than assuming a Gaussian tail for the propagated leg.

Apply the product rule with one factor in supremum norm and the other
in L2_X. Both S(L_f,L_g) and each derivative through order two of
L_f L_g have slice bounds

```text
C q(f)q(g) z3       near z=0,
C q(f)q(g) z^(-2)   for z>=2R_c.
```

After multiplying the squared bounds by dvol's radial factor z^(-3),
their radial densities are O(z3) and O(z^(-7)), respectively. Both are
integrable. This proves the bulk-stress L2 and scalar-product H2 bounds
for two different legs, including center derivatives of either leg.

For the preparation terms, the definitions of U,V,W and the bounds on
P,P_z give uniformly bounded order-zero Fourier multipliers for
0<=z<=R_c. They act boundedly on each required spatial Sobolev space.
The displayed products and their spatial derivatives consequently obey

```text
||P_zz(f,g)(z)||_(L2_X) <= C q(f)q(g),
||P_zi(f,g)(z)||_(L2_X) <= C z q(f)q(g).
```

Covariant tensor components acquire a factor z2 in an orthonormal frame.
Thus the preparation tensor has geometric slice norm O(z2), giving an
integrable O(z) norm-squared radial density. It vanishes above R_c. Its
moments vanish at R_c and the scalar leg/first derivative have the old
matching regularity; polarization introduces no new interface source.

In particular there are fixed constants K_T,K_S such that

```text
||mathcal T(f,g)||_(L2(H3)) <= K_T q(f)q(g),
||c L_f L_g||_(H2(H3))     <= K_S q(f)q(g).
```

H2 here uses full geometric derivatives and hyperbolic volume, not only
spatial derivatives on a finite observation slice. The extra trace source
also stays in L2: L_f j_g is O(z4) in the relevant slice norm and has
compact upper radial support, while z2 P_zz is O(z2). This is consistent
with, and preserves, the old complete-trace construction.

**4. Global Taylor remainder and source integration**

Let |a|<=a0, take a fixed compact enlargement K_* containing every
b+/-a n/2, and let the source measure have finite total variation
||J||_TV. At fixed positive regulators,

```text
M_j=sup_(b in K_*) q(partial_(b,n)^j f_b)<infinity,
                               j=0,1,2,3,4.
```

These bounds and the bilinear estimates justify the source integrals as
Bochner integrals and differentiation in their Hilbert norms. No derivative
of J, translation of the cap, positivity of J, or extension to infinitely
many noncompact centers is required.

For either symmetric bilinear map B above, put
H_b(a)=B(f_(b+a n/2),f_(b-a n/2)). It is even. Its first and third
derivatives at zero vanish, and

```text
H_b''(0)/2 = [B(f_b,f_nn)-B(f_n,f_n)]/4.
```

Its fourth derivative is a finite sum

```text
H_b^(4)(a)=(1/16) sum_(j=0)^4 (-1)^(4-j) binom(4,j)
 B(f_(b+a n/2)^(j), f_(b-a n/2)^(4-j)).
```

The norm is uniformly bounded by a constant times
sum_j binom(4,j) M_j M_(4-j). Banach-space Taylor's theorem with integral
remainder, followed by the total-variation bound on J, proves

```text
T_a=T_0+a2 T_(2)+O_L2(a4),
T_(2)=(1/4) integral J
             [mathcal T(f_b,f_nn)-mathcal T(f_n,f_n)].
```

The same argument proves the stronger scalar statement

```text
S_a=S_0+a2 S_(2)+O_H2(a4),
S_(2)=(c/4) integral J [L_f L_(f_nn)-L_(f_n)^2].
```

This establishes the stated S_a=S_0+O_H2(a2) as well. A formal pointwise
Taylor series alone would not prove these remainders; the uniform mixed
leg bounds and four center derivatives supply what it lacks. Conservation
passes to T_(2) because distributional divergence is continuous under L2
convergence when paired with compact smooth tests.

**5. Response formula, its norm, and reciprocity**

Use exactly the old complete-H3 Friedrichs realizations
A3=-Box+3 and G2=L_TT^(-1)P2. Their established bounds are
||A3^(-1)||<=1/3 and ||L_TT^(-1)||<=1. Neither the scalar/TT domains nor
the complete transverse projector are replaced here.

Write F_extra=C_a/2+z2 P_zz,a. The complete trace is
tau=A3 S/4+F_extra. Since S is in H2=D(A3),

```text
-4 pi G A3^(-1)tau=-pi G S-4 pi G A3^(-1)F_extra.
```

This is precisely the old psi_metric, including psi_extra. Applying the
old corollary to the conserved total stress therefore gives

```text
R(T)=-8 pi G g A3^(-1)tr T+16 pi G G2 T.
```

The corollary, not a new projection argument, justifies feeding the total
stress directly to G2. The scalar term is not omitted or counted twice.

Let tau=tr T and T_tf=T-g tau/3. In three dimensions
||g u||_2^2=3||u||_2^2, and
||T||_2^2=||T_tf||_2^2+||tau||_2^2/3. P2 kills
pure-trace tensors, so ||P2 T||<=||T_tf||. The scalar output and TT
output are orthogonal. Therefore

```text
||R(T)||_2^2
 <= (64 pi2 G2/3)||tau||_2^2+256 pi2 G2||T_tf||_2^2
 <= (16 pi |G|)^2 ||T||_2^2.
```

The factor from the geometric norm of g is essential. The last bound is
valid; sharpness is not asserted. The operator bound is independent of
source widths, but the norms and Taylor constants of the source need not
remain bounded when those widths vanish.

For real L2 tensors, self-adjointness of A3^(-1), the orthogonal projection
P2, and the TT inverse gives the exact form

```text
B(T1,T2)=<T1,R(T2)>
 =-8 pi G <tr T1,A3^(-1)tr T2>
  +16 pi G <P2 T1,L_TT^(-1)P2 T2>,
B(T1,T2)=B(T2,T1),
|B(T1,T2)|<=16 pi |G| ||T1||_2 ||T2||_2.
```

For complex fields with the usual sesquilinear Hilbert product the
corresponding statement is Hermitian reciprocity; the real bilinear
identity has a symmetric complexification. The formula defines a bounded
self-adjoint operator on the full symmetric-tensor L2 space, but its
identification as a sourced Einstein solution uses conservation and the
old physical-domain hypotheses. It is not an inverse Einstein solution
for an arbitrary nonconserved tensor.

In particular,

```text
h_a=h_0+a2 R(T_(2))+O_L2(|G|a4),
B(T_a,T_a)=B(T_0,T_0)+2a2 B(T_0,T_(2))+O(a4).
```

Thus the selected full-space response and pairing have no a^(-1)
singularity at fixed regulators. This statement concerns the selected
scalar-plus-TT representative; it is not a claim that every arbitrarily
chosen gauge representative must be uniformly bounded.

**6. Optional stationary-action corollary**

For the explicitly stated Euclidean form on the scalar and TT form
domains, with G nonzero,

```text
I2[psi,t]=-(1/(8 pi G))<psi,A3 psi>
          +(1/(64 pi G))<t,L_TT t>
          -<psi,tau>-(1/2)<t,T>,
```

the first two pairings mean their closed quadratic forms when the fields
are initially only in H1. The stationary equations are

```text
A3 psi=-4 pi G tau,
L_TT t=16 pi G P2 T.
```

The L2 source puts the stationary fields in the respective operator
domains. Their sum 2psi g+t is R(T). Direct substitution gives

```text
I2_stationary=2 pi G<tau,A3^(-1)tau>
              -4 pi G<P2 T,L_TT^(-1)P2 T>
            =-(1/4)<T,R(T)>.
```

The coefficients and sign pass. This is stationarity of the declared
Euclidean form with the COMPLETE bulk-plus-preparation source. For G>0
the conformal quadratic form is negative, so this is not a positive
Gaussian minimization. It does not independently identify a finite-wall
action, path-integral contour, or Lorentzian SK covariance. If a later
covariance identification is made, the canonical half-vertex requires
that covariance to act as 2R, not R, on the qualified sources.

**7. Limits of the conclusion and numerical status**

The exact reciprocity statement uses both sources on the same full-H3
Hilbert domain. A one-sided spatial cutoff generally inserts a
multiplication operator that does not commute with R. Cutting both
sources gives an algebraically symmetric restricted form, but can destroy
their conservation and does not by itself construct a physical finite-wall
Einstein problem. The boundary action and source prescription must be
matched there. No finite-region endpoint is discarded in this review.

Every global Taylor constant depends on the fixed heat/cap/radial data.
Center derivatives of a shrinking Gaussian, for example, grow with inverse
powers of its width. The estimates therefore do not interchange the
split-coincidence limit with removal of those regulators. They neither
determine a homogeneous subtraction for the unregulated separated metric
nor fix its endpoint defect, finite counterterm or distributional source
extension. The earlier singular point-source families lie outside this
uniform Hilbert conclusion. A smooth fixed-regulator limit and a singular
unregulated point limit can both be correct.

The protocol's finite-point checks can test polarization factors and the
second center coefficient in a chosen quadrature. They do not prove the
global Hilbert estimates. Nor is a finite momentum sum automatically a
globally L2 source just because it is used to approximate a continuous
Fourier integral. The analytic claims here concern the ideal continuous,
nonperiodic source; no tensor inverse is evaluated.

The [initial parent receipt](../data/derived/holographic-bulk-regulated-coincidence-v1/report.json)
was read without replay. It records seven of eight gates passing and
all_pass=false. The original-diagonal discrepancy is 4.847e-16; the finest
same-grid Taylor errors are 4.561e-6 for T and 3.755e-6 for S. However,
the heat-peak-normalized Fourier reconstruction error is 0.00780308219,
above the declared 1e-5 tolerance. Between-setting tensor amplitudes also
change by up to about 4.34 percent. These facts prevent calling that pilot
a successful reproduction of the continuous source, despite its successful
algebraic/Taylor gates. They do not refute the fixed-regulator analytic
continuity theorem.

The subsequently completed [v2 receipt](../data/derived/holographic-bulk-regulated-coincidence-v2/report.json)
was also read without replay. It passes all eight original gates with
source-inverse error 3.1652e-7, diagonal discrepancy 7.074e-16, and finest
Taylor errors 4.561e-6 for T and 3.755e-6 for S. The source-inversion
failure is therefore resolved for those declared finite-point checks.
The total-tensor amplitude changes between settings are about 0.26–0.52
percent; they mix source and quadrature refinements and are not certified
precision estimates. The original failed receipt is retained under its
own path, with no tolerance relaxation or silent replacement. These are
parent numerical results, not independent numerical reproductions or a
tensor-inverse calculation. The separate gauge review and future FG
cost-reduction work do not change this distinction.

Independent symbolic checks reproduced the centered bilinear coefficients
1/4 and -1/4, vanishing odd orders, the polarized inhomogeneous trace
identity, and the nonnegative slack in the response bound. No production
script was used for those checks. The frozen input hashes are

```text
argument  dd528db7a82e9751b981b68312126a3d6ef7fad3e3db5739224825b23e0beffa
protocol  c5223766e7d63e15d0a6d4c444f812bf592d9ac445c337ee1cc3c5769a71f3f3
```

**Disposition:** accept the actual-source polarization, strong global
split continuity, complete-trace response, 16 pi |G| norm bound, exact
common-domain reciprocity, and the conditional stationary-form identity.
Record the passing v2 finite-point checks alongside the preserved failed
v1, without claiming certified amplitude precision. Regulator removal,
unregulated point subtraction,
physical covariance/continuation, and the original modular volume–surface
and entropy identification remain unresolved. No inverse-domain theorem
or gauge-compensation result has been claimed as newly established here.
