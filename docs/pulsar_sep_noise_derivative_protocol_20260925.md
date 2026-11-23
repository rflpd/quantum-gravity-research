# Frozen analytic RN_PL derivative check

Scope: six active RN_PL aliases quadrupole1,2,3,5,7,8, evaluated at the
captured baseline. Eight-element RN_PL includes four harmonics, fourth
phase zero; fifth amplitude zero. Differentiate delay, emission-time minus
delay, spin polynomial, phase-zero and actual weighted centering. Native
scales are taken from exact zero native.tsv, not converted text units.

Compute all12474 analytic rows with NumPy longdouble. Independently check
uncentered residual derivatives with mpmath.diff at80 digits against the
complete scalar expression, at17 evenly spaced integer row indices including
both endpoints. Use additive delay changes about the captured baseline toe.
Require scaled absolute agreement abs(a-b)/max(1,abs(b)) <=1e-12 for every
sample. Do not select samples after seeing residuals. Center with the captured
weights, without renormalizing. Keep all6 columns, source hashes and spectra
out of scope: no full nuisance projection, refit or new constraint.

This validates a local analytic submodel, not the full numerical timing
pipeline or omitted parameter effects. Historical qualification remains
failed until a separately validated full derivative procedure exists.
