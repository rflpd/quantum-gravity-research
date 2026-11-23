# Leading scalar target and operator comparison

Date: 2026-10-01. Independent, bounded review of the SECOND observable,
the squared leading scalar OPE coefficient. Only this document was written.
The full-exchange-minus-stress-block completion is supplied by the parent's
separate argument and review and is not rederived here. No novelty,
publication-error, or physical-CFT
realization claim is made.

## Finding

**The stipulated pair K=-9, a1=-36 is a consistent formal two-chirality,
identical-scalar vacuum-residue target at physical D=3/2. Its leading OPE
coefficient can be compared directly to the local global-scalar a1, with
no additional Virasoro-to-global finite correction, under the stated
isolated-family and normalization assumptions. The sources do not establish
that this target is the physical lowest-scalar data of the specified minimal
Einstein-real-scalar EFT.**

There is also a narrower source-chain qualification: the target agrees with
2107's (2.36), after the additive convention in (2.24) and c=3/(2G) are
applied. The literal unsquared ratio in its (2.34) gives a different
coefficient. The explicit conversion supported by 1811's factorization is
to use TWO chiral residues and ONE identical-field multiplicity:

```text
r = -2pi Res S_(alpha_s,1) at alpha_s=2alpha,
C_formal,OOX^2 = 2 r rbar = 2 r^2,
r = 1 - 24 h^2/c + O(c^-2).

Delta_X - 2 Delta_O = -24 h^2/c + O(c^-2),
C_formal,OOX^2 = 2 - 96 h^2/c + O(c^-2).
h=3/4, 1/c=2G/3: K=-9, a1=-36.
```

This resolves commensurability of the specified coefficients; it does not
identify the two underlying physical models. The existing contact
exclusion should continue to say "stipulated formal target."

## Inputs and source locations

Read the current header of [RESEARCH_STATE](RESEARCH_STATE.md), the
[finite results](holographic_scalar_finite_results_20261001.md), the
[finite-spin audit](holographic_finite_spin_resolution_audit_20261001.md),
and the [review packet](holographic_static_entropy_review_packet_20261001.md).
Also checked the local finite and scalar-log arguments and normalization
review. Their exchange calculation and certified interval are inputs here,
not independently recertified results.

The primary equations were checked in the archived PDF-extracted texts,
with a fresh extraction of 2107's printed p. 12 directly from its PDF.
Versioned arXiv records and PDFs were also opened. Page references below
are PRINTED pages; the PDF viewer page is printed page plus one in both
papers.

| Primary source | Exact locations used |
| --- | --- |
| [1811.05710v4](https://arxiv.org/pdf/1811.05710v4) | (1.1), p. 4; (1.6), p. 5; block normalization (2.3), p. 12; leading residue (2.17), p. 18; VMFT definition (3.3), p. 22; pole and residue data (3.5)-(3.6), p. 23; section 3.2 and footnote 16, p. 25; global block (4.4), p. 31; (4.8)-(4.11), p. 32; (4.13), p. 33; footnote 25, p. 35; general residue (B.1), p. 53; (C.8) and following paragraph, p. 59. |
| [2107.07516v3](https://arxiv.org/pdf/2107.07516v3) | Leading coefficient (2.20), dimension scheme (2.22)-(2.23), and footnote 5, p. 10; additive squared-OPE definition (2.24), Ward coefficient (2.26), and stress contribution (2.30), p. 11; imported data (2.33)-(2.36), p. 12; stated bulk verification scope, p. 13. |

Archived PDFs and SHA-256:

```text
data/raw/holographic-ope-audit-v1/1811.05710v4.pdf
7182d31e753148d6c2de712a027bcead5d5ec88a7c89f8d49a2de27e01814e4c
data/raw/holographic-citation-audit-v1/2107.07516v3.pdf
0c0bdb8c73e1077e30e7261b61cfd38d7130fce185f7048c6c92299f1492f78a
```

## Residue, square, and multiplicity

This calculation can be checked without an asymptotic implementation of
the Barnes double gamma function. In 1811, (4.8) defines the expansion of
2pi times the residue. Equations (4.9) and (4.11), at m=0 and h1=h2=h,
give

```text
R^(0)(0)=-1, R^(2)(0)=4h^2,
2pi Res S = -1 + 4h^2 b^2 + O(b^4),
b^2 = 6/c + O(c^-2).
```

Thus the coefficient of the normalized CHIRAL block in (1.6) is
r=1-24h^2/c+..., not its square root. Despite the three-point-style
notation in (3.6), its operational definition is a block coefficient.
Equation (1.1) identifies the product of the two chiral coefficients as
the full squared OPE coefficient. Equation (4.10) supplies the same
product rule in the MFT limit. No extra square of that product is needed.

The single crossed vacuum product in 1811's (3.3) has leading coefficient
r*rbar, which tends to ONE. It was introduced for the O1 O2 correlator
with a single MFT contraction, (3.1). For the stipulated identical real
scalar extension, 2107's (2.20) fixes C_OOX^2=2, and (2.24) fixes the
even-spin multiplicity 1+(-1)^l. At l=0 this is ONE overall factor of two.
Applying that multiplicity to the factorized formal datum gives 2r^2.
This is an identical-field prescription for formal data, not a construction
of a complete identical-field CFT correlator.

In particular, do not multiply by two separately in each chirality, count
a spin-zero parity partner, or multiply again for the same two identical
contractions after using (2.24). Those choices would already give the
wrong leading coefficient. Conversely, using 2r retains only one chiral
residue correction. The distinct possibilities are

| Formal expression | Leading coefficient | Additive order-1/c term | Additive order-G term at h=3/4 |
| --- | ---: | ---: | ---: |
| r*rbar=r^2, one vacuum product | 1 | -48h^2 | -18 |
| 2r, literal ratio in 2107 (2.34) | 2 | -48h^2 | -18 |
| 2r*rbar=2r^2, stipulated identical scalar | 2 | -96h^2 | -36 |

The second and third rows differ even though both have the same free
normalization. Substituting alpha1=alpha2 into 1811's (2.17) shows that
the Barnes ratio printed in 2107's (2.34) is exactly r. Its printed
(2.36) instead corresponds to the third row, in the additive convention
of (2.24). Accordingly, "(2.34) expanded literally proves -36" is not a
valid source attribution. The defensible statement is that factorization
in 1811 plus the stipulated identical-field multiplicity gives -36, which
agrees with the coefficient stated in 2107 (2.36). This review does not
infer authorial intent or make a publication-error claim.

Changing the kernel variable from alpha to h creates no extra discrete
OPE normalization. The measure changes with the kernel: S_h dh=S_alpha
dalpha. The residue of this one-form at the transformed simple pole is
unchanged. Multiplying the discrete coefficient by dh/dalpha again would
double count the Jacobian.

For the energy datum, (3.5) at m=0 gives h_X=2h-2alpha^2. Both chiralities
therefore give Delta_X=4h-4alpha^2=4h-24h^2/c+.... This coefficient is a
dimension shift, not a spectral weight: the identical-field factor two
does not double it.

## Global versus Virasoro coefficient

Here the distinction between Virasoro primaries and global quasiprimaries
does not by itself invalidate the second observable. This follows from
the leading normalization, not from treating the entire two kinds of
block as interchangeable.

1811's (2.3) normalizes the unreduced chiral block to
z^(h_X-2h) with coefficient one. For identical scalars define the reduced
correlator by multiplying the full four-point function by
(z*zbar)^(2h). Both its Virasoro block and the global block

```text
g_X(z,zbar) = k_(2h_X)(z) k_(2hbar_X)(zbar),
k_(2q)(z) = z^q 2F1(q,q;2q;z)
```

then start with z^h_X zbar^hbar_X with coefficient one; the latter is
1811's (4.4) with identical external weights. A Virasoro module branches
into the global module generated by its highest-weight state with
coefficient ONE and additional global modules at higher levels. Thus the
coefficient of the same isolated highest-weight primary is the same in
both bases. The order-1/c change in the block does not produce a constant
renormalization of its leading monomial.

At h_X=hbar_X=3/2+O(G), descendants of X start above total dimension three.
The extra global quasiprimaries in its Virasoro module also start above
that dimension. Vacuum states have integer chiral levels; none has
weights (3/2,3/2). Hence there is no vacuum-to-scalar basis mixing at the
leading monomial. This supplies the concrete conversion for the present
comparison:

```text
C_global,OOX^2 = C_Virasoro,OOX^2,
a1_global = (2/3) a_00,Virasoro = -36  [formal target].
```

This statement concerns the leading scalar. It is not a claim that all
global double-trace coefficients equal Virasoro-primary coefficients:
higher global families can receive descendants of lower Virasoro
families. Nor does it establish isolation in an unspecified physical CFT.
Other primaries or degeneracies must be excluded separately. If several
dimension-three scalars are present, the leading diagonal coefficient
measures a sum of squared couplings and its logarithm a coupling-weighted
dimension-shift matrix, not one identified state's two data.

## Identity block at order G z^3

There IS an identity-family contribution with the same power on the
diagonal z=zbar. It is not a scalar contribution. For fixed light external
weight h, the Ward normalization in 2107 (2.26), with <TT>=c/2, gives

```text
V_vac(z) Vbar_vac(zbar)
  = 1 + (2h^2/c)[k4(z)+k4(zbar)] + O(c^-2),
k4(z) = z^2 2F1(2,2;4;z) = z^2 + z^3 + O(z^4).
```

At this order the global stress block already includes the vacuum
descendants that contribute; a separate additional Virasoro-vacuum
correction at this order would count them twice. At h=3/4,

```text
F1_vac(z,z) = (8h^2/3) k4(z) = (3/2)(z^2+z^3)+O(z^4).
```

The cubic term is from the level-one descendants of T and Tbar, with
weights (3,0) and (0,3), not (3/2,3/2). In a two-variable OPE their
monomials are distinct. On the diagonal they have to be subtracted before
calling the remaining finite coefficient a1:

```text
a1 = lim_(z->0+) { [F1(z,z)-(3/2)k4(z)]/z^3 - 2K log(z) }.
```

Subtracting only the leading quadratic stress term would return a1+3/2.
The current local finite argument specifies the entire stress block and
its script uses that subtraction. There is therefore no new -3/2 shift
to apply to the reported a1, and no identity-family scalar term to append
to 2r^2. This checks the observable definition, not the parent's exchange
evaluation.

An independent small-z check of the formal residue uses just ONE crossed
vacuum block, without constructing an exchange completion. Its reduced
diagonal contribution is

```text
F_t(z,z) = [z/(1-z)]^(4h) [1+(4h^2/c)k4(1-z)] + O(c^-2),
k4(1-z) = -6 log(z)-12+O(z log(z)).
```

Its leading scalar thus has dimension shift -24h^2/c and coefficient
1-48h^2/c, precisely r^2. Applying the stipulated identical-field factor
to that scalar datum gives 2-96h^2/c. This elementary block check directly
tests the finite constant and bypasses both Barnes functions and the
global-versus-Virasoro naming issue. It does not establish that summing
vacuum blocks gives a physical correlator.

## External dimension and normalization scheme

2107 (2.22)-(2.23), p. 10, and footnote 5 distinguish the infinite-c h
from the full external weight:

```text
Delta_O = 2h + 2 delta_h/c + ...,
Delta_X = 4h + (gamma_00+4 delta_h)/c + ...,
Delta_X - 2Delta_O = gamma_00/c + ... .
```

The local fixed-physical-D convention is obtained by expressing everything
in D=Delta_O. For this lowest scalar C_MFT^2=2 for every D, so the external
dimension reparametrization induces NO derivative-of-MFT-coefficient
contribution to a1. Substituting h_phys for h in the already order-1/c
residue correction changes it only at order c^-2. This is special to the
lowest coefficient; the general C_n C_(n+l) in (2.24) depends on h.

Explicitly, if D(G)=D0+G d1 along a bare-mass family, then

```text
F0(z,z;D) = 1 + z^(2D) + [z/(1-z)]^(2D),
F1_along_family = F1_fixed_D + d1 partial_D F0,
partial_D F0 = 4 z^(2D) log(z) + o(z^(2D)).
```

The leading scalar logarithm changes from 2K to 2K+4d1, while its
nonlogarithmic a1 does not change. Using the connected dimension shift
and the physical external prefactor removes this logarithmic scheme
term. Holding the physical two-point norms of both O and X at one is
essential: arbitrary rescalings of unnormalized operators are not a
conversion between physical squared OPE coefficients.

Likewise, a finite constant extracted in a different radial variable or
with a differently normalized block must first be returned to the
unit-leading z convention. Replacing log(z) by log(kappa*z) while keeping
the same expansion would shift the labeled constant by -2K log(kappa).
The present comparison uses the same cross-ratio and unit-leading blocks,
so it supplies no adjustable constant of that kind. Entropy-amplitude
conventions in 2107 (2.32) are not used to define this OPE target; (2.24)
is the explicit definition relevant here.

## Physical status and remaining work

The source qualification applies to a1 as well as K. Section 3.1 of 1811,
p. 22, defines VMFT by a single product of vacuum blocks and explicitly
does not promote it to a single-valued physical Euclidean correlator.
Its section 3.2, p. 25, footnote 16 excludes discrete-times-discrete
states from the stated large-spin universality sector. The scalar under
discussion is precisely discrete-times-discrete. Footnote 25, p. 35,
distinguishes vacuum-block data from the gravitational Witten diagram's
additional double-trace exchanges. Appendix C.2, p. 59 after (C.8), also
explains why low-spin data can be missed by a vanishing double
discontinuity. Those omitted contributions can affect finite OPE residues,
not only dimensions.

2107's section 2.4 attributes both dimension and OPE corrections to stress
crossing with no independent scalar quartic and imports the displayed
numbers. The paper does not supply in these passages a full spin-zero
crossing calculation identifying the imported a_00 with the minimal EFT's
coefficient. Its p. 13 limits the advertised bulk reproduction to the
first line of (2.37); that is not an independent verification of this
scalar OPE constant. No explicit physical CFT realizing the stipulated
pair at D=3/2 is identified by this source chain.

Established by this review:

- The chiral residue expansion, its two-chirality product, and the single
  identical-field multiplicity yield K=-9, a1=-36 as formal data.
- The literal (2.34) and the factorized prescription must be distinguished
  when attributing the second coefficient to the sources.
- For the isolated lowest scalar and standard unit norms, the leading
  global and Virasoro squared coefficients coincide. The local full stress
  subtraction removes the only specified order-G diagonal z^3 vacuum
  contamination. No additional basis or mass-scheme correction is found.
- Thus the local one-contact comparison is commensurable as a conditional
  comparison to those formal data. It is not thereby a comparison of two
  documented physical CFT observables.

## Parent completion result and closure

The subsequently supplied
[stress-completion argument](holographic_stress_completion_argument_20261001.md)
and [separate review](holographic_stress_completion_review_20261001.md)
derive K_S=-9 and a1_S=-36 for their specified three-channel sum S of
Ward-normalized stress blocks, using the same full direct-stress
subtraction. They also establish nonzero Euclidean monodromy for S.
These results agree with the normalization established here. Equality of
the two leading coefficients does not identify S with full VMFT, nor does
it identify either with a physical scalar four-point function.

The parent's difference F1_full-S now supplies a concrete comparison with
omitted completion terms. Its derivation belongs to those documents; it
is not an additional independent determination of the full-exchange a1
in this audit. The physical single-valuedness obstruction for S is distinct
from the successful coefficient-normalization check.

**Bounded audit closed:** the second datum is commensurable as stipulated;
no further block-basis, identical-field, identity-descendant, or
external-dimension correction to the local a1 is required under the stated
assumptions. No exhaustive literature search is needed for this conclusion.

Physical identifications not established by this check:

- Whether a specified physical completion has this isolated scalar with
  precisely the factorized formal squared coupling and connected shift.
- Identification of the parent's entire S with VMFT, or a unique physical
  completion inferred from its two leading coefficients and monodromy.
- A physical operator-identification or mixing analysis in any proposed
  microscopic CFT beyond the stipulated minimal EFT field content.

Read-only checks used the ordinary-gamma form of 1811 (2.17) at 70-digit
working precision. At h=3/4 and b=0.001 the G-normalized shifts were
K=-9.000014999998, 2r: -18.000039358803, and 2r^2: -36.000038217516,
approaching the analytic coefficients above as b decreases. Symbolic
expansion independently checked k4(z)=z^2+z^3+... and
k4(1-z)=-6log(z)-12+.... These checks support the convention algebra;
they do not replace a finite-c physical completion or certify the parent's
exchange result. No code, report, baseline, or other research document
was edited.
