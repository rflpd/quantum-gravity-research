# Euclidean Mixed-Metric Uniqueness and Source Domain

October9,2026. Local derivation for the fixed AdS3 calculation. This is
a conditional uniqueness result, not physical-correlator identification,
existence, a causal-cut theorem or an entropy result.

## Finite Boundary Identity

Use radius-one Euclidean H3, R_ab=-2g_ab, L=-nabla^2-2, and a symmetric
tracefree tensor b. Put C_ijk=nabla_i b_jk-nabla_j b_ik and
D_k=nabla^i b_ik. Norms sum all ordered indices; C has no extra1/2.
For complex tensors conjugate the first factor and take real parts.
The curvature commutator is

```text
nabla_i nabla^j b^{ik} = nabla^j D^k - 3 b^{jk}.
```

For TT b, D=0. Integrating the cross term in ||C||^2 gives, on a finite
smooth region Omega,

```text
int b:Lb = (1/2)||C||^2 + ||b||^2
           - int_boundary n_i b_jk C^{ijk}.
```

The boundary term is not optional. Direct connection differentiation
in the saved report checks b=diag(0,z^p,-z^p), per unit boundary area:

```text
Lb = -p(p+2)b,
sqrt(g)|b|^2 = 2 z^(2p+1),
upper boundary density = -2(p+1) z^(2p+2).
```

On z in[1,2], the bulk-minus-positive-terms and total boundary agree
exactly: -3/2,0,-6,-21 for p=-2,-1,0,1/2. The p=0 and p=-2 modes
solve Lb=0 but fail integrability at opposite ends. They illustrate why
local homogeneous equations alone do not prove uniqueness; they are not
globally admissible alternatives to the actual compact-source response.

## Positive Form and Uniqueness

For compactly supported symmetric tracefree b, not necessarily TT,
integration by parts gives

```text
int (nabla_i b_jk)(nabla^j b^{ik}) = ||D||^2 + 3||b||^2,
q_L[b] = ||nabla b||^2 - 2||b||^2
       = (1/2)||C||^2 + ||D||^2 + ||b||^2 >= ||b||^2.
```

This identity extends by H1 form closure on complete H3. Tracefree
cutoffs can be used; they need not preserve divergence. Their divergence
errors are retained and tend to zero for an H1 TT limit. Equivalently,
use the full tracefree Friedrichs form and restrict its identity to TT
elements. No density assertion about a compactly supported TT core is
needed here. A globally H1 TT weak solution of the FULL tensor equation
Lb=0 therefore vanishes. A projected equation with extra constraints or
boundary terms is not silently substituted for this full equation.

For two mixed responses in the same gauge with the same complete
distributional forcing, their difference is homogeneous. If its global
regularity and boundary behavior establish this form-domain membership,
the difference is zero. This proves uniqueness within that class only.
Neither a finite renormalized action nor a fixed induced boundary metric
by itself establishes H1 membership. One sufficient asymptotic condition
is that all frame components of the difference and its first derivatives
are O(z^2 times finite powers of log z) in a smooth compactified-boundary
atlas, with no interior singularities or omitted ends. Deriving that
condition for the actual physical correlator remains necessary.

## Actual Source-Induced Boundary Term

For the plane kernel f=z^3/(z^2+|x-b|^2)^3 and smooth compact J,
F_J=int J(b)f d^2b has expansion

```text
F_J = pi J/(2z) + pi z Delta J/8
      - pi z^3 log(z) Delta^2 J/32 + O(z^3).
```

Here the O(z^3) term includes the nonlocal finite response. The first
coefficient follows from the normalized radial integral; the equation
(Box-3)F=0 fixes the z and logarithmic terms. Independently, its Fourier
kernel is pi |k|^2 z K2(|k|z)/4. This is a local flat-chart statement;
the cylinder/plane source transformation must still be respected.

The z^-3 terms CANCEL in H_ab[F]=(nabla_a nabla_b-g_ab)F. In particular,

```text
H_ij[F_J] = pi/(2z) (partial_i partial_j J - delta_ij Delta J/2)
            + O(z log z),
H_zi[F_J] = pi partial_i Delta J/4 + O(z^2 log z),
H_zz[F_J] = O(z log z).
```

Thus the tensor has an unavoidable logarithmic ordinary norm for a
nonzero smooth compact source:

```text
int_{z>epsilon} |H F_J|^2 dV
  = (pi^2/8) log(1/epsilon) int (Delta J)^2 d^2x + O(1)
```

for a fixed boundary collar, including all compact source support. The
coefficient uses int|Hess^TF J|^2=(1/2)int(Delta J)^2, by integration by
parts. It is positive for nonzero compact smooth J, since a compact
harmonic function is zero. The actual preparation maps to such a source.
For h_part=-k H F_J, multiply by k^2, k=3G/sqrt(2).
The source-free preparation cut remains gapped and regular; this
Euclidean support divergence does not contradict its earlier checks.

Therefore the appropriate proposed space is an AFFINE source-dependent
class, h_part plus a normalizable difference, not an H1 class for h_part
itself. Declaring that affine class is not proof that the physical
renormalized source selects it. Matching its non-H1 asymptotic data and
complete forcing is the next eligibility test. Subleading logarithms
must be tracked according to their norm, not all banned indiscriminately.

## Contact and Scheme Conditions

Separated <T_ij Q>=0 does not on its own determine local source contacts.
For example c*mu*int sqrt(gamma) J R[gamma] would shift a mixed contact
by a multiple of (partial_i partial_j-delta_ij Delta)delta^2(x-y),
while leaving separated points unchanged. This is an illustration of
scheme freedom if a dimensionful finite term is allowed, not proof that
our conformal scheme permits it or that it changes a bulk homogeneous
solution. The distinction between local contact terms and response data
is standard in [Skenderis, sections4.5-4.6](https://arxiv.org/html/hep-th/0209067).

Under the ADDITIONAL leading conformal prescription with Delta_Q=3,
translation/rotation invariance, analytic locality and no new dimensionful
finite coefficient, such a TQ contact is excluded. Scaling requires
three derivatives on a two-dimensional delta distribution. Rotation by
pi leaves a rank-two tensor unchanged but reverses any cubic momentum
polynomial; it must therefore vanish. This is a conditional symmetry
argument, not a computation of the complete renormalized source action.
It does not exclude all higher-source, matter or gravitational contacts.
The leading metric correlator is O(G), so a multiplicative O(G) change of
Q affects it at O(G^2); that same change affects leading matter entropy
at O(G) and cannot be dropped from the full ledger.

Irrelevant-source holographic renormalization requires care about
source/asymptotic relations and multi-trace counterterms; see
[van Rees](https://arxiv.org/abs/1102.2239). This background reference does
not supply the missing fixed-model calculation or certify novelty.
