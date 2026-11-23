# Prospective phase-balanced convolution pilot

2026-10-24. Freeze before running new convolution evaluations. The
algebraic input is holographic_mixed_mellin_convolution_next_20261024.md.
Keep D=3/2,H=1, the reduced S_N truncation and exact regular constant.
This changes the evaluation of the SAME finite lattice; it is not a
new physical correlator or a source-integration result.

1. Implement the two linear convolutions with zero padding to at least
   4n+1. Construct each Gamma/tilt combination in one logarithmic exponent.
   Recompute the midpoint tilt for EACH transformed channel. Retain
   complex values, the original continued logs, all three channels and
   the explicit residue. Use compensated real/imaginary final sums.
2. Replay the18retained cases in the complex-exchange report. Use its
   exact grids and saved logs; compare each channel and total against
   the retained arrays. Require absolute discrepancy<2e-11. Check
   conjugacy and crossing to2e-11*(1+|value|); retain original hashes.
3. Independently compute small finite double sums with80digit mpmath,
   original Gamma products and explicit pole weights, without importing
   the convolution implementation's kernel or spectral helper. Use
   N=32,h=.25,cutoff1,c=.25 and.30; log pairs
   (-1,-.2),(-1+.5i,-.2-.7i),(-1+4.8i,-.2), and their conjugates where
   distinct. These include unequal, large and opposite tilts. Require
   normalized discrepancy |difference|/(1+|reference|)<5e-12.
4. Deliberately use circular convolution, and separately omit the third
   tilt, on the small high-phase control (-1+4.8i,-.2). Each must change
   the seed by>1e-6. The valid implementation must reject zero/outside
   phase gaps and invalid grids. These controls test specific mistakes,
   not full numerical accuracy.
5. Evaluate the source-uniform1e-8partial-budget grid N4096,h.03,cutoff160,
   c=.25 with O(n) sequences. Test the six original configurations and
   two synthetic tube probes with bounding real logs from combined.json:
   let t=2pi-eta_*-0.02, choose imaginary pairs (Im LU,Im LV)=(t,0)
   and(0,t). Synthetic probes are not claimed to be physical source
   configurations. Compare normal and doubled FFT padding to normalized
   tolerance5e-11 and retain all channel diagnostics.
6. On the first physical nonzero-s probe and the first synthetic probe,
   compare every seed to a direct balanced DOUBLE sum in row blocks of
   at most32, using compensated final sums. Never allocate the complete
   square matrix. Require normalized discrepancy<5e-11. This tests the
   FFT independently of linear convolution, but shares binary64 special
   functions; it is not a high-precision large-lattice reference.
7. Record elapsed kernel-build and evaluation times, sequence sizes,
   traced memory peak and process peak RSS. Report what each memory
   measurement includes. The old spectral sum already uses4n+1distinct
   sums. Do not misrepresent its complexity or claim a measured old/new
   speedup without running comparable code. Cache fixed-grid arrays;
   never reset continued branches or fit values to known entropy targets.
8. Obtain an independent model review of algebra, numerical failure
   modes and interpretation. Separate successful finite-case tests from
   a uniform floating-point bound. No full source integration, dense
   production, physical bulk-state fit or entropy completion follows.

Use up to32independent workers, each with all six scientific thread
variables1. Outputs refuse overwrite in
data/derived/holographic-mixed-mellin-convolution-v1. Preserve failures
and record script/protocol/input SHA256. If a gate fails, retain the run
and document an additional correction/protocol before changing thresholds
or algorithms. The original branch files and numerical reports are frozen.
