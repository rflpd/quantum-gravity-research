# Black-Hole Eikonal Hierarchy Audit

The omitted cubic-curvature term cannot be dropped merely because its
highest-derivative contraction vanished in the local plane-wave calculation.
For the known one-real-scalar coefficients, the leading real polarization
splitting from R4 is smaller than that from R3 in our conservative low-energy
screen. This is a known-physics consistency result, not a discovery, observed
anomaly, new theory or finite-ell black-hole frequency calculation.

An unresolved sign discrepancy is preserved: the literal static quartic
potential in arXiv2407.12080v2 gives the opposite leading real frequency
shift from its positive local dispersion relation. A later primary HTML
calculation supports the latter sign in the equal-coupling limit. No journal
version comparison or author confirmation was made, so this is a conditional
source-consistency issue, NOT a confirmed published error. No combined signed
physical prediction is emitted.

## Sources And Scope

[Cano and David, arXiv2407.12080v2](https://arxiv.org/abs/2407.12080v2)
supplies the static eikonal potentials, polarization labels and dispersion
relation. Selected PDF equations 1-11,18-19,24 and appendix A.2/A.3 were
reviewed; page images 3 and 4 were visually inspected. Their cubic expansion
loses its k^4 and k^3 pieces but retains order-k^2 terms, including derivatives
of the polarization. Thus our earlier principal-symbol zero is not a zero
of the complete cubic response.

[de Rham, Francfort and Zhang, arXiv2005.13923v3](https://arxiv.org/abs/2005.13923v3)
provides the frame and derivative-hierarchy checks. Its radial low-energy
sound speed must not be substituted for a circular ray's angular dispersion.
We do not implement its full master equation in this batch.

The [later eikonal study, arXiv2509.08664v2](https://arxiv.org/html/2509.08664v2)
is a selected-HTML sign and method crosscheck only. Its equal-quartic-coupling
model is not the scalar ratio-11 model. No high-spin or near-critical results
were imported. The HTML version header and rendered title give different
dates; no revision chronology is inferred. The separate
[arXiv2510.17962v2 lead](https://arxiv.org/abs/2510.17962v2) was metadata-only,
not a calculation input. No third PDF was acquired.

Exact extraction, artifact hashes and reviewed equations are recorded in
`data/index/eikonal_hierarchy_matching_v1.json`. Wilson coefficients come
from the previously pinned heavy-curvature and quartic-amplitude sources;
they are inputs, not newly reproduced loop amplitudes.

## Cancel The Unknown Common Term

Use c=hbar=1, geometric black-hole mass M, scalar mass m, and the action

```text
S = integral sqrt(-g) [R + lambda I3 + epsilon1 C^2
                        + epsilon2 Cdual^2]/(16 pi G).
```

For even parity, q=+1,-1. At leading real eikonal order, replace the source's
l by L=ell+1/2. This is an angular convention, not a derivation of subleading
finite-ell terms. Write Delta=r(r-2M), V0=omega^2 r^4-L^2 Delta. At the GR
circular peak,

```text
r0=3M, omega0^2=L^2/(27M^2), V0(r0)=partial_r V0(r0)=0,
delta omega/omega0 = -delta V(r0)/(2 omega0^2 r0^4).
```

The first-order peak displacement does not change the height because V0 is
stationary. We omit imaginary and subleading terms and impose no global QNM
boundary conditions. The displayed source cubic potential is

```text
delta V6(q) = -360 lambda L^2 M(7M-3r)Delta/(q r^6)
              + lambda L^2 delta V0_common.
```

The unknown common term cancels in q+ minus q-. Its individual contribution
must NOT be set to zero in a physical prediction. Evaluation at r0 gives

```text
S6 = (delta omega_q+ - delta omega_q-)/omega0
   = -(80/81) lambda/M^4.
```

The code tests exact common-term cancellation and independent mass/angular
scalings. It leaves the individual total cubic shift null.

## Preserve The Quartic Sign Issue

The literal Eq.11 quartic potential has prefactor -576. Its two polarizations
therefore give, in this same leading peak calculation,

```text
(delta omega_i/omega0)_literal = +(64/729) epsilon_i L^2/M^6.
```

The independent local action variation completed in the previous batch,
consistent with Eq.18's positive k^2 correction, instead gives

```text
delta n_eff_i = 128 epsilon_i h^2 omega0^2, h^2=1/(9M^4),
k^2 = -3E^2 + L^2/(9M^2) = E0^2 delta n_eff_i,
delta E/E0 = -delta n_eff_i/6 = -(64/729) epsilon_i L^2/M^6.
```

The absolute values match exactly and the signs oppose. Setting both
epsilon_i=alpha removes any ambiguity from exchanging polarization labels:
the common shift still has opposite signs. The later HTML Eqs.96-100 give
the positive static correction +1152 alpha M^2 L^4 Delta/r^8, using the
angular normalization integral S^2 dx=2pi. That yields the local-action sign.
It is corroboration from a related author team, not external replication of
our entire calculation or an author-confirmed correction to the earlier PDF.

The ledger deliberately has `source_quartic_sign_consistent=false` while
`all_arithmetic_checks_pass=true`. Tests pass because they correctly expose
the disagreement, not because that scientific gate has been cleared.
No silent sign change, claimed cancellation, or combined spectrum is used.

## Magnitude Hierarchy

The known single real scalar coefficients, in the above action convention,
are

```text
lambda   = G/(30240 pi m^2),
epsilon1 = 11 G/(604800 pi m^4),
epsilon2 =    G/(604800 pi m^4).
```

Taking the magnitude of the polarization difference avoids the unresolved
quartic sign. The local phase result and literal potential agree in magnitude:

```text
abs(S8/S6) = (2/45) [L/(mM)]^2
           = (2/5) (omega_local/m)^2,
omega_local = L/(3M) at r=3M.
```

Consequently our declared omega_local/m <= 0.1 screen implies a ratio <=
1/250 = 0.004. This bounds these TWO LEADING CONTRIBUTIONS in this selected
single-scalar model. It is not a rigorous bound on the complete EFT remainder,
all species, bare UV operators, finite-ell corrections, or observations.

Formal equality of the magnitudes needs omega_local/m=sqrt(5/2), about1.581,
outside that screen. Small eta alone does not impose the local-energy screen
and does not establish control over every omitted operator. We do not claim
omega_local<m is a necessary condition for every possible null observable;
the condition is deliberately conservative here. No frequency scan was used
to manufacture an enhancement or cancellation.

## Fixed Domain Checks

Set u=mM and affine energy E=1. The four diagnostic scales are

```text
sqrt(abs(H))/m         = 1/(sqrt(3) u),
sqrt(abs(H))/omega_inf = 3/L,
eta                    = L/(9 u^2),
omega_local/m          = L/(3 u).
```

Each ceiling was fixed at0.1 before calculation. The 18 settings combine
u=10,100,1000 and ell=2,10,30,100,300,1000. Only these pass all four screens:

| mM | ell | L | abs(S8/S6), leading only |
| --- | --- | --- | --- |
| 1000 | 30 | 30.5 | 0.0000413444444 |
| 1000 | 100 | 100.5 | 0.0004489 |

At mM=1000, ell=300, eta is small but the local-energy ceiling is exceeded.
At mM=10, ell=30, eta is still below0.1 even though omega_local/m>1. These
fixed negative controls demonstrate that eta cannot replace all the screens.
The low-ell rows are diagnostics and NOT trusted eikonal mode predictions.

Exact GR isospectrality allows cancellation of its shared frequency in a
polarization difference. It does not bound unknown finite-ell EFT terms.
No measured amplitude, detectability or complete uncertainty follows from
this hierarchy, and no numerical value of the absolute quantum coupling
G/M^2 was selected to claim an observable signal.

## Reproduction And Resources

```bash
.venv/bin/python scripts/audit_eikonal_hierarchy_sources.py
.venv/bin/python scripts/eikonal_hierarchy.py
.venv/bin/python -m unittest discover -s tests -p 'test_eikonal_hierarchy.py' -v
.venv/bin/python -m unittest discover -s tests -v
```

Both default source validation and calculation are offline; missing sources
can be recovered with the source helper's explicit `--fetch-sources` option.
Local hashes establish retained-byte identity, not publisher attestation.

Contract SHA256 `fdae82c94ec0af15ab51d99ce9e724d8e1f0a93d773ca5cb667b7a0975926583`.
Config SHA256 `51f393fc2831d6676464159c7616f478c8e375fcafd4ceace494c4695cc6b8e4`.
Matching index SHA256 `0ddab75274e156e5fb4606eb4694970382f833c3f801246c405142f149900633`.
Code SHA256 `048ad24bc3a908caedfae90a4d1792f6a57b3abbe1540df2e1b665c75d7a2119`.
Tests SHA256 `c85789b13eb0717ae7e6f867894375a32912e5696d694afe9d090b35a749e79c`.

Science ledger `data/derived/eikonal-hierarchy-v1/hierarchy_20260918T185113445317Z.json`,
SHA256 `7735cdb6559ad6f7b9af960b861486d4232011430920dd5ad61ab7b052544595`.
20,226 bytes; one worker; 0.010160 s including source-record validation.
Ten new tests passed first run in0.017s. All **289 main tests pass in16.678s**.
Separate native/ringdown suites were not rerun. Exact same-code replay checks
all17 scientific fields and unchanged source records. Replay and offline
source receipts are in `data/verification/discovery_eikonal_*20260918.log`.
This replay is not an external independent replication.

Acquired PDFs are635,786 and237,617 bytes, plus750 receipt bytes: **874,153
new source/receipt bytes**, cumulative **2,177,037,652 bytes**. PDFs, extracted
text and inspected page images remain local. About140.16GB free before the
checkpoint, above the100GiB reserve. The1MB ledger cap does not apply to
diagnostic PDF renderings. HTTP was serial; using32workers for exact rational
arithmetic of this size would add overhead rather than useful throughput.

No arithmetic/test/download failure occurred. Browser access to an earlier
2005.13923v2 HTML route returned429; v3 and the two contracted PDF fetches
succeeded. Exploratory lookups for a guessed older extracted-text path and
an absent AGENTS.md failed harmlessly; no evidence was inferred from them.
No packages, author-code execution, QNM solves, observational downloads,
data fits, paid work, outreach or deletion. All launched jobs finished.

## Decision And Next Gate

Do not use the isolated quartic phase as the leading heavy-field black-hole
prediction. Keep the full cubic response in scope and retain the magnitude
hierarchy even while the quartic source sign is unresolved.

Next perform a bounded version/convention check of the quartic sign using
the official publication and its source derivation. Do not call a typo a
discovery or silently adopt a repair. Then identify what the genuinely
finite-mass curved response would add beyond known local coefficients,
including state, contact terms, full Ward identity and causal contour.
No broader scan, high-spin substitution or new observational download is
justified by this result alone. The standing discovery goal remains ACTIVE.
