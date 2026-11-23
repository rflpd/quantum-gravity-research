# Direct radial gravitational action and the regulated scalar pairing

This derives the gravitational Hessian from the action, not by defining it
to equal the sourced Einstein equation. Its domain is the radial-gauge
subspace with fixed radial walls. It does not select a physical global
metric or establish the renormalized joint gravity/source functional.

## Action and exact boundary cancellation

Let ds^2=z^-2[dz^2+M_ij dx^i dx^j], A=M^-1 M', F=sqrt(det M)/z^2.
The lower outward unit normal is -z partial_z and its shape operator is
K^i_j=delta^i_j-z A^i_j/2. The upper wall has the opposite orientation.
The declared finite-wall gravitational action is

    Sg = -integral sqrt(g)(R+2)/(16piG)
         -integral_both_walls sqrt(gamma) K_out/(8piG)
         +integral_lower_wall sqrt(gamma)/(8piG).

EH plus GHY removes the radial second-derivative boundary term and gives

    -1/(16piG) integral dz d2x sqrt(det M)/z^3 *
       [R_gamma+4-z tr A+z^2*((tr A)^2-tr(A^2))/4].

Here R_gamma=z^2 R[M]. At each z the integral of sqrt(M) R[M] has zero
metric variation for closed/periodic slices or compactly supported
variations away from tangential edges. It is not pointwise zero and this
argument does not apply after multiplying the action density by a
nonconstant tangential source weight. Such terms cannot be discarded in
the source-weighted scalar contact ledger.

The algebraic terms obey

    sqrt(det M)*(4-z tr A)/z^3 = -2 F'.

Their action contribution is [F]_zeta^Z/(8piG). The lower area counterterm
cancels its lower endpoint exactly. The remaining upper endpoint has zero
variation with the frozen upper geometry. The variable radial action is

    Sg,rad = -integral sqrt(det M)*[(tr A)^2-tr(A^2)]/(64piG*z).

For M=I+epsilon q+eta v, its mixed derivative is

    D2 Sg[q,v] = -integral C(v',q')/(32piG*z),
    C(v,q)=tr(v)*tr(q)-tr(vq).

The quadratic Taylor action is half D2Sg[q,q]. By the separately tested
Green identity this equals

    integral v:Lq/(16piG*z) - [C(v,q')/z]_zeta^Z/(32piG).

For v(zeta)=0 and upper supported-away variations the endpoint vanishes.
Both q and v must meet the same boundary data to regard them as admissible
Dirichlet variations. No zero Brown-York response is imposed.

## Independent benchmark and preserved failed gate

For M=diag(exp(2a),exp(2b)), Christoffels independently give

    R=-6+4z(a'+b')-2z^2(a''+b''+a'^2+b'^2+a'b').

The implementation integrates this unreduced curvature, adds both outward
GHY terms and the lower area, then takes mixed finite differences. These
are compared to the predicted integral for trace, trace-free and varying
boundary-value profiles. No sourced metric or Einstein residual defines
the measured action. The GHY-omission control tests the first variation.

The original report fails strict monotone refinement only for the exact
trace-free family b=-a: its action is exactly quadratic at every amplitude.
Its tiny roundoff error grows when the difference step shrinks. The saved
report stays failed. A separately preregistered supplement proves the exact
centered-difference identity and checks the unreduced action at80 digits.
See the results document for numerical evidence and hashes.

## Scalar first variation before removing the heat regulator

For the fixed minimal mass m^2=-3/4, phi=sqrt(z)psi, the scalar bulk action
plus its lower phi^2/4 counterterm reduces, up to frozen upper data, to

    Sm = integral [sqrt(M)*(psi_z^2+M^ij psi_i psi_j)/2
                   -(sqrt(M))'*psi^2/(4z)].

This is an exact radial-metric identity. It does not replace minimal
coupling by a curvature-dependent mass. At M=I its first variation is

    delta Sm = integral [tr(v)*(psi_z^2+|grad psi|^2)/4
                         -v_ij psi_i psi_j/2 -(tr v)' psi^2/(8z)].

Integrating the final term by parts yields

    delta Sm = -integral v_ij T_ij/(2z)
               -[tr(v)*psi^2/(8z)]_zeta^Z.

Two separate symbolic tests verify the variation for a general symmetric
tensor, including shear, and its equality to the canonical minimal stress.
Tangential dependence of v is allowed in the displayed pointwise variation;
the tests use arbitrary radial coefficient functions to isolate this sector.

At fixed positive heat width, the state-difference covariance built from
the smoothed source legs is smooth up to the wall. For the specified radial
Dirichlet probe, the induced heat operator, source measure and unit normal
are fixed. With the fixed preparation reference, these explicit source
variations vanish; the scalar covariance variation supplies the interior
canonical stress pairing. Products involving independent normal coincidence
contacts still require the already declared prescription. No statement
about a full-geometry-following reference is being substituted here.
This argument applies to the smooth state-difference kernel. It is not a
proof that tangential smoothing alone makes every normal composite product
smooth, or that the entire source-leg/contact variation has been exhausted.
The full source-limit prescription must establish those additional premises.

## The missing limit, not an artificial no-go

For a correctly sourced h_ell in this same finite regulator, the displayed
gravity and matter bulk variations have the relative normalizations
E/(16piG) and -T/2. This provides an action-level normalization test for
E=8piG T, not an independent proof of existence or global selection.

Do not infer that gravity cannot cancel the finite scalar normal-jet terms
merely because the endpoint is zero at fixed positive ell. A family of
metric derivatives sourced by T_ell can develop a boundary layer as ell
vanishes. Its bulk weak pairing can acquire boundary-supported terms.
The canonical finite part and the heat finite part differ by the already
derived local jet functional; taking the limit before integration can
lose precisely such terms.

What remains is the common-regulator weak limit of the sourced metric AND
scalar variation with one declared counterterm/reference extension. It
must retain the known finite conversion exactly once, establish boundary
and global regularity, and account for lapse/shift, allowed homogeneous
modes and source-supported terms. Directly identifying h_part with the
finite-wall metric or cancelling a finite jet functional by fiat would
skip this requirement. Only afterward can the original modular/QES and
full state/entropy comparison advance.

Internal reviewer Noether independently checked the gravitational signs,
area cancellation, Hessian normalization and topological/edge caveats.
This is internal AI review, not external expert validation.
The follow-up review also confirmed that a weak boundary-layer contribution
can survive a vanishing explicit endpoint, but divergent metric jets alone
do not prove it: integrated moments against the full Dirichlet test space
must be controlled. Agreement for a metric constructed from the same source
equation cannot by itself select homogeneous modes or global regularity.
