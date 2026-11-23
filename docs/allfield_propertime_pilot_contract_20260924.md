# Coupled proper-time pilot contract

Use original 52-slot probe k=0 at r=2, eta=.5, mu=1000, chi_h=1,
e=.3, zero real Euclidean perturbation. Integrate the retained curvature
kernel's directional Hessian with exp(-t)/t^3, without the physical common
prefactor. Angular weights are 2*pi*(8/9,10/9) at x=0,sqrt(3/5).

Proper-time panels: [0,1],[1,4],[4,12],[12,24],[24,40]. Compare
Legendre orders 6 and 10 with internal u order12, then order10 with u20.
All calculations at60digits. Preserve every node value and source hashes.
Compare K''/t^3 with the independently expressed weak-invariant Hessian
at t=.0001,.00005 at both angular nodes. Also save per-panel integrals.

Pilot gates (relative to nonzero fine integral, never a unit denominator):
proper-time order difference <1e-6; internal-order difference <1e-6;
absolute panel [24,40] contribution <1e-8; imaginary fraction <1e-30;
both small-time errors <1e-7 at each node, resolving reference >1e-50.
These are empirical numerical controls, not rigorous tail or total-error
bounds, and not a matrix-wide accuracy guarantee. Preserve failures.

266 tasks,32 single-native-thread workers,4MiB output cap,100GiB disk
reserve. Refuse existing output/checkpoint; checkpoint every completed task.
No matrix-grid launch, downloads, physical flux or discovery claim.
