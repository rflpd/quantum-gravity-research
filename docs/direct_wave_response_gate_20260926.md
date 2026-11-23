# Reduced response reproducibility gate

Date: 2026-09-26. Previous turn: progress (current theory/source gate).
Acquired and inspected arXiv2609.09531v1, not merely its abstract.

## Provenance

Directory `data/raw/direct-wave-response-gate-v1/` with UTC/URL receipts.
paper.html658711 bytes,SHA256
ec1bb8bfd606f213abe3aca6675e502bd3bd22b84a2fe85b16f29040bd8bb86c.
paper.pdf2421163 bytes,SHA256
044e3fc89175ca2ea1db9132338a3def43fc85663e0f94ecf785f4c0bcf11b11.
https://arxiv.org/abs/2609.09531v1
Visually inspected PDFpage2, including equations2-6. HTML structured table
S1.T1.2 contains123 rows including headings and tabulated spin blocks.
Read source/residue/normalization and table-description paragraphs.

## Explicit source-response distinction

The reduced frequency response is G_BH=1/(i*omega*B_in). The waveform
quantity Z is G_BH*I, where I is an integral of the ingoing radial solution
times the particle source over the trajectory. This reduced response is
distinct from the full spatial retarded Green function. Its effective
time-domain source represents integrated excitation history.

Therefore our approximate screened strain h_DW is not automatically I.
Replacing I with h_DW, or putting an arbitrary EOB coordinate trajectory into
its place without a derived source integral, does not reproduce this model.
Also retain the distinction between its Teukolsky/Weyl variable and h22
strain: a conversion requires the correct integrations and conventions.

## Reproducible piece and limits

Eq5 constructs Q with a fourth-order zero at frequency0 and horizon zeros
j3..10, paired with prograde poles n3..10 and retrograde poles n1..4.
Eq6 multiplies Q by a partial-fraction sum at the remaining retained poles.
Physical residues c_n are used there; the residues at the paired poles are
then determined by this construction, not freely fit to waveform data.

Table1 reports frequencies,complex physical residues and ratios g_n/c_n
for spins0.5,0.6,0.7,0.8,0.9 in unit-mass normalization. These data suffice
for a finite-precision reconstruction of the rational response, NOT yet a
complete independent source-to-strain calculation. Phase ratios are printed
to limited decimal precision, so directly summing printed residues can
spoil cancellations; reconstructing Eq6 and propagating rounding is necessary.
Exact zeros imposed algebraically are not evidence that independently
measured physics validates those zeros.

No author repository or Zenodo link was found in the parsed article links
(GitHub links encountered belong to arXiv rendering infrastructure). This
does not establish that code/data are unavailable elsewhere. No contact,
external code execution or new runtime installation performed.

## Next bounded action

Parse Table1 using structured HTML/MathML, initially fixed spin0.7. Verify
numbers visually against the PDF table. Reconstruct Eq6 from rounded physical
residues and poles, compare against directly reported g_n, quantify rounding
and zero-cancellation sensitivity. This tests whether the published numerical
ingredients support a stable local response, not a new theoretical claim.

A full waveform test remains gated on the effective source integral and
normalization. Do not resume NR fitting using a substitute source or call the
response algebra a discovery. If reconstruction is usable, then assess an
official source-integral implementation or explicit public source samples;
otherwise close this branch rather than manufacture coefficients.
All jobs terminal; no discovery; ultimate goal incomplete.
