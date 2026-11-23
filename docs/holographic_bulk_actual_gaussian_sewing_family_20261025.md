# Actual source: continuum Gaussian family underlying the scalar sewing

2026-10-25, interval9. Parent construction for independent challenge.
This supplies the fixed-background continuum meaning of the conditional
Gaussian family in the sewing calculation. It does not construct a
gravitational right algebra or compute a missing order-G matter entropy.
The original ell=.16, radial epsilon=.04, R=.4, normalizable scalar,
positive ket weights and their matched reflected bra are fixed.

## 1. A trace-class covariance on the ACTUAL source space

On Euclidean H3 let K0=-Box-3/4 with its original normalizable domain,
and G=K0^-1. Its quadratic form has K0>=1/4. For compact tests this
follows directly by writing phi=z u:

```text
integral_H3 |grad phi|^2-integral_H3 |phi|^2
 =integral_(z>0) dz d2X z |partial u|^2 >=0.
```

Closure gives the same bound. This is the scalar covariance operator,
not the indefinite metric inverse.

The unchanged normal/geodesic source at this background has row

```text
s_c(z,X)=N z^(5/2) tau(z) f_c(X),
tau=-w', N=sqrt(2pi), supp tau subset [0,R],
f_c=chi_bank H_ell(X-c).
```

Its rewrite from the derivative row retains the previously established
normal covariance contact. C0_cc remains its fixed ORIGINAL covariance;
no metric-dependent normal-ordering replacement is made.

Let H_J=L2(dJ(c)), using the original positive full ket-plus-bra measure,
and L:L2(H3)->H_J be (L phi)(c)=<s_c,phi>_H3. The Gaussian normalization
H_ell(X)=exp(-|X|^2/(2ell^2))/(2pi ell^2) gives

```text
||s_c||^2=N^2 integral_0^R z^2 tau(z)^2 dz integral d2X |f_c|^2,
||L||_HS^2=integral dJ(c)||s_c||^2
 <= M_J/(2ell^2) integral_0^R z^2 tau(z)^2 dz <infinity,
M_J=integral dJ(c).
```

The cap mask has magnitude at most one. The same estimate works for
the saved positive quadrature weights. Thus

```text
C=L G L^* >=0, C trace class,
Tr C<=4||L||_HS^2
 <= (2 M_J/ell^2) integral_0^R z^2 tau(z)^2 dz=:B_J.      (G1)
```

There is no inference from two sampled source modes, and no source
integral is evaluated numerically here. B_J is a finite, explicit
bound determined by the existing source. The covariance C(c,d) is the
original Euclidean <O_c O_d>, represented on H_J; J is not inserted a
second time into its kernel. Real rows and weights define the positive
Euclidean statement. Complex real-time contour matrices require their
separate continuation and are not asserted positive.

## 2. Exact normalized Gaussian response at fixed background

The source-space random variable O=L phi is a centered Gaussian
H_J-valued variable with covariance C. Trace class makes ||O||^2 finite
almost surely. For Q_J=(||O||^2-Cref)/sqrt(2),
Cref=integral dJ C0_cc=Tr C at the original background,

```text
Z(lambda)/Z(0)=E exp(-lambda Q_J)
 =exp(lambda Cref/sqrt(2))
                         det_F(I+sqrt(2)lambda C)^(-1/2). (G2)
```

This is a Fredholm determinant on SOURCE space, not a thermal trace on
an infinite wedge. It exists for real lambda with
I+sqrt(2)lambda C>0; in particular the conservative neighborhood
|lambda|<1/(4sqrt(2) B_J) is sufficient when B_J>0.

The full Euclidean covariance is exactly

```text
G_lambda=G-sqrt(2)lambda G L^*
                  (I+sqrt(2)lambda C)^-1 L G,           (G3)
G'_0=-sqrt(2) G L^* L G,
G''_0=4 G L^* C L G.
```

These are bounded-operator identities for the covariance, with smooth
gapped prepared kernels when evaluated at the original initial slice.
Both original source labels occur at second order through C; this is
the two insertions of the original Q_J, not a changed b,c vertex.
The first logarithmic partition derivative is zero with the fixed
reference, and

```text
(log Z)''_0=Tr(C^2).                                    (G4)
```

No physical entropy or BKM value is identified with this Euclidean
variance. In particular the noncommuting reduced-state tangent form
is not generally Tr(C^2).

## 3. The matched ket and bra prepare a genuine scalar state family

Split J into the original ket support y<=-d and its reflected bra,
d=tanh(.25)/2. Set
F_lambda=exp[-lambda Q_J,ket] as a functional of the negative-time
Euclidean scalar field. The covariance of the actual minimal scalar
is the flat Dirichlet massless covariance multiplied by sqrt(zz');
its positive-frequency half-space representation is reflection positive
under y->-y. The prefactors preserve that reflection property.

The same trace-class bound applies to C_ket. For the conservative
lambda neighborhood in section2, F_lambda lies in Euclidean L2,
because its squared norm has determinant I+2sqrt(2)lambda C_ket>0.
Its derivatives have finite norms by the same Gaussian exponential
moment bound on a smaller closed neighborhood. The reflection-positive
map to the free scalar vacuum Hilbert space is norm-continuous by
Cauchy--Schwarz. Therefore

```text
|Psi_lambda>=F_lambda|vacuum>_Euclidean preparation,
||Psi_lambda||^2=E[(Theta F_lambda)F_lambda]
              =Z_full(lambda)/Z_full(0) >0              (G5)
```

defines an analytic unnormalized vector near zero and a smooth
normalized real-lambda state. The notation in G5 denotes preparation,
not multiplication by an equal-time operator. The full source in G2
already includes both reflected banks; no extra factor two is inserted.

Restriction of this vector state to the existing FREE SCALAR right
algebra is a normal twice differentiable state functional. Thus its
second state derivative exists at these fixed preparation regulators;
a finite density kernel is only a representation at a further finite
cutoff. This does not turn a continuum wedge algebra into a typeI factor.
The previously proved BKM tangent domain at lambda=0 remains a separate
result. G5 does not prove a uniform BKM bound at nonzero lambda.

This is a Gaussian global preparation. It does not equate that state
with the original primary excitation or its affine mixture. Their
different excitation content and second state derivatives remain in
the [original state dictionary](holographic_bulk_state_argument_20261001.md).
The finite trace-convention argument likewise retains that curvature.

## 4. What this permits in the actual sewing calculation

At a finite scalar cut the all-center conditional update is the
Woodbury/Schur family derived in the
[conditional response review](holographic_bulk_conditional_sewing_response_review_20261025.md).
For the positive Euclidean problem its conditional covariance on
source space satisfies 0<=C_D<=C, since conditioning subtracts a
positive covariance. It is trace class as well. This supplies the
Fredholm determinant for the conditional interior normalization and
the operator inverse in the source-conditioned Schur update, provided
the cut and conditional field realization are those of the SAME
Gaussian field. It does not define arbitrary pointwise retained
boundary fields without a trace/smearing prescription.

The explicit source-conditioned kernel can consequently be differentiated
in lambda; its acceleration is not silently set to zero. Metric
derivatives still require the original row, action, reference, basis
and gluing variations together. The fixed-background determinant
does not by itself prove the needed metric Hessian, its gravitational
renormalization, or an analytic continuation of every separately
ordered contour contribution. In particular it does not supply the
physical gravitational I_Gamma from scalar conditioning alone.

No regulator is removed, no scalar mass is changed, and no fitted
coefficient is introduced. The source norm B_J may grow when ell or
the radial regulators are removed; no uniform nonzero lambda interval
is asserted in that different limit. This is a continuum source-space
completion of the scalar sewing family at the original fixed source,
not a new numerical programme.

Status: parent analytic candidate, pending independent domain challenge.
