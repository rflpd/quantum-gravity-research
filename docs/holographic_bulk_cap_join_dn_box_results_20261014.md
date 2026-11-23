# DN Box Dependence: Failed Physical-Limit Check

The preceding turn made progress by establishing empirical fixed-box
resolution stability. This turn tests the distinct boundary-location
condition and finds that it fails at the preregistered tolerance 0.001.

| Box (L,T,Z) | Response | Relative change from baseline |
| --- | ---: | ---: |
| (3,4,2) | 3.1043820872156274e-5 | baseline |
| (4,4,2) | 2.950188349582955e-5 | 0.0496697 |
| (3,5,2) | 3.100334187026303e-5 | 0.00130393 |
| (3,4,3) | 4.4120207442905096e-5 | 0.42122349 |
| (4,5,3) | 3.9720567031623376e-5 | 0.27949994 |
| (4,5,3), higher resolution | 3.9721051019465096e-5 | see below |

Largest-box combined resolution change is 1.21848e-5 and passes its
separate gate. It changes several orders simultaneously, so cancellation
is possible; intermediate boxes lack independent resolution refinements.
Do not interpret it as a rigorous error bar or complete convergence proof.

Production and full --verify replay both finish with exit1 because box
gates fail. Replay itself matches all numbers and 13 provenance hashes.
Six focused DN tests pass, including supplemental domain/basis checks.
No full-suite claim. Original reports remain unchanged.

Report: data/derived/holographic-bulk-cap-join-dn-box-v1/report.json
SHA256: 0161339994fa4808a0a82a6ca86e9e6da9c6d8383d4c8d3ff8467ac29e56c3ee

Reproduce with OPENBLAS_NUM_THREADS=1 and OMP_NUM_THREADS=1:

```
python3 scripts/holographic_bulk_cap_join_dn_box.py --verify
python3 -m unittest discover -s tests -p 'test_holographic_bulk_cap_join_dn*.py'
```

## Independent Challenge and Interpretation

Darwin found no normalization or module-constant propagation error.
Sine factors 1/sqrt(L),1/sqrt(T), source projections, radial factor and
frequencies consistently follow box dimensions. Physical source and
perturbation are unchanged. Reviewer identified the combined-resolution
limitation above and recommended radial wall removal first.

[Weighted-form argument](holographic_bulk_cap_join_dn_domain_20261014.md)
resolves the finite-box compatible-source/corner approximation issue for
this specified weighted form, without asserting unweighted finite energy.
Darwin independently checked the bound and its domain qualifications.

Clarification to the previous DN results' generic source caveat: this
specific probe preserves conformal boundary g0, so delta S[g0]=0 for
the boundary heat source with all other preparation parameters fixed.
Generic pending source/reference derivatives do not demonstrate a missing
nonzero heat derivative here. No statement about arbitrary normal-jet
finite counterterms or the complete gravitational join variation follows.

## Next Required Step

Replace the upper Dirichlet wall radial factor with exp(-Ez), integrate
the same weighted form to infinity with controlled tails, and compare
against increasing Z at fixed lateral box. Then remove lateral walls
with independent resolution checks. As lateral boxes grow, Emin falls,
so radial control must remain valid jointly. No fitted correction or
subtraction of the observed box dependence is authorized.

This is one fixed-source covariance derivative, not entropy. State
selection, selected modular surface term, QES and missing matter remain
unresolved; the full objective stays active. All owned jobs terminal.
