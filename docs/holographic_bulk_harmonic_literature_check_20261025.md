# Primary-source check for the harmonic continuation

2026-10-25. Two versioned primary papers were fetched and retained with
URL, retrieval time, PDF/text hashes and HTTP headers in the
[retrieval receipt](../data/derived/holographic-bulk-harmonic-literature-20261025/retrieval-v1.json).
These are methodological inputs, not new astronomical data or evidence
that this project has found novel physics.

[Moga and Skenderis, arXiv:2512.20725v2](https://arxiv.org/abs/2512.20725v2)
(June2026 revision) gives a Euclidean graviton/ghost construction and
its BRST relation, equations3,9,13. The paper's coupling squared equals
our kappa=8piG. Matching the written gauge-fixing action places our
harmonic choice at alpha=4,beta=1/2 in its conventions. Its displayed
simple closed solution instead has beta=1 and alpha=4(d+2)/d, hence
alpha=8 in AdS3. It cannot be imported as our harmonic kernel without
a complete gauge/source/boundary translation. The paper does not
provide our physical entanglement-cut construction. Local
[PDF](../data/derived/holographic-bulk-harmonic-literature-20261025/2512.20725v2.pdf)
and [text](../data/derived/holographic-bulk-harmonic-literature-20261025/2512.20725v2.txt)
are preserved.

[Li, arXiv:2212.13195v3](https://arxiv.org/abs/2212.13195v3), AppendixD,
separates the harmonic graviton's tracefree and trace equations. Its
trace mass squared2d becomes4 in AdS3, consistent with our action
derivation. This is an external equation check, not independent
validation of our normalization, sources, cut or entropy. Local
[PDF](../data/derived/holographic-bulk-harmonic-literature-20261025/2212.13195v3.pdf)
and [text](../data/derived/holographic-bulk-harmonic-literature-20261025/2212.13195v3.txt)
are preserved.

## Explicit project Ward comparison

Independently from the local operator algebra, with R=Lie, F=div-d tr/2,
A=F R=Box-2, R^dagger=-2div and A_v=-A, our full inverse obeys

```
F D_H=2kappa A^-1 R^dagger.
```

The ghost normalization in the paper is G_gh=kappa A^-1 for our gauge.
Integration by parts converts the source-slot R^dagger into the
source-slot Lie derivative of the kernel. Thus this is precisely
`F_X D_H(X,Y)=2 R_Y G_gh(Y,X)` in consistent index positions, the
alpha/2=2 specialization of its Ward relation. No additional factor
of two or fitted ghost normalization is introduced. Ghost exchange
is not added as a second mean scalar-stress graviton diagram; the
Ward relation checks the gauge-fixed metric kernel and its reduction.

This comparison does not imply that a cutoff, artificial edge or
geodesically dressed source automatically preserves the same BRST
identity. Those must be implemented together in the original contour.
The full inverse/continuation candidate remains the current bounded
construction; this check does not replace it with the paper's other gauge.
