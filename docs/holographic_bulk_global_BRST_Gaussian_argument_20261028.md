# A gauge-compatible finite global Gaussian for the full auxiliary inverse

2026-10-28. Parent candidate, pending scoped challenge. This addresses the
GLOBAL FREE quadratic theory on the already specified complete H3 domain.
It does not construct the interacting BRST algebra, a positive physical
right density, replica fixed-point measure or a local time-sliced regulator.

## BG1. Action-adapted decomposition

Use the frozen definitions Rv=2nabla_(a v_b), F=div-d tr/2,
A_v=-Box_vector+2, Bf=gf-Hess G4 f, A3=-Box+3, L_TT=-Box_tensor-2
on the declared TT subspace. The accepted identities give

    F R=-A_v, F B=0, F t_TT=0,
    E R=0, E(Bf)=-J[f]/2,
    J[f]=Hess f-g Box f+2gf, tr J[f]=2 A3 f.

On proper complete-space form domains, integration by parts and TT
orthogonality give <Bf,E Bg>=-<f,A3 g>. Cross terms between t_TT,
Bf and Rv vanish in E+F^dagger F. Hence the SAME quadratic action is

    I_H[t+Bf+Rv]=<t,L_TT t>/(8kappa)
                  -<f,A3 f>/(4kappa)
                  +||A_v v||^2/(4kappa).               (BG1)

This is not removal of the physical scalar stress or a positive change
of sign of the conformal sector. Source/observation maps retain B and R.
The old R5 identity already proves their bounded inverse combination.

## BG2. Explicit finite ranks and integration cycle

Choose nested finite-dimensional orthogonal projections P_T,m, P_S,m and
P_V,m converging strongly to the identity in the TT, scalar and one-form
L2 spaces. Bases may be taken in smooth dense subspaces; form regularity
is sufficient here. Let t_m,s_m,x_m be independent standard real Gaussian
vectors in these finite ranges. Define

    h_m=2sqrt(kappa) L_TT^-1/2 t_m
        +i sqrt(2kappa) B A3^-1/2 s_m
        +sqrt(2kappa) R A_v^-1 x_m.                    (BG2)

BG1 becomes (||t_m||^2+||s_m||^2+||x_m||^2)/2. The scalar coefficient
f is integrated on its imaginary Gaussian contour, while the proper
gauge and TT coefficients are real. This realizes the declared indefinite
quadratic inverse with its original sign; it does not make h_m real or
assert physical reflection positivity. All contour statements concern
this finite free Gaussian and analytic linear sources.

The bilinear covariance, with NO complex conjugation between the two h
slots, is

    D_m=4kappa L_TT^-1/2 P_T,m L_TT^-1/2
       -2kappa B A3^-1/2 P_S,m A3^-1/2 B^dagger
       +2kappa R A_v^-1 P_V,m A_v^-1 R^dagger.         (BG3)

TT inclusion/projection in the first term is understood. The bounded
maps L_TT^-1/2, B A3^-1/2 and R A_v^-1, with the inherited positive
gaps, imply D_m J -> D_H J in L2 for every fixed L2 tensor J. Indeed
each difference is a bounded outer map times (P_m-I) acting on one fixed
L2 vector. The limit is EXACTLY R5, including its vector square.
This is strong convergence, not uniform operator-norm convergence.
It alone supplies neither H2 convergence nor a sharp cut/RT trace limit.

## BG3. A finite nilpotent gauge quartet

In the whitened gauge coordinates use Grassmann c,bar c and an auxiliary
bosonic b with the SAME finite number of components as x_m. Define the
linearized odd differential s by

    s x=c, s c=0, s bar c=i b, s b=0,
    s t_m=s s_m=0,
    c_phys=sqrt(2kappa) A_v^-1 c, s h_m=R c_phys.

Thus s^2=0 exactly in the finite subspace: no gauge-image mode is lost
by an unrelated tensor cutoff. The antighost/auxiliary pairing can use
the corresponding P_V,m basis, since A_v(A_v^-1 c)=c. A finite change
of basis and its Jacobian is retained in the normalization.

For Psi=bar c.(x-i b/2), the graded Leibniz rule gives

    I_quartet=s Psi=b.b/2+i b.x-bar c.c, s I_quartet=0. (BG4)

Integrate b first, or use b=b_real-i x. Completing the square gives
b.b/2+i b.x=(b+i x)^2/2+x.x/2. The remaining x integral is the
standard Gaussian of BG2. DO NOT add another x.x/2 before this step.
The ghost determinant is a nonzero source-independent finite constant,
with orientation fixed once. It cancels from normalized source ratios.
Nilpotent changes of variables are justified by the finite entire Gaussian
on this declared cycle; no boundary at infinity is discarded in a
nonconvergent real conformal integral.

This is the free, abelianized gauge quartet. The nonlinear gravitational
ghost transformation, scalar Lie derivative, interaction vertices and
their contact Ward identities require their own full-order construction.
No interacting BRST identity is obtained by setting those terms to zero.

## BG4. Normalized source response and its Ward scope

For the original half-vertex convention and a fixed L2 tensor K,

    Z_m[K]/Z_m[0]=E exp(<K,h_m>/2)
                 =exp(<K,D_m K>/8),
    <h_m>_K=D_m K/2 -> D_H K/2.                       (BG5)

Pairings are the declared contour-bilinear pairings, not a positive norm.
All source-independent finite determinants/Jacobians cancel in this
ratio before the strong limit. No unnormalized continuum determinant,
replica derivative of a ghost determinant, or gravitational entropy has
therefore been evaluated or shown to cancel.

If R^dagger K=-2div K=0, the gauge coordinate does not couple to K at
ANY finite rank. The source insertion is invariant under BG4's linear
gauge differential. For a windowed source wK, its variation contains
R^dagger(wK)=-2(dw).K and remains. Finite smearing of such interfaces is
required before any distributional limit; the construction does not erase
the inherited cap/root/contact terms. The complete-source covariance still
contains its constrained scalar sector and boundary-sensitive TT sector.

## BG5. What this closes and what still needs a construction

BG1--5 give an explicit gauge-compatible finite global free functional
and cycle whose normalized metric response tends to the already qualified
full harmonic inverse. This improves on merely naming an unspecified
free Gaussian. It does not prove that its ghost-free restriction or
conformal mode is a positive physical right state.

The projections in BG2 are global and generally nonlocal in time. Thus
one cannot cut their coefficient space and assume local Markov transfer
matrices, arbitrary independent Dirichlet seam data, or the physical
replica permutation. Gaussian conditioning on declared linear observations
is available at finite rank, but its identification with the original
metric/scalar/ghost/edge sewing and admissible cut observations is still
required. Strong L2 covariance convergence is insufficient to take the
canonical momentum or RT trace at a sharp cut; the earlier action rows
remain identities on compatible smooth tests before such limits.

The smooth-replica isometry may transport the WHOLE finite construction,
including its basis, cycle and sources. That statement does not determine
the original replica matching or allow an independent reset of the source,
cut regulator or joint reference. Keep the actual normalized-source/state
dictionary, configuration AND momentum rows, fixed-face conversion,
RT fixed-point reference and all bank Ward defects.

Next require a common-regulator conditioning/transmission limit for those
actual cut observations, with the induced source and original BRST/ghost
matching. The selected physical E/L plus surface, counterterms and
missing-matter feasibility remain open. No new physics or entropy value.
