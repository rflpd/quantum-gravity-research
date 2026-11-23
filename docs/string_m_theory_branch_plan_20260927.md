# String/M-Theory Branch Plan

## Why This Branch Is Relevant

The current numerical model is four-dimensional scalar-Gauss-Bonnet gravity.
String theory is relevant because higher-curvature terms coupled to scalar
fields occur in string effective actions, and because 11-dimensional
supergravity is a candidate low-energy parent related to Type IIA string
theory by circle reduction. But “11 dimensions” is not itself a new equation
or a prediction. We need a compactification and a controlled truncation.

The local primary source archive records that string-effective black-hole
solutions with Gauss-Bonnet corrections have been studied before, including
higher-dimensional mass/temperature and stability behavior. This makes the
branch useful as a comparison and derivation problem, not evidence that our
current fit is novel.

## Questions To Answer

1. Can a consistent reduction from an 11D parent produce a 4D scalar whose
   leading metric equation has the same tensor source and scalar-curvature
   coupling as the current model?
2. Which compactification modulus is the current scalar: a radion, dilaton,
   breathing mode, axion, or a mixture?
3. What additional fields are forced to accompany it: Kaluza-Klein vectors,
   form fields, moduli and a potential?
4. Does the reduction fix the sign and normalization of the Gauss-Bonnet
   coupling, or are they free EFT data?
5. Which predictions differ from ordinary 4D scalar-Gauss-Bonnet gravity near a
   rotating black hole: extra Yukawa/KK terms, scalar charges, horizon laws,
   ringdown channels, or compactification-dependent corrections?

## Bounded Work Packages

### A. Parent and convention ledger

Record the 11D supergravity fields, signature, curvature convention, form-field
normalization, and the reduction ansatz. Keep the current convention
`R_mu^nu = zeta*S_R` separate from any Einstein-trace-reversed convention.
No numerical black-hole claim in this stage.

### B. Circle reduction control

Derive the standard 11D-to-10D circle reduction symbolically. Verify the
Kaluza-Klein metric ansatz, radion/dilaton kinetic term, vector field and
three-form decomposition. Use a flat-product and constant-modulus control so
that omitted terms are detected rather than silently truncated.

### C. Four-dimensional truncation candidates

Compare explicit compactification routes that can reach four dimensions,
including a product reduction with a compact seven-dimensional internal space.
For each route list retained scalars, vectors, forms, potentials and the
condition for a consistent truncation. Do not call a scalar-only truncation
consistent merely because it is convenient.

### D. Curvature-coupling matching

Write the most general four-dimensional operators generated at the order being
tested and match the coefficient of `theta*GB`, the scalar kinetic term and
any potential. Use field redefinitions only when their boundary terms and
observable impact are recorded. A match of operator names is insufficient:
compare equations of motion and conserved identities.

### E. Black-hole reduction test

Insert the existing Kerr-background scalar and source into the candidate
reduced action. Check whether the extra compactification fields can consistently
remain constant or vanish. If not, record the obstruction and extend the model
with the minimum required fields. This is where the current numerical model
can be falsified by the higher-dimensional branch.

### F. Observable discriminator

Only after A-E pass, calculate dimensionless differences in horizon quantities,
scalar charge and perturbation channels. Keep coupling, compactification scale
and mass normalization explicit. No telescope or waveform comparison until a
controlled 4D reduction and error estimate exist.

## Immediate Next Batch

Start with A-C as a symbolic ledger and reduction control. Do not reinterpret
the existing fitted `c`, `kappa1` or `omega` as compactification observables.
Use the current physical-source and action-defect reports as the 4D baseline.
The current model remains the primary numerical branch; the M/string branch is
an independent theoretical consistency test.

## Decision Rules

- If the 4D scalar-Gauss-Bonnet action cannot be obtained without discarded
  fields or uncontrolled corrections, mark the current model as a phenomeno-
  logical EFT proxy, not an 11D derivation.
- If several reductions produce it, retain the degeneracy and do not claim
  string theory selects a unique prediction.
- If a reduction fixes a coefficient or adds a field with an observable effect,
  add that as a separately hashed model and rerun the black-hole checks.
- A mathematical match is not a quantum-gravity solution and does not bridge
  general relativity and quantum mechanics by itself.

## Sources

The local archive contains arXiv:2510.05208v2, which discusses rotating
beyond-Einstein metrics and string-effective Gauss-Bonnet applications. A
primary example of string-effective black holes with Gauss-Bonnet corrections
is Maeda, Ohta and Sasagawa, arXiv:0908.4151. A primary example of an explicit
D=11 to D=4 consistent sphere reduction is Cvetic, Lu and Pope,
hep-th/9910252. These are comparison sources; neither is treated as a
validation of the current implementation.
