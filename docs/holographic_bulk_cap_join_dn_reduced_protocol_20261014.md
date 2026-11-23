# Harmonic Reduced-Form Test

For g=z^2 exp(-z^2), harmonic extension obeys psi_zz+psi_yy-k^2 psi=0.
Integrating the original form by parts gives

    a_k = integral g[(z^2-2-k^2)eta+eta''/4]|psi|^2,

plus [eta*(g Re(psi*psi_z)/2-g'|psi|^2/4)] at the radial endpoints.
The term at zero vanishes for smooth finite Fourier sums. At infinity
the Gaussian weight kills the term. Extend to bottom L2 by boundedness.

Let E=sqrt(k^2+q^2), S=E+E',d=q-q'. The reduced kernel is
A(d)[I4-(2+k^2+d^2/4)I2], with In=integral z^n exp(-z^2-Sz)dz.
At finite R, original minus reduced is -A(d)[g(R)S+g'(R)]exp(-SR)/4.
Check this at small R where the boundary term is not negligible.

Recompute the base and split-fine cases from plane-control using this
kernel, requiring response agreement within1e-8 relative. Frozen inputs
stay unchanged. The R10 endpoint term is negligible, not silently
declared exactly zero in the finite-integral implementation.

For at least one |q|>Q, the reduced potential and semigroup L2 decay
give bound24/Q^5+2*(2+k^2+Deta2/4)/Q^3 per product of bottom norms.
The resulting full-response cutoff bound is

    M/ell^2 * [24/Q^5+2*(2+1/(2*ell^2)+Deta2/4)/Q^3].

Use conservative both-cap M=261 and analytic
Deta2<=exp(1)/.6^2*[2*(2/e)^2+8*(3/e)^3+4*(4/e)^4].
Require the bound below0.001 of the response to certify Q48; retain
failure if insufficient. This tests the certificate, not actual tail size.
