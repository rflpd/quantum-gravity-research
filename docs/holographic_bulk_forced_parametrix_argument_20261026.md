# A sufficient retarded forcing norm and finite-corner scaling

2026-10-26. The homogeneous peeled remainder is already controlled by
the preceding scalar cascade. This note extends that estimate to a
specified class of inhomogeneous sources, without asserting that the
complete actual source has yet been placed in that class.

## FP1. Tensor injection, including every induced scalar row

Use the five-slot frame operator L and matrices B_T,B_x,C in the
[tangential argument](holographic_bulk_tangential_corner_argument_20261026.md).
For a source F=(F_a,F_b,F_t,F_x,F_U), let S(t)(0,F) denote the
homogeneous evolution with tensor value zero and velocity F at t=0.
Its next two jets follow from Lq=0:

```text
q_2=-B_T F/z,
q_3=F_xx+F_zz-F_z/z-(B_T q_2+B_x partial_x F)/z-CF/z^2. (FP1)
```

In the matrix expression partial_x acts on the whole vector; the
slot F_x elsewhere denotes its mixed xz component.
The source injection's first-divergence data are exactly

```text
w_T,0=-F_a-F_U/2,  w_x,0=-F_b,  w_z,0=-F_t,
w_T,1=partial_x F_b+partial_z F_t+F_t/z,
w_x,1=partial_x F_a+partial_z F_x-F_x/z-partial_x F_U/2,
w_z,1=2F_a/z+partial_x F_x+partial_z F_U.              (FP2)
```

For c=z^-1/2 chi, chi=div w, the strongest scalar rows are

```text
c_0=-2 z^(3/2)(partial_x F_b+partial_z F_t),
c_1=z^(3/2)[F_a,zz+2F_a,xx+3F_a,z/z-4F_a/z^2
       +2F_x,xz+(3/2)F_U,zz+(3/2)F_U,z/z-2F_U/z^2].  (FP3)
```

They agree with the preceding domain review's FM12. The time index1
is the velocity of the homogeneous injection; no derivative of F with
respect to its external injection time has been taken. Multiplying
FP2 by z^-1/2 for w_z and z^1/2 for w_T,w_x supplies the other scalar
Cauchy data. Tensor values vanish and tensor velocities are
(F_U/z^(5/2), F_V/z^(3/2), F_A/z^(1/2)).

Let J_sigma(F)=I_sigma(0,F), where I_sigma is precisely the complete
norm FM3 in the
[homogeneous remainder proof](holographic_bulk_fractional_multiplier_domain_review_20261026.md).
Every term is computed from this SAME tensor injection. Independent
scalar zero-data assignments would change this source problem.

## FP2. A retarded bound with the source contacts retained

For 0<sigma<sqrt(5)-2, assume F is strongly measurable and

```text
integral_0^T0 J_sigma(F(s)) ds < infinity.             (FP4)
```

The admitted homogeneous estimate, stationary coefficients and
Minkowski's inequality give, for zero tensor Cauchy data,

```text
r(T)=integral_0^T S(T-s)(0,F(s)) ds,
sum_rows E_1^sigma(v_r) <= C integral J_sigma(F(s)) ds,
||Ext(v_r)||_H^sigma(R^3) + N_tail(r)
                         <= C integral J_sigma(F(s)) ds.         (FP5)
```

To justify the time endpoint, first take sources smooth and compactly
supported in the interior spatial domain. The homogeneous tensor value
is zero at its injection time. Its causal extension therefore has no
delta in its first time derivative. The identity for the second-order
operator is L[theta(t)S(t)(0,F)]=delta(t)F: the connection term
z^-1 B_T partial_t adds no delta because the tensor value is zero.
The scalar chi and w rows can have nonzero injection values; their
distributional contacts are already induced by FP1--FP3 and are not
discarded. Temporal translation leaves the homogeneous constants
uniform on the fixed interval. The same bounded time extension and
Sobolev/Holder argument as the preceding proof yield FP5.

Complete the common compatible source core in the L1 J_sigma norm.
The estimates give a unique value limit and agreement with the same
retarded kernel in compact smooth tests. FP5 applies to that completion;
it does not manufacture an unrelated scalar boundary realization.
For the concrete profiles below, smooth cutoffs and local Sobolev
approximation provide the requisite core approximation, with a strict
positive boundary margin. The positive/negative folds use their fixed
time pullbacks. Actual compact quantum interaction continuity remains
an additional obligation beyond this tail estimate.

## FP3. Boundary margin and exact corner loss

The following useful sufficient criterion is deliberately finite-order.
Consider a localized term

```text
F(T,x,z)=T^a U(x) G(z/T), 0<T<=min(T0,1),              (FP6)
```

with G supported in 0<rho<2, smooth except possibly at rho=1.
Assume G is H^(5+sigma) on a fixed neighborhood of rho=1 and has
conormal bounds through order6 near rho=0 with power gamma>3+sigma;
finite logarithmic factors are allowed. Take U in H^6(R). Then

```text
J_sigma(F(T)) <= C T^(a-3-sigma) ||U||_H6.             (FP7)
```

On the front annulus, rescale z=T rho. The radial part of c_0 has
amplitude T^(a+1/2); its H^(4+sigma) norm costs T^(-4-sigma)
and gains T^1/2 from the radial L2 measure. The radial second-derivative
part of c_1 has amplitude T^(a-1/2), with order3+sigma. Both give
T^(a-3-sigma). Ordinary x derivatives cost derivatives of U, without
inverse powers of T. More precisely radial dilation conjugates B_nu
to 1-partial_x^2+T^-2 L_nu,rho. Its two summands commute; joint spectral
calculus bounds its positive order-r norm by T^-r times that for
1-partial_x^2+L_nu,rho, for T<=1. Uniform interior elliptic equivalence between the
scalar graph norm and ordinary Sobolev norms after this rescaling
requires only the stated 5+sigma front regularity.

Near zero, dyadic annuli give the c_0 and c_1 boundary powers
gamma+1/2 and gamma-1/2. Their graph-norm annular factors are both
rho^(gamma-3-sigma), up to finitely many logarithms. The annular sum
converges with the strict margin assumed above. This uses compact
annular integer graph estimates and interpolation, retaining all
cutoff derivatives. Six conormal orders suffice for these scalar rows.
The w_z rows lose at most T^(2+sigma), the w_i rows at most
T^(1+sigma), relative to T^a. They therefore obey the weaker common
upper bound FP7. The tensor velocity's negative-order norm can simply
be bounded by its L2 norm, at worst T^(a-2); no false negative-order
homogeneous scaling rule is required.

Thus FP6 is integrable in the source norm whenever a>2+sigma.
If gamma=3+delta with delta=sqrt(5)-2, every 0<sigma<delta is
admitted. Logarithmic factors do not remove that strict margin.

## FP4. Consequence for a finite descendant construction

For q_N from TC2, the EXACT residual TC3 has corner homogeneities
a=N+2 and N+3. A boundary repair may introduce finitely many terms
of higher degree, with finitely many higher derivatives of U. If its
profiles meet FP3, their contribution is bounded by

```text
C T^(N-1-sigma) sum_j ||U^(j)||_H6.                  (FP8)
```

The displayed finite sum includes every derivative actually appearing
in the repair; no arbitrary source-independent derivative budget is
substituted for it. The region z>2T is handled separately by the
analytic r=T/z expansion on a fixed pre-front interval. On annuli
z~h>=T its leading graph factor is h^(N-1-sigma); the sum is uniformly
bounded for N>1+sigma. A fixed upper radial cutoff contributes a
smooth forcing if its transition lies beyond T0. Hence the combined
bound is C(1+T^(N-1-sigma)), integrable for the proposed N=10.

This conditional implication is useful because the candidate residual's
lowest fractional front power is11/2. Such a piece, with matched
analytic jets and finitely many logarithms, belongs locally to H^s
for s<6 and therefore meets the required 5+sigma bound. The finite
profile existence, reflecting continuation and matching of analytic
jets are substantive hypotheses, not consequences of power counting.
The independent front review examines them; the boundary review
examines the required removal of all powers up to3.

Actual initial jets must still match the full prepared source. Higher
descendant values n>=2 start at z^5, but the n=2 velocity starts at
z^4 and can contain the independent u_yy datum. It cannot be erased
by choosing zero higher profile jets. The a,c,gamma and trace/source
families must also be retained. FP5--FP8 do not by themselves establish
the full physical cap or the original entropy contribution.
