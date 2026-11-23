# Stable Source Transform Through High Momentum

The preceding turn established a sufficient future q cutoff for the
tail budget. This turn validates a source transform that can reach it
without relying on oscillatory integration over a large bottom interval.
No Q1024 response is computed here.

For a=(-GAP-b)/ell>=0, completing the Gaussian square gives the tail

    integral_-GAP^infinity G_ell(y-b)exp(-iqy)dy
      =.5 exp(-a^2/2+iq*GAP)erfcx((a+i*ell*q)/sqrt(2)).

The capped transform is the full Gaussian transform minus this tail
plus the cap transition integral on[-GAP,-GAP/2]. The scaled erfc keeps
the cancellation of exponential magnitudes inside the special function.
The formula integrates the infinite plateau exactly, so it introduces
no artificial y=-8 source window. All actual source centers satisfy
the required nonnegative real part of the erfcx argument.

## Checks

The protocol tests q=0,1,48,128,512,1024 at four representative centers,
including the closest permitted center. Independent weighted cosine/sine
adaptive integration gives maximum absolute discrepancy1.82077e-14.
That reference uses the old finite bottom window; its omission error is
separately bounded for the relevant source. Reference quadrature itself
is not an interval-certified integral.

Transition128->256 changes the transform by at most1.56919e-15 at
the six sampled momenta across all8192 source-grid centers. Reflection,
finite values and covariance symmetry/positivity checks pass.
These samples do not provide a uniform error bound in momentum or center.

At the original Q48 grid, transition128 gives response
3.543392416706252e-5, agreeing with the frozen plane pilot within
4.58079e-13 relative. Transition256 gives3.5433924167062584e-5,
a relative change1.77636e-15. All five audit gates pass.

## Reproduction

Three new focused source-transform tests pass. Production and full
replay exit0, matching27 provenance entries. No full-suite claim.
All owned computation jobs are terminal.
Independent Descartes review confirmed phase, normalization and covariance
and reproduced the audit. Reviewer closed. Reference integration shares
cap_filter, although its integration method is independent. Its fixed
-8 lower endpoint is valid for the actual/tested source centers, not
arbitrary b accepted by the transform helper (b=-8 would be a counterexample).
The review also reproduced an error about0.01036 at q4096,b=-GAP,
transition order128, outside the audited range. Do not extrapolate the
sampled high-q checks to arbitrary momenta or assume relative accuracy
when the true transform is tiny. Future bands need their own refinement.

```
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/holographic_bulk_cap_fourier_source.py --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p test_holographic_bulk_cap_fourier_source.py
```

Report: data/derived/holographic-bulk-cap-fourier-source-v1/report.json
SHA256: 40a43b53fb4704981238b8ec8f70bb8b8956d38ac107d5437716ccdc7f49ed77

## Next Calculation

Use this source transform for banded high-q integration while retaining
the full q,q' covariance and localized-probe coupling. At large E+E',
the radial integral is concentrated very close to zero; the current
fixed radial quadrature must not be assumed resolved there. Test a
stable radial-moment evaluator or appropriately refined integration
before combining bands. Preserve the analytic endpoint/tail budgets
and independently refine bands, source, transition and low-energy grids.

A direct diagnostic confirms this limitation for
I2(S)=integral_0^infinity z^2 exp(-z^2-Sz)dz. Gauss192 on[0,10]
was compared with scipy adaptive integration after u=S*z:
I2=S^-3 integral_0^infinity u^2 exp(-u-(u/S)^2)du.
Relative discrepancies at S=32,128,512,2048 were approximately
4.0e-14,5.35e-13,1.82e-9,0.0646777, respectively. At S2048 the old
quadrature gives2.17771078345e-10 versus2.32829977522e-10 from the
scaled reference. This diagnostic is not an interval error certificate,
but it rules out blindly reusing radial192 for the future high-q run.
No old low-cutoff report is changed by this new range-of-validity check.

This source audit neither certifies the existing Q48 response nor
computes the future Q1024 response. Full gravitational-state selection,
modular surface/QES/matter and entropy requirements remain open.
Goal ACTIVE.
