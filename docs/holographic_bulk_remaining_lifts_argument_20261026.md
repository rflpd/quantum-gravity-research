# Remaining scalar-Hessian and chiral lifts

2026-10-26. Working checkpoint before the mandatory allowance stop.
The argument below requires its pending independent domain review and
exact component verification before being treated as a completed result.
The full physical entropy and compact interaction remain open.

## RL1. Candidate weighted derivative estimate

Write nu=sqrt(5), K_nu=-partial_x^2-partial_z^2+(nu^2-1/4)/z^2,
B_nu=1+K_nu, H_nu^s=D(B_nu^(s/2)) with the inherited Friedrichs scale.
For fixed0<sigma<sqrt(5)-2, the already proved
[multiplier argument](holographic_bulk_fractional_multiplier_argument_20261026.md)
extends to weights lambda=1,2:

```text
z^-lambda:H_nu^(lambda+sigma)->H_1^sigma,
z^-1:H_(nu+1)^(1+sigma)->H_1^sigma.                  (RL1)
```

Use its SAME analytic family B_1^(zeta/2) z^(-t+zeta)B_index^(-t/2),
t=lambda+sigma. The two strip endpoints use the scalar Pitt inequality
and the closed first-order intertwiner. Their strict conditions are
t<index+1 and t-1<index+2, satisfied here; t-1>=0. The target index1
has positive form potential3/4, and the same cutoff derivative is
bounded by the Pitt weight. Thus the previous regularization/removal
argument applies without a new boundary extension.

At orders0<=sigma<=1 every index used here has a form norm equivalent
to the ordinary Dirichlet form, by Hardy's inequality. Interpolation
therefore identifies their H^sigma norms up to constants. Since
A_nu=partial_z-(nu+1/2)/z intertwines the closed scalar operators,
RL1 gives

```text
||z^-2 u||_(H_1^sigma)+||z^-1 partial_z u||_(H_1^sigma)
                       +||partial_z^2 u||_(H_1^sigma)
                       <= C||u||_(H_nu^(2+sigma)).    (RL2)
```

For the middle term use partial_z u=A_nu u+(nu+1/2)u/z and
A_nu:H_nu^(2+sigma)->H_(nu+1)^(1+sigma). For the last term use
partial_z^2 u=-K_nu u-partial_x^2 u+(nu^2-1/4)u/z^2.
The same reasoning with one fewer derivative controls partial_z u
in H_1^sigma by H_nu^(1+sigma). All bounds include low frequency
because B=1+K and no inverse of K at zero is used.

## RL2. Explicit scalar-Hessian components to verify

Let tau=z^(1/2)u solve(-Box+4)tau=0 and set
t_gamma=Hess_g(tau)/4-g tau/3. Its trace vanishes and the inherited
intertwiner gives P_tf t_gamma=0. In the frame q=z^2 t_gamma, use
q_ij=A_ij-eta_ij U/2, V_i=q_zi and eta=diag(-1,1). Direct expansion
gives the candidate normalized components

```text
v_U=U/z^(5/2)=u_zz/4+u_z/(2z)-13u/(48z^2),
v_Vi=V_i/z^(3/2)=z partial_i partial_z u/4+3 partial_i u/8,
v_Aij=A_ij/z^(1/2)
      =z^2[partial_i partial_j u-eta_ij Box_eta u/2]/4. (RL3)
```

These formulas still need an exact component check. On a fixed finite
radial observation region, multiplication by smooth cutoffs times z or
z^2 is bounded on H_1^sigma. RL2 and the scalar wave equation suggest

```text
sum_rows sup_T (||v||_(H_1^sigma)+||v_T||_(H_1^sigma))
 <= C[||u0||_(H_nu^(3+sigma))+||u1||_(H_nu^(2+sigma))]. (RL4)
```

For time derivatives use u_TT=-K_nu u and
u_TTT=-K_nu u_T; no extra initial time jet is assigned. For example
partial_z u_TT costs H_nu^(3+sigma) of u. The initial fast scalar
u0=chi(z)z^(nu+1/2)gamma(x), u1=0 is a candidate for these graph
norms: its radial factor is annihilated by L_nu near zero, and repeated
K_nu acts on gamma or on the fixed smooth upper transition. The full
closed-domain justification and compatibility with the original
tensor kernel belong in the review, not just formal powers of K_nu.

If RL4 and that identification hold, the existing spacetime extension
and Sobolev/tail estimate give TD8 for this gamma lift. The actual
Delta+1 initial differences stay in the already certified remainder;
the full trace and the tensor contact Z remain separately present.

## RL3. Separate chiral lift and remaining assembly

The local a lift is the exact chiral solution in the
[actual source ledger](holographic_bulk_boundary_completion_source_review_20261026.md).
Its frame is z^2(a_ch,b_ch,0,0,0), so its normalized value is z^(3/2)
times smooth translated coefficient functions. A fixed radial
localization outside the entire observation's initial causal past
should give its value/tail bound while retaining the upper commutator.
That global comparison must be checked in the inherited kernel domain.

After these two bounds, combine a, gamma, the proved integer U+c
family, the fully peeled homogeneous remainder and the full trace.
Continuity must use the actual source-preserving RD9 coefficient and
remainder topology, not arbitrary weak source convergence. This
checkpoint does not assert that the assembly has been completed.
