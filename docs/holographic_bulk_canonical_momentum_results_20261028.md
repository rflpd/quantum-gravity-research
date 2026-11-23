# Explicit action-momentum kernel checkpoint

2026-10-28. Extends checkpoint465. The previous turn was progress:
moving-source/minimal-action derivatives and the contact diagnostic were
saved and verified. This turn derives the missing explicit momentum
observation rows for the same auxiliary gauge-fixed quadratic action.
The full physical reconstruction goal remains ACTIVE and incomplete.

## Accepted result

Use q=z^2 h in six orthonormal symmetric-tensor slots, with trace vector
t3=(1,1,1,0,0,0). The kinetic matrix and covariant time derivative are

    A=(I-t3 t3^t/2)/(4kappa z),
    D_tau q=partial_tau q+[omega,q],
    omega_z0=1/z, omega_0z=-1/z, M=A D_tau.

Completing the same regulated phase-space Gaussian gives

    <q q>=D, <pi q>=i M D, <q pi>=i D M^t,
    <pi pi>=A delta-M D M^t.

The equal-time contact is fixed by the action. It cannot be deleted or
added a second time after an existing phase-space calculation. D is the
q-frame kernel with consistent source/measure conversion; the trace
direction remains indefinite on the inherited contour. This is not a
positive gravitational probability distribution.

The original EH/GHY plus gauge-fixing momentum differs from this minimal
bulk momentum by an explicit spatial operator C. CM6 gives a local face
functional B_Sigma with interior variational derivative Cq. The resulting
phase momentum is pi_act=pi+iCq. With S=M+C,

    <pi_act q>=i S D,
    <pi_act pi_act>=A delta-S D S^t.

This supplies the formerly symbolic RS9a canonical observation row:
the selected source contraction is +i S D K_E/2, while the configuration
row is +D K_E/2. Original metric slots, half vertices and the distinct
action-source derivative sign are retained.

For the spatial ADM projection, R=P+t2 e00^t and R A R^t=a0 S2,
a0=1/(4kappa z), S2=I-t2 t2^t. The accepted action rows imply R C=L,
so Pi_ADM,L=R pi_act. This is an observable projection, not the canonical
elimination of lapse/shift: it still brackets with q00 in the unreduced
six-slot algebra. The auxiliary ADM contact has the spatial DeWitt form;
its negative trace direction alone is not a physical negative-norm state.

CM7 gives the explicit boundary one-form in delta B_Sigma on a subregion.
It must remain when converting the momentum and transmission data. On
complete compact-tested slices C is formally symmetric and the shift is
canonical; on a region with boundary, deleting this one-form invalidates
that conclusion. The original area/boost corner, ghost, embedding/frame
and outer data are not independently recomputed or replaced by an edge
oscillator.

## Review and controls

The complete parent argument has SHA256
`4a4408295d72423a776a4f6878d350d411f1ff9489fa8b0dcadc5684b6f20c1d`.
The final scoped review has SHA256
`e0c142b3230f95eef80739266d0ab04ad6cce8708873d5875f16be6ec711d3f7`.
It accepts CM1--9, including signs, off-diagonal factors, generating
functional, explicit edge one-form and source half-vertex rows. It does
not claim the physical RT/constraint identification or a new global
Gaussian domain. This is an internal review, not external peer review.

Thirteen exact checks pass: the original coordinate harmonic condition,
ADM/gauge-fixing momenta and six-slot action Hessian enter the independent
action comparison; all six generator variations agree; finite indefinite
Gaussian block inversion reproduces the contact/cross kernels; all four
edge coefficients agree. Some gates are narrow matrix or coefficient
checks. They do not test a continuum quantum state, BRST quotient or
physical entropy. Check script SHA256
`a47b8adc2cebf49f52d379659a318d1ddd4ec9dbd98f874ce50712366fe5d389`.

## Exact remaining work

NEXT: convert CM7 to the actual RT normal/tangent frame and compare its
field-space exterior derivative with the already fixed J6/J10--14
covariant/minimal/ADM face improvements. Combine the same corner once.
Apply the original replica transmission to the full configuration AND
action-momentum tuple, with ghosts, constraints, moving embeddings and
induced sources. Compare the resulting source-saturated reduced kernel
with PC3 of the physical-cut review. Do not infer this equality from a
bare Schur formula, a matching configuration Hessian, or a physical-mode
sum that omits its constraint contacts.

The Gaussian integration cycle and physical observable identification
remain actual hypotheses. Complete-source conservation cannot discard
bank/window defects. Preserve the sourced normal constraint root and the
actual two-angle preparation; no replacement by a standalone midpoint
operator is permitted. The selected E/L value, its surface term, physical
state dictionary, counterterms and independently challenged missing-matter
feasibility remain in the unchanged objective. No entropy coefficient,
new physics or unification is claimed.

## Resource and continuation state

Live allowance42% at21:35:28UTC,40% at21:44:00UTC. User reserve30% WEEKLY;
stop physics at35% or unknown, including agents. The parent direct-check
gap21:35:28--21:38:21 was about173seconds and exceeded120seconds. The
reviewer records a124.544second gap. Live45second watchers did not cure
either lapse; shorten derivation blocks on resume. Other parent direct
checks in this batch were within120seconds.
Reviewer stopped21:43:01, watcher closed, quota40%; agent now closed.
All calculations terminal. Parent watcher47436 was inspected through
21:43:20 and intentionally stopped21:44:00 (exit130). No research remains
running. Fresh guard before any resumed work; this snapshot is historical.
