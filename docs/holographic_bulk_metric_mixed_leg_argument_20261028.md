# Scalar-leg quotient norm for the actual replica metric-row coefficient

2026-10-28. Parent analytic supplement under targeted challenge. It addresses
MM9 of the metric-mixed replica argument, not the gravitational kernel,
moving modular window or complete entropy. Use the original source and
the reviewed near-identity normalized embedding on enlarged source banks.

## ML1. Source input and its exact directional scope

Let eps=n-1, F_n=T_n F, F=tau(z)f_c(X), with original compact centers.
On target half-space define

```text
K_b(H)=ess sup exp(b|X|^2) sum_(|alpha|<=2)|partial_X^alpha H|,
supp(H) in {0<=U<=2R}.
```

The source-domain sidecar separately challenges the following input:

```text
K_b((F_n-F)/eps-dot F) ->0,
sup_n K_b(F_n)<infinity,
sup_n ||partial_U F_n||_infinity<infinity.               (ML1)
```

It uses the actual tau in W2,infinity, with tau,tau' continuous at the
two joins and zero at R, not an invented smooth radial source. In the
inverse map r_n, partial_X r_n and partial_X^2 r_n are O(eps U).
The only tau'' term in two target horizontal derivatives contains two
such first derivatives, hence is O(eps^2). All other terms use tau and
its Lipschitz first derivative. The bottom is fixed and no source zero
extension across U=0 is taken. This proves a derivative AT n=1, not
global C1 dependence in n into K_b. General moving radial joins need not
be differentiable in that stronger topology away from this base point.

## ML2. Elementary half-space potential bounds

Put p_H=G_D H, where G_D is the original 3D Dirichlet image kernel.
All estimates below are on a fixed finite radial interval containing
the images of the original source collar; the potential itself is
computed on the full half-space. No radial wall is introduced.

For any horizontal multi-index alpha of length at most2,
partial_X^alpha p_H=G_D partial_X^alpha H. Horizontal integration by
parts is justified by Gaussian tails and weak derivatives. The Newton
kernel and its first derivatives have local singularities bounded by
C/|Y-Y'| and C/|Y-Y'|^2 respectively. These are integrable in3D.
Outside a unit ball their absolute values are bounded, and the Gaussian
source slab has finite integral. The reflected kernel obeys the same
bounds up to a constant. Consequently

```text
sup |partial_X^alpha p_H|+
sup |partial_U partial_X^alpha p_H| <= C_b K_b(H).       (ML2)
```

These convolution derivatives are uniformly continuous when the source
derivatives are continuous and Gaussian bounded. This follows by splitting
off a uniformly small near-singular ball and translating the smooth
far kernel, with the tail controlled by the Gaussian. The statement also
gives continuous potentials for bounded weak source derivatives.

The Dirichlet trace vanishes, so A_H=p_H/U extends to U=0 and

```text
partial_X^alpha A_H(U,X)
 =int_0^1 partial_U partial_X^alpha p_H(tU,X)dt.          (ML3)
```

Use -Delta p_H=H on the positive side, rather than assuming an odd smooth
source extension through U=0. Then

```text
(A_H)_U=-int_0^1 t[H+Delta_X p_H](tU,X)dt,
(A_H)_UX=-int_0^1 t[H_X+Delta_X(p_H)_X](tU,X)dt.        (ML4)
```

The last potential derivative has three horizontal derivatives; move
two onto H and retain one on the integrable first kernel derivative.
Thus A_H, its horizontal derivatives through2, A_H,U and A_H,UX have
uniform bounds linear in K_b(H). The first three of these maps are
continuous under K_b convergence; so is A_H,UX by the same kernel bound.
If H_U is uniformly bounded, one further normal derivative satisfies

```text
(A_H)_UU=-int_0^1 t^2[H_U+Delta_X(p_H)_U](tU,X)dt,     (ML5)
sup |(A_H)_UU|<=C(K_b(H)+||H_U||_infinity).
```

The base F has all horizontal derivatives Gaussian bounded, F_U continuous
and bounded, and no forbidden third tau derivative is needed. In particular
A_F,XX has bounded uniformly continuous first derivatives in U and X:
the U derivative uses F_XX and p_F,XXXX in ML4; horizontal differentiation
in ML3 moves all three horizontal derivatives to F and keeps only the
first normal derivative on the kernel. The base A_F,U has bounded
uniformly continuous first derivatives via ML4--5. The same required
continuity for A_dotF,XX and A_dotF,U follows from dot F and its horizontal
derivatives being continuous (they use only tau and tau', not tau'').

## ML3. Pullback without an unjustified isotropic C3 assumption

Write lambda_n=U_n/z, p_n=G_D F_n, A_n=p_n/U. The actual original-label
scalar leg is

```text
q_n=C sqrt(lambda_n) p_n(Psi_n)
   =C z lambda_n^(3/2) A_n(Psi_n), C=sqrt(2pi).         (ML6)
```

ML1--5 give A_n=A_0+eps A_dotF+o(eps) uniformly with its horizontal
derivatives through2 and its first U derivative. Also A_n,UX -> A_0,UX,
and A_n,UU is uniformly bounded. These claims use the indicated anisotropic
norms; no uniform third radial derivative of F_n or p_n is assumed.

In two horizontal derivatives of A_n(Psi_n), the only two-normal-derivative
term is (A_n)_UU (partial_X U_n)(partial_X U_n)=O(eps^2 z^2).
The mixed UX terms have one partial_X U_n=O(eps z), so their first
difference quotient uses only A_n,UX -> A_0,UX. The term with
partial_X^2 U_n is also O(eps z) and uses A_n,U -> A_0,U.
The principal horizontal Hessian term uses the strong expansion of A_n,XX
and the uniformly continuous first derivatives of A_0,XX. The latter
give its ordinary first-order shift at Psi_n, including the normal shift.
All horizontal Jacobians, lambda factors and their required derivatives
are uniformly smooth and near identity by the embedding theorem.

For the ordinary normal derivative, differentiate ML6 once:

```text
q_n,z/C=[lambda_n^(3/2)+z partial_z(lambda_n^(3/2))] A_n(Psi_n)
 +z lambda_n^(3/2)[A_n,U(Psi_n) partial_z U_n
                         +A_n,X(Psi_n).partial_z Z_n]. (ML7)
```

Here partial_z Z_1=0, partial_z U_1=1. The A_n,U secant is controlled
by ML4; its base first derivatives are continuous by ML4--5. The term
with partial_z Z_n=O(eps z) requires only convergence of A_n,X.
These facts prove the actual first difference quotient at1 in

```text
L(q)=sup [sum_(|alpha|<=2)|partial_X^alpha q|/z+|q_z|],
L((q_n-q_1)/eps-dot q_1)->0,                           (ML8)
```

on both original source banks and 0<z<=R, uniformly in the compact
center set. ML6 directly supplies the factor z in the horizontal terms;
one does not infer it from an insufficient unweighted C2 estimate.

The derivative itself can be written

```text
dot q=C[ sigmahat p_F/2+W.partial p_F+G_D dot F],        (ML9)
```

with all functions evaluated at the original n=1 point. This is consistent
with differentiating q/z=C lambda^(3/2)A_n(Psi_n); the apparently different
3/2 factor there includes the derivative of p_F=U A_F. Source cutoffs must
converge in the indicated K_b and bounded normal-derivative topology.

## ML4. Consequence and scope if the input and pullback challenge pass

ML8 supplies precisely MM9. The reviewed MM8 radial-tail coefficients then
have the Gaussian-weighted strong secant MM10, and hence a continuous
coefficient derivative paired with the actual cap in its frozen N_EP norm.
This is the direct scalar-closed row coefficient, on the fixed reference
tensor/angle/window/word identification. It includes the scalar and
gamma-inverse background derivatives once each. A varying metric direction
adds the original row applied to dot h; the window and cut still have
their own derivatives. The physical gravitational kernel and full ordered
mixed state/action response remain open. Internal review is required before
promoting this supplement to an accepted actual-cap theorem.
