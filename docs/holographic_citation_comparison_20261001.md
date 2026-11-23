# Primary source comparison and remaining literature gaps

October 1, 2026. This is a partial citation audit. The original protocol's
requirement to screen every abstract has not been completed. The archive
contains 106 incoming citation links and 104 distinct INSPIRE records, not
necessarily 104 distinct works. Database coverage is not literature coverage.
A long abstract listing was truncated during inspection; it is not counted
as a completed review of those abstracts. The machine-readable register
deliberately leaves unrecorded reviews pending.

## Scope of the comparisons

| Primary source | Sections checked | Consequence for our claim |
| --- | --- | --- |
| [Grace and Guha, 2106.05533v3](https://arxiv.org/abs/2106.05533v3) | II; III, Theorems 2-3 | The stated proofs concern finite-dimensional or truncatable state spaces and support-preserving matrix perturbations. Their cubic-order expansion alone does not establish our cutoff-uniform weighted norm bound. This is overlapping machinery, not evidence of our novelty. |
| [Lashkari, Liu and Rajagopal, JHEP11(2023)097](https://doi.org/10.1007/JHEP11(2023)097) | 2.1, especially 2.8-2.10 | The expansion variable is a bounded resummation of a relative positive-operator perturbation. Common domains and vector convergence conditions remain. It cannot simply be identified with our signed state functional or its L4 norm. The published PDF was checked, not just the older arXiv text. |
| [Lashkari, Liu and Rajagopal, 1811.05052v2](https://arxiv.org/abs/1811.05052v2) | Appendix H, especially H.3 | Relative modular operators, invertibility, Tomita-analytic vectors and closed-operator arguments address real domain issues. Density of states alone does not give the entropy convergence or quantitative remainder needed here. |
| [Dey, Dutta and Ezhuthachan, 2606.17625v1](https://arxiv.org/abs/2606.17625v1) | Introduction; 3.2-3.3; 4 | Direct overlap with time-dependent scalar entropy plus backreaction at G^0. The state involves primary/global-descendant superpositions, not a replacement by a Gaussian covariance. Section 4 identifies next-order bulk entropy as unavailable to the authors and cites reference 32. This is recent positive evidence of an unfinished calculation, not a conclusive current-community survey. |
| [Belin and Colin-Ellerin, 2107.07516v3](https://arxiv.org/abs/2107.07516v3) | 1.1; 5.1-5.3 | Reference 32 above. The next-order area result leaves bulk entropy and the entropy-induced surface displacement unfinished. Section 5.1 lists background-metric, surface-shape, and gravity-corrected scalar-sector contributions. Free Gaussian Wick contractions alone do not supply the last term. This gives a concrete higher-order feasibility target, not a solved extension. |

All five PDFs and extracted texts now have local URL, timestamp, byte-count
and SHA-256 receipts under `data/raw/holographic-citation-audit-v1`.
Extraction emitted no stderr. This is an integrity statement, not a claim
that every formula in the PDFs has been visually checked. Equation numbering
in the arXiv HTML and PDF differs: cite sections or specify the format.

## Hypothesis comparison with our working proof

Our finite estimate starts from an actually positive convex path between
states with faithful reference. It controls a finite Taylor remainder through
a Schatten-resolvent integral; it never needs convergence of an infinite
operator-logarithm series. Its L4 bound is then passed through restrictions
of the same pair of normal functionals on increasing subalgebras.

The comparison above does not discharge the physical L4 membership, common
algebra, Hessian identification, or entropy convergence steps. Those steps
are written in our existing proof chain and need specialist scrutiny. A
source's general domain machinery cannot substitute for checking our
unbounded products and limits. Conversely, identifying different hypotheses
does not establish that our result is stronger or unpublished.

## Precise unresolved questions

1. Original candidate: is our explicit cutoff-independent cubic remainder
   for the specified non-Gaussian AdS3 state new, or an application of an
   existing weighted-relative-entropy theorem? Still unqualified.
2. Source-supported extension candidate: can the omitted O(G) bulk terms
   for the one-particle scalar be computed and combined with the known area
   response to recover the corresponding CFT entropy, including cancellations?
   Recently described as unfinished, but later citations and model assumptions
   still need checking. Not answered by our G^0 inequality.

Two targeted web searches for the next part of the 2021 work and later bulk
corrections did not establish a completed solution. This is not evidence of
absence. Before expanding the calculation, inspect incoming citations to
2107.07516 and 2606.17625, check state and renormalization conventions, and
produce a term-by-term feasibility decision. No broad download or numerical
parameter scan is justified by the present evidence.

## Recovery record

Three prior continuations could not execute local commands because of
`bwrap: loopback: Failed RTM_NEWADDR: Operation not permitted`. Two attempted
research-note writes failed. Their claims were not saved as local evidence.
Execution recovered in this continuation. The original citation index was
replayed exactly before new work. The driven-map diagnostic is now recorded
separately; no failed note is described as having existed on disk.
