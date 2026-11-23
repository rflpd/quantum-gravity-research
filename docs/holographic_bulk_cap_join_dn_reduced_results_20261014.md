# Harmonic Reduction Exposes Stronger Tail Decay

The previous turn established numerical stability but an unusable
uniform first-derivative certificate. This turn uses the harmonic
equation to expose cancellation rather than bounding all gradients
separately. It does not change the physical source, probe or target.

## Exact Identity

For g=z^2 exp(-z^2), eta=bump(y/.6), fixed x momentum k, and decaying
harmonic psi with psi_zz+psi_yy-k^2 psi=0, integration by parts yields

    a_k = integral g[(z^2-2-k^2)eta+eta''/4]|psi|^2.

Use g''/4-g'/(4z)=g(z^2-2). At finite upper radius R also retain

    B_R = integral eta[g Re(conj(psi)*psi_z)/2-g'|psi|^2/4]_R.

The lower endpoint vanishes; the Gaussian weight controls infinity.
Start with smooth finite Fourier sums, then extend by the bounded forms.
For E=sqrt(k^2+q^2), E'=sqrt(k^2+q'^2), d=q-q', and
In=integral z^n exp(-z^2-(E+E')z) dz, the reduced kernel is

    A(d)[I4-(2+k^2+d^2/4)I2].

Original minus reduced at finite R is

    -A(d)[g(R)(E+E')+g'(R)]exp(-(E+E')R)/4.

Tests verify this at R=.7,2,10 and mixed momenta; the R=.7 negative
control fails if the endpoint is omitted. Independent Helmholtz review
confirmed the identity, signs, Fourier kernel, endpoint and tail constants.

## Reproduction and Results

Recomputed base response3.543392416690309e-5 agrees with the original
within4.045e-12 relative. Split-fine response3.5433936656616585e-5 agrees
within4.046e-12. Both identity gates pass. These differences are numerical
errors, not a measured endpoint term.

Twenty-four focused DN tests pass, including finite-radius identities
and a negative control. No full-suite claim. The eta bound test samples
the formula as a regression check; the proof below supplies its global
validity, not the samples. Report contains31 provenance entries.
Full replay matches the report and provenance, then intentionally exits1
on the failed certificate. All owned jobs terminal; reviewer closed.

```
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/holographic_bulk_cap_join_dn_reduced.py --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p 'test_holographic_bulk_cap_join_dn*.py'
```

Report: data/derived/holographic-bulk-cap-join-dn-reduced-v1/report.json
SHA256: 5e305aa0a1119e989b761a4bbbe1eb6a125520c541e070ad7af7980ae9cff3ac

## Sharper Bound, Still Insufficient

For t=y/.6 and u=1/(1-t^2), eta=exp(1-u). The absolute second
derivative is bounded using |t|<=1 and u^n exp(-u)<=(n/e)^n:

    Deta2 = e/.6^2*[2*(2/e)^2+8*(3/e)^3+4*(4/e)^4]
           =230.9928186588127.

For one high-momentum datum |q|>Q, Poisson L2 contraction gives
exp(-Qz). Bounding the reduced potential and integrating z^2,z^4
against exp(-Qz) gives per product of bottom norms

    24/Q^5+2*(2+k^2+Deta2/4)/Q^3.

The two projection-error terms, Gaussian k integral and both-cap mass M
then give an absolute response bound

    M/ell^2 * [24/Q^5+2*(2+1/(2*ell^2)+Deta2/4)/Q^3].

With M=261,Q48 this equals14.61827104532279, an improvement by795.14
over the previous bound, but still far above the required response error.
The certificate gate FAILS and is preserved. This is not evidence for
a large actual tail. The useful progress is exact cancellation and
Q^-3 control without requiring source derivatives, not a certified value.

For the finite-R implementation, ||psi_R||<=N and
||psi_z(R)||<=N/(eR) bound the full endpoint response by

    261/(2*ell^2) * [g(R)/(2*e*R)+|g'(R)|/4].

At R10 this is9.42189765101355e-38. Add the already established
original radial-tail bound4.82487e-40 when comparing the finite reduced
form with the original infinite-radial form. These estimates do not
bound quadrature error.
Helmholtz separately checked this endpoint normalization; the combined
endpoint plus original-tail bound is less than9.47015e-38.

## Next Step

Combine the reduced kernel's smoothing with actual source-weighted
high-momentum norms, and tighten the very loose mass/probe bounds where
justified. Preserve cap derivatives and source-window errors correctly;
do not fit the response or infer a tail certificate from sampled agreement.
The present identity may also simplify direct real-space evaluation.
Full state matching, modular surface/QES/matter and entropy remain open.
Goal ACTIVE; this result does not redefine the objective.
