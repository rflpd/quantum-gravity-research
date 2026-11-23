# Two-Mode Leading Response

## Outcome

The leading published EdGB correction to 220 and 330 is locally distinguishable
from mass/spin changes in this spectral model. This is not a measurement,
discovery, quantum-gravity derivation, or detector sensitivity forecast.
Previous goal turn: progress (source qualification and measure check).

| Spin | Surviving fraction, Pade | Projected norm per q | Taylor/Pade spread |
| --- | --- | --- | --- |
| 0.20 | 0.327313 | 0.0456436 | 0.004806 |
| 0.50 | 0.310011 | 0.0551783 | 0.115287 |
| 0.68 | 0.165171 | 0.0605667 | 0.412879 |

All six two-mode cases have local augmented rank three. The single-220-mode
control absorbs the entire leading shift with mass/spin changes, to residual
below 1.4e-17. Rank is necessary, not sufficient, for an observational test.

## Physical Map

Source: [Pierini and Gualtieri v2](https://arxiv.org/html/2207.11267v2),
Table 5 and equations 40, 42, 48. The action uses alpha_GB*exp(phi)*GB/4,
with no scalar potential, zeta=alpha_GB/M^2. We use q=zeta^2 and the
leading coupling expansion only. Gravitational-led polar fundamental modes
with l=m=2,3 are covered. Neither an overtone nor 440 is substituted.
The coefficients describe a known modified-gravity model, not our invention.

Manual transcription of all 32 entries agrees with structured HTML extraction
within 1e-14 relative tolerance. This guards transcription, not the original
physics calculation. The archived source SHA256 is verified against its receipt.

For both approximations we restore the numerical Kerr baseline:

    M omega = Omega_Kerr(chi) + F(chi,q) - F(chi,0)

F is either the second-order spin polynomial or its complex [1,1] Pade form.
We evaluate the analytic derivative at q=0, not a finite-coupling prediction.
The first omitted coupling term can be order q^(3/2); no finite-q accuracy
claim follows. Negative q in the numerical derivative check is only an
algebraic continuation, never a physical injection.

## Projection And Checks

Numerical Kerr spectra use existing qnm 0.4.4. The nuisance columns are
derivatives with respect to log mass and dimensionless spin at the GR limit.
At q=0 the mass derivative is -Omega_Kerr even if the dimensional coupling
is regarded as fixed. Spin derivatives use central steps 1e-4 and 5e-5;
their largest absolute difference is 1.237e-8 in dimensionless frequency.

The four observables are real frequency and positive damping rate for each
mode. Each row is scaled by its GR value. This imposes equal fractional
measurement errors as a diagnostic metric, NOT an observed covariance.
Surviving fractions and norms depend on this metric; nonsingular row scaling
does not change the exact rank.

SVD projection and independent least-squares elimination agree within 1e-13.
Analytic Pade derivatives agree with symmetric finite differences within
1e-7 relative plus 1e-10 absolute tolerance. The Kerr samples, coefficients,
script/source hashes and full response vectors are retained in the report.
Offline exact replay passes without rerunning qnm. It verifies retained inputs
and deterministic calculations, not independent validation of the Kerr solver.

Taylor/Pade spread is the norm of the difference between projected derivatives
divided by the Pade projected norm. It is NOT a rigorous truncation error,
nor does its small low-spin value certify validity. At spin 0.68 it changes
the residual direction substantially even though the norms are similar.

## Next Decision

Keep event production deferred. The algebraic degeneracy is no longer the
only obstacle; now a defensible correction error and measurable 330 content
are required. Next compare this slow-spin correction with a primary independent
rotating gravitational-spectrum calculation in the same coupling convention
and sector. If available, test projected rather than only raw spectral errors.
Otherwise retain model uncertainty explicitly; do not label an approximation
spread as a confidence interval or force a detection from more sampling.

Also inspect existing event inventories for independent 330 information.
The earlier single-mode GW250114 recipe does not establish it. No new strain
download, fit, artificial noise realization or inference prior was introduced.

Reproduce:

    .venv/bin/python scripts/edgb_two_mode_response.py --verify

Artifacts: `data/derived/edgb-two-mode-response-v1/{kerr,report}.json`.
All jobs terminal; no new physics. Broad research goal remains active.
