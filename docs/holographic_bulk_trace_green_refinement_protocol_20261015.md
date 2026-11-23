# Trace-Amplitude Refinement After Retained Failures

Keep the existing actual-source and nonperiodic H3 convolution unchanged.
Keep all previous failures and the1e-3 componentwise threshold. This batch
uses16 process workers with BLAS/OMP threads1 and independently checkpoints
104 radial slices. It must not overwrite the initial report.

Configurations, all with compact epsilon.04,R.4 and heat width.16:

| Case | Source | Spatial size | Box length | Radial order per segment |
|---|---:|---:|---:|---:|
| Baseline | 16 | 257 | 10 | 8 |
| Source | 24 | 257 | 10 | 8 |
| Spatial | 16 | 385 | 10 | 8 |
| Box20 | 16 | 515 | 10*515/257 | 8 |
| Box30 | 16 | 771 | 30 | 8 |
| Radial | 16 | 257 | 10 | 12 |

The enlarged boxes share exactly d=10/257 and retain all baseline interior
nodes. The unit test checks alignment, not just equal nominal resolution.
The radial intervals remain(0,.2),(.2,.4). Compare all three observation
points and scalar-source, preparation and total contributions separately.

Retain baseline->Box20 even if it fails. Also evaluate Box20->Box30 so a
later reduction in domain error can be distinguished from claiming the
smallest box was accurate. Report all gates without selecting favorable
components. The old source8/grid257 case provides a separate source8->16
comparison; only16->24 is the new source refinement pair.

These are separate refinements, not a joint finest-source/finest-spatial/
large-box calculation. Passing them does not provide a rigorous uniform
error bound, a regulator limit, full metric, or entropy prediction. A
failed early box gate is not erased by a passing later one. If further
combined error control is needed, record that explicitly before using
the trace response in the TT source or intrinsic curvature calculation.
