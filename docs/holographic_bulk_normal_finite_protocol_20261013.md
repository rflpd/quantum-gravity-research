# Finite normal-jet scheme alignment protocol

Keep the fixed minimally coupled scalar, the prior normal-jet probe and
the frozen failed-completeness diagnostic unchanged. No entropy fit.
For smooth decaying a(s), a(0)=0, write aj=a^(j)(0). The spectral DN
coefficients are c0=a1/2, c1=a2/4-a1/(2zeta), and
c2=a3/8-a2/(4zeta)+a1/(4zeta^2). Define the heat-renormalized trace by
subtracting c0/(4pi ell^2)+c1/(4sqrt(pi)ell)+c2/(2pi)log[1/(mu ell)].

The canonical bulk kernel after radial IBP is
K=3/(4s^4)-1/(2s^3(zeta+s))-1/(4s^2(zeta+s)^2).
Define its radial finite part with subtractions
A3/(4pi epsilon^2)+A2/(2pi epsilon)+c2/(2pi)log[1/(mu epsilon)],
A3=3a1/4,A2=3a2/8-a1/(2zeta). At common mu, the predicted scheme difference is

    Bjet=(log2+EulerGamma/2)*c2/(2pi)-11a3/(96pi)
          +3a2/(16pi*zeta)-a1/(4pi*zeta^2).

Freeze a=s^n exp(-beta*s), n1,2,3,4 at beta3,zeta.04. Add n1 at beta1,
zeta.08 to change the scales. The first three n resolve independent jets;
n4 has zero first three jets and must have zero scheme difference, but
need not have zero bulk response. This is not a compact-interior-support
profile: it vanishes to fourth order at the wall.

Compute at50 decimal digits. Compare three constructions:
1. Direct finite-heat spectral integral at ell .001,.0003,.0001,.00003.
2. Independent spectral finite limit: subtract c0+c1/r+c2/(r^2+1),
   integrate to R2000, then analytic inverse-momentum tail through order12.
   Compare R1000/order10. Include the exact -EulerGamma*c2/(4pi) term.
3. Radial canonical FP from elementary incomplete-Gamma finite parts and
   a convergent independent integral of s^n exp(-beta*s)/(s+zeta)^2.

Gates: spectral tail refinement<1e-7, predicted boundary conversion<1e-8,
finest heat convergence<1e-3 with monotonically decreasing errors, all
normalized by max(1,abs(spectral finite limit)). Zero-jet conversion<1e-8
and nonzero zero-jet bulk pairing. Mu2-minus-mu1 shift must equal
c2*log2/(2pi) within1e-30 for the radial formula; this is a scale identity,
not a separate physical test. Preserve any failed gates and do not fit
coefficients or relax thresholds after seeing results.

This tests a linear uniform-warp sector. A local finite scheme conversion
is not a physical failure of stationarity. Total gravity-plus-matter
differentiability and independent nonuniform metric components remain
requirements before physical metric or modular/QES identification.
