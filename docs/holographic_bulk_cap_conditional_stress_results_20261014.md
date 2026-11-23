# Conditional Insertion for the Metric Variation

## Result and evidence

The open cap metric derivative can be expressed as a conditional quadratic
insertion, retaining the mean response at nonzero join data. This is the
object needed to formulate a coupled metric boundary variation; it is not
itself a solution of the gravitational boundary problem.

Report: `data/derived/holographic-bulk-cap-conditional-stress-v1/report.json`.
SHA256: 6c7c087cf163a4b8fec04f1ae31a61be00d4add6a5a77ee46457ea7aa3937f92.
Seven gates pass, full replay with four provenance files passes, and two
focused tests pass. No full-project test run or physical-state claim.
Maximum conditional finite-difference error1.417e-11; maximum scaled metric
pairing error1.388e-8; maximum sewn relative error4.238e-16.
Omitting the join score gives relative errors5.857%,30.948%,24.690%.
Doubling that score produces the same error norms with opposite residual.
Omitting the conditional mean terms gives absolute norm errors
0.15098,0.05806,0.21086. Negative controls detect all three mistakes.

## Conditional action derivative

Write Dbar=diag(D,0), Sbar=diag(S,0), m=(K phi,phi), mu=K phi.
The source changes D by -sqrt(2) DSD and mu by -sqrt(2) DS mu.
Therefore the conditional second moment M=Dbar+m m^T obeys

    delta_lambda M=-sqrt(2)[Dbar Sbar Dbar
                            +Dbar Sbar m m^T+m m^T Sbar Dbar],
    dF=-Tr(dH delta_lambda M)/2
         -Tr[dS(D+mu mu^T)]/sqrt(2)+dr/sqrt(2).

The mixed interior/join block is nonzero; only the join/join block vanishes.
The dS and dr terms are explicit source/reference variations, not an extra
bulk stress. The numerical metric test holds them fixed. A moving field
chart adds -sqrt(2)(Q phi)^T dphi, plus the separately handled measure terms.
Calling the first term a stress pairing requires dH to be the actual
regulated metric derivative of the scalar action, including its boundary terms.

For ONE full Gaussian H, put L=(K,I)^T, C=N^-1, R=LCL^T. Then

    G=Dbar+R,
    <delta_lambda M>=-sqrt(2)[Dbar Sbar Dbar+Dbar Sbar R+R Sbar Dbar],
    Cov(M,F)=-sqrt(2) R Sbar R,
    delta_lambda G=<delta_lambda M>+Cov(M,F)=-sqrt(2) G Sbar G.

The centered score is F-<F>, not twice this. A squared real cap amplitude
has a different precision and score; one cannot import its factor of two
while retaining C=N^-1. The scalar reference cancels from this centered score.
This is scalar sewing at fixed geometry, distinct from the geometry-weight
connected term in `holographic_bulk_cap_open_functional_results_20261014.md`.

## Translation to the actual smooth bulk legs

At fixed positive source regulator, away from the asymptotic wall and join
edges, let u(X) be the harmonic extension of fixed joining scalar data,
L_D,b(X) the cap-Dirichlet covariance leg to the regulated boundary source,
and a_b=B_b phi its conditional mean at that source. For the same source
normalization as the existing actual-cap kernel, the conditional field
second-moment response is

    delta_lambda M(X,X')=-sqrt(2) integral_ket J(b) [
      L_D,b(X)L_D,b(X')
      +a_b L_D,b(X)u(X')+a_b u(X)L_D,b(X')] db.

For the minimal mass m^2=-3/4 define the symmetric polarized stress

    B_ab(f,g)=(partial_a f partial_b g+partial_a g partial_b f)/2
              -g_ab[(partial f).(partial g)+m^2 f g]/2.

Then the separated, smooth interior contribution is

    delta_lambda <T_ab>|phi = -sqrt(2) integral_ket J(b)
       [B_ab(L_D,b,L_D,b)+2 a_b B_ab(L_D,b,u)] db.

This follows by applying the point-split minimal stress operator to M;
it is not a renormalization prescription at the wall. Both fields satisfy
the same homogeneous KG equation in the interior, so

    nabla^a B_ab(f,g)=[(Box-m^2)f partial_b g
                       +(Box-m^2)g partial_b f]/2=0.

Thus the conditional mean contribution is a conserved interior source, not
an optional normalization correction. Contact terms, source transport,
normal-derivative variations and boundary distributions remain separate.
Use physical scalar phi=sqrt(z)psi when applying the AdS stress operator;
the flat psi stress is not interchangeable with the minimal AdS tensor.

## Review and next action

Internal reviewer Pauli independently derived the finite conditional moments,
metric pairing, and Wick-contracted sewing identity, including the single
versus squared amplitude factor. No numerical check was delegated. The
continuum translation above is an algebraic consequence for smooth interior
legs, not a completed continuum boundary or gravitational-state computation.

The next physical calculation is to evaluate these conditional stress/metric
pairings for actual nonzero smooth join profiles and then obtain the coupled
cap's induced gravitational metric and canonical momentum with the declared
boundary action. Preserve the geometry-weight response. Do not treat a
conditional scalar source or an off-shell metric probe as the selected
modular-Witten state. Actual contour, counterterm/corner, QES and full matter
terms remain open; the full goal remains active.

Reproduction:

    env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/holographic_bulk_cap_conditional_stress.py --verify
    env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p 'test_holographic_bulk_cap_conditional_stress.py'
