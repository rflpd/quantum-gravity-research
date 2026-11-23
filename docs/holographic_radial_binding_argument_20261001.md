# Radial two particle binding discrepancy

Date: 2026-10-01. A direct connected tree calculation in the specified
Einstein-scalar sector disagrees with the formal VMFT input used in the
[conditional entropy logarithm](holographic_scalar_log_argument_20261001.md).
The derivation has been challenged independently by another agent. This
is a model-comparison discrepancy, not evidence of new physics, and not
an independently evaluated bulk entropy. Historical reports are retained.

## Model and boundary conditions

Use the real minimally coupled scalar action

```text
S = (16 pi G)^-1 integral sqrt(-g) (R+2)
    - (1/2) integral sqrt(-g) [(grad phi)^2+mu^2 phi^2],
mu^2=4h(h-1), h>1/2, L_AdS=1, angular period=2pi.
```

There is no added finite scalar quartic or nonminimal curvature coupling.
Use standard source-free reflecting falloff, a regular center, and
boundary-normalized time. The connected observable is E2-2E1+E0; vacuum
and one-body counterterms cancel at first order. It is not the energy
of an occupation-dependent mean geometry or a replacement mixture.

The [Fitzpatrick-Shih method](https://arxiv.org/abs/1104.5013), sections
3.2-3.4, motivates extracting a normal-ordered quartic matrix element
after eliminating gravity. Its AdS5 coefficients are not used here.
Self-contraction subtraction and time-dependent annihilation exchange
are retained. The local source is
[archived text](../data/derived/holographic-binding-audit-v1/1104.5013v2.txt).

## Reduced Hamiltonian

In circular polar-areal gauge write

```text
ds^2 = -A exp(-2delta) dt^2 + dr^2/A + r^2 dphi_angle^2,
A = F - 8G m, F=1+r^2,
P = 2pi r exp(delta) dot(phi)/A,
X = (partial_r phi)^2 + P^2/(4pi^2 r^2).
```

P is the angular-integrated canonical momentum. The scalar energy density
is rho=(A X+mu^2 phi^2)/2. The Einstein constraints give

```text
m' = pi r (F X+mu^2 phi^2) - 8pi G r m X,
delta' = -8pi G r X,
m(0)=0, delta(infinity)=0.
```

The gravitational symplectic potential also needs checking. In circular
ADM variables (Lambda,R), R=r and polar slicing imply P_Lambda=0 through
K^angle_angle=0. Hence P_Lambda dLambda+P_R dR vanishes on the gauge
surface. The remaining potential is integral P dphi dr, giving the
canonical scalar bracket. This is a classical reduction; it does not
assert that all sectors of the quantum theory are radial.

Solving the linear mass constraint at fixed canonical data gives the
boundary Hamiltonian, with the AdS vacuum subtracted:

```text
H = m(infinity)
  = pi integral_0^infinity r [F X+mu^2 phi^2]
       exp[-8pi G integral_r^infinity s X(s) ds] dr.
```

Functional variation confirms dH/dP(r)=A exp(-delta) P/(2pi r)=dot(phi).
No additional lapse multiplies the boundary charge. Expanding and
exchanging radial integration order produces

```text
H=H0+G H1+...,
m0(r)=pi integral_0^r s [F X+mu^2 phi^2] ds,
H1=-8pi integral_0^infinity r X(r) m0(r) dr.
```

The diagnostic implementation also evaluates the exact fixed-data mass
functional and differentiates it at two small steps. These classical
trial data are not exact finite-G quantum eigenstates.

## Independent exchange action check

Let Y=F X+mu^2 phi^2 and delta=G delta1. On the free scalar solution,
the linear metric change in the matter action gives

```text
L_matter,4/G = pi integral r [8m0 X+delta1 Y] dr.
```

The two terms are equal after integrating delta1 m0' by parts, using
delta1'=-8pi rX. The endpoints vanish with our conditions. Eliminating
the quadratic gravitational action supplies one factor of 1/2, so
L_effective,4/G=8pi integral r m0 X dr=-H1. Adding another factor of
1/2 would double-count this step. This independently checks the
normalization of the reduced quartic, but is not a completed boundary
four-point/Witten-diagram calculation.

## Real scalar contractions

Use f=F^(-h)/sqrt(2pi), omega=2h. Its Klein-Gordon norm is one. At t=0,

```text
phi = f(a+a_dagger),
P = -i 2pi r omega f/F (a-a_dagger),
x_num = (f')^2 + omega^2 f^2/F^2,
x_pair = (f')^2 - omega^2 f^2/F^2,
m_num = h[1-F^(1-2h)],
m_pair = -h r^2 F^(-2h).
```

The number and pair primitives are checked against their local source
densities. The oscillating pair also satisfies the tr constraint:
`-2i omega m_pair = 2pi rF (-i omega f) f'`.
Its integrated free mass vanishes at infinity, but its local metric
response must not be discarded.

In normal symbols, X=x_pair(a^2+a_dagger^2)+2x_num a_dagger a,
with the analogous expression for m0. Fully normal order the PRODUCT,
not just its factors. The a_dagger^2 a^2 coefficient is
2 x_pair m_pair+4 x_num m_num. Its expectation in the normalized
two-particle state is twice that coefficient. Therefore

```text
E2-2E1+E0 = G K(h)+O(G^2),
K = -32pi [I_pair+2 I_num],
I_num  = integral r x_num m_num dr
       = h^2(2h-1)/[2pi(4h-1)],
I_pair = integral r x_pair m_pair dr
       = h^2(4h-3)/[4pi(16h^2-1)],
K(h) = -8h^2(32h^2-4h-7)/(16h^2-1).
```

Finite oscillator matrices independently check the connected combination
and cancellation of added constant/linear terms. A coherent classical
phase average checks the same quartic coefficient, not its interpretation
as a complete quantum entropy. The expression for I_pair involves local
positive and negative pieces: at h=3/4 its integral vanishes, although
the channel was included.

## Scope and discrepancy

Each external ground-mode pair carries angular momentum zero, so a
single exchanged nonaxisymmetric graviton cannot contribute to this
four-scalar tree matrix element. This selection rule does not truncate
the full quantum Hilbert space. Degenerate states still require mixing
analysis before a diagonal matrix element becomes an energy eigenvalue.
At h=3/4, free pair energy 3 is below the first spin-zero boundary-graviton
pair at energy 4. Other fields or microscopic degeneracies are not excluded
by this minimal effective theory. Do not interpret all numerical h rows
as fully diagonalized spectra, particularly at resonant weights.

For this standard falloff, r^2 phi^2 tends to zero; no extra scalar boundary
charge remains. A real finite contact interaction changes the answer.
For example adding G lambda phi^4/4! to the potential shifts K by
lambda/[8pi(4h-1)]. Ordering-induced one-body terms cannot produce that
shift in the connected observable. No such interaction is fitted here.

At h=3/4 the result is

```text
K_radial=-9/2,    gamma_radial=(3/2)K_radial=-27/4,
K_formal_VMFT=-9, gamma_formal_VMFT=-27/2.
```

More generally gamma_radial-gamma_VMFT=
12h^2(4h+5)/(16h^2-1). The sign of K itself need not be negative for
all allowed tachyonic masses: it is positive just above h=1/2 until
h=(1+sqrt(57))/16. This algebraic feature needs no new force and should
not be generalized to flat-space massive particles.

The [bootstrap source, section 5.1 footnote 25](https://arxiv.org/html/1811.05710v4#S5.SS1)
explicitly distinguishes the vacuum block from full gravitational exchange,
which includes further double-trace contributions. Together with the
large-spin limitation, this supplies a plausible known explanation of
the mismatch. We have not extracted the corresponding complete boundary
correlator, so the detailed matching remains to be checked.

## Consequence for the entropy program

The unfitted replica relation remains `log coefficient=-q/105`, with
q=gamma+3 M1. The physical binding input is not supplied just by VMFT.
If this tree matrix element is adopted with the prior semiclassical
endpoint M1=-9/4, then q=-27/2 and the coefficient becomes 9/70,
instead of the earlier conditional 27/140. Both multiply
G epsilon^2 theta^6 log(theta). The complete one-body dimension and
its scheme remain inputs to this numerical illustration.

Separately, holding the physical one-particle dimension fixed would set
M1=0 as a different mass-renormalization condition. The same connected
tree input would then give a binding-only log coefficient 9/140. This
does not silently replace the original fixed-bare-mass convention, and
does not turn the semiclassical one-body shift into a full quantum one.

This is not a bulk entropy calculation. Do not alter the historical
27/140 report to erase its explicit assumption. Pause promotion of either
number into a full matching claim until the contact prescription, complete
exchange comparison and endpoint renormalization are reconciled.

GO: challenge this connected matrix element against an independent
covariant exchange/crossing calculation and qualify its nearest prior art.
The discrepancy plus a reproducible derivation is suitable for a narrow
external-review question, not a discovery announcement. No submission
or external contact has occurred. Full order-G entropy and time-dependent
extension remain gated by the original ledger.

The frozen numerical report conservatively leaves full gravity
equivalence and physical CFT completion false. The independent agent
supports completeness of the specified four-scalar tree matrix element;
that is narrower than those flags. It also checked the symplectic,
boundary, oscillating-channel and exchange-action normalizations.
