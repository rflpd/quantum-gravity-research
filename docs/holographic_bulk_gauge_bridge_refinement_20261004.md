# Gauge Bridge Source Refinement

October4,2026. The original prospective protocol and v1 report are retained
unchanged. All six analytic/kernel/dimension/finite-boundary gates passed,
but the independent-refinement gate FAILED. At the same vertex grids the
advanced source128->256 changes the boundary sum by0.0202134265. Small
trace residuals do not certify source quadrature. No threshold is relaxed.

The finest v1 direct difference and its boundary sum agree to6.82e-6, but
that fact alone does not qualify the source integral. The v2 driver uses
the exact same kernel, gauge vector, fields, regions, and thresholds, with
configurations (fold,cap,advanced source,prepared source):

    (20,6,256,64), (28,8,256,64), (28,8,384,64),
    (20,8,512,64), (28,6,512,64), (28,8,512,64), (28,8,512,96).

The existing report builder is called with only its configuration list
temporarily changed, then restored even on failure. Its original module
and tests are NOT edited. The same comparisons use indices3->5 for fold,
4->5 for cap,2->5 for advanced source,5->6 for prepared source. All must
remain below1e-4 for each of full,core,difference,boundary. The v1 failure,
new driver/protocol/tests, and finalized analytic review are pinned inputs.

This is an explicitly post-failure numerical repair, not a new blind
prediction. It cannot change the analytic representation identity or the
physical scope. If it fails, retain the new failure and diagnose it.
Keep at most28 parent workers and one BLAS thread each.
