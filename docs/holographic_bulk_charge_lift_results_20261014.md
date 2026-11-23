# Coupled-action identity: the inner face cannot be omitted

## Decision

The stationary-envelope argument does not, by itself, turn the uniform
same-cap covariance zero into Q(0)=0. It contains a bulk contribution
from the chosen boundary lift, and its boundary identity contains every
face. On the exact uniform lapse extension the remaining radial term is
Q(epsilon)-Q(R), not Q(epsilon) alone. This identifies a concrete missing
state/domain condition rather than an unknown normalization factor.

No earlier conditional wall offset is promoted to an actual selected
metric. Localized lapse reports remain failed and unchanged.

## Full regulated variational identity

First work on epsilon<=z<=R and -T<=y<=T, with spatial exhaustion or
declared integrable boundary data. Include GHY, counterterms, joints
and the actual gravitational vacuum-end functional in I0. Write

    D I0[g](eta) = <E0[g],eta> + B0[g;eta].

Here B0 is ALL boundary/end terms. At the background g0 set
J=D E0, B_h(eta)=D_g B0[g0;eta](h). For a source perturbation V,

    D V(eta)=<s,eta>+B_V(eta), J h=-s.

Explicit source/reference dependence on external preparation data is
kept separately where needed. The source-action convention here is
V=-W1; its explicit preparation derivative is P_I=-P_W from the
uniform-lapse document. This avoids confusing an action derivative with
a log-partition derivative.

Let g=lift(b)+X, where X carries homogeneous OUTER boundary data. With
ell=partial_b lift and k=ell+X0,b, differentiability gives

    I0,bX h = <J h,ell> + B_h(ell).

The first term cannot be dropped because h solves the sourced equation,
not the vacuum equation. In a complete differentiable stationary problem,
the usual symmetric-Hessian envelope algebra yields

    B_h(ell)+B_V(ell)=D V(k).

The identity is invariant under admissible changes of lift only with
ALL terms retained. If ell changes by a homogeneous direction a, then
X0,b changes by -a and stationarity requires B_h(a)+B_V(a)=0.
Gauge fixing, zero modes, domains and the existence of a stationary
family are assumptions of this derivation, not established by a matrix
example or by inverting an unspecified Hessian.

A Green identity avoids identifying k with an already selected inverse:

    <J h,k>+B_h(k)=<J k,h>+B_k(h).

For a genuine vacuum deformation J k=0,

    B_h(k)-B_k(h)+B_V(k)=D V(k).

This is the useful complete relation. Zero OUTER boundary data for h
does not by itself make B_k(h) vanish at other faces or joints.

## Explicit boundary-lift negative control

Take I0(q,b)=k*q^2/2+c*q*b+d*b^2/2 and V=v*q+r*b.
Then q1=-v/k and the physical metric-sector boundary derivative changes
by B1=-c*v/k. Reparameterize q=X+l*b. Its envelope component is

    R=I0,bX X1=-(k*l+c)*v/k,
    V_b|X=l*v+r,
    R+V_b|X=r-c*v/k.

The total is invariant, but R alone is not B1: B1=R+l*v. Choosing
l=-c/k makes R=0 without setting B1=0. With k=2,c=3,v=5, the components
are R=0 and B1=-7.5. Setting r=7.5 also makes the total derivative zero.
This finite example demonstrates the invalid inference; it is not a
gravitational reconstruction or a selection of physical boundary data.

## The missing radial face for the actual uniform probe

For xi=v(y)*partial_y with v'=f, the exact vacuum perturbation has
k_yy=2*f/z^2. Its coordinate decay at large z does not remove its
inner boundary pairing: its relative induced-metric variation is finite.
In the established charge orientation, the radial contribution is
proportional to

    (integral f dy) * [Q(epsilon)-Q(R)].

Combining the uniform covariance zero with cancellation of the declared
explicit preparation variation therefore still leaves a difference of
charges. Even if all other terms were controlled, this proves equality,
not the vanishing of their common value.

A direct linearized Einstein negative control is

    q_tt=q_xx=B*z^2, q_tx=0,
    Qdensity=B/(8*pi*G).

Symbolic Ricci variation verifies Ric^(1)+2h=0. Both radial faces carry
the same nonzero charge density, with zero source and zero difference.
It is a finite-annulus, per-unit-x control; its unbounded relative
large-z metric is NOT claimed admissible in the full vacuum-prepared
domain. Excluding it requires that domain, not just the local equations.

Trying xi=chi(z)*v(y)*partial_y gives instead

    k_yy=2*chi*f/z^2, k_zy=chi'*v/z^2, k_zz=0.

When integral f!=0, v tends to different constants at the two temporal
ends. The mixed component persists there in the radial transition zone.
Thus the cutoff changes temporal-end geometry and/or joint data. Cutting
off v in time adds compensating clock-transition terms. Neither operation
permits importing the earlier uniform covariance zero without deriving
the new state, regulator transport and endpoint response.

## Next physical gate

Stop repeating the zero canonical-energy identity or envelope algebra.
The remaining calculation must establish the gravitational state/domain:

1. Fix the regulated radial and temporal faces, corner data and vacuum-end
   wavefunctional. Distinguish the conformal-boundary point at Poincare
   infinity from a freely adjustable inner wall.
2. Either retain the exact uniform k and independently prove that the
   selected global gravitational domain makes its inner pairing vanish,
   or construct an admissible vacuum k with the prescribed inner/end
   data and compute its covariance/preparation response anew.
3. Evaluate the complete Green identity above in that domain. Do not
   impose zero inner charge in an inverse and then claim the identity
   derived it. Once the charge is fixed, return to full prepared Cauchy
   data, the actual modular/QES term and the complete order-G ledger.

This is a boundary/state selection task, not a request for more scalar
moment grids. Failure to construct the full problem should trigger a
documented feasibility decision or the smallest explicitly changed
preparation/domain, not a fitted entropy coefficient.

## Evidence and review

Ten gates, three focused tests and full replay with three provenance
hashes pass. Report:
data/derived/holographic-bulk-charge-lift-v1/report.json.
SHA256: 0dd3fcc09c241213ea6155665af7d2d88eb20bf343f23a3a947149f54900e188.

    env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/holographic_bulk_charge_lift.py --verify
    env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p test_holographic_bulk_charge_lift.py

The first launch stopped before calculation/serialization with an
IndentationError in a split tuple return. Parenthesizing the return
fixed syntax; no scientific threshold or saved report was changed.

Mencius (01a139fb-f32a-7e20-afb2-9f2481ddc5fa) independently audited the
variational inference and supplied the arbitrary-lift/all-face identity
and cutoff qualification. Read-only review; it did not run the new tests
or inspect their completed report. The examples test negative controls,
not actual infinite-dimensional state existence, uniqueness or novelty.

Reviewer completed and closed. All owned production, replay and test
sessions are terminal. The full original research goal remains ACTIVE.
