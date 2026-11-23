# Channel Certificate Observable Audit

## Decision

Current empirical application is UNQUALIFIED. The mathematical certificate
survives bounded leakage, but we have not acquired measurements that establish
its inputs. Stop further toy-channel expansion by default. This is a failure
of this local application gate, not a disproof of the published theorem or a
claim that suitable experiments cannot be performed.

## Sources And Version Boundaries

- Plavala, PRD113085004, https://doi.org/10.1103/87dc-qt73:
  pinned local publisher PDF, corrected September 11, 2026. Sections III-IV
  invoke verification experiments and explicit transfer assumptions. Section
  IVB assumes the cesium/tungsten verification and uses projected precision;
  Appendix B retains exact basis populations. Its numerical repository is not
  an experimental likelihood. The local 450-micrometre benchmark differs from
  the quantitative 5.3-centimetre example. Do not transfer its thresholds.
- Plavala, Nimmrichter and Kleinmann, https://arxiv.org/html/2502.03489v2:
  March 23, 2026 version. Proposes an asymmetric two-source interferometer,
  suppressing the classical-limit contribution. The displayed signal is a
  recombination projection; the paper does not report its completed measurement.
  Existing gravitational Aharonov-Bohm observations alone do not establish the
  proposed dynamics test. Keep this later preprint version distinct from the
  November 2025 journal record. Captured locally with SHA256.
- Panda et al., https://www.nature.com/articles/s41586-024-07561-3:
  completed lattice gravimetry, reporting 33.3 +/-5.6 statistical +/-2.7
  systematic nm/s^2, consistent with Newtonian gravity. Publisher links
  https://doi.org/10.5281/zenodo.10995225; analysis code is on request.
  Metadata's older title differs, but its arXiv2310.01344 link and publisher
  reference63 identify the deposit. Four files listed. Three small figure
  tables were acquired and verified; the 2,446,506-byte extended table was not.

## Requirement Mapping

| Required input | Evidence inspected | Status |
|---|---|---|
| Known ideal phases and geometry | Benchmark constants and proposed configurations | Model input, not fitted experiment |
| Four basis-conditioned leakage bounds | No such calibrated intervals in acquired figure tables | Missing |
| Complex matched single-bit-flip transfer coefficients | Proposed interference signal; acceleration summaries in deposit | Not established |
| Preparation and readout error control | No joint channel-calibration record acquired | Missing |
| Simultaneous uncertainty coverage | Individual acceleration errors are not channel intervals | Missing |
| Transfer from atom/source experiment to two mesoscopic systems | Explicit mass-product or symmetry/delocalization assumptions | Assumption, not data |
| CP and gravitational attribution | Required separately by local proof | Not measured by these tables |

This mapping is our inference from the inspected sources, not a claim to have
audited every supplement or ruled out newer experimental work worldwide.
The bounded search did not establish a completed implementation of the proposal.

## Why Phase Sensitivity Alone Is Insufficient

In a simplified fringe model P(phi)=[1+v cos(phi+theta)]/2, uncertainty on theta
does not by itself bound v or channel leakage. With preparation/readout factors,
v_observed=v_preparation*v_channel*v_readout; identifying one factor needs
calibration or justified bounds on the others. Inferring a complex channel
coefficient further requires connecting the input and measurement operators
to that coefficient. Sensitivity forecasts must not be relabelled as measured
confidence intervals. This is an elementary identifiability observation, not
a claim that the cited experiment's own reported acceleration is invalid.

## Preserved Artifacts And Next Action

data/raw/gme-observable-audit-v1/: proposal HTML and Zenodo JSON, 274253 bytes.
data/raw/lattice-figure-pilot-v1/: three CSVs, 14425 bytes. HTTP200 and original
publisher MD5 checked for every CSV; SHA256, UTC, URLs and runner hashes retained.
Fig3a has 553 data rows, two columns: acceleration means and stated Std.
Fig3b has 15 bins and some symbolic Sqrt entries; Fig3d has three headerless
rows containing Mathematica Around expressions. Do not eval these strings or
pretend all columns are numeric without an explicit schema.

Next bounded action: read the gravimetry methods to determine the meaning of
Std and ordering/grouping of the 553 points; reproduce only the published
acceleration summary with its stated error treatment. Gate any new-physics
fit on apparatus geometry, covariance/systematics and likelihood availability.
No scanning residuals for significance, gravity-quantization inference, or
new discovery label from a summary-statistic match. This is a separate empirical
calibration route, not a repair of the missing entanglement-channel measurement.
No external contact, bulk download, fitting or long-running process this batch.
