# Source model applicability audit

Date: 2026-09-26. Previous turn: progress (overtone prior-art gate).
This batch changes the interpretation and next action, not the numerical data.

## Sources acquired and inspected

`data/raw/direct-wave-model-gate-v1/paper.html`: arXiv2510.01001 unversioned
HTML retrieval, 425214 bytes, SHA256
f8c4d3a8c36cbc9d3b946d810138158f7f98d427baea6cb00a983c20c38a2016.
Current abstract page identifies v3, revised2026-05-23; downloaded HTML URL
did not redirect to a version-specific URL. Preserve hash as content identity.
https://arxiv.org/abs/2510.01001v3

`supplement.pdf`: publisher supplement,1735979 bytes,SHA256
6fba1d051f265368af09e518f8dcda607edb073995892976e8e819e5010446a0.
Publisher link and UTC receipt retained. Visually inspected PDFpages6/7
(printed pages5/6), equationsS18-S25 and figuresS3/S4, using pdftoppm.
The earlier Nature HTML is a subscription preview plus references and other
metadata, NOT the full main text. Full model details here come from the public
author manuscript and publisher-provided supplement, with no access bypass.

## Scope correction

Main-text Eq5 models h_DW proportional to

    [omega_G(u)-omega_H] exp[-i integral omega_G(u) du].

The paper expressly does not identify the observed instantaneous complex
frequency exactly with omega_H. Its demonstrated template agreement and
primary event analysis begin around -7 detector-frame remnant-mass units,
relative to inferred strain peak, with remnant spin near0.67. Earlier fits
are explicitly cautioned against interpretation as direct-wave searches.
Its event filter removes220,221,222, not our ten-pole diagnostic prescription.

Our stable interval[-20,-10) uses native simulation units relative to the
full-norm peak, not the detector strain peak. For0178, dividing byMf gives
approximately[-22.6,-11.3) remnant units even before the different peak
convention is considered. We have not established validity of the near-horizon
template there or at spin0.95. Therefore the27% comparison is NOT a refutation
of the full model or evidence of new physics. Preserve it only as a diagnostic
against a universal exact identification of filtered frequency with2Omega_H.

## Mathematical distinction

Supplement S18 has observer retarded time u=t-r_star(t).
S20/S21 give omega_G=2*Omega_hat-i*kappa_hat with

    Omega_hat = (beta*Omega_H + phi_dot)/(1+beta)
    kappa_hat = 2*beta*kappa/(1+beta)
    beta = abs(dr_star/dt).

Here derivatives defining beta and phi_dot are in source coordinate time t.
For an inward plunge, du/dt=1+beta. They must not be confused with derivatives
in the observer waveform time. The supplement uses an equatorial ISCO plunge
with spin0.672509 and initial radius r_ISCO-1e-5.

Our algebraic consequence of Eq5, away from its prefactor zeros, is

    i*(d h_DW/du)/h_DW = omega_G + i*(d omega_G/du)/(omega_G-omega_H).

Thus even omega_G is not generally the instantaneous frequency of the
screened waveform. The complex logarithmic derivative of the prefactor
changes frequency and damping. This is elementary model algebra, not a new
result. Merely fitting a constant oscillator or comparing time medians cannot
test all of these relationships. Near zeros the logarithmic derivative is
ill-conditioned; no new anomaly should be inferred there.

## Next bounded batch

Implement the published ISCO-plunge model first at the paper's fixed spin,
with the explicit source-to-observer time conversion. Verify its geodesic
equations, near-horizon limits and screened log-derivative identity before
comparing waveforms. Any spin0.95 extension is a separate extrapolation test,
not a claimed reproduction. Do not optimize a start time to manufacture
agreement or discrepancy. Exact template normalization, time shift and
application of rational filters still need reconciliation with released code.
No detector fit or new downloads of strain justified by this diagnostic yet.
All jobs terminal; no discovery; broad goal incomplete.
