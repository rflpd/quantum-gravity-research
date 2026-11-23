# Sharpened tail-envelope evaluation

2026-10-24. The completed tail review proves Cchi=1 and
c1<=sqrt(10pi) for the fixed4/6 window, and gives closed formulas for
integral z a_inf and integral z g_inf. Apply only these improvements to
the passed v2 conditional table; generate no fields and retain N4,D4 as
uncertified proxies.

For the global family, eta_new=eta_old-3|kappa|N_tail. For the
fixed-window family use the reviewed closed formulas with
c0=6sqrt(pi), c1=sqrt(10pi). Check that the same formulas with the old
c1=4sqrt(20pi) reproduce the original table, and that c0 M_inf
reproduces its N_tail, within1e-12. Keep the original volume envelope.
Recompute the conditional retained D_Z using the new eta at4 and Z.

Require positive new eta, no increase of the conditional total bound,
closed-form replay and unchanged hashes. Keep the same radii and1e-8
planning target. No resulting threshold is certified for the true fields:
this update measures the usefulness of sharper analytic constants only.
