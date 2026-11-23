# Independent bounded review: physical trace and scalar H3 inverse

Date: 2026-10-15. Scope: the preparation-tail and trace-domain arguments
dated 20261015 and their two implementation modules, checked against
`holographic_bulk_cap_constraint_results_20261013.md` and
`holographic_bulk_inverse_argument_20261004.md`. Direct imported definitions
of the cross-kernel, cap, source assembly, and collar weight were read only
to identify the inputs to these modules. No amplitude refinement, production
batch, tensor inverse, entropy calculation, or goal change was performed.

## Verdict and findings

**ACCEPT the trace algebra and the complete-H3 scalar inverse for the
specified fixed-regulator source. CONDITIONALLY ACCEPT identification of
the displayed preparation tensor with the physical metric variation of
the declared geodesic prescription.** No sign, factor, or scalar-domain
counterexample was found. This is not unconditional approval of the entire
physical source prescription or of numerical amplitudes.

1. **Physical-source identification remains conditional.** The displayed
   preparation tensor satisfies the required off-shell conservation
   cancellation, including all radial factors. However, the reviewed
   argument starts with the radial moments, without displaying the
   off-background operator functional and its metric variation. A Ward
   identity alone cannot exclude an additional conserved stress with a
   different trace. The asserted geodesic extension, fixed boundary
   regulator data, and absence of additional metric-source vertices must
   therefore remain explicit hypotheses. This is a limitation of the
   evidence within scope, not a demonstrated error in that extension.
   References: preparation argument lines 5-26, 81-85.

2. **The nonperiodic kernel does not make the numerical source nonperiodic.**
   The implementation integrates a finite window of an FFT-generated
   source against the genuine H3 kernel. It does not integrate the exact
   continuum source over the whole plane. Source images, truncation, and
   discretization remain numerical errors requiring the separate checks
   already specified in the protocol. Three exterior observation points
   cannot validate interior coincidence treatment or boundary asymptotic
   coefficients. No production refinement result is certified here.
   References: trace-domain argument lines 75-95; trace-green script
   lines 15-29; preparation-tail script lines 47-57.

3. **The continuum endpoint argument is defensible, but requires uniform
   estimates on the multipliers acting on the smooth source.** A statement
   that P(z,k)=O(z) at each fixed k, or at finite bandlimit, would not alone
   justify the continuum claim. The fixed heat width and actual Dirichlet
   kernel supply the missing uniform estimates, given below. Thus this
   attempted invalidation does not defeat the L2 conclusion. No estimate
   here is uniform as the heat width or radial regulator is removed.
   References: preparation argument lines 28-34; trace-domain argument
   lines 21-42.

4. **L2 solvability is a scalar result, not full boundary regularity of the
   gravitational response.** The forced z^2 term is compatible with a fixed
   leading boundary metric. It does not establish the complete tensor
   domain, all subleading boundary data, or the boundary response of the
   remaining source. The original arguments mostly state this restriction
   correctly. Reject any stronger inference from this review.

## Mathematical derivation: bulk trace and normalization

Use the radius-one Euclidean convention

    Box = z^2(partial_z^2 + Delta_X) - z partial_z,
    m^2 = -3/4,
    B_ab[L] = partial_a L partial_b L
              - g_ab ((grad L)^2 + m^2 L^2)/2.

Writing j=(Box-m^2)L gives

    tr B = -(grad L)^2/2 - 3 m^2 L^2/2,
    Box(L^2) = 2(grad L)^2 + 2 m^2 L^2 + 2 L j,
    tr B = -(Box-3)L^2/4 + L j/2.

Consequently, with c=-sqrt(2), S=c sum_b weight_b L_b^2 and
C=c sum_b weight_b L_b j_b,

    tau_bulk = -(Box-3)S/4 + C/2.

The plus sign of C/2 is required. These are bilinears, not modulus squares;
the source sign c does not reverse the resolvent sign later. The older
homogeneous identity is recovered exactly when j=0.

For the imported half-line Dirichlet Green kernel,

    g_p(z,s) = [exp(-p|z-s|)-exp(-p(z+s))]/(2p),
    g_0(z,s) = min(z,s),
    P(z,p) = -N integral_0^R g_p(z,s) w'(s) ds,
    (partial_z^2-p^2)P = N w'(z).

The derivative jump of g_p is -1. Since L=sqrt(z)P f,

    (Box+3/4)L = z^(5/2)(partial_z^2+Delta_X)(P f)
               = N z^(5/2) w'(z) f.

Thus C/2=-sqrt(2)N z^3 w'(z) sum_b weight_b f_b(P f_b)/2,
exactly as implemented at preparation-tail line 57. The imported kernel
already contains one N; the explicit N here is the second contraction
normalization, not an accidental duplicate.

The original Einstein convention is

    tr E[2 psi g] = 2(Box-3)psi,    E[h] = 8 pi G T.

It fixes

    psi_metric = -pi G S + psi_extra,
    (Box-3)psi_extra = 4 pi G (C/2 + z^2 Tprep_zz).

Neither a minus C/2 nor an additional physical trace supplied by the
auxiliary TT projector is consistent with these equations.

## Mathematical derivation: explicit preparation trace and Ward check

For one source set kappa=-sqrt(2)N and suppress its weight. The declared
tensor is

    Tzz = kappa [f U f + div(f grad(W f))/2],
    Tzi = kappa z f partial_i(V f),    Tij = 0.

Its trace is z^2 Tzz, not z^2(Tzz+2Tzi) or a trace of the returned
three-component array. The script returns (Tzz,Tzx/z,Tzy/z);
`radial_slice` correctly uses only s^2*tensor[0]. The unused z argument
of `tensor_products` is consistent with these scaled mixed components.
Spatial derivatives in its divergence term act on the individual legs,
as the displayed continuum product rule requires.

Differentiating the moments gives

    U' = -w'(z)[z P_z + P/2],
    V' = -w'(z)P,
    W' = -2z V.

For this symmetric tensor with Tij=0, the covector divergence is

    nabla^a T_az = z^2(partial_z Tzz + partial_i Tiz),
    nabla^a T_ai = z^2 partial_z Tzi - z Tzi.

The W' and mixed-component terms cancel in the radial equation, leaving

    nabla^a Tprep_az = sqrt(2)N z^3 w' f(P_z f + P f/(2z)),
    nabla^a Tprep_ai = sqrt(2)N z^3 w' f partial_i(P f).

The bulk divergence c j partial_b L is their negative. This independent
calculation checks the preparation sign, the factor 1/2 multiplying the
spatial divergence, and the factor z in Tzi. Raising the free index adds
z^2; this accounts for the z^5 form used in the stated numerical Ward
comparison. There is no disagreement between those two conventions.

The conditions Tij=0 and vanishing upper-end data also eliminate the
integration constants in these radial equations. They do not prove that
Tij=0 is mandated by every possible regulated operator functional.

## Conditional assumptions: geodesics and collar

The conclusion applies to linear metric variation about H3 using the
specified boundary-anchored geodesic normal extension, with its boundary
representative held fixed. The heat operator, cap filter, source weights,
and radial profile must be held or transported exactly as that extension
declares. Additional variations of regulator data or finite source
vertices can change the stress and are not derived by these two modules.

Normal-coordinate tails can reach every 0<z<R even if w is concentrated
near epsilon. Compact upper radial support does not mean support is
separated from z=0. In particular, deleting the preparation tail below
epsilon would change the source and its leading trace.

The calculation needs a regular normal-coordinate variation on the collar
and the specified anchoring constants. It establishes no finite-metric
global geodesic construction. The planar regulator is additional source
data on H3, not permission to quotient H3 by numerical periodicity.

At R the implemented C2 cutoff has w(R)=w'(R)=0. All tail moments vanish,
and the compact extension creates no jump in the displayed stress that
would require a delta-function trace there. Unlimited differentiability
is not established. The `tail_moments` API rejects z>R rather than returning
zero; its callers must enforce the stated zero extension. The reviewed
Green calculation only samples 0<s<R, so this is not an error in that use.

## Mathematical derivation: continuum L2 qualification

Fix positive heat width, epsilon, and R, and a finite source measure on
the stated compact set of centers. The smooth bounded cap and Gaussian
heat kernel give uniformly Schwartz f_b. The following estimates avoid
assuming a spatial bandlimit or Gaussian decay of the propagator itself:

    0 <= g_p(z,s) <= min(z,s),    |partial_z g_p(z,s)| <= 1,
    |P(z,p)| <= N z integral_0^R |w'(s)| ds,
    |P_z(z,p)| <= N integral_0^R |w'(s)| ds.

They hold uniformly for all real p>=0, including p=0. Fourier multiplier
bounds therefore give P(z,D)f=O(z) and P_z(z,D)f=O(1) in every fixed
spatial Sobolev norm. Dominated convergence gives the boundary limit of
P/z and P_z. The moments U,V,W and all needed spatial derivatives acting
on f have finite Sobolev bounds uniform in z in [0,R]. Sobolev embedding
then bounds their spatial derivatives pointwise. Multiplication by f or
its derivatives makes the resulting products rapidly decaying, even
though P f itself can have long spatial tails.

From the moment derivatives above,

    Tprep_zz = B(X) + O(z^2),    C/2 = O(z^4),
    F = z^2 B(X) + O(z^4).

These statements hold in sufficient spatial Sobolev norms, and in L2_X,
with fixed-regulator constants. They imply the weaker O(z^3) remainder
claimed in the domain argument. In particular ||F(z,.)||_2 <= K z^2
near zero and

    ||F||^2_L2(H3) = integral_0^R z^-3 ||F(z,.)||^2_L2_X dz < infinity.

Boundedness on the rest of the finite collar completes the estimate.
Rapid spatial decay controls the planar point at infinity; z>R contributes
nothing to F. This proves the needed source membership without claiming
a smooth conformal compactification of every component of the metric.
It fails to provide regulator-uniform constants, as expected.

For A=-Box+3 on complete H3, its Friedrichs form satisfies

    q[u] = integral (|grad u|^2+3|u|^2) dvol >= 3 ||u||_2^2.

Hence A has a bounded L2 inverse with norm at most 1/3, and
psi_extra=-4 pi G A^-1 F lies in its operator domain. There is no nonzero
homogeneous addition in this scalar domain. This uniqueness is restricted
to the scalar boundary-value problem, not the full gravitational solution.

## Mathematical derivation: nonperiodic Green function and endpoints

For d>0,

    G3(d) = exp(-2d)/(4 pi sinh d),
    (-partial_d^2-2 coth(d)partial_d+3)G3 = 0,
    lim_(d->0) [-4 pi sinh^2(d) G3'(d)] = 1.

Decay at infinity and this positive delta normalization agree with A^-1.
The script uses

    cosh d = [z^2+s^2+|X-Y|^2]/(2zs),
    4 pi G3 = 1/[(cosh d+sinh d)^2 sinh d].

Thus the minus sign, s^-3 volume factor, spatial cell area, and radial
quadrature measure in `radial_slice` give psi_extra/G with no missing
4 pi. There is no periodic distance or image sum in this kernel.

For fixed interior observation, G3=O(s^3) as s->0 and F=O(s^2), so the
radial density is O(s^2). Near interior coincidence, G3~1/(4 pi d) is
integrable against this locally bounded source in three dimensions.
These are properties of this source, not a claim that arbitrary L2 data
necessarily have a finite pointwise Green integral everywhere. The
implemented observation points satisfy z>R and avoid coincidence entirely.

The scalar indicial polynomial is a(a-2)-3=(a-3)(a+1). A boundary-reaching
z^2 source forces

    psi_extra = -(4 pi G/3) B(X) z^2 + subleading terms.

A z^3 response can also occur and is fixed globally by the inverse. The
z^-1 branch is excluded by its L2 divergence. Requiring pure z^3 falloff
for this inhomogeneous problem would be incorrect. Locally at finite X,
2 psi_extra g has finite leading covariant components, while z^2 times
that metric perturbation tends to zero. This is the stated leading-metric
condition, not a proof of the full gravitational boundary conditions.

## Tested facts and unresolved work

Executed one small, in-memory Python check with bytecode writing disabled
and BLAS/OMP restricted to one thread. SymPy returned exactly zero for the
off-shell trace residual, radial Green ODE, and both preparation Ward
residuals; the Green delta flux was exactly one. Three nonsingular calls
to the actual `green_times_four_pi` function agreed with
exp(-2 arccosh(cosh d))/sinh(d) to relative errors 4.44e-16, 6.66e-16,
and 3.33e-16. These checks verify identities and pointwise kernel algebra,
not integrated amplitudes or convergence gates.

Unresolved within scope: independent reconstruction of the operator's
full metric variation and any permitted boundary vertices; numerical
source/box/radial error control; and extension of numerical evaluation to
coincidence or boundary observations when needed. The parent's amplitude
batch was neither repeated nor used as evidence here. No claim is made
about the full entropy, state mapping, tensor uniqueness, novelty, or
general feasibility. Only this review file was written.

## Bounded supplement: metric variation of the declared prescription

Added 2026-10-15 after reviewing
`holographic_bulk_interior_normal_results_20261015.md`,
`scripts/holographic_bulk_interior_normal_transport.py`, and the two tests
`tests/test_holographic_bulk_interior_normal_transport.py` and
`tests/test_holographic_bulk_interior_vertex_ward.py`.

**Supplemental verdict: ACCEPT the identification of K and Tprep WITHIN
this declared fixed-g0 geodesic prescription and its stated endpoint
domain.** The original verdict and findings above are preserved as the
record of the initial bounded review. The additional functional supplies
the previously unexamined metric variation and resolves that evidentiary
gap within this prescription. It neither proves uniqueness of the
prescription nor excludes separately chosen finite metric-source vertices.

### Independent mathematical derivation

Let g=z^-2 delta, delta g=h, H=z^2 h, r=z+xi^r, and X^i=x^i+xi^i.
Linearizing the two defining coordinate equations, before gauge fixing,
gives

    partial_z xi^r - xi^r/z = Hzz/2,
    partial_z xi^i = Hzi - partial_i xi^r.

The first minus sign follows from varying the r^2 on the right of
|dr|_g^2=r^2; the inverse-metric variation supplies -Hzz on the left.
With xi^r/z -> 0 and xi^i -> 0 at the boundary, integration yields

    xi^r(z) = z/2 integral_0^z Hzz(s)/s ds,
    xi^i(z) = integral_0^z [Hzi(s)
                 - (z^2-s^2) partial_i Hzz(s)/(4s)] ds.

These agree with the result document lines 18-21 and the implementation
lines 7-16. A free Cz radial term is excluded by the fixed representative
r/z -> 1. For h=Lie_v g,

    Hzz = 2(partial_z v^z-v^z/z),
    Hzi = partial_z v^i+partial_i v^z,

so xi=v when v^z/z -> 0 and v^i -> 0. Boundary-trivial here must include
this fixed-representative condition; v^z=z sigma(X) is not allowed merely
because its coordinate component tends to zero.

The coordinates change by +xi, whereas their inverse embedding changes
by -xi. At fixed geodesic arguments (r,X) and fixed ambient phi,

    delta psi = -xi^r phi_z/sqrt(z) - xi^i phi_i/sqrt(z)
              = -xi^r(psi_z+psi/(2z)) - xi^i partial_i psi.

The rescaling denominator is fixed r in this variation. This explains
both the minus sign and the extra psi/(2z); varying a fixed-coordinate
psi instead would miss the latter. For a joint scalar pullback
delta phi=Lie_v phi, the two variations cancel.

Now keep w, its normalization, the measure dr, and the boundary heat/cap
data fixed in the declared geodesic/boundary coordinates. With the endpoint
conditions below,

    delta O = -N integral w' delta psi,
    delta A = integral (Ar xi^r + Ai xi^i) dr dX,
    Ar = 2N w' b(psi_r+psi/(2r)),
    Ai = 2N w' b partial_i psi.

Here the factor two is the variation of the quadratic A, and b is its
linear boundary leg as specified in the result document lines 40-44.
Swapping the triangular radial integrals and integrating the tangential
derivative by parts gives

    Vzz(s) = (1/(2s)) integral_s^R r Ar(r) dr
           + (1/(4s)) partial_i integral_s^R (r^2-s^2) Ai(r) dr,
    Vzi(s) = integral_s^R Ai(r) dr,
    delta A = integral (Vzz Hzz + Vzi Hzi) ds dX.

The positive spatial-divergence term is a consequence of integration by
parts applied to the negative displacement term. These are precisely
the coefficients implemented at lines 19-32.

Since sqrt(g)=z^-3 and H=z^2 h, comparison with
delta A=integral sqrt(g) K^MN h_MN gives CONTRAVARIANT components

    K^zz=z^5 Vzz,    K^zi=z^5 Vzi/2,    K^ij=0.

The mixed term in the symmetric tensor contraction occurs twice. Lowering
both indices subsequently gives K_zz=z Vzz and K_zi=z Vzi/2; confusing
these index placements would change the trace by four powers of z.
For I_prep=lambda A/sqrt(2) and the declared stress convention
delta I=-1/2 integral sqrt(g) T^MN h_MN,

    Tprep_MN/lambda = -sqrt(2) K_MN.

To connect to the actual-source formulas, write
b(X)=sum_b weight_b f_b(X) O_b and use the fixed cross-contraction
<O_b psi(r,X)>=P(r,D)f_b(X). The quadratic-variation factor two is already
in Ar,Ai; no further Wick factor two is needed for this remaining pair.
Inserting these contractions into V gives

    <K_zz> = N sum_b weight_b
              [f_b U f_b + div(f_b grad(W f_b))/2],
    <K_zi> = N z sum_b weight_b f_b partial_i(V f_b),
    <K_ij> = 0.

Multiplication by -sqrt(2) recovers exactly the preparation tensor in the
initial review and in `holographic_bulk_preparation_tail.py`. The same
calculation verifies its physical trace z^2 Tprep_zz, not merely its
divergence. The independent operator Ward relation
nabla_M K^MN=E_A partial^N phi/2 is consistent with this derivation.

### Lapse, shift, and boundary qualifications

Hzz and Hzi are independent variations throughout this derivation. Their
responses are nonzero even though the background is in FG coordinates.
Setting them to zero before variation would conceal the lapse and shift
constraints and cannot establish a vanishing preparation stress. The
absence of Kij follows here from the linearized geodesic equations at
fixed g0, not from prematurely restricting the metric variations.

The first integration by parts has endpoint term N[w delta psi]_0^R.
The upper term vanishes because w(R)=0; compact upper support alone says
nothing about the lower term, since this regulator has finite nonzero
w(0). A sufficient domain, including the tested profiles, is

    psi=O(z), partial_z psi=O(1), partial_i psi=O(z),
    Hzz=O(z^2), Hzi=O(z), partial_i Hzz=O(z^2).

Then xi^r=O(z^3), xi^i=O(z^2), and delta psi=O(z^3), so the lower term
vanishes. Compact interior metric variations also suffice. More general
variations require the stated convergent anchoring integrals and vanishing
w delta psi, rather than an appeal to fixed g0 alone. The scalar functional
derivative likewise requires [w b delta phi/sqrt(z)] at the endpoints to
vanish; fixed normalizable scalar variations satisfy this condition.

Tangential integration by parts requires decay or compactly supported
test variations; the fixed heat/cap contractions provide the needed decay
for the physical source. The radial integral swaps are absolutely
convergent in this domain. Fixed geodesic integration limits and profile
introduce no additional moving-upper-limit term. Variations of boundary
data, regulator normalization, or independently added induced-metric
functionals are different prescriptions and are not included in this
identification. The C2 collar suffices for the derivatives used here.

### Tested facts and remaining limits

Re-ran only the two requested test modules, with bytecode and pytest cache
writing disabled and BLAS/OMP restricted to one thread:

    python3 -m pytest -q -p no:cacheprovider \
      tests/test_holographic_bulk_interior_normal_transport.py \
      tests/test_holographic_bulk_interior_vertex_ward.py

Result: **5 passed in 1.04s**. They cover gauge-vector recovery, general
normal/shift displacement, finite inverse-map operator variation and joint
covariance, tail pairing with symmetric-index normalization, and the
covariant divergence. The finite inverse-map oracle uses a diffeomorphic
metric family; it is not a finite arbitrary-curvature metric test. General
linear variations are justified by the coordinate-equation derivation
above. The Wick reduction here is algebraic using the specified covariance,
not a new production contraction or amplitude-convergence test.

No other original qualification is lifted: independently chosen finite
metric vertices remain possible, numerical amplitude/error control remains
with the parent work, and no uniqueness or broader physical conclusion is
claimed. Only this supplement was appended; no goals or other files were
changed.
