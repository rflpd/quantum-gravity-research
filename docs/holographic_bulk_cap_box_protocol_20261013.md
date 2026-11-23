# Fixed-spacing periodic-image refinement

Preserve the position-v2 report. Its origin has1.23% box sensitivity,
although the combined two-point criterion passed. Continue the SAME
periodic pilot at dx=12/255, ell=.16, wall=.08, z=.2 and source16x32,
radial12. Add (N,halfwidth)=(425,10),(511,6*511/255), two processes.
Use previous (341,6*341/255) as the smaller-box anchor.

At each point independently, compare consecutive box tensors using the
Frobenius norm (double weight for xy). Require the last difference
smaller than the preceding difference AND <.005 relative. Retain wall
and zero-trace checks <1e-10. Report the fixed-spacing metric estimates
without extrapolating or deleting constant modes. These are empirical
finite-box differences, not a certified remaining image-error bound.

Verify every input hash of the retained position-v2 report before using
its anchor. Replay new calculations and hash the old report as an input.
Do not call this the whole-plane metric or physical inverse on success.
