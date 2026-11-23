# Separated Axial Stress Conservation

## Result

The last turn completed the direct Wick crosscheck. This batch derives the
missing axial angular-tensor vertex and verifies the separated bilinear
conservation identity symbolically and on saved radial modes.

There are 576 numerical fixtures: 12 by 12 frequency pairs, pair/scattering
channels and two radial finite-difference steps. Maximum residual scaled by
the sum of term magnitudes is 1.126e-6 at h=.001 and 2.815e-7 at h=.0005.
Both pass the pre-run 1e-5 tolerance. The factor-four improvement is
consistent with the centered stencil's second-order truncation.
Dropping the angular term gives a minimum scaled residual 0.3158.
This is established stress conservation, not a discovery.

## Projection And Derivation

Use signature (-,+,+,+), f=1-2/r and the prior unit-normalized sphere
vector X_A. Define X_AB=D_(A X_B), with parentheses including one half.
For external L=2, its norm is

```
integral dOmega conj(X_AB)*X^AB = [L*(L+1)-2]/2 = 2.
```

Let t and s be the projected covariant components T_tA and T_rA, and let
q be the coefficient of X_AB in T_AB, hence the tensor projection divided
by two. For time dependence exp(-i*sigma*t), angular stress conservation is

```
i*sigma*t/f + (r^2*f*s)'/r^2 - 2*q/r^2 = 0.
```

The angular trace has no axial projection. For two scalar harmonics with
Li=li*(li+1), Lj=lj*(lj+1), and their radial factors Ri,Rj,

```
t = -i*(wi-wj)*Cij*Ri*Rj
s = Cij*(Ri'*Rj-Rj'*Ri)
q = (Li-Lj)*Cij*Ri*Rj/2
sigma = wi+wj.
```

Direct sphere integration verifies q for the li=1,lj=2,mi=+/-1 pairs
within 3.331e-16. The explicit contravariant tensor component is
X^(theta,phi)=-sqrt(15/(8*pi))*sin(theta)/2. Its independently integrated
norm is two.

Each R obeys

```
R'' = -(2/r+f'/f)*R' - [w^2/f^2-m^2/f-L/(f*r^2)]*R.
```

Substitution leaves an exact zero for arbitrary signed frequencies,
angular eigenvalues and radial values/first derivatives. The radial term
contains -(wi^2-wj^2)/f+(Li-Lj)/r^2, so it cancels the time and tensor
terms. Equal scalar masses are assumed; unequal masses are not this
single-field stress tensor.

For scattering, conjugate Ri and replace wi by -wi, with the conjugated
harmonic phase carried consistently. That common phase cancels from this
homogeneous identity and its scaled residual. This tests conservation,
not an independently normalized scattering observable.

## Numerical Check And Scope

The pinned n=12, boundary-variant1 modes provide u and du/drstar at r=3.
Convert to KG-normalized R and R', then integrate a short interval on each
side. Evaluate (r^2*f*s)' by centered differences, rather than substituting
the radial equation for the second derivative in the numerical residual.
The local ODE still shares the original dynamics. This is a stencil and
component consistency check, not an independent physical solver.

Three focused tests cover the generic symbolic identity, tensor norm and
direct angular vertex. No full-suite claim. The finite separated bilinear
identity is NOT the distributional Ward identity of a complete retarded
two-point response: time ordering, contacts, renormalization, quantum-state
variation and background response have not been supplied.

## Next Decision

Close component-level calibration for the selected filtered stress model.
Before expanding it, derive the explicit equal-time/contact contribution
that arises when differentiating its retarded commutator, and distinguish
that finite-filter object from a local metric variation. Use the existing
causal-response source inventory for the required metric-variation terms;
do not guess them from a conserved separated correlator. This is the next
missing link toward a legitimate gravitational response, not permission
to advertise a quantum-gravity frequency shift.

## Reproduction

```
OPENBLAS_NUM_THREADS=1 python3 scripts/scalar_axial_ward_control.py
python3 -m unittest discover -s tests -p test_scalar_axial_ward_control.py -v
```

Report: `data/derived/scalar-axial-ward-v1/report.json`.
Frozen parent SHA256:
`caddee067c5cce05905b30b6a1a97c64fb303f2dfeb806a206dc17725be86ddd`.
All frequency-pair residuals and omitted-term controls are retained.
No source download, new global radial grid, observation or QNM solve.
