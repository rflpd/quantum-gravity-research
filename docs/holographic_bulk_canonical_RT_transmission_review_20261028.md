# Canonical RT frame and artificial transmission

2026-10-28. FINAL scoped acceptance; sole owned file.
Physics and watcher stopped21:49:30UTC, before parent stop21:51UTC.
Only fixed-face quadratic conversion and matched local transmission are
tested. The physical replica kernel and moving embedding are not inferred.

## RT1. CM7 to the actual frame: accepted

Write Q for the spatial2x2 q block, beta_i=q_tau,i, u=q_tau,tau and
m_flat for the outward unit normal in the coordinate (z,x) plane.
CM7 is a0 ds_flat [(u+tr Q)m_flat-2Qm_flat].delta beta.
Resolve it in the background orthonormal normal/tangent frame (m,e).
Since ds_gamma=ds_flat/z and a0=1/(4kappa z), this gives exactly

 b_E=ds_gamma/(4kappa)[(q_nn,E-q_mm+q_ee)delta q_nm,E
                                  -2q_me delta q_ne,E].       (RT1)

The frame rotation is evaluated at the fixed background; q is already
the orthonormal-frame tensor, so no further z factors multiply its slots.
Use positive arc length and the outward normal once. Reversing the
Stokes tangent consistently changes both tangent components in the
second product and leaves that product unchanged. Do not add a second
orientation sign after using the normal in the coordinate Stokes flux.

With the SAME future convention as J1/J19, tau=i t implies
q_nn,E=-h_nn,L, q_nm,E=-i h_nm,L, q_ne,E=-i h_ne,L.
The momentum potential continues as b_L=i b_E, hence

 b_L=-ds_gamma/(4kappa)[(h_nn+h_mm-h_ee)delta h_nm
                                      +2h_me delta h_ne].    (RT2)

This is the continued momentum potential, not a continuation of the
Euclidean corner reference angle. Past/outward-cap conventions require
their existing oriented signs; RT2 uses one common future normal.

## RT2. Ordered curvature and the fixed-face joint: accepted

For commuting variations, d_P b=delta2 b[h1]-delta1 b[h2]. Since
delta B_Sigma=integral Cq.delta q+b, the bulk momentum change has
Delta Omega_act-min=-d_P b_L, BEFORE the corner. Directly from RT2,

 Delta Omega_nojoint=ds/(4kappa){
 h1_nm(h2_nn+h2_mm-h2_ee)-h2_nm(h1_nn+h1_mm-h1_ee)
                       +2(h1_ne h2_me-h2_ne h1_me)}.        (RT3)

The fixed-face J3 data are delta A=h_ee/2 and delta eta=-h_nm.
J4 therefore supplies ds/(2kappa)(h1_nm h2_ee-h2_nm h1_ee).
Adding it to RT3 changes the minus h_ee coefficient to plus h_ee
and gives EXACTLY J13, including its2 in the tangent/mixed term.
This verifies CM7 against the action-current improvement with no fitted
surface coefficient. It neither freezes independent frame variables nor
derives a moving-QES phase space: those require the full pullback and
shape/normal-frame variations of E14--17 and the action.

## RT3. Matched artificial seam: local cancellation

Pull both sides to one common seam, with identical fields and allowed
variations, shared tangent labels, and m_l=-m_r. The scalar length is
shared. In a common tangent frame h_nm and h_me reverse sign while
h_nn,h_mm,h_ee,h_ne do not, so b_r+b_l=0. If each side uses its own
Stokes tangent, both tangent slots change consistently and the same
cancellation holds. Consequently the curvature of this particular edge
term cancels too. No assumption that the individual term vanishes is used.

On the same future cap the matched boost has eta_l=-eta_r and A_l=A_r;
the joint potentials eta delta A/kappa cancel, as do their curvatures.
This is E11's matched transmission locus. It requires the canonical
metric/scalar conormal data, normal frames and ghost/gauge traces to be
transmitted; it does not replace future Cauchy-momentum equality by an
opposite-sign condition. Constraint/normal-translation matter fluxes
cancel only in their full matched transmission problem, not in an
isolated area/boost system.

## RT4. Replica and fixed-point limits: precise qualification

At a finite common regulator a change of polarization contributes the
generator with opposite endpoint signs. It telescopes across a sheet
permutation only if the identified variables, frames, generator, integration
cycle and endpoint action convention are the SAME, and the sheet sum is
permutation invariant. This is an integrand change-of-polarization identity;
it neither computes the ghost/constraint determinant nor constructs a
physical right algebra. Differing generators, unmatched edge data or
omitted endpoint terms would invalidate the telescoping premise.

Even the original Euclidean joint is not automatically a cancelling
boost pair: it is A(theta-pi)/kappa in J18. The inherited J20 reference
restoration is (m-1)pi A/kappa for an open union of m sectors, and
(m pi-2pi)A/kappa for a closed smooth normal disk. Because A varies,
these are not disposable numerical constants. Use the fixed compatible
reference once when recombining the split action. Reversing eta in the
Lorentzian matched-frame formula is not permission to set theta_l=-theta_r.

No extra LOCAL CM7 residue remains on matched smooth patches of the seam.
This does not prove zero total contribution from its RT endpoint/fixed
point. Smoothness and allowed variations at the origin of the replica
normal disk, or the appropriate conical-quotient prescription, must still
be specified and tested with the inherited joint/reference and regulator.
Pairwise cancellation away from that origin does not establish that
condition or remove its replica derivative. The original outer anchors,
charged boundary modes and their endpoint terms are likewise untouched.
No quantum RT trace product or actual continued surface value is licensed
merely by the local polynomial identity.

## RT5. Exact candidate receipt and verdict

Full parent sectionsRT1--4, equationsRT1--5 and sectionRT3 limitations,
read at SHA256
`d60057795de4bb232b6c0207b86f56e5553a33f035217a20dcc06727792d333d`.
ACCEPT the frame/density and Wick orientations, ordered curvature,
joint coefficient, exact J13 match and local shared smooth seam
transmission. No equation correction is required. The parent's restricted
replica/fixed-point interpretation agrees with RT4 above. Its CM
generating functional B_Sigma and J10 two-form B_Sigma are distinct;
their explicit name qualification avoids equating them.

The remaining physical statement is conditional on the full replica-
selected constrained/gauge/ghost/corner construction. This review supplies
the action-polarization compatibility, not that quantum identification.
No moving-embedding assertion, new edge state, complete E/L or entropy
claim follows. Parent owns the independent symbolic controls; none were
duplicated here, and no external claims or sources were needed.

Frozen source receipts and read scopes:
- CM7, CM8--9 and inherited canonical review:
  `4a4408295d72423a776a4f6878d350d411f1ff9489fa8b0dcadc5684b6f20c1d`.
- Harmonic join J1--4,J9--14,J18--20:
  `cf4f6d50838a685fd1c072cf63ce3b3ac1810953f51e73894eeb4e6c692d8b2f`.
- Edge E11--17, with inherited E10 flux qualification:
  `512dece9e45230caecaf4a44de338c85b64dbc8561e6895fdfe02ff7abd5bdf8`.
- Replica-right RS2--3 transmission and conditional Gaussian:
  `9967399f00d4d08d082bfe219b469a14a7cdf9ef7fdb4d5e658fe6a0f0b7d933`.

Operational: fresh guard21:47:10:39%; watcher52471 live21:47:11.
Direct guards21:47:36,21:48:23,21:48:36,21:49:25; final quota39%.
Maximum direct-check gap50 seconds rounded upward; cadence complied.
Watcher52471 repeatedly inspected, then stopped21:49:30, exit130.
Core saved21:48:23, within three minutes. Parent hash unchanged at close.
No agents, other writes or remaining research sessions; file frozen after
the final receipt/hash notification.
