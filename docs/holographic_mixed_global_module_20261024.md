# What is already fixed about the interacting wavepacket state

2026-10-24. A representation-theory clarification for the next calculation.
This is a standard conformal-algebra derivation, not new physics or a
construction of the bulk gravitational Hilbert space. It sharpens the
distinction between a known boundary preparation and an unknown reduced
bulk state. It does not evaluate the four-leg contour assigned to the
separate reviewer.

Assume the boundary theory has a normalized scalar primary O with fixed
physical weights h=hbar=D/2, D=3/2, and the usual vacuum state-operator
correspondence. Work within each theory, subtracting the cylinder vacuum
energy. No finite-G family of complete microscopic CFTs is constructed
by making this assumption for the perturbative EFT comparison.

The global conformal generators have no central term:

```
[L1,L-1]=2L0, [L0,L-1]=L-1,
L1 |O>=0, L0 |O>=h |O>.
```

Induction gives

```
L1 L-1^n |O> = n(2h+n-1)L-1^(n-1)|O>,
||L-1^n |O>||^2=n!(2h)_n.
```

The two chiral copies commute. Therefore the normalized angular-zero
global descendant is

```
|n,n;G> = L-1^n Lbar-1^n |O;G> / [n!(D)_n],
(H-Evac)|n,n;G> = (D+2n)|n,n;G>.
```

Different n have different energies and are orthogonal. This does not
assert that other Virasoro descendants at a degenerate level are
orthogonal to this vector. It only defines one normalized global
descendant per level, sufficient for this source. The norm formula and
relative energies do not depend on the central charge at fixed D.

On the plane, translation covariance gives

```
O(z,zbar)|0> = exp(z L-1+zbar Lbar-1)|O>.
```

The cylinder-to-plane Jacobian supplies exp[-D(T+s)] for a ket insertion
at Euclidean time -T-s. Angular averaging sets the two descendant levels
equal. Thus the boundary version of the existing source dictionary is

```
B_T|0;G> = sum_n b_n(T) |n,n;G>,
b_n(T) = (D)_n/n! exp[-(D+2n)T] I(D+2n),
I(omega)=integral_0^2 j(s) exp(-omega s) ds,
j(s)=exp[-s-1/s-1/(2-s)].
```

These are precisely the already computed coefficients. In the fixed
physical-D/unit-two-point branch, they are not merely free-theory
estimates of boundary descendant amplitudes: conformal symmetry fixes
them in each theory satisfying the assumptions. In particular Z=sum|b_n|^2
and the normalized coefficient vector have zero G derivative in this
abstract global-descendant identification. This is consistent with Z1=0
in the existing interacting four-leg note. It does not set the connected
four-point correction to zero.

## What this does not fix

The ket vectors and the boundary-to-bulk encoding depend on the theory.
Equating the coefficient sequences does not identify the physical
Hilbert spaces, gravitational dressings, or regional algebras across G.
In a regulated notation an isometry V_G can map the abstract coefficient
space into the global physical space, but a regional density matrix is
schematically a restriction of

```
V_G |c_T><c_T| V_G^dagger.
```

Its derivative need not vanish when c_T is constant. The encoding,
vacuum correlations and the restriction/algebra map can change. These
are exactly the data hidden by an unjustified substitution of the free
bulk Fock vectors for |n,n;G>. The minimal scalar action and the leading
mean metric do not construct that map. A change of representation can
move the response between states and observables but cannot erase the
physical connected four-point function.

This is why “compute the interacting state correction” must not mean
fitting new boundary b_n coefficients in the fixed-D branch. The actual
missing quantities are the interacting reduced reference/tangent and
operator/algebra identification, or their properly ordered correlator
representation. The Oct1 BKM derivative remains the appropriate formal
interface once those inputs exist.

The old norm-tail bound also has a boundary interpretation. With
x=exp(-4T), D=3/2, (D)_n/n!<=2sqrt(n+1), and I(D+2n)<=I(D),

```
sum_(n>N)|b_n/b_0|^2
 <=4 x^(N+1)[(N+2)-(N+1)x]/(1-x)^2.
```

It is uniform across theories at fixed D under these assumptions, and
controls normalized global-state approximation in trace distance.
It is not an interacting entropy-Hessian error bound: that requires
weighted modular norm control and the pertinent derivative/interchange
estimates. No additional norm-tail numerical run is needed; the source
coefficients and tails have already been evaluated.

This clarification does not alter frozen source, metric or entropy
artifacts. The pure double-trace source has a different operator content
and is not identified with this module merely by sharing a mean metric.
