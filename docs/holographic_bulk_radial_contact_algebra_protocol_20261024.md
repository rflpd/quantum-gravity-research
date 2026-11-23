# Exact checks for the radial-contact candidate

Frozen before execution, 2026-10-24. This is an exact symbolic qualification
of one candidate, not a numerical source-integration campaign. Use one
process, no field grids and no parameter scan. Preserve report and script
in a new exclusive directory. No existing output is overwritten.

Input: [the candidate](holographic_bulk_radial_contact_candidate_20261024.md),
the accepted Euclidean radial form and FG reduction, and the primary
paper's local text, equations 3.12-3.13. All inputs are hashed.

Required exact identities:

1. p^2 Q_perp=kappa p_i p_j M_ij for an arbitrary symmetric 2x2 M.
2. The pole matrix equals P_ord+N/(omega_E^2+k^2), component by component.
3. Its source contraction uses the mixed-index multiplicity two and agrees
   with (p_i p_j M_ij)^2/(p^2). A deliberately omitted mixed copy must fail.
4. The separated-time Lorentzian residue matrix agrees, after tensor Wick
   factors, with the positive massless boundary mode coefficients.
5. Compute the primary paper's full Einstein symplectic tensor current on
   arbitrary FG chiral perturbations h_tt=h_xx=F(t+x), h_tx=F(t+x), h_za=0,
   and independently on the opposite chirality. Retain background
   connections, all tensor terms, and the declared antisymmetric ordering.

The fifth item is a physical admissibility question, NOT a gate expected
to pass a prescribed normalization. If the raw FG modes have zero current
with their same-chirality partners while the scalar pole has nonzero
canonical norm, record that as failure of the *raw FG mode/current*
identification. Do not redefine it as a successful physical covariance.
An opposite-chirality calculation provides a nonzero-current control.

Also check the standard boundary scalar's positive plane-wave norm density
2E for E>0. Plane modes are algebraic controls; a claim about normalizable
global metric modes or a source-integrated selected diagram does not follow.

The result must distinguish exact algebra checks from this physical
eligibility disposition. No actual-source entropy, cutoff removal, full
physical contour, or selected volume/surface completion is tested here.
