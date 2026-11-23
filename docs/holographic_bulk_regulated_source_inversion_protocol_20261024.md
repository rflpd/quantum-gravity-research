# Diagnose the failed continuous-source inversion gate

The frozen regulated-coincidence-v1 run exited1: seven gates pass, but its
source-inversion gate fails with maximum heat-peak-normalized error
.007803082189659154 against threshold1e-5. Preserve that failure and its
inputs. No analytic model is rejected by this numerical discrepancy.

Before another field evaluation, isolate the separable continuous Fourier
input inversion at original source order12, observations from the original
protocol, horizontal shifts0,+/-.02,+/-.0005. Use exact Gaussian/cap
factors as the independent reference. Check x and y factors separately
as well as their product; source centers are the original reflected nodes.

Use panel orders8,12,16,24 at q cutoffs128,256,512, with the original
k cutoff48, k panelwidth4, q panelwidth8 and cap transitionorder64.
Do not evaluate bulk kernels or tail moments for this diagnostic.
Retain all12settings and every worst-component location. A setting
qualifies this sampled input test only if its maximum product error is
below1e-5. For any full-source followup retain that threshold and change
quadrature in a separate script/output; do not modify the original run.
This test does not certify the propagated field quadrature, derivatives,
source continuum, or any physical amplitude.
