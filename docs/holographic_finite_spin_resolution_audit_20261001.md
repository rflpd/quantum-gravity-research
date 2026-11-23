# Finite-spin source resolution audit

Date: 2026-10-01. Independent source audit of the
[review packet](holographic_static_entropy_review_packet_20261001.md) and
[prior-art audit](holographic_static_entropy_prior_art_20261001.md).
This pass did not rederive the exchange amplitude, binding energy, entropy,
or independent phi^4 contact response. No authors were contacted.

## Conclusion

**The inspected assumptions in 2107.07516 do not establish that its formal
VMFT lowest-scalar coefficient is the coefficient of the stipulated minimal
Einstein-real-scalar EFT. Nor did I find an explicit statement that the
authors knowingly choose a different finite-spin completion.** The paper
imports the coefficient as a consequence of stress-tensor crossing data,
while its cited VMFT source explicitly distinguishes vacuum-block data
from the full gravitational EFT correlator.

Thus there is a specific unproved identification to audit, not a documented
choice between two physically specified completions. Conditional on the
parent's complete minimal-EFT result, the two coefficients disagree in the
same connected-energy convention. This source audit alone establishes
neither the correctness of that result nor a publication error.

The strongest additional primary-source check found here is
[Kraus--Sivaramakrishnan--Snively, 1810.01439v2](https://arxiv.org/html/1810.01439v2).
It discusses AdS3 graviton exchange and anomalous dimensions directly, but
states a spin threshold on the inversion argument. It is not an independent
evaluation of the identical-real-scalar lowest state at Delta=3/2.

## Matched conventions

Use the packet's canonical action and boundary conditions:

```text
L_AdS=1, circumference=2pi, c=3/(2G), physical Delta=2h=3/2,
I=I_Einstein-(1/2) integral sqrt(-g)[(partial phi)^2+m^2 phi^2],
real phi, standard reflecting quantization, fixed physical two-point norm,
no xi R phi^2, zero independent finite scalar quartic.

E2-2E1+E0 = G K + O(G^2) = gamma_00/c + O(c^-2),
gamma_00=(3/2)K.
```

In 2107, (2.22)-(2.23) instead keep the infinite-c weight h visible:

```text
Delta_O = 2h + 2 delta_h/c + ...,
Delta_[OO]00 = 4h + (gamma_00+4 delta_h)/c + ...,
Delta_[OO]00 - 2 Delta_O = gamma_00/c + ... .
```

The subtraction is the same connected observable. Replacing the leading
h by the fixed physical weight changes gamma_00/c only beyond the order
being compared. A choice of one-body mass renormalization cannot repair
this leading connected discrepancy.

| Quantity at h=3/4 | Parent minimal-EFT result, not rederived here | Formal VMFT used in 2107 |
| --- | ---: | ---: |
| gamma_00 | -27/4 | -24h^2=-27/2 |
| K | -9/2 | -9 |

The required change from the parent's result to VMFT is therefore
delta gamma_00=-27/4, or equivalently delta K=-9/2.

For the formal VMFT pole, alpha_pair=2alpha and h=alpha(Q-alpha),
c=1+6Q^2. Hence delta h_pair=-2alpha^2=-12h^2/c+O(c^-2), and adding
both chiralities gives delta Delta_pair=-24h^2/c+O(c^-2). This is a
convention check, not a derivation of physical spin-zero EFT data. There is
no unused factor of two from chirality.

## What the original papers actually specify

The following checks use the supplied local primary-paper text, with
equation numbers and printed page numbers from the corresponding PDFs.

### 2107.07516v3

[Belin--Colin-Ellerin, PDF](https://arxiv.org/pdf/2107.07516v3),
section 2.4, pp. 10-12:

- Item 2 excludes other single-trace exchanges, including a scalar cubic.
  It cannot literally exclude multi-traces, which items 3-4 discuss.
- Item 3 distinguishes homogeneous truncated crossing solutions from
  exchange-induced data, then says: "We will assume the bulk scalar sector
  is free and thus does not have quartic couplings". It attributes the
  remaining anomalous dimensions to stress-tensor crossing.
- Footnote 5 specifies that h is the bare, infinite-c weight, rather than
  half the full dimension. Equations (2.22)-(2.23) give the subtraction above.
- Equation (2.33) imports gamma_00=-24h^2 from reference [61], 1811.05710.
  Equations (2.34)-(2.36) also import its lowest-pole residue, giving
  a_00=-96h^2. No finite-spin EFT matching calculation intervenes.

Section 3, pp. 13-14, specifies minimally coupled Einstein gravity; the
Hermitian expansion (3.4), stress tensor (3.9), and real-scalar OPE
coefficient sqrt(2) in (2.20) match the packet's species and normalization.
No nonminimal stress-tensor improvement appears.

Footnote 7, p. 16, acknowledges gravitational interactions, nonadditive
two-particle energy, and mixing. It does not prescribe a different
two-particle Hamiltonian or a compensating finite quartic. Section 3.3,
(3.38)-(3.40), permits adjusting the single-particle mass. Section 5.1
defers interacting-matter entropy, and discusses a scalar quartic only as
an interaction that could have been included.

**Interpretation:** these passages support the minimal-EFT reading. They
show awareness of interactions and of an unfinished bulk entropy check;
they do not document awareness of, or an intentional remedy for, this
particular finite-spin mismatch. Intent beyond the text cannot be inferred.
The area calculation does not independently test the imported gamma_00.

### 1811.05710v4

[Collier--Gobeil--Maxfield--Perlmutter, PDF](https://arxiv.org/pdf/1811.05710v4),
section 3.1, (3.3)-(3.5), pp. 22-23, defines VMFT through the product of
vacuum blocks. The text notes its failure to be a single-valued Euclidean
correlator; the discrete momenta add as alpha_1+alpha_2+mb. Footnote 13
points to a proposed upgrade to a full correlator, reference [67], rather
than declaring VMFT itself a physical completion.

The decisive statement is section 5.1, **footnote 25**, p. 35:
"the Virasoro vacuum block does not capture the full gravitational dressing
of the MFT four-point function". It identifies the missing double-trace
exchanges in the graviton Witten diagram and interprets their omission as
neglecting particle-wavefunction overlap. Appendix C.2, after (C.8), p. 59,
also warns that a vanishing double discontinuity can miss low-spin terms.

The large-spin universality statement in section 3.2 therefore does not
fix the lowest scalar. Section 5.1's classical coincident-particle argument
uses heavy worldlines; it is not a calculation for light Delta=3/2 quanta.

### 1104.5013v2

[Fitzpatrick--Shih, PDF](https://arxiv.org/pdf/1104.5013v2), section 2.2,
(2.2)-(2.3), treats a charged complex scalar, a graviphoton, and scalar
quartics in AdS5. Its Hamiltonian method is relevant, but its numerical
coefficients do not answer the AdS3 real-scalar comparison. Footnote 4,
p. 12, explicitly explains why self-contractions that shift the
single-particle mass cancel from the leading binding energy. That supports
the connected subtraction without settling the coefficient.

## Targeted independent checks

**Direct AdS3 inversion comparison.**
[1810.01439v2](https://arxiv.org/html/1810.01439v2), section 4, paragraph
before (4.5), says the extracted OPE data apply above a critical spin set
by the exchanged field. It studies distinct O_1,O_2 with a t-channel
graviton diagram. Its (4.35) has the form

```text
delta Delta_(n,nbar) = -(12/c) [C2(h1+h2+min(n,nbar))-C2(h1)-C2(h2)],
C2(x)=x(x-1).
```

Formally setting n=nbar=0 gives -24h1h2/c, but this sets J=0 outside the
stated justification. The paper discards double-trace terms through the
double discontinuity, not through an explicit low-spin projection of the
full exchange. Section 4.3 also distinguishes block-derived energies from
physical anomalous dimensions. **Inference:** this is relevant prior art
and a warning against unqualified spin-zero extrapolation, not an
independent confirmation of either candidate coefficient. Identifying the
two external species also requires the identical-field pairings.

**Meaning of the worldline approximation.**
[Maxfield, 1712.00885v1](https://arxiv.org/html/1712.00885v1), sections 4.5
and 5.5, explains that at first order in G an exact worldline calculation
would give the full graviton Witten diagram. The missing double traces
are nonperturbative in the inverse-external-dimension expansion, while
remaining present at tree order in G. The paper proposes an additional
saddle and leaves its detailed matching for future work. Consequently,
calling the omitted terms nonperturbative is not grounds to discard them
at fixed light Delta. This is historical evidence of a known distinction,
not evidence that this specific coefficient question remains open today.

**Long-distance binding.**
[Fitzpatrick--Kaplan--Walters, 1403.6829v2](https://arxiv.org/html/1403.6829v2),
section 2.2, (2.26), gives -6 Delta_1 Delta_2/c for large-spin operators in
the stated regime 1,n << Delta_1,Delta_2 << c. Section 1's footnote 4
likewise limits reliability to large angular momentum. Its point-source
deficit-angle comparison does not cover two overlapping light ground-state
wavefunctions at Delta=3/2.

**Required low-spin terms versus optional contacts.**
[Alday--Bissi--Perlmutter, 1705.02318v2](https://arxiv.org/html/1705.02318v2),
reference [59] of 2107, constructs exchange-induced finite-spin corrections
in CFT4 in addition to the large-spin answer. Section 2.3, (54)-(57), also
allows a homogeneous spin-zero term. Its outlook leaves extension to d=2
for future work. This source demonstrates why setting optional quartics
to zero does not amount to setting all finite-spin corrections to zero;
it supplies no AdS3 value for this audit.

## What a contact match would and would not resolve

There are two different statements to keep separate:

1. Specifying stress-tensor exchange and its Ward normalization, without
   a complete bulk action or subtraction prescription, leaves low-spin
   information to be fixed.
2. Specifying the canonical minimal Einstein-scalar action, its boundary
   conditions, and zero independent finite quartic fixes an EFT calculation.
   Its exchange-induced regular terms are part of that calculation.

The first statement does not turn the second into an arbitrary choice.
In particular, absence of an independent quartic does not remove the
double-trace content required to complete a graviton exchange diagram.
Conversely, the sources' warning about missing double traces does not
prove that those terms produce exactly the parent's numerical gap.

The parent is deriving the independent phi^4 response. No part of that
calculation is repeated here. If its response permits tuning the lowest
scalar shift by the required amount, that establishes a way to match one
datum in a modified EFT. It does not establish that 2107 chose that
coupling, that the coupling vanishes in the stated canonical basis, or that
the entire correlator equals a physical VMFT completion. In particular it
does not automatically match the separately imported a_00 or the full
entropy observable. Equality of one coefficient is insufficient evidence
of equality of theories. Field redefinitions must retain their induced
contacts and cannot change the connected energy spectrum.

## Remaining question and current search status

The precise remaining question is:

> For the stated canonical minimal Einstein-real-scalar action at fixed
> physical Delta=3/2, what is the lowest connected spin-zero projection of
> the complete tree four-point function? If it is gamma_00=-27/4, which
> explicit additional low-spin prescription, interaction, or correction
> would justify replacing it by -27/2 in 2107's (2.33), consistently with
> that paper's exclusion of independent scalar quartics?

This is a conditional comparison question. It should not be replaced by
the assertion that the authors selected an unspecified completion.

Fresh browsing on the audit date checked the
[2107 arXiv record](https://arxiv.org/abs/2107.07516), its
[journal page](https://link.springer.com/article/10.1007/JHEP11(2021)021),
and the [1811](https://arxiv.org/abs/1811.05710) and
[1104](https://arxiv.org/abs/1104.5013) version records. They identify v3,
v4 and v2 respectively. The inspected journal page showed no correction
notice. Targeted searches did not locate a direct low-spin erratum, a
published Part II resolving this comparison, or a convention-matched
independent real-scalar AdS3 binding calculation. Search silence is not
proof that none exists.

Searches concentrated on the paper identifier with erratum/correction,
anomalous dimension, low spin and the numerical coefficient; the Part II
title; AdS3 scalar binding and graviton-exchange spin-zero terms; and VMFT
finite-spin qualifications. Representative exact queries were:

```text
"2107.07516" erratum correction anomalous dimension
"2107.07516" "erratum"
"Bootstrapping Quantum Extremal Surfaces" "correction"
"2107.07516" "low spin"
"AdS3" "binding" "real scalar"
"graviton exchange" "d = 2" "anomalous"  [arxiv.org filter]
"AdS3" "binding" "27/4"
"AdS3" "scalar" "finite-spin" corrections
"Bootstrapping Quantum Extremal Surfaces II"
```

Follow-up inspection was confined to the primary sources above, especially
the direct references behind footnote 25. No citation inventory was built.
The substantive audit used local PDF-extracted text and selected rendered
primary-paper sections, not a new derivation or a full TeX-source audit.

**Positive evidence found:** an explicit, already-published distinction
between VMFT and full gravitational EFT, together with an explicit spin
restriction in the closest additional AdS3 inversion comparison.
**Positive evidence not found:** a current primary statement identifying
this particular Delta=3/2 discrepancy as an unresolved community problem.
Historical future-work statements are not promoted to current status.
This bounded search cannot qualify community novelty.
