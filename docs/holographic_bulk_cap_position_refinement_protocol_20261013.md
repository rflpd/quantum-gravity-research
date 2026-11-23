# Position pilot refinement after retained grid failure

The v1 report failed the frozen1% grid criterion (2.1453% change).
Its report, original script and tests remain in the v1 directory. Do
not overwrite or relabel it as passing. The original protocol is unchanged.

Refine to centered ODD grids to avoid scalar and external-tensor Nyquist
ambiguities. Evaluate observation points spectrally, rather than requiring
grid alignment. Coordinate reflection index is (N-1-j)%N, while frequency
reflection remains (-j)%N. Check wall constraints AFTER reconstructing
the real slope field, not just on pre-inverse Fourier coefficients.

Configurations (N,halfwidth,source,radial): (189,6,16,12),
(255,6,16,12), (255,6,24,12), (341,6*341/255,16,12), (255,6,16,8).
The box comparison preserves dx exactly by the stated halfwidth ratio.
Keep all v1 numerical acceptance thresholds unchanged. This remains a
periodic pilot, not a certified whole-plane reconstruction or physical
inverse. Source/grid/box errors must remain separately visible.
