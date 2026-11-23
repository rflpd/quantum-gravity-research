# Nonperiodic exterior-field pilot

2026-10-24, frozen before running. Reuse the exact original source8 finite
quadrature and preparation. For z>Rc=.4 let a=z-Rc and write the continuous
two-dimensional Fourier integral in polar momenta p=t/a. Use generalized
Gauss-Laguerre(alpha=1) in t and a periodic angular trapezoid, so

```
q_b(z,X) = 1/(2pi n_theta a^2) sum_kt w_k P(Rc,t_k/a)
             fhat_b(p_k cos theta_t,p_k sin theta_t) exp(i p_k n_t.X).
```

The Laguerre weights include t exp(-t). P(Rc,p) already contains sqrt(2pi);
do not multiply it again. Derivatives multiply by -p, i kx, i ky.
The resulting L=sqrt(z)q and original spatial stress are unchanged. There
is no scalar periodic box, zero-mode cell, source mask change or field-rank
truncation. This is a quadrature of the original continuum Fourier source.

Use all128 original centers, cap-transform order64 and radial-kernel
order36. Compare radial/angular rules (48,96) and (80,160) at z=4,16,64,256
and plane points (0,0),(.2,-.35),(4,2):12 cases, each with both rules.
Use at most24 independent single-thread jobs. Compare two z=4 cases
against the existing nonperiodic Cartesian RefinedPreparation at order16,
qcut512/kcut48; retain that reference's own quadrature limitations.

Predeclare: all fields finite, imaginary jet leakage below1e-10 relative
to the full real jet, positive real q for every original positive source,
rule-refinement and Cartesian-reference relative errors below5e-6 for
both the full source jets and weighted Frobenius spatial stress. This is
sampled evidence, not a global quadrature certificate.

Compute source masses m_b=fhat_b(0) independently at cap order96. At z=256
compare q to sqrt(2pi)m_b/(2pi z^2), and the total spatial tensor to
[3sqrt(2)/(8pi)] sum j_b m_b^2 I/z^5. Require relative differences below1%;
these are large-distance normalization controls, not bounds or a fit.
Keep the finite-z differences and off-diagonal terms.

Save every case, exact inputs and timing. A failing gate remains failed
with its script preserved; refine in a separate output series. Passing
qualifies the representation at these samples only. No actual source
continuum limit, full exterior volume/moment, physical contour or entropy
coefficient is supplied by this pilot.
