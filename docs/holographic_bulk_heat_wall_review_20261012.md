# Internal heat-wall and reference review

Ramanujan independently reviewed the analytic constants, global boundary
constraint construction, implementation and saved arithmetic. Four heat
tests passed in the reviewer run; all six main provenance entries matched.
No duplicate production run or reviewer edits. Review completed and closed.
This is internal checking, not external expert validation or novelty review.

No blocking main implementation error was found. Qualifications retained:
- Main production tests moments and sampled stress, not a full global metric.
- Actual integrated entries multiply source mass by unit-kernel moments;
  they are not independent observation-plane integrations.
- Source refinements change both axes jointly and do not give uniform bounds.
- Saved metric-variation contributions use half-density variables. Scalar
  volume and heat pieces differ individually, while their sum agrees.
- Zero monopole permits integrable r^-6 initial tensor falloff. Without it,
  r^-2 decay is still possible; do not confuse decay with integrability.
- Global uniqueness in a decaying tempered initial-tensor class does not
  establish global radial/horizon regularity or the physical state.
- The nonzero smoothed wall kernel is a distributional boundary limit;
  smoothing must precede the limit. Radial contacts remain separate.

Follow-up analytic review confirmed that a full-geometry vacuum subtraction
r(g)=Tr[A(g)C(g)] removes the first-order source coefficient of log Z and
its complete mixed metric derivative, while leaving normalized covariance
response unchanged. A fixed reference generally does not. Reviewer called
this the next decisive dictionary gate. No statement that physical canonical
bulk stress vanishes was endorsed.

The reference diagnostic scripts and the nondegenerate follow-up were not
independently code-reviewed by this reviewer. Their exact Gaussian identity
was reviewed, and their full replays and provenance were checked by the
parent. The original diagnostic's failure remains preserved.
