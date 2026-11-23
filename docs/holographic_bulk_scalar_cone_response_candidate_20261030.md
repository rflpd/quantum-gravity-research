# Fixed-background scalar cone: controlled replica-kernel variation

2026-10-30. Parent candidate for independent challenge. This is the
minimal scalar's fixed-background conical route, not the smooth
gravitational replica saddle, a replacement source, or a computed entropy.
The original source rows and their replica transport remain required.

## FC1. A common Friedrichs form with a uniform mass gap

For r>0, theta of period2pi, ell in R, use the AdS-Rindler cone

 g_n=dr^2+n^2 sinh(r)^2 dtheta^2+cosh(r)^2 d ell^2, n>0.

Here n is replica angle, NOT state coupling. The cone's scalar realization
is the minimal Friedrichs closure from compact smooth tests away from
the axis, retaining the normalizable domain at infinity. There is no
additional tip interaction or reflecting wall. In fixed L2(dV_1), the
unitary half-density conversion is multiplication by sqrt(n), a constant.
The mass is the original m^2=-3/4. Its operator/form is

 K_n=K_1+(n^-2-1)A_theta,
 A_theta=-sinh(r)^-2 partial_theta^2>=0.

The positive angular forms are equivalent for n in any compact subset
of(0,infinity), so they have the SAME Friedrichs form domain. This
does not assert equal operator domains or pointwise tip traces.

Set w=sinh(r)cosh(r) and u=sech(r). Direct differentiation gives

 -[u''+(coth(r)+tanh(r))u']/u=1+sech(r)^2.

The ground-state identity, initially for compact radial tests, is

 int w[|f'|^2-(1+sech(r)^2)|f|^2]dr
       =int w u^2 |partial_r(f/u)|^2dr>=0.

Integrate in(theta,ell), add the nonnegative angular/longitudinal
energies, subtract3/4 times the norm and close the form. Therefore

 K_n>=1/4 for EVERY n>0.

The lower bound uses the prescribed minimal action; a curvature-delta
coupling at the cone tip is not introduced from the conformal mass.
At n=1 its angular form a_theta obeys
 a_theta(f,f)<=q_1(f,f)+(3/4)||f||^2<=4q_1(f,f).

## FC2. Exact inverse response and source bookkeeping

Let G_n=K_n^-1. The bounded positive form operator
 B=K_1^-1/2 A_theta K_1^-1/2 has norm<=4, and

 G_n=K_1^-1/2 [I+(n^-2-1)B]^-1 K_1^-1/2.

This gives norm differentiability near n=1 without differentiating
an unproved n-dependent operator domain. In form notation,

 dot G_1=2 G_1 A_theta G_1.

For REAL fixed source rows s_b,s_c in L2, L_j=G_1 s_j, the inverse-only
covariance derivative is

 dot C_bc|fixed_rows=2<a_theta^1/2 L_b,a_theta^1/2 L_c>.

Here a_theta^1/2 denotes the operator A_theta^1/2; no source averaging
precedes the bilinear. This pairing is finite by the admitted form
domain. For a transported source row s_c(n) the FULL derivative is

 dot C_bc=<dot s_b,G_1 s_c>+<s_b,G_1 dot s_c>
                         +2<A_theta^1/2 L_b,A_theta^1/2 L_c>.

This formula requires the actual row derivative in L2 or its admitted
form dual. The constant half-density conversion, source measure,
original angular word, both endpoints, normal-geodesic definition and
fixed C0 must all be carried through that derivative. An angular
rescaling is not permission to hold a new row fixed.

## FC3. Relation to the live entropy/contact problem

This establishes a possible controlled K_n family for the CANONICAL
free scalar cone. It does not identify the original boundary replica's
smooth saddle or its graviton covariance with this family. Nor does
it equate a fully closed n=1 source covariance with a half-region
entropy response. The original density/word continuation, row derivative
and region-shape derivative must be matched before using dot C in the
entropy. Generic Schur joining alone does not supply those operations.

At a finite Gaussian replica, its linear source coefficient is given
by the normalized source covariance on that SAME replica. No entropy
coefficient is assigned here from this statement or from the frozen
target. The cone form lemma isolates an available kernel derivative;
the original matching and finite contact calculation remain separate.
