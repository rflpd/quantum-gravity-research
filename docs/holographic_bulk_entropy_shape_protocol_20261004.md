# Leading Matter Entropy Shape Response

October 4, 2026. Prospective protocol after the verified two-charge gauge
balance. The previous turn made progress and changed the next action.
No old frozen files are modified. The full reconstruction goal is intact.

## Observable and Scope

Use the same normalized, gapped compact-source tangent of the minimally
coupled real scalar, Delta=3/2 and mass squared=-3/4. Calculate only the
coefficient linear in preparation strength and leading G^0 of the vacuum-
subtracted matter entropy shape response. This is the term which, when
multiplied by the O(G) vector V, could account for the retained O(G)
second surface charge. It is not the full quadratic-state order-G entropy.

Fix p=x+t, m=x-t, g_pm=1/2, xi=2pi(p partial_p-m partial_m), positive
Y measure on X. For the actual ball a=tan(pi/8), test the candidate
s_p=s_m=-2pi integral_0^infinity T_vv dv on the respective horizons.
The physical justification, regulator/contact qualification and both
signs must be independently reviewed, not inferred from a QES target.

## Independent Matter Construction

Construct T_vv=2 Re sum_ordered K_ab (partial_v u_a)(partial_v u_b)
from canonical global Jacobi modes and the existing compact-source
Laplace moments. Include every angular pair and both ket and bra.
No H[F] input generates this stress. On the future horizon, let

```text
U=cosh(Y)(1+a^2)/(2a)+v(1-a^2)/(4a), W=v/2,
Z=cosh(Y)(1-a^2)/(2a)+v(1+a^2)/(4a), X=sinh(Y),
R=sqrt(X^2+Z^2), T=atan2(W,U), phi=atan2(X,Z).
```

The past horizon has W=-v/2. Differentiate this coordinate map and check
that its tangent is null. Global times extend beyond the old time-collar
test; evaluate canonical mode phases explicitly in a new helper rather
than changing the frozen collar-limited code or choosing a scalar branch.

At Y=0,.4,.9,2 and v=0,.5,2,10 compare the independent null stress with
the source-integrated kernel derivative. Use shell16,24,32 and source
moments64/96, requiring final local stress and shell agreement below1e-7
with a1e-12 norm floor. Integrate horizons using v=2cosh(Y)u/(1-u),
u in(0,1), quadrature64/128/192. Require final relative flux change below
1e-6, source-moment change below1e-7, and agreement with k F_p/(8G)
below1e-6. Retain missing-bra and missing-angular-pair negative controls.

## Independent Entropy Derivative

For nearby boundary balls, keep the physical global state fixed. The
vacuum AdS wedge modular generator on t_P=0 is
xi^t=pi(a^2-x^2-z^2)/a. By the leading state first law, the derivative
of the matter entropy with respect to radius is the derivative of its
vacuum modular energy:

```text
d(delta S_bulk)/da
 = pi integral_(x^2+z^2<a^2,z>0) dx dz/z
       [1+(x^2+z^2)/a^2] delta T_tt.
```

The moving-boundary term vanishes because xi=0 on the hemisphere, subject
to actual normalizable endpoint control. Compute this using the existing
canonical pair stress at global time0, transformed by
T_tt,P=4 T_TT,global/(1+x^2+z^2)^2. Separately compare the horizon response
integrated with the radius-displacement profile delta p=delta m=
-cosh(Y)delta a/a. This tests a true entropy derivative without imposing
extremality or assuming the arbitrary-profile shape formula.

Use spatial radial/angular quadratures(32,48),(48,64),(64,96) with shell
24/32 control and source64/96. Use transverse integral cutoffs6/8/10,
orders64/96/128, with analytic decay examined independently. Require
spatial and transverse refinements below1e-6 and the two entropy derivative
representations to agree below1e-5. Also check a central finite difference
of the modular energy at step1e-3 and5e-4, without fitting coefficients.

If numerical gates fail, preserve the report and diagnose the failed
representation before creating a repair. Independent jobs may use up to
28workers with BLAS1; reviewer maximum4. Preserve receipts and replay.

## Decision

A leading shape match qualifies the leading displacement/second-charge
interpretation only. It does not establish that the charge cancels in
the full matter/surface form. A failed curved-space/contact qualification
must remain explicit even if the radius-family numerical test passes.
Continue to require the original unprojected contour, interacting state
dictionary, renormalization ledger, physical selected contribution and
unfitted complete bulk sum.
