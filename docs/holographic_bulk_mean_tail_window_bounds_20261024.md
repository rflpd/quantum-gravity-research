# Fixed-window improvement of radial tail envelopes

2026-10-24. Parent supplement for independent review, not a completed error
certificate. It concerns the original nonperiodic source with the spatial
window kept fixed. It does not replace the global bounds in
[holographic_bulk_mean_tail_next_20261024.md](holographic_bulk_mean_tail_next_20261024.md).

With a=z-Rc and N=sqrt(2pi), the same Fourier envelope gives
Hinf=3sqrt(2/pi)/a^4 for the Frobenius spatial Hessian and grad q_z.
The pointwise tensor estimates are

```
||A(z,X)||_F <= a_inf(z)
 = J [4z/(pi a^6)+1/(pi a^5)+1/(4pi z a^4)],

||grad A(z,X)||_F <= g_inf(z)
 = J [24z/(pi a^7)+5/(pi a^6)+1/(pi z a^5)].
```

The unexpanded products are
2z Vinf^2+Qinf Vinf+Qinf^2/(2z) and
4z Vinf Hinf+Vinf^2+Qinf Hinf+Qinf Vinf/z.
These bounds use Frobenius tensor norms and the full spatial derivative,
with the same original positive source mass J.

If c0=||chi||_2 and c1=||grad chi||_2, then

```
a_chi(z)=min(a_bound(z),c0 a_inf(z)) bounds ||chi A(z)||_2,
d_chi(z)=min(g_bound(z),c0 g_inf(z))+c1 a_inf(z)
                                     bounds ||grad(chi A(z))||_2.
```

One can use the two envelope families separately instead of integrating
a minimum. For the fixed-window family the moment tails obey

```
||delta Q_chi||_2 <= |kappa| c0 integral_Z^infinity z a_inf(z) dz,
eta_Z <= |kappa| integral_Z^infinity z [c0 g_inf(z)+c1 a_inf(z)] dz.
```

The latter is O(Z^-3), with the mask-gradient term retained. This improves
the O(Z^-2) conservative mask term obtained by combining a global A_L2
bound with ||grad chi||_infinity. It is a fixed-window statement only;
its constants grow as the window expands. It must not be used as a
uniform joint spatial/radial exhaustion estimate.

For chi supported in radius6 and transitioning over [4,6], conservative
analytic constants are c0<=6sqrt(pi), c1<=4sqrt(20pi), using the proposed
Cchi<=4 bound. The true norms can be evaluated from one-dimensional radial
integrals as diagnostics, but numerical quadrature without enclosures is
not a certified replacement for these upper constants.

For reflected legs, the earlier volume-tail bound applies with a_chi and
the true retained N_Z. The boundary-tail bound applies with eta_Z and the
true retained D_Z. Estimates of N_Z,D_Z from the saved periodic field are
not bounds on the nonperiodic fields. Until those errors are controlled,
numerical substitution yields a conditional feasibility table only.
