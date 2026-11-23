# Causal Projector and Finite Original-Fold Boundary Test

October4,2026. Previous batch: progress, with a scalar constraint inverse
and actual prepared Poisson completion, but no full TT kernel map. This
batch returns to the covariant TT projector, not another H2 quadrature.

In the frozen Euclidean convention L=-Box-2 and L U=P2, the separated
identity is E_X P2=H_X H_Y G3/4. The scalar branch G3=e^(-2d)/(4pi sinh d)
has first-timelike-interval commutator C3=iDiscG3. For X earlier than Y,

```text
C3(Z)=-(2Z^2-1)/(2pi sqrt(1-Z^2)), -1<Z<1,
E_X P2_C=H_X H_Y C3/4,
E_X E_Y U_C=H_X H_Y C3/8.
```

The full distribution, contact prescription and allowed projector domain
need a separate analytic derivation; do not infer them from this separated
formula. Obtain an independent York-decomposition/time-window review.

Use the actual unprojected probe q and its canonical stress alpha H[q],
alpha=3/(16pi sqrt2). In the original Rindler chart choose the finite
fold subregion T in[.06,.12],rho in[1.93,1.97],Y in[.49,.51]. Observation
X=(0,1.95,.5) is on the original initial slice; this entire integration
region is timelike separated on the first branch, with no light-cone or
coincident contact. Check that separation explicitly.

Evaluate all six components of

```text
B_ab=integral_D sqrt|g| H_Y[q]^(cd) (H_X H_Y C3)_ab,cd,
F_ab=sum_faces integral directed_density H[q]^(normal,d)
                                  (H_X partial_Yd C3)_ab.
```

Stress conservation and tracefreeness give B=F. Keep the lower/upper time
faces and both rho/Y faces separately. The actual source-paired Einstein
projector response is alpha B/4; the double-Einstein inverse response is
alpha B/8 in unit U normalization, not a physical diagram value.

Derive the tensor derivatives using invariant geometry; check them against
independent50-digit coordinate differentiation for mixed component pairs.
Check scalar KG equation exactly, and the bank sign against regulated
complex G3. Use quadrature/source configurations(12,384),(20,384),
(28,384),(28,512). Require tensor/face agreement and separate grid/source
refinements1e-7, normalized observation trace1e-9, mixed derivative check
1e-10, and nonzero projector constraint row. Record omission of lower
time and spatial faces as negative controls; do not assume their sizes.

This bounded diagnostic does NOT integrate the full original time window,
take its initial endpoint contact, determine vector/dressing terms, supply
the complete response8piG tau, or establish the physical symplectic cut.
Failures remain frozen; a separated kernel witness cannot be promoted to
an equal-time contact calculation. Use at most4 single-BLAS-thread jobs.
