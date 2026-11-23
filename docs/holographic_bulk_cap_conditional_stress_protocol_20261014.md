# Conditional Stress Insertion Protocol

At fixed regulator take positive H, interior S, and fixed nonzero join phi.
Let Dbar=diag(A^-1,0), Sbar=diag(S,0), m=(K phi,phi), K=-A^-1 B.
Differentiate the exact conditional Gaussian under source lambda x^T S x/sqrt(2):

    delta_lambda <vv^T>|phi = -sqrt(2) [Dbar Sbar Dbar
                            +Dbar Sbar m m^T+m m^T Sbar Dbar].

Compare with direct finite differences at step1e-5, absolute norm tolerance1e-7.
Pair with -.5 dH and compare with the mixed exact log-integral derivative,
scaled tolerance1e-5. Freeze S and reference for this numerical test.
Analytically, explicit source/reference variation adds
-Tr[dS(D+mu mu^T)]/sqrt(2)+dr/sqrt(2).

Sew the conditional second moment using normalized join Gaussian C=N^-1
for ONE full H, not a doubled cap. Differentiate both the conditional moment
and join probability. The latter score is F-<F>, with
F=-(Tr(SD)+phi^TQphi)/sqrt(2). Four-point product Gauss-Hermite quadrature
integrates this degree-four expression exactly in exact arithmetic.
Compare with -sqrt(2) H^-1 Sbar H^-1, relative tolerance1e-12, and require
unsourced sewing absolute error<1e-12. Seeds71,83,97, interior3/join2.
Negative controls omit conditional mean terms, omit join weight derivative,
or double the join score; require each error>1e-3 in every seeded case.

This tests a finite quadratic insertion. It does not supply the metric
Hessian inverse, actual boundary-to-bulk stress renormalization, physical
contour, counterterms, surface term, or order-G entropy. Gaussian sewing
over scalar join fields is distinct from integrating over bulk geometries.
