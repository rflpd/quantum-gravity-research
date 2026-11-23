# Scalar-velocity extension of the retained lifts

FINAL scoped lift theorem, 2026-10-28. Only this new file owned; no agents.
Start20:48:49UTC; parent partial checkpoint20:57, physics stop21:02.
Scope: finite-slab scalar sine estimate, two actual Hessian/trace Cauchy
jets, and original-kernel identification. No claim that replica data
satisfy this new sufficient domain or the remaining LC4 topology.

## SV1. Inhomogeneous graph norms and the low-frequency bound

Use the SAME Friedrichs K_nu=-partial_x^2-partial_z^2+(nu^2-1/4)/z^2,
nu=sqrt(5), H_nu^S=D((1+K_nu)^(S/2)), Delta=1+nu. Set
u(T)=cos(T sqrt(K_nu))u0+sin(T sqrt(K_nu))/sqrt(K_nu) u1,
where u1 is the ORDINARY velocity partial_T u|0.

For omega=sqrt(k^2+rho^2), the continuous value of sin(T omega)/omega
at zero is T. On |T|<=a,

```text
|sin(T omega)/omega|<=min(a,1/omega)
                    <=sqrt(1+a^2)(1+omega^2)^(-1/2).
|partial_T^l[sin(T omega)/omega]|<=omega^(l-1), l>=1. (SV1)
```

For l=1 the value at zero is1; for l>=2 it is0. Thus, uniformly on
the slab, the l-th sine multiplier is bounded by C_a(1+omega^2)^((l-1)/2)
for ALL l>=0. No K^-1/2 norm of u1 or separate zero-frequency exclusion
is imposed. A time-uniform bound on all real T is not claimed for this
velocity term.

Repeating LC1's Hankel Cauchy--Schwarz proof gives, for nonnegative
integers j,l,m and0<z<=Z,

```text
sup_|T|<=a ||(z partial_z)^j partial_T^l u(T,.,z)||_H_x^m
 <= C_a,Z z^(nu+1/2)(||u0||_H_nu^S0+||u1||_H_nu^S1),
S0>nu+j+l+m+1,  S1>nu+j+l+m.                         (SV2)
```

For the velocity term the residual radial weight order is
s=S1-l+1-m. Its comparison integral is precisely
integral rho^(2nu+1)(1+rho)^(2j)(1+rho^2)^(-s)drho;
it converges iff s>nu+j+1. The small-rho power is integrable, and SV1
also controls small TOTAL omega. Spectral truncation differences satisfy
the same bound, so the differentiated boundary traces follow in the
closed graph solution, uniformly after division by z^(nu+1/2).

In particular S0=8,S1=7 suffice for j+l+m<=4, because
8>sqrt(5)+5 and7>sqrt(5)+4. Fast-root data
u_i=chi(z)z^(nu+1/2)gamma_i(x) obey these graph bounds from
gamma_0 in H_x^8 and gamma_1 in H_x^7. The fixed cutoff is one near
the lower boundary; its transition is retained. No shrinking lower
cutoff convergence in these high graph norms is asserted.

## SV2. Exact two-jet Hessian ledger

Let tau=z^(1/2)u, f=tau|0, g=partial_T tau|0. Define

```text
D=partial_x^2+partial_z^2-z^-1 partial_z-4z^-2,
M=(z^2 partial_z+z)/4,
A=(z^2 partial_z^2+z partial_z)/4-1/3.
```

The mass-four equation gives tau_TT=D tau, equivalently D(sqrt(z)u)
=-sqrt(z)K_nu u. With t=Hess_(g_metric)(tau)/4-g_metric tau/3 and q=z^2 t,
use the ORIGINAL five slots (a,b,v_T,v_x,U):
q_TT=a+U/2, q_xx=a-U/2, q_Tx=b, q_Tz=v_T, q_xz=v_x, q_zz=U.
The complete initial value and ORDINARY time derivative are

```text
q0=( z^2(D+partial_x^2)f/8, z^2 partial_x g/4,
      M g, M partial_x f, A f ),
q1=( z^2(D+partial_x^2)g/8, z^2 partial_x D f/4,
      M D f, M partial_x g, A g ).                    (SV3)
```

In particular g changes q0's Tx and Tz slots, not just q1. Conversely
even g=0 generally leaves q1's Tx and Tz slots NONZERO. These are
constrained Hessian data, not ten independent tensor functions.
The trace vanishes, and div_g t=d tau/6. Both identities and all higher
time jets are inherited from the SAME scalar wave, with tau_TTT|0=Dg;
no independent second/third scalar time data are assigned.

For fast-root collar data f=z^Delta gamma0, g=z^Delta gamma1, put
G=Delta^2/4-1/3 and H=(Delta+1)/4. The EXACT collar jets are

```text
q0=(z^(Delta+2) gamma0_xx/4, z^(Delta+2) gamma1_x/4,
     H z^(Delta+1) gamma1, H z^(Delta+1) gamma0_x,
     G z^Delta gamma0),
q1=(z^(Delta+2) gamma1_xx/4, z^(Delta+2) gamma0_xxx/4,
     H z^(Delta+1) gamma0_xx, H z^(Delta+1) gamma1_x,
     G z^Delta gamma1).                              (SV4)
```

Thus gamma1 creates a leading U velocity z^Delta G gamma1; its new
mixed VALUE begins at Delta+1. All Delta+1 and higher differences stay
above4+eta for0<eta<nu-2. This permits a two-coefficient fractional peel
IF those coefficients have actually been extracted from the original
two tensor jets. It does not certify such extraction or set any remaining
normal derivative/contact equal to the homogeneous scalar one. Away
from the collar, use SV3 with the actual cutoff derivatives retained.

## SV3. Gamma estimate and original tensor Cauchy identification

For (u0,u1) in H_nu^8 x H_nu^7, SV2 through total order4 gives

```text
sup_|T|<=a ||q_gamma(T,.,z)||_H_x^1 <= C z^Delta N_gamma,
sup_|T|<=a ||partial_z q_gamma(T,.,z)||_L_x^2
                                    <=C z^(Delta-1) N_gamma,
N_gamma=||u0||_H_nu^8+||u1||_H_nu^7.                 (SV5)
```

The required ordinary time-slice derivatives have the same finite-order
control. The exact intertwiner is unchanged: t is tracefree and solves
the homogeneous original tracefree tensor equation. Against the admitted
original advanced tensor test solution phi=O(z^2 log^M z),
phi_z=O(z log^M z), its radial Green concomitant has integral
z^-1[<q,phi_z>-<q_z,phi>]=O(z^Delta log^M z). It vanishes uniformly
through T=0; the sine term introduces no initial-boundary defect.

Use the SAME tensor Cauchy functional of LC2, never a substituted scalar
one. More explicitly, in TE1's normalized convention
L=partial_T^2-partial_x^2-partial_z^2+z^-1 partial_z
  +z^-1(B_T partial_T+B_x partial_x)+z^-2 C,
with its original indefinite fiber pairing and B_T skew for that pairing,
the time concomitant is

```text
F_T(q,phi)=z^-1[<q,phi_T>-<q_T,phi>+z^-1<q,B_T phi>].
C_L(q0,q1;phi)=-int F_T|0
 =int dx dz z^-1[<q1+B_T q0/z,phi(0)>-<q0,phi_T(0)>]. (SV6)
```

The sign is for an advanced test with zero final data and L phi=psi.
It follows by integration by parts, using G B_T=-B_T^t G from TE2.
For other inherited fiber normalizations use the same functional with
that normalization; no tensor-contact factor is discarded. The boundary
decay above makes its lower-end integrals convergent. Green transposition
therefore identifies this lift with the original kernel applied to the
actual SV3 tensor pair, including every B_T q0/z contribution. Scalar
rows and contact Z are obtained from this SAME tensor distribution.

On the finite slab, H_x^1 embeds in L_x^6 and
integral_0^Z z^(6Delta-3)dz<infinity. Thus the lift is in the admitted
L6/tail class with a bound linear in N_gamma, and so are differences of
such data. Fixed upper localization must cover the full initial causal
past; all induced initial cutoff terms and evolution commutators remain.
This is an identification/continuity theorem for this two-jet lift,
not a uniqueness claim for arbitrary low-regularity tensor distributions.

## SV4. Full trace with an independent ordinary velocity

Let f=tau0, g=tau1 and u0=z^-1/2 f, u1=z^-1/2 g. The sufficient pair is

```text
u0 in H_nu^(9/2), u1 in H_nu^(7/2).                  (SV7)
```

Since9/2>nu+2 and7/2>nu+1, SV2 applies to j+l+m<=1. It gives tau in
z^Delta H_x^1, tau_z in z^(Delta-1)L_x^2 and tau_T in z^Delta L_x^2,
uniformly on the slab. Its tensor is q_trace=eta_3 tau/3,
eta_3=diag(-1,1,1), with q0=eta_3 f/3 and q1=eta_3 g/3.
There is no Hessian-induced mixed VALUE for this separate trace lift.
The identity P(g_metric tau/3)=g_metric(-Box+4)tau/3, the same vanishing
Green flux, and the ORIGINAL full-tensor Cauchy functional identify it
with the admitted full trace evolution. The same L6/tail conclusion holds.

Concrete sufficient localized scalar data are
f=z^Delta gamma0+B0 z^5+r0, g=z^Delta gamma1+B1 z^5+r1,
with r_i in the corresponding finite z^(5+eta) conormal classes.
The normalized B_i term is z^(9/2). On z~h the graph orders9/2 and7/2
give factors h^(1/2) and h^(3/2), respectively; each is summable.
Remainders improve these by eta. Integer graph estimates up to6 and4,
respectively, followed by spectral interpolation give these estimates;
conormal radial and ordinary x orders at least6 for r0 and4 for r1
suffice for this conservative criterion, including their mixed derivatives.
The fast-root terms use
gamma0 in H_x^(9/2), gamma1 in H_x^(7/2), or the stronger gamma norms
already required in SV5. Retain any original factor4kappa/11 in B_i.
Both B0,B1 and both remainders are evolved; no parity condition is imposed.

## SV5. Root, normalization and actual-data limitations

Both scalar initial entries use the same Friedrichs fast-root realization.
The one-order graph gain for the sine propagator is NOT permission to
replace its velocity by a slower radial root or by a value divided by z.
For gamma the chosen ordinary tau velocity is chi z^Delta gamma1.
If the input instead is the scalar unit-normal jet pi=z partial_T tau,
then the actual graph datum is u1=z^(-3/2)pi. Tensor normal jets also
require their frame-connection conversion; SV3 uses ordinary partial_T q.
The basic velocity L2 norm is integral z^-1|tau1|^2 dx dz, but that
energy bound alone is weaker than SV5/SV7's boundary-trace domains.

Read the COMPLETE parent general ledger, with targeted audit of equations
GL3--GL5, at SHA256
`424d129ed87894729b7725af8900c8919e066ad8ee56fe98dbab365e8afcbca5`,
`docs/holographic_bulk_replica_general_initial_ledger_20261028.md`.
ACCEPT GL3's two chiral values with their constrained velocity
(b0_x,a0_x). ACCEPT GL4's fractional pair and Delta+1 remainder, by SV4.
ACCEPT GL5's two full-trace data with SV7 as a sufficient finite norm.
The same extracted gamma_i appear in both tracefree and trace pieces:
G+1/3=Delta^2/4 and -G+2/3=-Delta/2 restore GL1's leading full-tensor
U and T_b coefficients. The separate B_i trace data and contact Z remain.
The general integer GL2 hierarchy was read but not independently certified
in this task. No new replica RD9 coefficient/remainder secant is inferred.

If actual coefficient/data secants converge in the displayed pairs of
finite norms, these LINEAR lift bounds immediately give convergence of
their original-kernel lifts in the proved L6/tail norm. Establishing those
actual secants, source-gap hypotheses, the other tensor families and the
remaining LC4 conormal topology is still required. This is not a full
Lorentzian cap, compact quantum-interaction or entropy derivative theorem.

## SV6. Algebra checks and exact read receipt

Six exact in-memory symbolic gates passed for independent arbitrary
f(x,z),g(x,z): both five-slot initial jets in SV3; all SIX TE1 tensor
equations at T=0 and their first T derivative; both initial trace jets;
and G B_T+B_T^t G=0. The scalar Taylor polynomial retained f,g,Df,Dg,
D^2f,D^2g through time order5, enough for those tensor equation jets.
These checks support the algebra, not the graph/Green-domain proof.
No test script, report or other data file was written.

Other exact frozen read inputs:

- LC1--4 complete, `holographic_bulk_lift_closure_argument_20261028.md`,
  SHA256 `2e4a39583a555d664872ae9e452aeb2d9bf9b727137d87d7ce958549a0a23b36`.
- RL1--4 and source scope, `holographic_bulk_remaining_lifts_argument_20261026.md`,
  SHA256 `49b5ae2925e7284d6a749a2331715688b2b8cebec6c7ea229eb37811ac68f64c`.
- Boundary-completion domain review, complete, particularly section4:
  SHA256 `645365fd960804b266d8b93b52aac1db355a70af0aba6089695cba872041d99f`.
- Boundary-completion source review sections1--4, actual component/trace ledger:
  SHA256 `d84624e6a3d82064debbb26e77cb153376e861c1eb1ea8b487c5276167b9ba97`.
- TE1--2 exact operator and fiber pairing, `holographic_bulk_tensor_energy_argument_20261026.md`,
  SHA256 `672b3a1b69c05fdde69d6e75afa711cdfe4dc889caa32f788462b7c2b5fbb8f7`.

The reflecting-domain T3--4/T11 and energy-domain trace normalization were
read as targeted excerpts. Existing Bessel kernel estimates were reused
from frozen LC1; no new external identity or alternative boundary extension
was invoked. The437 handoff/state and AGENTS instructions were read first.

VERDICT: the two-jet sine extension and its original tensor-kernel
identification are proved in the stated finite domains. Gamma uses
H_nu^8 x H_nu^7; the full trace uses H_nu^(9/2) x H_nu^(7/2).
The scalar velocity changes the Hessian's mixed INITIAL VALUES as well
as its ordinary tensor velocity. GL3--5 are accepted in their conditional
local-ledger scope at the exact read hash above. Actual replica membership,
extracted coefficient secants, contact matching and full LC4 assembly are
not established by this bounded review.

Operational close: initial clock20:48:49, first guard20:48:50 at53%.
Core spectral/two-jet proof saved20:51:43 and full trace/Green extension
saved20:53:55, before the parent-assigned20:57 partial checkpoint.
Direct guards20:48:50,20:49:19,20:49:52,20:51:43,20:52:23,20:53:55,
20:54:33,20:55:15,20:56:14,20:57:25,20:58:18,20:58:55UTC.
Maximum gap110.469seconds; no120second lapse. Final allowance50%.
Own45second watcher13064 was confirmed live48:51, repeatedly inspected
through58:51 at50%, then stopped58:55, exit130. Physics also stopped
20:58:55, before21:02. The in-memory symbolic session completed normally.
Only this new file was written; all frozen inputs stayed read-only.
No research agents or calculation/monitor sessions remain.
