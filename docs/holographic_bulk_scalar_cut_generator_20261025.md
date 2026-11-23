# Actual scalar cut generator and quantum phase-space transport

2026-10-25, interval13. Parent candidate for independent challenge.
The original minimal scalar has m^2=-3/4. The initial metric is
gamma=z^-2(dx^2+dz^2), future lapse N=1/z, background extrinsic
curvature zero. The cut and action polarization remain unchanged.
This is a canonical transport calculation, not a new edge algebra.

## 1. Scalar generator, canonical data and its actual boundary form

Write p=pi_phi/sqrt(gamma) for the scalar normal velocity and reserve
pi_phi for its canonical coordinate density. For a specified spacetime
vector zeta let v=zeta_parallel and F=zeta_perp=N zeta^t. The matter
part of the surface-deformation generator on the original region r is

```text
C_r[zeta]=integral_r dSigma {
 (F/2)[p^2+D_i phi D^i phi+m^2 phi^2]+v^i p D_i phi }.
                                                               (CG1)
```

Products are symmetrized in a finite quantum realization. Its interior
Hamiltonian action on (phi,pi_phi) is the differential block

```text
delta phi=v^i partial_i phi+F pi_phi/sqrt(gamma),
delta pi_phi=partial_i(F sqrt(gamma) gamma^ij partial_j phi)
               -F sqrt(gamma)m^2 phi+partial_i(v^i pi_phi).
                                                               (CG2)
```

The density factors are essential. This is the canonical scalar
pullback plus normal embedding evolution, not merely phi(F(x)).
At fixed metric its variation has the boundary one-form

```text
delta C_r=interior canonical derivatives+alpha_boundary,
alpha_boundary(delta phi)
 =integral_boundary_r dℓ [F D_m phi+v_m p] delta phi,
v_m=m_i v^i.                                             (CG3)
```

Here m is outward. At RT it is the already fixed outward normal of
the disk; the complement uses the opposite normal. Taking the exterior
derivative on scalar field space gives

```text
d alpha_boundary(delta1,delta2)=integral dℓ {
 F[(D_m delta1 phi)delta2 phi-(D_m delta2 phi)delta1 phi]
 +v_m[(delta1 p)delta2 phi-(delta2 p)delta1 phi] }.        (CG4)
```

For nonzero F or v_m this is generally nonzero on smooth trace tests.
It is therefore not removed by inventing a scalar boundary potential
whose variation cancels CG3 for unrestricted traces. Across the SAME
transmitting cut, matched fields and opposite outward normals cancel
the two sides. A separate right generator instead needs the actual
embedding/frame, matter flux and gravitational joint prescription.
No reflecting RT condition is introduced to kill CG3.

For normalizable scalar test data phi,p=O(z^(3/2)), the charged York
F=O(1/z), v^z=O(z), v^x=O(1) give a vanishing scalar outer face at
z->0 with the corresponding smooth tangential moments. This checks
the ordinary scalar test domain only; it is not a theorem about
unsmeared quantum composites or the gravitational boundary charge.

## 2. The fixed York vector gives explicit RT coefficients

Use the actual normalized mode of the
[York construction](holographic_bulk_initial_york_source_pairing_20261025.md),
Y1--5, with its original f_E phase and |f_E|^2=2kappa E^-3. For one
complex branch at t=0, f=f_E exp(iEx) and r_E=Ez,

```text
F_Y=f exp(-r_E)(1+r_E)/(2z),
v_Y^x=f exp(-r_E)(1+r_E+r_E^2)/2,
v_Y^z=i f exp(-r_E)r_E(1+r_E)/2.
```

On the original RT curve x=a tanh u,z=a sech u,
a=tan(pi/8), outward m^i=(zx/a,z^2/a). Thus

```text
v_Y,m=f exp(-r_E)/(2a)
          [(x/z)(1+r_E+r_E^2)+i r_E(1+r_E)].             (CG5)
```

At its midpoint x=0,z=a,

```text
F_Y=f_E exp(-Ea)(1+Ea)/(2a),
v_Y,m=i f_E exp(-Ea)(Ea)(1+Ea)/(2a).                    (CG6)
```

These are nonzero complex mode coefficients. Physical real variations
combine the prescribed conjugate/chirality partners; no particular
source-integrated flux is inferred nonzero from a single mode. CG6
does show why a modewise claim that the actual generator is supported
away from RT is false. The original bank/source pairing is retained.

## 3. Normal transport uses the independent gravitational momentum

On this time-symmetric AdS slice a pure-gauge vacuum perturbation obeys

```text
q_ij=(Lie_v gamma)_ij,
k_ij=D_i D_j F-gamma_ij F.                              (CG7)
```

The admitted charged extensions specify their asymptotic data; a
proper L2 homogeneous inverse cannot replace them. Thus the full
linear reconstruction of zeta uses q for its spatial part and the
INDEPENDENT k for its normal part. The complex positive-frequency
York branch k_Y=i q_Y/2 is a property of that mode, not a constraint
on all real canonical initial data. Its conjugate and the other
chirality must be retained before identifying independent data.

In Darboux coordinates Q_i,P_i for the EXISTING charged phase space,
the full linear scalar transport generator therefore has the general
form

```text
K=sum_i (Q_i C_i+P_i D_i),
C_i=C_r[zeta_i^(Q)],  D_i=C_r[zeta_i^(P)].               (CG8)
```

The linear maps zeta_i^(Q/P) are obtained from CG7 in the chosen
original polarization, with the original mode normalization. In a
polarization separating q and k they are spatial and normal maps,
respectively. Equation CG8 does not choose new oscillators or claim
a source-independent right factorization. The metric/interface
completion of CG3 is still needed for a generator of the full cut.
At a regulated quantum level C_i,D_i commute with the initial Q,P,
but need not commute with each other. Their original zeta mode
normalization carries the order sqrt(kappa).

The one-amplitude q_g C_zeta example in JR18 remains correct in its
scope. It is not by itself the whole normal-plus-spatial transport
on the independent real gravitational phase space.

## 4. Explicit second-order canonical contacts

Choose the ACTIVE convention U=exp(i epsilon K), O'=U O U^dagger,
with [Q_i,P_j]=i delta_ij. Epsilon is only a bookkeeping parameter.
Direct BCH expansion gives

```text
Q_i'=Q_i+epsilon D_i+(i epsilon^2/2)[K,D_i]+O(epsilon^3),
P_i'=P_i-epsilon C_i-(i epsilon^2/2)[K,C_i]+O(epsilon^3),
[K,D_i]=sum_j (Q_j[C_j,D_i]+P_j[D_j,D_i]),
[K,C_i]=sum_j (Q_j[C_j,C_i]+P_j[D_j,C_i]).               (CG9)
```

These second-order terms are necessary even at a finite cutoff:
keeping only Q+epsilon D and P-epsilon C leaves the order-epsilon^2
bracket defect -[D_i,C_j]. The two BCH terms cancel it exactly, and
likewise restore the Q/Q and P/P brackets. They carry order kappa
with the original normalized modes, so cannot be discarded in the
target coefficient. Scalar constraint commutators are those of the
SAME regulator/action. They are not replaced by a guessed commuting
or anomaly-free algebra. In particular a matter-only spatial
generator at fixed gamma need not realize the full gravitational
surface-deformation algebra without its metric and boundary parts.

The induced Hamiltonian and source contacts are fixed by this same
conjugation:

```text
H'=H+i epsilon[K,H]-(epsilon^2/2)[K,[K,H]]+...,
Q_source'=Q_source+i epsilon[K,Q_source]
                        -(epsilon^2/2)[K,[K,Q_source]]+... . (CG10)
```

For an explicitly time-dependent U, the active state Hamiltonian
also contains i (partial_t U) U^dagger. One must specify which
mode-coordinate dependence is explicit time dependence before using
this term; no second free evolution is inserted by hand.

As a useful restricted check, if D_i=0 and U depends only on Q,
define A_i=-i(partial_Qi U)U^dagger. Then

```text
P_i'=P_i-A_i,
A_i=epsilon C_i+(i epsilon^2/2)sum_j Q_j[C_j,C_i]+...,
partial_i A_j-partial_j A_i-i[A_i,A_j]=0.                (CG11)
```

For a constant symmetric inverse kinetic matrix W, the transformed
gravitational kinetic energy is (P-A)^T W(P-A)/2, including its
ordered linear term, C^T W C/2 and the second connection contact.
The full CG8 transformation also shifts Q and cannot be reduced to
this restricted formula.

For the PASSIVE density convention of JR18, tilde rho=U^dagger rho U
and tilde X=U^dagger X U, reverse the first commutator sign and use
the inverse canonical map consistently. The full joint resolvent
trace is invariant when source and reference are transformed together.
At a free product reference X0=X_phi tensor rho_g, the first
gravitational marginal instead changes by

```text
Tr_phi(tilde X_A-X_A)
 =-i sum_i {Tr_phi(C_i X_phi)[Q_i,rho_g]
                         +Tr_phi(D_i X_phi)[P_i,rho_g]}. (CG12)
```

This extends JR19 to the normal part of the actual phase space.
It is not a change of joint physical entropy; it demonstrates the
dependence of an isolated marginal on the cut identification.

## 5. Original source contractions and the unresolved physical step

No unknown coefficient occurs in CG12's scalar closure. With the
original sign delta_lambda rho_phi=-X_phi and its original local
stress variation tau_J, each admissible completed generator has

```text
Tr_phi(C_r[zeta] X_phi)
 =-integral_r dSigma [F (delta_lambda H_density)_0
                           +v^i (delta_lambda P_i)_0], (CG13)
```

plus precisely the corresponding action-derived boundary completion
when it is part of that generator. The original same-center source
pair supplies tau_J; no b,c replacement or fitted subtraction is
made. Time-reflection properties may eliminate particular components,
but do not erase the normal term or the RT flux as an identity.

CG1--13 describe the actual interior matter transport, its nontrivial
right-face variation and quantum contacts. They do not yet supply
the full differentiable gravitational/interface generator or prove
its equality with the original replica right-cut identification.
The normal embedding and density factors must be matched to that
same cut before invoking a covariant Gaussian cancellation. A direct
renormalized combined-coefficient proof is also allowed; existence
of separate interacting-vacuum jets in the free Fock space is not
required by the target.

Status: parent candidate; independent action, domain and sewing
challenges pending. No numerical campaign or new source/state/algebra.
