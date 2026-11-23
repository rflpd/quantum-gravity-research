# Copied-cap normalization test for the partial collar logarithm

## Decision and remaining qualification

Copying the existing regulated preparation onto each sewn sheet makes the
designated source-only radial logarithm additive: K_n=n*K_1 at positive
integer n. This is not obtained by redefining the heat operator on the
branched surface. A common scalar factor cancels from the normalized
density operator before any replica continuation, but that conclusion
requires the residue to be independent of its open-kernel arguments.
The restricted smooth-join argument below addresses this at the free-scalar,
stationary-gravity order in question; it is not a full gravitational
functional-integral or replica-continuation theorem.

Previous turn made progress by computing the partial action residue and
preserving a failed numerical method. This turn classifies its copied-cap
normalization, not a new entropy coefficient. The original goal stays ACTIVE.

## The regulator being replicated

Each prepared ket and bra already contains the operator
S=chi*H_plane*J*H_plane*chi at fixed ell. On each sheet, copy this operator,
including its fixed plane-defined profile, onto its preparation cap.
The cap filters vanish on |y|<=d/2, while sewing and branch points lie
on y=0. The supports therefore remain disjoint as subsets of the sewn
manifold. Equal projected coordinates on different sheets are not the
same point. The heat kernel itself has tails, but its filtered legs do
not reach the sewing surface.

Replacing H_plane by H_replica would be a different regulator-dependent
preparation. No equality between the two at fixed ell is asserted. Nor
is a geometry-following covariance reference subtraction being adopted.

With a labeling sheet and cap, put A_a=integral J_a*f_a^2. Disjointness gives
A_a*A_b=0 for a!=b, so

    integral_Mn (sum_a A_a)^2=sum_a integral A_a^2
                            =n*integral_M1 A^2,
    K_n=4*pi^3*G*integral_Mn A^2=n*K_1.

K_1 already includes both ket and bra; no further factor2 appears.
The leading radial leg coefficient is prescribed by its boundary source.
A leg sourced on another sheet has zero such coefficient locally, though
its normalizable response can be nonzero. Smooth replica-background
corrections g-g0=O(z^2) away from the branch do not alter the q1^2/z residue.
This statement identifies only the previously computed partial logarithm.

## Open-kernel universality in a restricted domain

Consider smooth fixed scalar join data on the half-AdS region y<0 with
conformal Dirichlet data fixed. For m^2=-3/4, phi=sqrt(z)*psi converts the
free scalar equation to the flat harmonic equation. A Dirichlet time join
changes its Green function by the reflected image at y=0. For a ket cap leg,

    L_join[f_-]=sqrt(2*pi*z)*(P_z*f_- - P_z*f_reflected),
    P_z(X)=z/(2*pi*(z^2+|X|^2)^(3/2)).

The reflected profile is supported at y>=d/2, a positive distance from
the original cap. There P_z*f_reflected=O(z), with the fixed spatial
derivatives needed in the stress. Hence the leg has

    L_join=sqrt(2*pi*z)*f_-+O(z^(3/2)).

The conditional classical scalar mean has zero conformal source, and is
O(z^(3/2)) on the cap for smooth controlled join data. An order-source
change of that mean can have an O(sqrt(z)) piece; its cross term with
the unperturbed mean contributes O(1) stress, not the1/z residue.

For a general leg phi=sqrt(z)*a(X)+z^(3/2)*b(X), direct minimal-stress
expansion gives

    lim_(z->0) z*Tzz=a^2/2,
    lim_(z->0) z*Tij=delta_ij*a^2/4,
    lim_(z->0) z*Tzi=0.

These are single classical-leg bilinears before the actual covariance
weight and normalization; they do not replace the quantum stress by a
coherent field. The subleading b, including the reflected join response,
does not change this residue. Including the original -sqrt(2) covariance
weight reproduces the earlier q1=C*A*I.

For the gravitational step fix radial gauge in a conformal-boundary cap
collar, as in the declared candidate. The full constrained equations include
q''-q'/z=S. The indicial operator on z^r is r*(r-2)*z^(r-2), with roots0,2,
NOT1. A change of smooth join data is free of a CHANGE in the leading1/z
source; it is not necessarily source-free at subleading orders. With
delta S=O(1), this equation and fixed delta q0=0 give
delta q=O(z^2*log z), since (z^2*log z/2)''-(z^2*log z/2)'/z=1.
Equivalently, comparing1/z coefficients enforces delta q1=0. The radial
constraints remain required for the full solution and impose additional
conditions on the subleading coefficients; they do not supply a missing
homogeneous z mode. This is a local fixed-gauge statement, not a new
global admissible-gauge theorem. Subleading O(z^2), or O(z^2*log z), responses
produce integrable cross terms with z*q1 in this radial action. Thus
within this smooth fixed-data perturbative sector the designated residue
is independent of join data. This is not a proof of uniform bounds for
arbitrary rough kernel arguments or unrestricted metric integration.
Non-normalizable boundary variations, other interaction diagrams and
boundary reference/contact terms are not covered by this argument.
The square of the source-induced conditional mean may itself supply1/z
stress at SECOND source order. That is outside the first-order stress
used here; it does not change this partial G*lambda^2 residue quadratic
in q1 at FIRST source order. No conclusion about its other contributions
is inferred.

## What normalization does and does not prove

If the effective open kernel at the retained order has the decomposition

    R_epsilon=exp(-K_1*log(w/epsilon))*R_rest,

with this prefactor independent of its remaining arguments, then exactly

    rho_epsilon=R_rest/Tr(R_rest).

This cancellation occurs before taking powers, so it also holds for real
n where the operator traces exist. Finite-dimensional positive-matrix
checks illustrate this algebra, not the existence of continuum traces.
No extrapolation from integer values of n is needed for a common scalar.

Integer additivity by itself would be insufficient: adding alpha*sin(pi*(n-1))
to n*K_1 leaves every integer value unchanged but changes the derivative
at1 by pi*alpha. The tests retain this counterexample. They also show that
an operator-valued factor changes normalized probabilities and cannot be
discarded like a scalar.

If the external boundary metric is itself integrated over, K[g0,J] can
reweight geometries and cannot be pulled out merely because J is fixed.
The present test holds g0 fixed on the copied caps. Metric variation of
the action can still carry contact responses; declaring this one scalar
residue harmless for a normalized fixed-boundary kernel does not remove
its entry from the gravitational action ledger.

## Evidence

Script: scripts/holographic_bulk_cap_log_replica.py.
Protocol: holographic_bulk_cap_log_replica_protocol_20261014.md.
Main test: tests/test_holographic_bulk_cap_log_replica.py.
Five exact algebra gates and the focused test pass. Supplemental tests in
test_holographic_bulk_cap_log_kernel.py check the subleading-stress and
conditional-mean power counting separately from the frozen main report.
These do not constitute a full replicated bulk solution or an entropy
calculation, and no original divergent-action report is overwritten.
Main report: data/derived/holographic-bulk-cap-log-replica-v1/report.json.
SHA256: 4762c14fb53a953d85eced23b2e157c91c472556a83f87c7b3b4a8b565ef2d1d.
Full main replay with five immediate hashes passes.

Confucius (01a13a27-ad6f-7322-849f-aa7eaf5a7ed7) first rejected
inferring kernel universality from the single stationary result alone.
It then accepted the restricted half-AdS scalar argument subject to an
explicit gravitational indicial check; that check is displayed and tested
above. It required the distinction between absent leading source change
and a fully source-free difference. This is internal analytic review,
not external peer review or a full entropy calculation.
Eight log-pattern tests pass, including the three kernel-residue tests.
Kernel-test SHA256: 9ee94e59b9daff2123529e52351f42b9ac33223c699facd9c5e8830ead99fb1c.
Reviewer closed; all owned production, replay and test jobs are terminal.
No full-project green test claim is made.

Next verify the complete source/contact/reference functional on this
open-kernel domain and the prepared gravitational time-join data. The
finite action and modular/QES surface contribution are not eliminated by
this leading-log cancellation test. Missing matter and the unfitted full
entropy sum remain open; no finite part has been adjusted to the target.
