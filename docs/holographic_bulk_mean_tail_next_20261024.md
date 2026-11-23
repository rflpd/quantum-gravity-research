# Next radial-tail construction: explicit nonperiodic bounds

2026-10-24. Parent derivation proposed after the finite-window diagnostic.
**Not independently reviewed or a numerical tail certificate.** It is a
candidate next gate, not a completed result. It retains the original scalar
and preparation. The large observed Z=3.2/4 difference makes radial
exhaustion a more consequential numerical question than increasing radial
quadrature order again.

For the exact normalized radial weight w on [0,Rc], let tau=-w'>=0,
integral s tau(s) ds=1, Rc=.4, N=sqrt(2pi). The original positive capped
Gaussian f_b obeys ||f_b||_1<=1. For z>Rc the nonperiodic prepared leg is
L_b=sqrt(z) q_b with

```
qhat_b(z,p)=N fhat_b(p) exp(-|p|z)
                       integral tau(s) sinh(|p|s)/|p| ds.
```

Since sinh(u)<=u exp(u), with a=z-Rc>0,
`|qhat_b| <= N exp(-a|p|)`. Spatial derivatives and q_z acquire the
corresponding powers of |p|. With the same continuum Fourier normalization
as the reviewed response, Fourier inversion and Plancherel give

```
Qinf=1/(sqrt(2pi) a^2),           Q2=1/(2a),
Vinf=sqrt(2/pi)/a^3,             V2=sqrt(3/8)/a^2,
H2=sqrt(15/8)/a^3.
```

Here Q bounds q; V bounds either the full spatial gradient or q_z;
H2 bounds the Frobenius spatial Hessian or grad q_z. These are upper
bounds, not evaluations. They use the exact normalization of w; a numerical
normalization error must be included separately before applying them to
an implemented kernel.

Let J=sum_b j_b for the finite positive center quadrature, or the total
positive source mass for its continuum version. For the spatial stress

```
A_ij=-sqrt(2) sum_b j_b [z q_i q_j
 -(delta_ij/2){z(q_z^2+|grad q|^2)+q q_z-q^2/(2z)}],
```

the spatial trace-free and trace parts imply the candidate explicit bounds

```
||A(z)||_2 <= a_bound(z)
 =J [sqrt(3/pi) z/a^5 + sqrt(3)/(4sqrt(pi) a^4)
                           +1/(4sqrt(2pi) z a^3)],

||grad A(z)||_2 <= g_bound(z)
 =J [2sqrt(15/pi) z/a^6 +(2sqrt(3)+sqrt(15))/(4sqrt(pi) a^5)
                           +sqrt(3)/(4sqrt(pi) z a^4)].
```

For example the first estimate follows from
`2z Vinf V2 + Qinf V2 + Qinf Q2/(2z)` per source. The gradient estimate
uses `4z Vinf H2 + Vinf V2 + Qinf H2 + Qinf V2/z`.
All source weights are kept; orthogonal modes need not individually be
positive. These formulas are derived for the original center legs.

For the fixed smooth window chi, retain its gradient bound Cchi explicitly:

```
||delta Q_chi||_2 <= |kappa| integral_Z^infinity z a_bound(z) dz,
||grad delta Q_chi||_2 <= eta_Z
 = |kappa| integral_Z^infinity z [g_bound(z)+Cchi a_bound(z)] dz.
```

The existing window has width2. One conservative candidate is Cchi<=4:
on 0<t<=1/2, sigmoid'(1/t-1/(1-t))<=exp(2-1/t),
and the two derivative terms are each bounded by4 after multiplication
by exp(2-1/t); divide their sum8 by the window width. Use reflection for
t>=1/2. A sharp constant is unnecessary for validity, but this estimate
and the tensor constants require adversarial review.

For reflected sources with the same norm, define
`N_Z=integral_0^Z z ||chi A(z)||_2 dz` and
`D_Z=||grad Q_chi^Z||_2`. The omitted volume has the conservative bound

```
|delta V| <= |kappa| [2 N_Z integral_Z^infinity a_bound(t)/t dt
                          +(integral_Z^infinity a_bound(t) dt)^2].
|delta C| <= (2 D_Z eta_Z+eta_Z^2)/(2|kappa|).
```

These are not usable error bars until N_Z,D_Z and all implemented-field
errors are bounded. They concern the true nonperiodic source at fixed chi;
spatial exhaustion and source quadrature remain separate. The integrals of
the displayed rational powers can be evaluated without a new field grid.

Do not extend the saved periodic fields to infinity. At fixed scalar box
L, their nonzero Fourier zero modes give q_b(z)->N fhat_b(0)/L^2 and
therefore A_ij~ -delta_ij sum_b j_b q_b(0)^2/(2sqrt(2) z), not the true
z^-4 norm decay. In particular their z-weighted Q moment is not a valid
global tail model. Any outward numerical study needs nonperiodic fields
or a justified joint large-box/radial limit. This restriction was already
identified by the earlier quadrature review; it is not a new obstruction.

Next: review these constants, evaluate their usefulness for the actual
source mass, and choose an outward diagnostic with an explicit error target.
If the estimates are too loose, improve the representation or bound rather
than interpreting an inward-window difference as an exterior error bar.
This is only the raw mean-response route. C2/contact renormalization and
the published modular volume/surface reconstruction remain required.
