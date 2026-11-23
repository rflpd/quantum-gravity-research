# Finite-square weak form of the preparation collar response

Status: independently derived alternative, 2026-10-15. This note contains
analytic identities, not computed response values, convergence evidence,
or a global response. The parent continues smaller-panel direct quadrature
tests. This route is useful only if direct integration remains costly or
cancellation-sensitive. No production job or source-code edit was made.

## Scope and conventions

Read against `holographic_bulk_collar_response_results_20261015.md`,
`../scripts/holographic_bulk_continuum_preparation.py`, and the moment,
plane, response-runner, tensor-kernel and trace-Green implementations.
The preparation-tail argument fixes the meaning of C below.

Fix an observation p=(z,x,y), z>R=0.4. Source coordinates are (s,X,Y),
0<s<R, with Q=[-L,L]^2 and L=2 for the recorded collar. All spatial
derivatives below act on source coordinates at fixed p,s, in the coordinate
basis used by the contraction helper. They are ordinary planar derivatives,
not covariant derivatives of a bitensor. Write dA=dX dY and d ell for face
length. The scalar s-dependent measure has no planar derivative.

For each original cap/source label b, with its original weight omega_b, set

    f_b = chi_b H_ell(.-b),       ell=0.16,
    u_b = U_s f_b,   v_b = V_s f_b,   w_b = W_s f_b,
    p_b = P_s f_b,               kappa=-sqrt(2) N.

Here u,v,w,p are fields obtained from the original whole-plane Fourier
multipliers; multiplication by f is pointwise. The square restricts the
response integral only. It does not truncate the inputs to U,V,W,P, impose
periodicity, or define a new conserved source. Both caps and their weights
remain present. Use a different symbol a(r) for the radial smearing weight
(`weight.base(r)[1]` is a'(r)); thus

    U_s = integral_s^R a'(r) [r partial_r P_r + P_r/2] dr,
    V_s = integral_s^R a'(r) P_r dr,
    W_s = integral_s^R (r^2-s^2) a'(r) P_r dr.

The implemented covariant preparation tensor is

    Tzz = kappa sum_b omega_b [f_b u_b + div(f_b grad w_b)/2],
    Tzi = Tiz = kappa s sum_b omega_b f_b partial_i v_b,
    Tij = 0,                    i,j in {X,Y}.

No scalar-stress contribution is included in the tensor formulas below.
Although the contraction is denoted hTT, this finite-domain preparation
piece alone is not a separately conserved full gravitational solution.

## Four-face convention and elementary identities

For any planar vector J, define the outward flux explicitly by

    B[J] = integral_-L^L [J_X(L,Y)-J_X(-L,Y)] dY
         + integral_-L^L [J_Y(X,L)-J_Y(X,-L)] dX.

Thus the normals are +e_X,-e_X,+e_Y,-e_Y. Every occurrence of B below
means all four terms in this equation, not a whole-space limit. For a scalar
test field A and fields f,w,v, ordinary integration by parts gives

    integral_Q A div(f grad w)
      = B[A f grad w] - integral_Q f grad A . grad w,                 (1)

      = integral_Q w [f Delta A + grad f . grad A]
        + B[A f grad w - f w grad A],                               (2)

    integral_Q B_i f partial_i v
      = B[f v B] - integral_Q v [f div B + B . grad f].              (3)

Repeated i in (3) is summed. B on the right of (3) inside the flux is
the vector with components B_i; B[ ... ] is the flux functional.
Equation (2) follows by applying integration by parts once more to the
negative volume term in (1). In particular its volume sign is positive,
and its second face term has a minus sign. No corner terms occur: these
identities never integrate tangentially along a face.

## Actual G2 preparation contribution

For each fixed observation-index pair ab define

    A = G2_ab;zz(p;s,X,Y),
    B_i = G2_ab;zi(p;s,X,Y) + G2_ab;iz(p;s,X,Y).

The kernel is symmetric in its source pair, so B_i=2 G2_ab;zi. Keeping
the sum definition prevents accidentally losing the off-diagonal factor
of two. In terms of the existing contraction helper, A is its output for
a tensor with Tzz=1 only; B_i is its output for a tensor with both
Tzi=Tiz=1. Do not multiply that second helper output by two again.
The complete kernel, including all five structures and the accepted trace
reconstruction, is required in A,B and their derivatives.

Starting with the actual raising/volume convention gives

    hTT_prep_ab/G = 16 pi kappa integral_0^R ds s sum_b omega_b I_b,

    I_b = integral_Q [A f_b u_b
                     + A div(f_b grad w_b)/2
                     + s f_b B . grad v_b].                        (4)

The first useful weak form, using (1), is

    I_b = integral_Q [A f_b u_b
                     - f_b grad A . grad w_b/2
                     + s f_b B . grad v_b]
          + B[A f_b grad w_b]/2.                                   (5)

Its four face terms are, explicitly,

    (1/2) integral_-L^L [A f_b partial_X w_b]_(X=-L)^(X=L) dY
  + (1/2) integral_-L^L [A f_b partial_Y w_b]_(Y=-L)^(Y=L) dX.

The bracket means upper minus lower. Multiplication by the outer factor
16 pi kappa s is still required for every face and volume term. Formula
(5) eliminates the explicit external-source gradient and second derivatives
of Wf from the volume integrand; it retains first derivatives of Wf and Vf.

If instead the aim is to eliminate differentiated multiplier fields from
the volume, apply (2) and (3):

    I_b = integral_Q {
             A f_b u_b
           + (w_b/2) [f_b Delta A + grad f_b . grad A]
           - s v_b [f_b div B + B . grad f_b]
          } + B[J_b],                                             (6)

    J_b,i = (A f_b partial_i w_b - f_b w_b partial_i A)/2
            + s f_b v_b B_i.

In particular the entire face contribution in (6) is

    integral_-L^L [J_b,X(L,Y)-J_b,X(-L,Y)] dY
  + integral_-L^L [J_b,Y(X,L)-J_b,Y(X,-L)] dX.

This retains normal derivatives of w_b on the faces. It does not remove
all source derivatives: grad f_b appears in the volume. One may apply
(3) to the mixed term in (5) without applying (2), if that hybrid is cheaper.
With B_i=2 G2_ab;zi, the mixed volume coefficient in (6) is -2s and its
face coefficient is +2s, before the common 16 pi kappa s factor.

## Corresponding extra trace

The function named `source_trace` in the preparation evaluator is C/2,
not C. Its value and the corrected extra source are

    C/2 = (kappa/2) s^3 a'(s) sum_b omega_b f_b p_b,
    F = C/2 + s^2 Tzz.

Let K=K3=4 pi G3 at the same separated points. The trace helper already
returns K; it must not receive another 4 pi. Direct substitution yields

    psi_extra/G = -kappa integral_0^R ds sum_b omega_b {
        (a'(s)/2) integral_Q K f_b p_b
        + (1/s) integral_Q K f_b u_b
        + (1/(2s)) integral_Q K div(f_b grad w_b)
    }.                                                            (7)

The part sourced strictly by Tprep is the last two terms. The first term
is the scalar inhomogeneity C/2 and is essential to the runner's complete
psi_extra collar contribution. It is not an additional preparation trace
to add twice. There is no mixed Tzi term in this trace.

The first weak form, with signs displayed outside the braces, is

    psi_extra/G = integral_0^R ds sum_b omega_b {
        - (kappa a'(s)/2) integral_Q K f_b p_b
        - (kappa/s) integral_Q K f_b u_b
        + (kappa/(2s)) integral_Q f_b grad K . grad w_b
        - (kappa/(2s)) B[K f_b grad w_b]
    }.                                                            (8)

The two-integration form replaces the last two terms of (8) with

        - (kappa/(2s)) integral_Q w_b
                              [f_b Delta K + grad f_b . grad K]
        - (kappa/(2s)) B[K f_b grad w_b - f_b w_b grad K].            (9)

For complete face orientation, the flux in (8) is

    integral_-L^L [K f_b partial_X w_b]_(X=-L)^(X=L) dY
  + integral_-L^L [K f_b partial_Y w_b]_(Y=-L)^(Y=L) dX;

the flux in (9) is

    integral_-L^L [K f_b partial_X w_b
                   - f_b w_b partial_X K]_(X=-L)^(X=L) dY
  + integral_-L^L [K f_b partial_Y w_b
                   - f_b w_b partial_Y K]_(Y=-L)^(Y=L) dX.

Both fluxes carry -kappa/(2s). The leading minus sign in (7) is the
inverse convention for (Box-3), and kappa itself is negative. These are
distinct signs. Physical conformal metric assembly would use
2(-pi G S+psi_extra)g; neither that assembly nor the full h is computed here.

## What can be transferred without changing the state?

Yes: equation (1) transfers the outer divergence of f grad(Wf) onto the
smooth separated kernel, exactly, provided its flux is retained. This
removes the explicit derivative of the heat/cap factor in the original
expanded product f Delta(Wf)+grad f . grad(Wf). It is the most direct
candidate for reducing differentiation cost and cancellation.

There is no general product-rule license to transfer each derivative
solely onto G2 or K3. For any additional field q,

    integral_Q A q partial_i f
      = integral_boundary_Q n_i A q f d ell
        - integral_Q f [q partial_i A + A partial_i q].              (10)

The derivative of q cannot be discarded. Setting q=partial_i w shows
why the original divergence combination is special: the extra second
derivative term cancels its existing partner, giving (1). For the mixed
term, q=f and the differentiated leg is v, so (3) necessarily retains
grad f. Likewise the second integration in the zz term gives (2), not
just integral f w Delta A and faces. In general Wf and Vf are not local
constant multiples of f, so identities for f grad f do not apply to them.

Specifically f=chi H implies partial_i f=chi partial_i H+H partial_i chi.
Moving a derivative of H alone by parts also differentiates chi and all
other factors. The y cap-transition contribution must remain; replacing
chi H by unrestricted H changes the preparation. Commuting a derivative
through a whole-plane Fourier multiplier is valid for the original smooth
source, but only moves it between that multiplier's kernel and input. It
does not move it solely onto the separated response kernel. A convolution
rewrite must still use the whole-plane input, and a finite-square adjoint
rewrite must retain the window and its boundary distributions. No claim
that all differentiated source legs have been removed follows from (5).

The external f used in the code is analytic, whereas multiplier fields
use finite momentum quadrature. Equations (1)-(9) remain identities for
those finite Fourier sums and that analytic f: they require the ordinary
product rule, not exact reconstruction of f by the Fourier quadrature.
Their integrals will generally differ at finite spatial quadrature order;
agreement after spatial refinement is a future check, not evidence here.

## Domain and verification limits

For each fixed s>0 the kernels are smooth on the closed square because
z>R. Derivatives must act on the entire coordinate kernel, including its
bitensor factors, not merely its scalar invariant coefficients. This avoids
any coincidence contact manipulation in the present derivation. Separation
does not by itself prove a uniform radial bound at s=0: the identities can
first be integrated over epsilon<s<R, and epsilon taken to zero only with
the requisite integrability control. No radial integration by parts was
used, so there are no radial face terms generated here.

The cap is smooth across its transition and gap edges. Artificial internal
quadrature-panel faces cancel in pairs with opposite normals if evaluated
consistently; they are not additional physical source interfaces. The four
outer faces survive. Gaussian decay is not exact vanishing at L=2, and cap
support does not make every outer face vanish. Neglecting even a small face
requires a separate quantitative bound, particularly for cancelling totals.

Algebraic checks: inserting constant A in (5) leaves exactly half the
divergence flux; inserting constant K in (8) leaves exactly the negative
trace flux coefficient. Constant B in (3) still leaves -v B.grad f in
addition to its face flux. These checks expose the principal lost-term
and sign errors. The factors s, 2s, 1/s and a'(s)/2 above follow directly
from the implemented source raising, mixed-index contraction and F/s^3.
No numerical weak-form evaluation or production test was performed.

If this alternative is implemented later, compare strong and weak forms
on the same square, radial nodes, source/momentum quadratures and original
state; retain individual volume and four-face contributions and refine
their spatial quadratures independently. It may reduce derivative work,
but narrow heat factors and cancellations remain and no speedup is proved.
It supplies neither missing spatial tails nor exterior scalar response,
and does not repair the recorded failed response-convergence gates.
