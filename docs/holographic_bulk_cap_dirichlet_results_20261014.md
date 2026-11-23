# Conformal-boundary candidate and its ordered inner flux

## Result and scope

For the actual finite-heat cap source, a separate ordinary-Fourier metric
candidate fixes q(0)=0 rather than the earlier finite-wall q(w)=0.
It passes the tested Einstein constraints and evolution equation. Its
spatially exhausted inner radial charge vanishes by the argument below.
Neither result selects the full gravitational state, its admissible gauge,
nor all action faces. No actual QES or full entropy result follows yet.

## Candidate

Use the definitions and full canonical stress in
scripts/holographic_bulk_cap_radial.py. For p=|P|>0, in the longitudinal/
transverse frame, Q=|u+P/2|+|u-P/2| and C=16*pi^2*G/sqrt(2):

    R(z)=-C*W*exp(-Q*z)*[B*(2*z/Q^2+2/Q^3)+I/Q],
    q(z)=z^2*C2+C0+R(z),
    C0=-R(0), C2_LL=-p^2*C0_TT/2, C2_LT=C2_TT=0.

These coefficients obey the homogeneous constraints and q(0)=0.
Boundary cancellation is by construction, not independent state evidence.
The source-supported q'(0)=C*W*I need not vanish globally. Thus q(0)=0
alone does not establish globally normalizable physical h=q/z^2.
The local source term vanishes on the reflection join because cap filters
vanish there. Independent distributions at P=0 are not in this candidate.

## Actual-source numerical checks

At ell=.16 and P=(1,.7), the fine internal integral gives
C2_LL=-.20012239884536825, C0_TT=.26862066959109787, and
q_TT(.08)=.19535561383401673. These are Fourier coefficients, not
position-space values. Combined-norm relative changes are 4.55e-6
(quadrature), 1.54e-5 (source), and 3.93e-9 (cutoff). Six gates pass.
The separate transition-order96->128 supplement passes its two gates;
the combined change is about1e-18. This is not a certified tail bound,
componentwise accuracy guarantee, or external-momentum inversion.
The previous positive-wall exponential tail estimate cannot be used at0.

Main report: data/derived/holographic-bulk-cap-dirichlet-v1/report.json
SHA256: 0c0466dfaf22704174eccb858df18946cef9f7830064d92488cda123427645e3.
Supplement: data/derived/holographic-bulk-cap-dirichlet-transition-v1/report.json.
Supplement SHA256: 7b043bd7013c7bc556aeeef2e2727b84d1d00947d08e3d0b92647cb4c54c77b9.
Protocols and scripts with matching stems are retained separately from
the old wall pilot; no frozen result was overwritten.

## Inner-charge proof for this candidate

Integrate internal momentum with measure d^2u/(2*pi)^2. In Cartesian
external coordinates C2_ij=P_i*P_j*sigmahat, with

    sigmahat(P)=-2*C*integral W(P,u)*u_L^2/Q^3.

Since 4*u_L^2<=Q^2, its absolute value is bounded by
(C/2)*integral |W|/Q. At fixed positive ell, the filtered cap profiles
are uniformly Schwartz over the compact source centers. The change
(P,u)->(k,l) has unit Jacobian, and 1/(|k|+|l|) is locally integrable
in four dimensions. Thus sigmahat is integrable and sigma(X) bounded.

Set chi_L(x)=exp(-x^2/(2*L^2)). Since C2_xx=-partial_x^2 sigma,
distributional integration by parts gives, at fixed y,

    |integral chi_L*C2_xx dx|
      <=||sigma||infinity*||chi_L''||1
      =4*exp(-1/2)*||sigma||infinity/L ->0.

C0 has no radial derivative and contributes nothing to this charge.
For the remainder, |Bxx|<=2*|k|*|l|<=Q^2/2 and |W|<=M, where M is
the total absolute source mass of both caps. Hence

    |R'_xx integrand|<=C*M*exp(-z*Q)*(z*Q+1).

Spatial Gaussian exhaustion selects P_x=0. At each fixed z>0 this is
justified by Cartesian momentum continuity after the u,P_y integration
and exponential domination; no continuous P-adapted frame at0 is needed.
Writing p=|P_y| and rho=|u|, Q>=p/2+rho and Q<=p+2*rho. Consequently

    integral dp_y/(2*pi) d^2u/(2*pi)^2
      exp(-z*(p/2+rho))*[z*(p+2*rho)+1] =7/(pi^2*z^3).

For Q_D(z;L,y)=integral chi_L*q'_xx dx/(16*pi*G*z), this proves

    |lim_(L->infinity) Q_D(z;L,y)|<=7*M/(sqrt(2)*pi*z^4),
    lim_(z->infinity) lim_(L->infinity) Q_D(z;L,y)=0.

The order of limits is essential. Arbitrary joint exhaustion, absolute
spatial integrability, inverted-chart physical-C1 regularity, and all-face
action pairings have NOT been established by this proof. An additional
delta(P) homogeneous mass sector is excluded by construction, not ruled
out by nonzero-mode constraints. The bound does not prove its exclusion
is the physical state prescription.

## Review and next decision

Halley (01a13a0c-ff2d-7d02-bf39-abff01a52f65) checked the candidate
algebra and separately accepted the ordered-flux proof, including the
constant7, Cartesian continuity argument and distributional exhaustion.
This was internal analytic review, not external peer review.
Tests in test_holographic_bulk_cap_dirichlet_charge.py check the envelope
integral and Gaussian norm; they do not by themselves prove state selection.
All four Dirichlet-pattern tests pass on this continuation. The transition
supplement full replay passes. The earlier main replay handle19526 is
missing and no matching process was live, so a fresh main replay was
launched; missing observation was not treated as a successful replay.
That fresh main replay completed successfully with all six gates. Both
replay jobs and the test job are terminal. Halley is closed. This is
focused verification, not a full-project green test claim.

Next compare this candidate's complete prepared time-join data and
source/reference/end contributions against the action-selected state.
Establish exclusion of charged homogeneous sectors from that preparation,
not by imposing a desired charge. Only then apply the selected modular
contour and compute the actual surface displacement. The full same-order
matter/counterterm/entropy ledger and unfitted replica comparison remain open.
