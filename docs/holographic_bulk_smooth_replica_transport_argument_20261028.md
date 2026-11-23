# Exact smooth-replica scalar source transport

2026-10-28. Parent derivation, awaiting independent challenge. This
completes the fixed-PHYSICAL-coordinate-density scalar kernel route
proposed in the earlier candidate. The original metric-dependent
geodesic source has an additional variation; a separate review examines it.
No gravitational cut, selected E/L value or full entropy is asserted.

## ST3. Exact finite-n source map

Use RS5--6's transported GLOBAL scalar domain and noncompact u. At the
reference point rho=coth(v), N=csch(v), dmu3=dtheta cosh(v)dvdu.
The smooth replica isometry sends

```text
F_n(theta,v,u)=(theta/n, arccoth(n coth(v)), u/n),
E_n(v)=[n^2 cosh(v)^2-sinh(v)^2]^(1/2),
sinh(v_n)=sinh(v)/E_n, cosh(v_n)=n cosh(v)/E_n,
dmu3(F_n X)=E_n^-3 dmu3(X), N(F_n X)/N(X)=E_n.        (ST3)
```

First restrict n to a fixed neighborhood of1 for which n>tanh(V)
on the original closed support0<=v<=V. Shrink it further so the
original theta gap stays positive under theta/n. All images then lie
in one slightly larger closed spatial rectangle and angular interval.
This restriction is possible because V is finite. It is not a change
to the physical RT boundary or an additional reflecting wall.

Write the original source row O=int s phi dmu3=int Q U dmu3, where
phi=N^-1/2 U and Q=N^-1/2 s. If s is fixed as a COORDINATE DENSITY
relative to the reference dmu3, the scalar covariance pullback
G_n=F_n^*G_1 can be evaluated with the original n=1 optical covariance
and the exactly transported source

```text
(T_n Q)(F_n X)=E_n(X)^(5/2) Q(X).                   (ST4)
```

Indeed phi(F_n X)=N(X)^(-1/2)E_n^(-1/2)U(F_n X),
while the integration-variable change contributes E_n^3. The exponent
5/2 is their sum, not an assumed primary conformal weight. If the
original coordinate density s_n varies, ST4 acts on Q_n=N^-1/2 s_n
as well. Volume/measure transport already contained in s_n is not
added a second time. Both ends of each original source pair transform.

For local trajectories F_m F_n=F_mn. At n=1 its generator is
V=-sinh(v)cosh(v)partial_v-theta partial_theta-u partial_u. Directly,

```text
div_mu3 V=-3cosh(v)^2, V(log N)=cosh(v)^2,
A Q=partial_n T_nQ|1=-V(Q)+(5/2)cosh(v)^2 Q.          (ST5)
```

These identities retain the ORIGINAL unwrapped angular branch. An
image may cross theta=pi without crossing the period seam. Reflected
source labels are transported as given; they are not re-paired or
individually wrapped onto a new circle.

## ST4. The actual source is in the required H1 domain

Let F_c=tau(z)f_c(x,y), tau=-w', and
P=(a^2-x^2-y^2-z^2)^2+4a^2y^2. The original source is
Q_c=sqrt(2pi)(2a)^(-5/2)P^(5/4)F_c. CS1--2 already control its
angularly integrated spatial H1 norm. The missing angular derivative
is explicit. With the original Euclidean angular Killing vector

```text
K=(xy/a)partial_x+(a^2+y^2-x^2-z^2)/(2a)partial_y
                                      +(zy/a)partial_z,
K(P)=2yP/a,
int dmu3 |partial_theta Q_c|^2
 =pi/(2a^2) int dx dy dz P |K(F_c)+(5y/(2a))F_c|^2.   (ST6)
```

Every coefficient is polynomial in the original coordinates. The
Gaussian, compact radial support, bounded cap derivatives and C2
weight make the right side finite, uniformly over the original
compact centers. Only one weak derivative of tau is required. At
radial joins no distributional first derivative is introduced. The
coordinate-infinity seam is controlled by the same Gaussian decay;
the original source is zero near theta=0 and2pi.

Thus Q_c is H1 on the three-dimensional optical half-space with
angle support in the declared interval. No zero boundary trace is
imposed at v=0. A bounded even extension is available there for the
SOURCE; its use is unrelated to the odd Dirichlet FIELD realization.

## ST5. Strong first derivative and covariance form

On the common enlarged support E_n and the map derivatives are bounded
above and away from zero. In particular

```text
||T_n Q||_L2(dmu3)^2=int dmu3 E_n^2 |Q|^2.            (ST7)
```

The corresponding H1 norm is also uniformly bounded by the ordinary
chain rule. For smooth sources differentiate ST4, then integrate in
n to get ||(T_n-I)Q/(n-1)||_2<=C||Q||_H1. Approximate the actual Q in
H1 by smooth even extensions at v=0 with the same outer/angle support.
Uniform operator bounds and the smooth-source derivative yield

```text
||(T_n Q-Q)/(n-1)-A Q||_2 ->0 as n->1.                (ST8)
```

One may equivalently extend the smooth vector field outside the fixed
support neighborhood to a bounded flow; all actual trajectories and
the source map there are unchanged. Since V^v=O(v), this flow preserves
the half-space. It does not impose an artificial boundary condition.
Only strong first differentiability is proved, not an O((n-1)^2)
remainder: Q has only the first weak derivatives established above.

Let B be the original scalar covariance bilinear form at period beta.
Its high-frequency multiplier C_1(p,|theta-theta'|) is uniformly bounded
for p>=1, even at coincident angles. On the common closed spatial
rectangle, the low-frequency p^-2 bound is compensated by the O(p^2)
Dirichlet spectral kernel. Schur's estimate there and angular
Cauchy--Schwarz imply

```text
|B(Q,R)|<=C ||Q||_L2(dmu3) ||R||_L2(dmu3).            (ST9)
```

This is a local source-form estimate, not a global inverse-h-squared
operator claim. With the same transported scalar domain, the fixed-s
covariance is exactly B(T_n Q_c,T_n Q_d). Consequently

```text
partial_n C_cd(n)|1=B(AQ_c,Q_d)+B(Q_c,AQ_d).          (ST10)
```

This carries the combined smooth geometry and period variation into
the original scalar source class. Center integration and differences
are continuous in the established H1/L2 bounds. There is no need to
add the isolated fixed-background period term S2 to ST10.

The finite-n change of variables derives ST10 without assuming an
unregulated integration-by-parts flux vanishes. On smooth regulated
tests, the equivalent formal adjoint has no angle/outer flux by the
source support, and the v=0 factor V^v Q U vanishes. ST8--9 then give
the source-form continuation. This statement does not remove RS7's
seam jump from the full replica action, gravity or surface ledger.

## ST6. Actual source variation and physical scope

For a differentiable actual coordinate-density family s_n, set
dot Q_source=N^-1/2 dot s. If this derivative is controlled in the
same L2 source topology, replace AQ by AQ+dot Q_source in ST10.
The original geodesic prescription determines dot s, and cannot be
set to zero merely because the reference metrics are isometric.
The independently assigned geodesic-transport calculation tests an
explicit way to combine these variations before any entropy claim.

The fixed C0 is not reset to C_n. The source expectation derivative
is the derivative of its original covariance divided by sqrt(2).
This is a scalar preparation input; normalized metric responses,
the full graviton kernel, ordered E/L extraction, surface/current,
matter, counterterm and renormalization requirements remain open.
