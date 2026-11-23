# Weight-matched coupled integration contract

Use the same r2,eta.5,mu1000,chi_h1,e.3,real Euclidean zero-perturbation
benchmark as the proper-time pilot. All three original 52-slot probes,
both angular nodes; direct directional derivatives, no sparsity mask.
Integrate K''/t^3 with Gauss-Laguerre orders12,20 (weights already include
exp(-t), never multiply it twice). Internal u20,60digits throughout.
Separately evaluate an order8 Legendre rule on [40,60], including exp(-t).
Report both signed tail and sum of absolute weighted angular-node values.
This absolute quadrature diagnostic is NOT a rigorous tail bound, nor does
it cover t>60. The global Laguerre rules also do not certify their own error.

For each probe require order12/20 difference relative to resolved fine
integral<1e-6; imaginary fraction<1e-30; absolute tail diagnostic relative
to fine integral<1e-12. Require integral magnitude>1e-50. For k0 require
fine Laguerre versus prior fine/u20 panel integral difference<1e-6.
Only k0 has the independent panel cross-check; do not attribute it to k1,2.
Preserve all failures and raw numeric pairs. No post-result tolerance tuning.

240 tasks,32 single-native-thread workers,4MiB cap,100GiB disk reserve;
checkpoint each completed task, refuse preexisting output. Hash dependencies
and prior receipt. No downloads, full matrix grid, observable or discovery.
