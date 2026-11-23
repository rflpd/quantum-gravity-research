# Full prepared initial strip: source cancellation and radial jets

26 October2026. Parent calculation. The scalar/source expansion below is
derived from the original image integral. The metric recurrence is first
a conditional regular-singular expansion; its membership and remainder
must be justified by the domain review. The homogeneous Lorentzian cap
must not be equated with this sourced Euclidean field at later times.

## 1. Original source in the gap, with its minimal stress

Let X=(y,x), |y|<d/2, d=tanh(.25)/2. The outer preparation density is
zero there, so P=0 locally, although P still contributes nonlocally to
the full Euclidean inverse. The exact Dirichlet image representation
and its source separation give, locally uniformly in X with any fixed
finite number of derivatives,

```text
L=z^(3/2)[l(X)+z^2 b(X)+O(z^4)],
b=-(1/6)Delta_X l.                                      (IR1)
```

Indeed psi=L/sqrt(z) is odd and harmonic in the flat strip, giving
psi=z l-z^3 Delta_X l/6+z^5 Delta_X^2 l/120+... . These coefficients
come from the same original radial and center integrals. No arbitrary
new boundary source is chosen. For an integrated center source all
bilinear coefficients below are integrated with that same measure.

Define A=sqrt(2)l^2 and B=(sqrt(2)/2)(l Delta_X l-|d_X l|^2).
For K_E=sqrt(2)S(L,L), with the unchanged MINIMAL mass m^2=-3/4,

```text
z^2 K_ij=-(3/4)delta_ij A z^3+O(z^5),
z^2 K_zz= (3/2)A z^3+O(z^5),
z^2 K_zi= (3/4)partial_i A z^4+O(z^6),
tr K_E=B z^5+O(z^7).                                   (IR2)
```

The order-z^3 trace cancels exactly: 2(-3/4)+3/2=0. Retaining only
componentwise absolute estimates loses this cancellation. The trace
formula follows from tr S=-|nabla L|^2/2-3m^2 L^2/2 and IR1.
This is a property of the full ordinary stress in the strip, not a claim
that the preparation trace vanishes everywhere.

## 2. Full inverse and the forced metric coefficients

Use q=z^2 M_E, M_E=D_H,E K_E/2, so

```text
P_E M_E=2kappa (K_E-g tr K_E),   F_E M_E=0.              (IR3)
```

Write q_ij=A_ij+delta_ij T_b/2, q_zi=V_i, q_zz=U,
tau=T_b+U, and Delta=1+sqrt(5). To avoid ambiguity A_ij is the metric's
tangential tracefree tensor; A without indices is the source coefficient.
The exact tensor equations are T3 with Euclidean boundary metric.
The indicial matrix is C-s(s-2), C=(0,0,3,3,4,4).

Conditional on the fast-domain expansion and differentiable remainders,
the leading coefficients must be

```text
A_ij=z^2 a_ij+O(z^4 log z),
V_i=z^3[c_i-(1/2)d_i log z]+(3kappa/2)partial_i A z^4
                                      +higher powers,
T_b=-3kappa A z^3+t z^Delta+z^4 partial^i c_i+...,
U=   3kappa A z^3+u z^Delta-z^4 partial^i c_i+...,
d_i=partial^j a_ji.                                    (IR4)
```

The displayed z^4 scalar terms in IR4 use d_i=0 as established in IR5
below; before imposing that relation the old d log(z) descendants must
be retained. There is no freely chosen z^2 scalar or mixed coefficient
in this strip: such a coefficient would require a local order-z^2
source, absent from IR2. The source-dependent constants a,c,t,u remain
fixed by the COMPLETE inverse, including the distant preparation term.

## 3. Ward relations remove a leading logarithm

In Euclidean coordinates the exact harmonic constraint is

```text
F_i=partial^j A_ji+partial_z V_i-3V_i/z-(1/2)partial_i U,
F_z=partial^i V_i+(1/2)partial_z(U-T_b)+(T_b-2U)/z.
```

The z^2 coefficient of F_i is d_i/2, so

```text
partial^j a_ji=0,  delta^ij a_ij=0,
V has NO z^3 log z term in this strip.                   (IR5)
```

In two Euclidean boundary dimensions these relations imply Delta_X a=0.
The next tangential coefficient is therefore
A_ij=z^2 a_ij+(z^4/4)K_ij(c)+higher powers. At z^(Delta-1), F_z gives

```text
(Delta/2-2)u+(1-Delta/2)t=0,
gamma=t+u,  u=Delta^2 gamma/4,  t=-Delta gamma/2.         (IR6)
```

These are the leading frame coefficients of (1/4)Hess(tau_fast).
At order z^2, F_z cancels between the forced T_b/U terms in IR4.
At order z^3, F_i cancels between V_4 and partial_i U_3. Both are
checks that the source-induced coefficients have not been dropped.

The closed trace equation and IR2 give its first particular coefficient:

```text
(-Box_E+4)tau=-4kappa tr K_E,
tau=z^Delta gamma+(4kappa/11)B z^5+higher powers.         (IR7)
```

The omitted homogeneous scalar descendant first occurs at z^(Delta+2).
These equations do not determine gamma or a from local data alone.

## 4. The initial corner is a separate Lorentzian problem

Only the value and first normal jet of IR4 are initial data for the
homogeneous cap. Its source-free equation at later times cannot retain
the same z^3 particular by fiat. The action review must retain the
original normal constraint root and the previously identified tensor
Cauchy contact when interpreting that mismatch.

A concrete leading model freezes A at a boundary point and scales
rho=T/z. For Lorentzian y=(a,b,V_T,V_x,T_b,U)=z^3 f(rho), neglecting
higher-order tangential derivatives gives the exact reduced ODE

```text
(1-rho^2)f''+(3rho I+B_T)f'+(C-3I)f=0,
f(0)=(0,0,0,0,-u0,u0), f'(0)=0, u0=3kappa A.           (IR8)
```

The nonzero subspace is (a,V_T,U), with T_b=-U,
B_T=[[0,2,0],[2,0,3],[0,4,0]], C=diag(0,3,4).
At rho=1 its Frobenius candidates are p=0 or
p=(5+lambda(B_T))/2, namely1/2,5/2,9/2. A square-root front is therefore
possible in this reduced model. Its coefficient, continuation past the
front, and relevance to the actual full solution are NOT established
by these indicial exponents. No divergence or actual Lq theorem follows.

The next inference must use a proved expansion/remainder and this same
initial source range. Source peeling must retain the explicit peeled
field and its resulting forcing, rather than deleting a boundary term.

Inputs: [original image and source bounds](holographic_bulk_integrated_charge_bounds_20261025.md),
[complete prepared domain](holographic_bulk_actual_prepared_domain_review_20261025.md),
[tensor recurrence](holographic_bulk_reflecting_tensor_domain_review_20261025.md),
[retained Cauchy contact](holographic_bulk_prepared_tracefree_action_review_20261026.md).
