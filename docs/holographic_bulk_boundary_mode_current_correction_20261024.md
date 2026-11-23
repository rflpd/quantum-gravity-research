# Current derivation: endpoint terms and orientation correction

2026-10-24. This is a separate correction; the original protocol, script
and failed v1 report remain unchanged. It follows inspection of the exact
canonical-action output, not a change to the pole coefficient.

The v1 symbolic calculation correctly computed the canonical EH current,
including all metric and connection variations. Its proposed processing
was too restrictive: the density is not just a constant times (chi^2)'.
It also contains a total derivative of (chi')^2. The boundary-charge and
scalar predictions in v1 used the opposite current orientation from the
one explicitly implemented. Consequently v1 remains failed on three gates.

For f1=exp(ik(t+x)), f2=exp(-ik(t+x)), k>0, the exact result is

```
J^t = i k/(4 kappa) d_z F,
F=(1-k^2 z^2/2)(chi')^2+2 k^2 chi^2,
J^z=0,
J^x=i k/(4 kappa)[k^2 z^2 chi'' chi'+k^2 z(chi')^2
                  -4 k^2 chi chi'+2 chi'' chi'].
```

Here J is a vector DENSITY in the orientation dt wedge dz wedge dx,
and J=delta_2 Theta[h1]-delta_1 Theta[h2]. With chi=1 near zero and
zero for sufficiently large z, chi' vanishes at both ends and

```
integral_0^infinity J^t dz = -i k^3/(2 kappa).               (1)
```

The exact direct variation also gives
`J_canonical=(1/2) sqrt(-g) J_P_literal`, where J_P_literal is the
P-tensor expression with prefactor 1/kappa and a literal two-term
antisymmetrization in the earlier algebra report. Its same-chirality
zero remains valid. Its nonzero numerical prefactor must NOT be used
as the canonical EH normalization. No claim about a paper error is made;
the application needs this explicitly action-derived convention map.

For the Brown-York check, near the boundary
gamma_ij=z^-2 eta_ij+h2_ij, h2 is tracefree and chiral, outward n=-z d_z.
With K_ij=(1/2) Lie_n gamma_ij and the radius-one AdS counterterm,

```
T_ren,ij=-(K_ij-K gamma_ij+gamma_ij)/kappa=h2_ij/kappa.
```

For the boundary conformal vector (f/2,f/2) and
h2_tt=h2_tx=h2_xx=-f1'''/2, the positive-energy charge variation is
`delta_1 Q[f2]=-f2 f1'''/(2kappa)=+i k^3/(2kappa)` per unit x.
The *implemented reversed field-variation orientation* is minus this
charge variation, agreeing with (1). Reversing the current reverses both
sides; no metric or pole amplitude is rescaled.

For the canonical boundary scalar, Theta^t_sigma=dot(sigma) delta sigma.
The same orientation gives

```
J_sigma=dot(sigma2) sigma1-dot(sigma1) sigma2,
sigma=-f'/(2sqrt(kappa)),
J_sigma=-i k^3/(2kappa),                                    (2)
```

again matching (1). Thus the candidate boundary-pole coefficient has an
action-derived full-slice normalization for this regular metric family.
This does not yet identify the full interacting constrained covariance,
or the source-contracted modular diagram.

The separate exact postprocess will verify the derivative primitive,
both endpoint substitutions, the Brown-York expansion and (2), and keep
the failed report as an input. It will not rerun or redefine the v1 gates.
The subregion RT face and source-window terms remain to be evaluated.
