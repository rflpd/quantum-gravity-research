# Banded Q1024 Pilot

Combine stable capped source128, hybrid radial moments, frequency-scaled
eta transform, source64 and radial192. Positive q bands have endpoints
0,1,16,48,128,384,1024 and orders24,64,80,64,64,96. Reflect all nodes
and weights. k spans(0,1),(1,48) with orders32,96.

Run Q48 anchor using only first three q bands. Run Q1024 base, then
independently refine q orders to32,80,96,96,96,128 and k orders48,128.
Require anchor agreement with prior split-fine response<1e-6; q and k
refinement changes<0.001. Attach the certified Q1024 tail bound from
the mass-certificate report and require it below3e-8.

Two worker processes, four BLAS threads each; preserve full q,q' terms.
No high-frequency block is discarded. This is a pilot, not a total
error certificate: source, transition, eta and radial implementation
errors still need joint high-range validation and propagated budgets.
