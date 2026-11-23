# Quartic Sign: Official Version And Independent Master Equations

An independent author team's static gravitational master equations reproduce
the sign and absolute normalization of our local quartic-action phase result
after explicit convention conversion. The literal potential in the official
Cano-David publication still gives the opposite sign. The preprint-only
explanation is therefore falsified; a universal literature-sign consistency
claim is not established. No author-confirmed correction was obtained.

This is a known-physics validation and a source-consistency finding, NOT an
observed GR violation, new interaction, novel quantum-gravity model, or
completion of the active discovery goal. The independently derived local
result has a corroborating master-equation calculation; the conflicting
literal formula remains excluded rather than silently rewritten.

## Official Source Check

The retained [PRL134191401 main article](https://doi.org/10.1103/PhysRevLett.134.191401)
has the same negative prefactor in Eq.11 and positive dispersion correction
in Eq.18 as arXiv2407.12080v2. The action and plus-delta-V convention also
remain unchanged at the selected equations. Its page3 image was inspected.
This is a comparison of selected equations, not a full-paper reproduction.

The [official supplemental PDF](https://journals.aps.org/prl/supplemental/10.1103/PhysRevLett.134.191401/Isospectrality_supplemental_v2.pdf)
states the Einstein principal variation as delta G_ab=-Box h_ab/2. Its
general variation agrees with our local-action sign convention. The wider
wavelength window discussed there assumes an action algebraic in curvature,
without derivatives of Riemann, and explicitly leaves its applicability to
the UV completion. That is NOT a theorem allowing us to extend the complete
massive-scalar loop EFT beyond its controlled domain.

The earlier equal-coupling control still matters: opposite common frequency
shifts cannot be repaired simply by exchanging polarization names.
No blanket claim about every equation in the journal paper is made.

## Independent Convention Match

[Cardoso, Kimura, Maselli and Senatore, arXiv1808.08962v3](https://arxiv.org/abs/1808.08962v3)
give full static master potentials. We use the current v3, whose metadata
records an Eq.16 correction. PDF pages1 and5 were visually checked. Appendix
PDF labels A1,A3,A5,A6,A9,A10 correspond to HTML21,23,25,26,29,30; do not
confuse their numbering. Selected source equations are inputs, not a complete
independent reproduction of the authors' perturbation derivation.

Distinguish their dimensionless b_i from our dimensionful epsilon_i:

```text
Source action: 2 Mpl^2 [R-C^2/Lambda^6-Ctilde_source^2/Lambda_tilde^6].
Source dual: Rtilde_source = epsilon_tensor R = 2 (*R)_canonical.
b1=1/(M^6 Lambda^6), b2=1/(M^6 Lambda_tilde^6).

Our action: [R+epsilon1 C^2+epsilon2 Cdual^2]/(16 pi G).
epsilon1=-M^6 b1, epsilon2=-4 M^6 b2.
```

Metric signature alone would not establish a curvature-sign convention.
There is a further equation-of-motion check: the general variation of
L=a C^2, with P_abcd=4a C R_abcd and the 4D vacuum identity
R_acde R_b^cde=g_ab C/4, gives

```text
T_ab = -(a/2) g_ab C^2 - 8a R_arbs nabla^r nabla^s C.
```

At a=-1/Lambda^6 this matches the source Eq.2 C^2 sector, including both
the algebraic and derivative signs. The arithmetic code checks these factors;
the standard 4D vacuum identity is an explicit input, not reproved here.

Matching positive canonical epsilon_i requires negative formal b_i. This is
a conversion of the linear coefficient derivative at zero, not a claim that
a literal positive mass scale has a negative sixth power. We do NOT import
the source's stability claims for positive b_i to negative b_i, nor claim
UV positivity or complete stability from this comparison.

## Leading Response

The source equations have Schrodinger form

```text
Psi''_rstar + [omega^2-sqrt(ft fr)(V_GR+b_i V_i)] Psi=0.
```

Let J=ell(ell+1), L=ell+1/2. In the C^2 sector the polar potential's leading
piece is +1152 M^8 J^2/r^10; its axial potential is only order J. In the
dual-squared sector the axial piece is
+4608 M^8 J(J-2)/r^10 and the polar piece vanishes. The source defines its
dual without a half: the apparent factor4 is exactly the coupling conversion
above. Equal canonical couplings correspond to b1=4b2, not b1=b2.

Our code extracts the leading polynomial degree from the complete displayed
C^2 potential, rather than fitting large-ell samples. At M=1,r=3 and
omega0^2=J/27 its numerator has coefficients, in ascending powers of J,

```text
[-19008, 65880, -40176, -24300, -3240, 2187],
denominator = 27 J^3,
outer factor = 128/3^12.
```

After coupling conversion, both sectors give the same canonical leading
Schrodinger potential coefficient, with the appropriate epsilon_i:

```text
delta U_i = -1152 epsilon_i M^2 f L^4/r^10,
f=1-2M/r.
```

At the GR circular peak r0=3M, omega0^2=L^2/(27M^2), this gives

```text
delta omega_i/omega0 = delta U_i(r0)/(2 omega0^2)
                    = -(64/729) epsilon_i L^2/M^6.
```

It matches the independently varied local R4 action in sign and magnitude.
The equivalent leading Teukolsky delta V is positive, whereas the literal
official Eq.11 is negative. Both readings and their provenance are preserved.
Dropping the action minus sign reverses the answer; dropping the source dual
factor2 makes the axial response four times too large. These negative
controls are implemented and detected.

This is only a leading real eikonal response. There are no new numerical
QNM solves, damping times, observational amplitudes or complete EFT error
bars. The cubic term remains essential, as the previous hierarchy audit
showed. The combined physical QNM field stays null.

## Finite-Ell Diagnostics Are Not Frequencies

The C^2 polar and axial potentials share the exact term
-16128 M^8 omega^2/r^8. It cancels in their potential difference. We evaluate
that difference and the dual axial potential at the five frozen ell values,
M=1,r=3, normalized by their respective leading L^4 potentials:

| ell | C^2 Difference / Leading | Dual Potential / Leading |
| --- | --- | --- |
| 2 | 1.079788569 | 0.614400000 |
| 3 | 0.927065331 | 0.799666805 |
| 10 | 0.979038974 | 0.977370540 |
| 30 | 0.997336803 | 0.997313200 |
| 100 | 0.999752687 | 0.999752487 |

These are exact-rational source-potential diagnostics with decimals shown
for readability. They are NOT frequency shifts or bounds on eikonal error.
They omit background times GR-potential differences, peak changes at finite
ell, higher WKB terms and global boundary conditions. Distinct GR potentials
can be isospectral, so their difference alone is not a spectral observable.

## Artifacts And Verification

```bash
.venv/bin/python scripts/audit_quartic_sign_sources.py
.venv/bin/python scripts/quartic_sign_audit.py
.venv/bin/python -m unittest discover -s tests -p 'test_quartic_sign_audit.py' -v
.venv/bin/python -m unittest discover -s tests -v
```

Defaults verify offline. The source helper has an explicit --fetch-sources
recovery option and preserves failures independently for each selected PDF.
No source-fetch failure occurred. Publisher receipts use DOI/URL and retained
content identity, with arxiv_version=null. Do not invent a publisher version.

Contract SHA256 `860e86b6124b9a262c444e100d3ae0298211efbdfd6dfd7518dcc549f7f8c3b3`.
Config SHA256 `f3c35d3940ec72f23047223acf0906eb09f7063f9f0b7267449087923eda30a2`.
Index SHA256 `0cd09b410e47affbd2410405552a50f6528c99efd50c2bc27052fd3cc69f883e`.
Code SHA256 `8380e20661827e2a018333cd3b21ee5f361cc996b8b48bb650c6d239aa5b996d`.
Tests SHA256 `553270409d2b5c01aea5e033ee61b05cdc35a3da320aad34e4bfdccb93cfc86a`.

Science ledger `data/derived/quartic-sign-v1/sign_20260918T190622715718Z.json`,
SHA256 `913122d085d04cc1d7d5457d52c9e723b0ec8901a750b66133534e41126cee28`.
9,192 bytes; one worker;0.011907s including source validation. Eight new tests
passed first run0.035s. All **297 main tests pass in16.637s**. Exact replay
matches all12 scientific fields and source records. Separate native/ringdown
suites were not rerun. Logs are `data/verification/discovery_quartic_sign_*20260918.log`.
Source-independent corroboration is not the same as an external rerun of our
software; none occurred.

New PDFs:195,595,242,127,197,245 bytes; receipts1,309 bytes. Total636,276 new
bytes; cumulative counted acquisitions **2,177,673,928 bytes**. No package
install, author-code execution, data fit, new observations, paid work,
outreach or deletion. All launched processes completed. An exploratory
lookup for the wrong older script filename failed; the correct existing
module was then read, with no science inferred from the failed lookup.

Selected follow-up HTML2307.07431v2 confirms q+=polar and q-=axial. HTML
2304.02663v3 was a convention/reference lookup only. Neither supplied imported
numerical results or another retained PDF. Search results from secondary or
unrelated sites were not used as physics evidence.

## Decision: Move Beyond Local Coefficients

Keep the independent local-action/master-equation sign as the supported
leading reference. Retain the official-source discrepancy, without treating
it as evidence against GR or waiting indefinitely for an author erratum.
The local coefficient and omitted-order checks have now served their purpose;
another local-coefficient scan is not the next useful discovery step.

Next define ONE finite-mass retarded-response observable whose content is
not already fixed by these local terms. Specify the quantum state, boundary
conditions, conserved tensor projection, local contact/subtraction terms and
the causal prescription before numerical integration. A tractable plane-wave
model can be a control, but it must not be called a full black-hole response.
Require an explicit statement of what remains unknown in prior work and
what new result would change the physical conclusion. If the full tensor
response cannot yet be derived, record that missing operator rather than
substitute a test-scalar spectrum or a fitted phenomenological correction.

The broader goal remains ACTIVE. No significant independently checked
new-physics discovery has been established in this batch.
