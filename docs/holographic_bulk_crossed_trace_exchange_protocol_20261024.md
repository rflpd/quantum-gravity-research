# Prospective crossed trace response and boundary check

Freeze before evaluating new coefficients. Keep the full reconstruction goal.
Use holographic_bulk_crossed_trace_exchange_argument_20261024.md; no full
graviton inverse, SK continuation or entropy production is claimed.

1. At delta=.2,.05,.01,.001,.00001 compute B/G,H,Phi in units R=1 by
   independent parameter quadrature and derivatives of the elementary J(s),
   using50digits. Require relative agreement <1e-35 on each nonzero value.
   Require the finite boundary identity B+3*pi*H-pi*Phi/8 to relative1e-35.
   Repeat delta=.01,.00001 at80digits; compare to50digits to1e-35.
2. Check the original planar surface flux directly, without the Feynman
   parameter reduction, at epsilon/R=.2,.05. Put b=(-1/2,0),c=(1/2,0).
   Numerically integrate over x,y after splitting around both source centers
   and using a decaying map for infinity; require agreement with Phi <1e-6
   relative. Freeze the concrete mapped quadrature before producing output.
3. Save asymptotic residuals at every delta. At the finest point require
   the finite conversion R^6*pi*Phi/8 to agree with -1/16 within1e-7
   absolute; logarithm-subtracted B with1/8 within1e-7 absolute. Retain all
   finite-cutoff differences; these are not full physical error bars.
4. For the original source, integrate N and L using the reduced common-angle
   formula at(time,angle)=(32,64),(48,64),(64,96). Require last time change
   and comparison with the old compact norm <1e-8 relative. At(time24,angle32)
   compare both N and L to a direct full Cayley-source-pair sum at the SAME
   grid to1e-10 relative. That check does not certify the coarse grid.
5. Preserve all values, hashes, derivative coefficients and physical-scope
   flags in new exclusive holographic-bulk-crossed-trace-exchange-v1 outputs.
   Use one scientific-library thread per independent task, no old dense
   restart. If a gate fails, retain it and correct separately without tuning.
6. Independently challenge scalar inverse domain, trace/action normalization,
   Green reciprocity, finite contact conversion and original-source projection.
   An accepted trace representative still does not identify the full physical
   covariance, composite scheme or modular surface. Record the next decision.
