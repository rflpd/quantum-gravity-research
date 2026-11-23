# Time dependent scalar and geometry consistency benchmark

September30,2026. Frozen before executing the quench benchmark. The preceding
[feasibility decision](holographic_quantum_feasibility_20260930.md) authorized
source/state qualification. Those gates are now met for the known light
one-particle local-quench model below. GO for this bounded calculation,
not for a full entropy solver or a new-physics claim. The full goal is unchanged.

## State and order

Use the same minimally coupled real scalar, AdS radius1, standard reflecting
boundary conditions and m^2=Delta(Delta-2), Delta>1. Einstein gravity has
c=3/(2G) and G Delta <<1. Quantum vacuum contributions are subtracted by
normal ordering against the AdS vacuum. The boundary preparation is

```text
|psi(t)> = (2 alpha)^Delta exp(-iHt) exp(-alpha H) O(0)|0>,
<O(tau) O(0)> = |tau|^(-2 Delta), alpha>0.
```

The prefactor gives unit norm. This state is a single scalar particle, not
a coherent classical field, a Gaussian mixed state or the old tanh Vaidya
shell. In global AdS its positive-frequency mode is
f0=exp(-i Delta tau)/(sqrt(2 pi)*(1+r^2)^(Delta/2)). The Klein-Gordon norm is
2 Delta integral_0^infinity r(1+r^2)^(-Delta-1)dr=1.
After the source's global/Poincare transformation it becomes

```text
D = x^2+z^2+(alpha+i t)^2,
f(t,x,z) = (2 alpha z/D)^Delta/sqrt(2 pi).
```

The vacuum-subtracted two-point function is
delta W(X,Y)=f(X)conj(f(Y))+conj(f(X))f(Y). This does not authorize Gaussian
Wick factorization of the one-particle state's higher correlations.
The primary benchmark is Delta=3/2; Delta=2 is an independent mass control.
No microscopic string/CFT completion is constructed.

Compute at orderG^0 in vacuum-subtracted boundary entropy/modular energy:
metric response is orderG and its area term is divided by4G; bulk stress
and modular energy are order1. All state-independent local renormalization
terms are subtracted with the same vacuum and fixed boundary sources.

## Three independent calculations

Source: [2004.15010v3](https://arxiv.org/abs/2004.15010v3), printed
Eqs3.6-3.12,4.8,4.17-4.20,4.56-4.70. These are known model relations.
We test, without defining any term as the difference of the other two,

```text
Delta<K_boundary> = Delta A/(4G) + Delta<K_bulk>.
```

1. Boundary stress integration on A=[xc-R,xc+R], fixed time t:

```text
Ttt_boundary = Delta alpha^2/pi *
 [((x-t)^2+alpha^2)^(-2)+((x+t)^2+alpha^2)^(-2)],
K_boundary = pi/R integral_A [R^2-(x-xc)^2] Ttt_boundary dx.
```

Check total energy Delta/alpha and an independent arctangent primitive.
Restrict R<alpha/2, so there is no arctangent-branch transition.

2. Geometric area variation on the vacuum semicircle x=xc+R sin(theta),
z=R cos(theta), -pi/2<theta<pi/2. Write A=alpha^2+x^2+z^2-t^2,
F=A^2+4 alpha^2 t^2 and r^2=F/(4 alpha^2 z^2)-1, tau=arg(A+2i alpha t).
The metric perturbation divided by8G Delta has entries
h_tau_tau=1, h_rr=[1-(1+r^2)^(1-Delta)]/(1+r^2)^2, h_angle_angle=0.
Differentiate the embedding analytically and integrate
Delta integral cos(theta) [tau'^2+h_rr r'^2] dtheta.
No factor of G remains in this order's area contribution.

3. Bulk quantum modular energy on the half disk (x-xc)^2+z^2<R^2,z>0:

```text
Ttt_bulk = |df/dt|^2+|df/dx|^2+|df/dz|^2+m^2 |f|^2/z^2,
K_bulk = pi/R integral_halfdisk [R^2-(x-xc)^2-z^2] Ttt_bulk dx dz/z.
```

The tensor follows from the canonical normal-ordered scalar stress, not
from the target modular identity. Compare its derivative expression with
the independently simplified density

```text
Ttt_bulk = |f|^2 [2 Delta(Delta-1)/z^2+8 Delta^2 t^2/|D|^2].
```

At linear order in a reduced-density-matrix perturbation, Delta<K_bulk>
is the first entropy variation. A one-particle state is NOT globally close
to the vacuum. The full nonlinear entropy is NOT equal to this first-law
term. Small R controls the entropy expansion; this batch does not compute
the quadratic entropy or a Page curve.

## Unfitted finite size coefficient

Our Taylor/moment derivation of the bulk integral gives, for fixed t,xc,alpha,

```text
P = (alpha^2+xc^2-t^2)^2+4 alpha^2 t^2, A0=alpha^2+xc^2-t^2,
K_bulk = C (2 alpha R)^(2 Delta)/P^Delta *[1+c2 R^2+O(R^4)],
C = Gamma(3/2) Gamma(Delta+1)/Gamma(Delta+3/2),
c2 = Delta/(2 Delta+3) *
 [(-(4 Delta-2) A0-4 xc^2+8 t^2)/P
  +8(Delta+1) xc^2 A0^2/P^2].
```

Derivation: write Ttt/z=z^(2 Delta-3)B(x,z^2), expand B about(xc,0).
Odd terms integrate to zero. With the half-disk modular weight,
<y^2>=R^2/(2 Delta+3), <z^2>=(2 Delta-2)R^2/(2 Delta+3).
Thus c2=[Bxx/2+(2 Delta-2)B_z2]/[(2 Delta+3)B0]. This coefficient
is derived before the finite-R comparison and is not fitted. It is a
local reproduction/extension of an already specified source integral;
novelty is NOT established and the underlying identity is established.

## Fixed coverage and rejection gates

- Cartesian grid Delta={1.5,2}, t={0,.5,1.5}, xc={0,.7}, R={.1,.2},
  alpha=1:24cases, base64-point Gauss-Legendre per integration coordinate,
  repeat128. Boundary, geometric and bulk integrals are separate routines.
- Require |Kboundary-area-Kbulk|/max(|Kboundary|,1e-14)<1e-9 in all cases.
  Refinements normalized by the individual nonzero observable: <1e-8.
- Centered cases: independent50-digit hypergeometric formulas for area
  and bulk, each relative error<1e-9; boundary primitive error<1e-10.
- State normalization and total boundary energy: error<1e-10. Verify the
  local wave equation using independent high-precision differentiation at
  six fixed off-axis points; residual relative to |f| <1e-30.
- Derivative stress versus simplified stress: relative error<1e-12.
- Dimensional rescaling alpha,t,xc,R by2 and time/reflection symmetries:
  modular energies/area invariant to relative1e-9.
- Finite-size prediction: Delta1.5,alpha1,(t,xc)={(0,0),(.5,.7),(1.5,.7)},
  R={.1,.05,.025}. Corrected relative remainder at least5times smaller
  than leading-only; successive corrected relative-remainder ratios in
  [12,20] provided resolved above1e-12. Unresolved ratios are not passes.
- Omitting bulk modular energy and halving its one-particle normalization
  must fail the modular identity at threshold1e-9 in every grid case.
- Reproduce the old static coefficient and exact old completion audit;
  run the existing holographic tests plus new quench tests.

No special-function parameter fitting, shell download or broad scan. All
artifacts are exclusive-create, with source and code hashes. Failure is
retained. Algebraic and discretization checks are not rigorous all-error bounds.

## Next research boundary

The literature audit rules out leading excited-state small-region MI as a
novel target:1611.03163 Eq21 already gives its connected-correlator square.
The2024 scalar work covers finite sets of descendants/superpositions;
2025/2026 modular-flow formulas cover vacuum two-copy resummation, not
automatically this time-dependent one-particle density matrix.

Candidate next question for an equation-level novelty check: the first
subleading finite-interval term of the NONLINEAR bulk relative entropy
of the off-center local-operator state. At Delta3/2 its leading small-R
term scales R^6; target the R^8 coefficient and its domain of validity.
This is not the c2 above, which corrects only the linear modular term.
Do not assert R^8 is open, or insert the already known leading quadratic
entropy formula and count that as an independently challenged new result.
