# One candidate continuation: radial constraints and a boundary pole

2026-10-24. Parent derivation for the active physical-prescription cycle.
This is a new candidate, not an accepted physical graviton covariance or
a completed selected modular diagram. It uses the original conserved
source and the already qualified full Euclidean response. No numerical
campaign is authorized by this note alone. Independent challenge is needed.

## Exact Euclidean reduction on the admitted source space

Use the [accepted symmetric form](holographic_bulk_radial_symmetric_form_20261024.md),
its [boundary review](holographic_bulk_radial_boundary_review_20261024.md),
and the [six-component Einstein reduction](holographic_bulk_fg_einstein_reduction_20261024.md).
Here i,j label the TWO EUCLIDEAN boundary coordinates x,tau, not two
Lorentzian spatial directions. A_ij=T_ij is the tangential block of the
full conserved covariant source, and kappa=8piG. Define

```
P(A)_ij=delta_ij tr(A)-A_ij,
M_ij(X)=integral_0^infinity dz z A_ij(z,X),
Q=kappa P(M),
j_A=-partial_i partial_j M_ij.
```

The original source bounds make M an admitted plane Sobolev function.
They also justify the completed radial pairing, including preparation
normal components through conservation. In Fourier convention exp(ip.X),

```
p^2 Q_perp = p^2 tr(Q)-p_i p_j Q_ij = kappa p_i p_j M_ij.
```

Consequently the FULL previously qualified form is exactly

```
B(T1,T2) = -kappa integral d2X dz dr min(z,r)/max(z,r)
                              conjugate(A1(z)):P(A2(r))
           + (kappa/2) <j_A1,(-partial^2)^(-1) j_A2>_R2.       (1)
```

The inverse in (1) is understood through its weighted Fourier form.
There is no independently adjustable zero-mode delta function. Derivatives
of the massless Green function, rather than its arbitrary additive
constant, enter every expression below.

The first term is local in the boundary plane, but is NONLOCAL radially.
The second has a massless boundary pole. This is an algebraic rewriting of
the full Euclidean response, not an additional field or interaction.

## Source-equivalent FG kernel, with its domain limitation

For covariant h and T the tangential pairing measure is dz d2X z T_ij h_ij.
Thus a tangential representative for D_E=2R on these conserved sources is

```
D_rad,ij,kl(z,X;r,Y)
 = -2kappa P_ij,kl delta^2(X-Y)/max(z,r)^2,

D_pole,ij,kl(z,X;r,Y)
 = kappa partial_i partial_j partial'_k partial'_l G_0(X-Y),
(-partial^2)G_0=delta^2,                                    (2)
```

with normal components zero in this representation. Contraction of (2)
with half a source reproduces (1), with no fitted coefficient. Explicitly,

```
h_FG,ij(z,p)
 = -kappa/z integral_0^infinity dr [min(z,r)/max(z,r)] P(A(r,p))_ij
   +(kappa/2) p_i p_j [p_k p_l M_kl(p)]/p^2.                 (3)
```

Equation (3) is also the independently derived fixed-g0 FG solution:
write the upper radial tail as R_tail, Q=R_tail(0),
sigma=Q_perp/2. Then its rescaled metric is

```
H_FG=R_tail-Q+z^2 p_i p_j sigma.
```

The radial integral in (3) follows by splitting at r=z. The source's
normal components still follow the conserved full-source constraints;
the formula is not an inverse for arbitrary unconserved tangential arrays.

This FG representative can grow like z^2 in H at the Poincare upper end,
and need not be in the original H1 metric domain. The reviewed cutoff Lie
derivative restores that domain, with nonzero normal components. Equation
(1) supplies a source-pairing equivalence, NOT permission to discard this
conversion's current or charges on a wedge. Nor does (2) by itself prove
the tensor distribution E_X E_Y D_E=2kappa E_X delta_sym off the conserved
source quotient. That already accepted full-kernel identity is separate.

## Time ordering produces a second, explicitly fixed contact

Write p=(k,omega_E), p^2=k^2+omega_E^2, and label symmetric components
(xx,x tau,tau tau). The component covariance of the pole is

```
D_pole = kappa v v^T/(omega_E^2+k^2),
v=(k^2,k omega_E,omega_E^2).
```

An exact polynomial division gives D_pole=kappa(P_ord+N/p^2), where

```
P_ord = [[0,       0,           k^2],
         [0,       k^2,         k omega_E],
         [k^2,     k omega_E,   omega_E^2-k^2]],

N = [[k^4,        k^3 omega_E, -k^4],
     [k^3 omega_E,-k^4,        -k^3 omega_E],
     [-k^4,       -k^3 omega_E,k^4]].                        (4)
```

P_ord is a polynomial, hence a derivative of the boundary-plane delta.
It is distinct from the radially nonlocal constraint contact D_rad and
from scalar C2/seagull terms. The remainder N/p^2 is proper in omega_E
and supplies the separated-time mode part. Equivalently,
G_0(k,tau)=exp(-|k||tau|)/(2|k|); differentiating its ordering at tau=0
produces precisely these polynomials. An analytic continuation based
only on separated-time modes cannot reconstruct them by itself.

Tensor contractions must retain both mixed-index copies. For a source
moment M, the column contracted into this component matrix is
(M_xx,2M_x_tau,M_tau_tau), not (M_xx,M_x_tau,M_tau_tau).

A useful *candidate* for the separated boundary sector is a massless
boundary variable sigma with h_ij=sqrt(kappa) partial_i partial_j sigma.
It parametrizes gravitational boundary modes; it is not another bulk
matter scalar. With E=|k| and standard positive-frequency measure
dk/(2pi 2E), Lorentzian h components have mode coefficients

```
(h_xx,h_xt,h_tt)/sigma = sqrt(kappa)(-k^2,kE,-E^2).
```

Their xx covariance has spectral weight kappa |k|^3/2. Derivatives remove
the undifferentiated boundary scalar's infrared constant. This alone
does NOT establish the EH/GHY symplectic normalization, allowed global
boundary sector, modular restriction or wedge edge charges. Those are
physical admissibility checks, not inferred from the pole factorization.

## The actual original insertion fixes the source sign

Let Q_b[g]=(O_w[g](f_b)^2-C0_bb)/sqrt(2) with the fixed reference and
original radial/heat/cap preparation. The
[Gaussian first-variation ledger](holographic_bulk_regulated_gaussian_ledger_20261024.md)
gives C1_bb[h]=-<T_bb,h>/sqrt(2), hence

```
delta_g <Q_b> = -1/2 <T_bb,h> = 1/2 <Kfull_b,h>,
Kfull_b=-T_bb=Kbulk_b-P_bb,
Kbulk_b=<T_m Q_b>_connected=sqrt(2) S(L_b,L_b).             (5)
```

Here P_bb is the PREPARATION part of the negative action-source tensor,
not the trace-reversal operator P above. Its tangential components vanish.
The explicit variation of the normal operator is already inside (5).
Adding it again to R[Kfull_b] would double count it. A varying reference
or a different operator prescription would require its own additional
derivative; none is silently assumed here.

For the Euclidean mixed inverse leg, M_E=R[Kfull_b], the explicitly fixed
constraint portion at an observation on Poincare tau=0 is

```
C_rad,b,ij(z,x)
 = -kappa [z^-2 integral_0^z dr r P(A_b(r,x,0))_ij
           + integral_z^infinity dr P(A_b(r,x,0))_ij/r],
A_b,ij=(Kfull_b)_ij=sqrt(2) S_ij(L_b,L_b).                 (6)
```

The ordering-contact contribution is also fixed. Fourier transform only
x and replace omega_E by -i partial_tau in (4):

```
C_ord,b = (kappa/2) P_ord(k,-i partial_tau)
                    (M_b,xx,2M_b,x_tau,M_b,tau_tau)^T |tau=0. (7)
```

Equations (6)-(7) use the original prepared scalar legs, not a compact
probe, a different external pairing or an entropy remainder. They give
explicit source-dependent terms that a separated-time boundary-mode
convolution alone omits in this Euclidean representation. No value of
their full symplectic pairing has been computed. A nonzero term by itself
would not prove a nonzero *sum* or reject the selected diagram.

## Contour and physical-current obligations

Boundary-plane time locality must not be confused with locality in modular
angle. In the Poincare tau=0 plane, the disk x^2+z^2<a^2 is the tau_R=0
AdS-Rindler cut, while its complement is tau_R=pi. At fixed x, the radial
integral in (6) traverses both whenever |x|<a. Thus restricting it to the
entanglement wedge, or treating every point it samples as the same modular
join, changes the declared response. The metric-dependent source must be
transported with the same map, not rebuilt with a constant Rindler width.

The full Euclidean cap contains both sides of this Poincare slice. A
calculation of the individual contour endpoints must use one shared
regulator and the original regular/excess split; assigning an arbitrary
half-delta at a join is not justified by (6). Distributional continuation
of the polynomial terms in (4) is part of the candidate SK action, not
an arbitrary addition to a Wightman commutator.

Required next checks are concrete: challenge (1)-(7), identify the admissible
Lorentzian representative and its canonical boundary algebra, and transport
the same two source-dependent contact terms through the original contour.
Then evaluate the actual selected remainder, including the gauge-conversion
current and the stress-volume/inner-surface terms. The accepted full-goal
obligations and eight-hour active-session cap are unchanged.
