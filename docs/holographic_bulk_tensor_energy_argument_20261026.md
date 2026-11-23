# Full tensor energy: exact null-transport diagnostic

26 October2026. This tests FD22 for the inherited six-component harmonic
operator. It does not impose transverse-traceless data or identify the
actual homogeneous cap with the sourced mean. The general propagation
claim and the actual-source question are distinct.

## 1. Full frame system

Use the Poincare metric z^-2(-dT^2+dx^2+dz^2), q_ab=z^2 h_ab,
A_TT=A_xx=a, A_Tx=b, V_i=q_zi, T_b=-q_TT+q_xx, U=q_zz.
In the order y=(a,b,V_T,V_x,T_b,U), reflecting-domain T3 gives

```text
[D I + z B_T partial_T + z B_x partial_x + C] y=0,
D=z^2(partial_T^2-partial_x^2-partial_z^2)+z partial_z,
C=diag(0,0,3,3,4,4),

B_T=[[0,0, 2,0, 0,0],
     [0,0, 0,2, 0,0],
     [2,0, 0,0,-1,2],
     [0,2, 0,0, 0,0],
     [0,0,-4,0, 0,0],
     [0,0, 4,0, 0,0]],

B_x=[[ 0, 0,0, 2, 0,0],
     [ 0, 0,2, 0, 0,0],
     [ 0,-2,0, 0, 0,0],
     [-2, 0,0, 0,-1,2],
     [ 0, 0,0, 4, 0,0],
     [ 0, 0,0,-4, 0,0]].                         (TE1)
```

The positive component norm is |q|^2=2 y^* W y with
W=diag(1,1,1,1,1/4,1/2). The covariant Lorentzian contraction uses
instead G=diag(1,-1,-1,1,1/4,1/2).

```text
W B_T=B_T^t W,       W B_x=-B_x^t W,
G B_T=-B_T^t G,      G B_x=-B_x^t G.                (TE2)
```

Thus conservation of the indefinite contraction does not establish the
positive component estimate. B_T has real eigenvalues +4,-4,+2,-2,0,0;
no constant positive inner product can make this time-connection matrix
skew-adjoint. This excludes that simple symmetrizer argument only.

## 2. An exact leading transport solution

For the phase phi=T+x, whose null rays have x=x_0-T and constant z,
substitution y=exp(i k phi) A leaves at order k

```text
(partial_T-partial_x) A=-(B_T+B_x) A/(2z).             (TE3)
```

Set B=B_T+B_x. Its successive ranks are4,3,2,1,0, so B^5=0 but
B^4 is nonzero. For any smooth compact amplitude f(x+T,z),

```text
A(T,x,z)=exp[-T B/(2z)] e_1 f(x+T,z),
sigma=T/z,
exp[-sigma B/2]e_1=
 (1+sigma^4/2, sigma^4/2, -sigma^3-sigma,
  -sigma^3+sigma, -2sigma^2, 2sigma^2)^t.             (TE4)
```

The exact transported norms are

```text
|A/f|_W^2=1+2sigma^2+4sigma^4+2sigma^6+sigma^8/2,
(A/f)^t G (A/f)=1.                                  (TE5)
```

This is polynomial amplification, not an exponentially unstable mode.
The ansatz is a leading high-frequency solution, NOT an exact solution
of the full wave equation. Its order k^2 and k residuals vanish; the
remaining residual is independent of k for fixed smooth f away from z=0.
For packets near z=epsilon, TE5 makes a support-independent estimate
suspect. Turning this into a counterexample requires control of that
residual and of the exact reflecting evolution. The action review must
state its argument rather than treating geometric optics as an exact wave.

## 3. Scope and next decision

FD22 asks for a single finite-time constant for positive component energy
of compact cap approximants. TE5 challenges a claim for unrestricted
smooth compact harmonic data. It does not prove failure on the correlated
range of the original Euclidean preparation map, nor divergence of the
assembled response. The actual cap begins with specific weighted traces,
including forced z^2 terms and gauge-constraint correlations. Source
regularity, derivative loss and boundary compatibility must be retained.

The domain review should identify the smallest actual-source estimate
that suffices for the already proved finite-fold criterion. No fitted
counterterm, new boundary condition or replacement by a physical TT
sector is authorized by this diagnostic.

Inputs: [reflecting tensor system](holographic_bulk_reflecting_tensor_domain_review_20261025.md),
[finite-fold domain and FD22](holographic_bulk_finite_fold_domain_review_20261026.md),
[actual prepared domain](holographic_bulk_actual_prepared_domain_review_20261025.md).
