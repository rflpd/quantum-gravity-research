# Radial action selects a nonzero effective wall datum

## Decision and limits

Integrating out the radial collar gives an affine relation between its
upper induced metric and radial derivative. With fixed conformal metric,
the limit is not zero Dirichlet data at a finite numerical wall. Combining
this relation with the full radial constraints reproduces the actual
conformal candidate's wall tensor, without an entropy fit.

This derives the radial variational boundary relation from the declared
action and smooth canonical forcing. It is not a completed derivation of
the preparation's full gravitational wavefunctional, normal contacts,
time-join data or global vacuum selection. The explicit reference and
replica variations remain in the ledger. Previous turn made progress by
establishing charge transfer; this turn moves to the action/collar question.

## Collar stationary action

Use the already derived EH/GHY Hessian and canonical source pairing, with
C(v,q)=tr(v)*tr(q)-tr(v*q), and
S=16*pi*G*(I*tr(T)-T). In two tangential dimensions C(v,S)=16*pi*G*v:T.
The source-linear quadratic radial action on epsilon<=z<=w is

    I[q]=-1/(64*pi*G)*integral dz/z
            [C(q',q')+2*C(q,S)].

This is the canonical bulk part, with scalar interface endpoints accounted
for separately below. The tangential curvature variation vanishes only
with the same tangential-edge assumptions as the original Hessian argument.
No nonconstant source-weighted topological term is discarded here.
Stationarity with endpoints fixed gives q''-q'/z=S.

Let R solve that forced equation, q(epsilon)=a and q(w)=b. Then

    q(z)=a+R(z)-R(epsilon)+(z^2-epsilon^2)*B,
    B=[b-a-R(w)+R(epsilon)]/(w^2-epsilon^2),
    q'(w)=2*w/(w^2-epsilon^2)*(b-a)
           +R'(w)-2*w/(w^2-epsilon^2)*(R(w)-R(epsilon)).

The on-shell derivative at the upper boundary is

    delta_b I=-C(delta b,q'(w))/(32*pi*G*w).

Thus the displayed slope is the affine Dirichlet-to-Neumann relation of
this radial action, not a slope chosen by imposing a charge target.
This action is indefinite in metric components; the operation is stationary
elimination, not a positive-definite minimization or a path-integral theorem.

Important endpoint convention: this is the REDUCED radial action. The
unreduced EH/GHY collar has an upper area endpoint
sqrt(det M(w))/(8*pi*G*w^2), which the earlier fixed-upper-boundary argument
could omit. It cannot be omitted when b varies. Its mixed metric variation
is [tr(q)*tr(v)/4-tr(q*v)/2]/(8*pi*G*w^2). The adjacent exterior has the
opposite endpoint. They cancel as complete functionals at a shared metric.
Equivalently one uses the reduced actions on both sides from the outset.
These are alternative bookkeeping conventions, not additive corrections
or new physical counterterms at the interface.

At fixed positive heat regulator R is differentiable at zero. For a=0,
or for a=O(epsilon) with the same fixed conformal limit, the wall relation
as epsilon->0 becomes

    q'(w)=2*b/w+K_w,
    K_w=R'(w)-2*(R(w)-R(0))/w.

The derivative relation can converge even when the on-shell action needs
source-local subtractions. In particular the actual q1*z term produces
logarithmic radial integrals; this calculation does not declare the full
unsubtracted collar action finite or supply its renormalized finite part.
For S=D/z+O(1), the reduced stationary action contains
C(D,D)*log(w/epsilon)/(64*pi*G), with tangential integration understood,
up to finite terms under the stated controlled boundary data. At fixed
source this coefficient is independent of b; it explains why the derivative
can converge without the action value converging.

## Actual wall constraints

At p>0, in the P-adapted frame, the full canonical constraints are

    -i*p*q'_TT=16*pi*G*TzL,
     i*p*q'_LT=16*pi*G*TzT,
     tr(q')/w+p^2*b_TT=-16*pi*G*Tzz.

Together with q'=2*b/w+K_w they determine the three components of b:
the two mixed constraints fix b_TT and b_LT, then the normal constraint
fixes b_LL. Equivalently, since R satisfies the full sourced constraints,
the homogeneous coefficients obey C2_TT=C2_LT=0 and
2*C2_LL+p^2*C0_TT=0. The collar relation fixes C0=-R(0), hence

    b=w^2*C2-R(0)+R(w), C2_LL=p^2*R_TT(0)/2.

These are the existing conformal candidate's coefficients. The inference
is restricted to the ordinary nonzero-momentum radial class. It does not
discard independent distributional zero modes or fix a global action domain.
The numerical actual-mode check confirms this relation; it is not an
independent measurement of the full quantum boundary functional.

## Scalar interface term and no double counting

For phi=sqrt(z)*psi, the existing radial scalar-action variation gives

    delta Sm=-integral dz d^2X v:T/(2*z)
              -[tr(v)*psi^2/(8*z)]_lower^upper.

For the smooth state difference, take the corresponding covariance in
psi^2. At the artificial collar/exterior interface the collar contributes
-tr(delta b)*delta<psi^2(w)>/(8*w), while the exterior contributes the
same expression with the opposite sign. They cancel when the same scalar
covariance and regulator are used on both sides. The gravitational endpoint
momenta likewise match with opposite outward signs.

One must not append independent copies of a scalar counterterm at the
artificial wall and call the resulting difference a new physical source.
The common interface cancellation leaves explicit physical-boundary and
upper-end terms intact. It concerns the smooth canonical pairing only;
radial coincidence contacts and source normal-momentum transport are not
proved canceled by this argument.

Alternatively the unreduced scalar collar retains the upper endpoint
+sqrt(det M)*<psi^2>/(4*w). Its explicit metric variation at fixed scalar
covariance cancels the negative integration-by-parts endpoint above.
The exterior carries the opposite full endpoint functional; their sum
and variations cancel even when the matched covariance varies. One must
choose reduced or unreduced accounting consistently, not add both.

For radial probes fixing the actual induced boundary metric, the induced
heat kernel, scalar source and declared reference are held fixed. That
restricted explicit variation vanishes as in the original Hessian note.
It does not justify dropping their variations under lapse, normal
displacement, replica, or boundary-clock changes.

## Independent checks

The script integrates I[q] directly with a fixed1/z plus nonconstant matrix
force and nonzero endpoint values. It varies b in trace, traceless and
shear directions, holding the source fixed, then compares central action
differences with the predicted canonical boundary derivative. These are
action tests, not Einstein residuals. The synthetic matrix forcing is not
claimed to represent a separately conserved physical scalar source.

At epsilon=.02,.01 and Gauss orders64,96, the largest relative derivative
error is2.906e-12. Three actual finite-heat source modes at P=(1,.7)
obey the collar relation with largest relative error1.466e-16. Both frozen
production gates and three focused tests pass. No scientific threshold was
changed and no entropy coefficient was fitted.

Script: scripts/holographic_bulk_cap_collar.py.
Tests: tests/test_holographic_bulk_cap_collar.py.
Protocol: holographic_bulk_cap_collar_protocol_20261014.md.
Report: data/derived/holographic-bulk-cap-collar-v1/report.json.
SHA256: 842f5e91d3392e3686b7bfd90a5db05979e49ad218cbbed1e9c65b06d8bc4877.
Full replay passes with six immediate input hashes. The supplemental
test_holographic_bulk_cap_collar_endpoints.py checks the area Hessian and
full-functional interface cancellation separately from the frozen report.

Kierkegaard (01a13a1f-7027-75a1-af30-b890290baac9) confirmed the sign,
DtN relation and constrained uniqueness, but required the explicit moving
interface accounting above and the distinction between finite derivative
and divergent action. Those qualifications were added, not fitted away.
The reviewer stressed that the constraints, not the radial action alone,
select b. Read-only internal analytic review, not external peer review.
All five collar-pattern tests pass. Reviewer closed; production, replay
and test processes terminal. No full-project green test claim is made.

Next test the remaining physical-boundary normal/contact/reference
variation in one common regulator, and match the prepared time-join data.
The radial relation alone does not complete state selection or license
using the selected modular contour. Actual QES, missing matter and the
unfitted full entropy sum remain open. Goal ACTIVE.
