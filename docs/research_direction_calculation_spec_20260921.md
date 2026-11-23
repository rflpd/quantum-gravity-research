# Direction selection: numerical specification before execution

This continues the approved selection contract dated 2026-09-20. Local date
rolled to 2026-09-21 during the reading stage. These are small, unblinded
feasibility calculations, not new observations or production branch execution.
Inputs and tolerances are in `config/discovery_research_direction_feasibility_v1.json`.
No numerical feasibility run preceded this specification; installed constants
were read to freeze their decimal representations.

## A: exact identifiable combinations

Oppenheim/Sajjad2605.05375v1 PDF Eqs80,89 (pp16-17) define
Ds=(3a-8b)/(a*(a-3b)), Dt=1/a, with a>0 and a-3b>0.
Writing r=b/a, y=Ds/Dt gives r=(y-3)/(3y-8), y>8/3.
The Jacobian determinant of (Ds,Dt) with respect to (Dt,r) is
-Dt/(1-3r)^2, nonzero in the finite domain. Thus an exact pair of values
can identify two parameters, while one combination or two upper bounds do
not identify a unique pair. This is algebra of published results, not novelty.
Check five rational cases, including (a,b)=(3,0) and (4,1): both Ds=1,
but Dt differs. Reject singular/unphysical cases. The source already includes
the cross term in differential acceleration, Eq78; do not claim it is missing.
The spherical trace approximation is not independently certified here.

## B: units and physical realization

Use hbar=c=1, Maxwell density -F^2/4, kappa^2=8*pi*G and
F_theta_phi=q*sin(theta). Nomura2004.07560v2 Eqs2.5,2.8,2.12-13 give
f=1-2GM/r+kappa^2*q^2/(2r^2) in the Maxwell limit. Set
eta=kappa^2*q^2/(2*r_plus^2), mu=m*r_plus, chi_h=g*q/(m^2*r_plus^2).
Then q=chi_h*mu^2/g and
m/M_Pl=g*sqrt(2*eta)/(sqrt(8*pi)*mu*chi_h), M_Pl=G^(-1/2).
All charge/field magnitudes are positive in these three checks. This restores
the charge absorbed into the loop field as explained by Bastianelli0812.4849v1.
Check eta=0.5, mu=1000, g=0.3, chi_h=0.01,1,100; each can be a hypothetical
model, but changing chi_h with the other quantities fixed changes particle
mass in Planck units. Do not call it a fixed-particle scan or electron benchmark.
Record leading hierarchy indicators mu^-2 and (g^2/(12*pi^2))*log(1+chi_h)
ONLY as scale diagnostics, not full EFT remainder bounds. No loop integration.

## C: numerical reproduction and statistical counterexample

Use Helou1606.03637v1 Eqs1-6 and Dai2411.17588v1 Eqs10-11:
lambda=S_a*m0^2*M^2/(32*pi*hbar^2*r_c^2*rho^2*b^2),
sigma=a_lattice*(2*hbar*G*rho/(3*sqrt(pi)*M*S_a))^(1/3).
S_a is one-sided differential acceleration PSD, not its square root. For
independent masses, S_F,one-sided=2D and S_a=4D/M^2. Helou Eq3 has b^2
in its geometry numerator. Dai Eq6 prints it in the denominator and is not
used: its Eq10 agrees with Helou's dimensionally consistent formula.
This transcription discrepancy is separate from the statistical issue.

Evaluate (5.2e-15)^2 and 0.075e-30 in SI. The latter is the quoted uncertainty
used by Dai, not an independently measured residual. Compare to published
2.96e-8/8.3e-11 per second and 40.1/285.5 fm within 2%, allowing rounding and
the atomic-mass versus nucleon reference convention. Record both atomic-mass
and proton-mass CSL normalizations; do not tune either to force agreement.
Use independent force-diffusion formulas and high-precision arithmetic checks.

Armano2405.05207v3 PDF Eqs3-4 (p7) fit white W_k plus excess E_ki.
For independent added white collapse power C>=0, W_k=B_k+C. For any
0<=delta<=min B_k, the change C->C+delta, B_k->B_k-delta preserves every
predicted PSD. It therefore preserves the full spectral likelihood, not
merely a Gaussian approximation. The original prior for total W does not
independently calibrate B; splitting priors require additional assumptions.
For Gamma-distributed averaged periodograms the parameter-dependent log
likelihood is -sum M*(log(S)+Pi/S), up to data-only constants.

Use synthetic B=[2,4,7], E=[1,4,9], shifts0,0.075,0.75,1.5, M=10.
Synthetic Pi is the zero-collapse predicted spectrum. Units may be regarded
as fm^2 s^-4/Hz solely for illustration; these are NOT Pathfinder data.
Verify exactly equal spectra and log likelihood; preserving the unshifted
background instead must change the likelihood. Independently known background
information or a validated joint temperature/time model may remove ambiguity,
but that is not supplied by the uncertainty of W alone. No claim that actual
spacecraft noise includes C, or that all bounds/Orch OR are refuted.

## Limits and receipts

One process/native thread, 30 CPU-seconds and 1 MB per run, within the parent
one-CPU-hour/100MiB caps. One primary and one replay. Fraction checks exact;
independent floating-point comparison relative1e-12. Freeze inputs before
execution. Record numerical, tests and wall costs separately. Preserve failures.
No new data fit, figure digitization, empirical interval, or significance claim.
