# Separate cap-wall resolution follow-up

The frozen main report passes six of seven gates. Its zero-flux residual
2.57004e-8 fails the predeclared1e-8 threshold. Box4 residual decreases
from5.03580e-6 to2.57106e-8 when spacing is halved; changing box4 to8 at
fixed spacing barely changes that residual. Test the resolution hypothesis
without overwriting the original failure or changing its thresholds.

Run side4 grid2048 and side8 grid4096, both spacing1/512. Compare each
against its frozen coarser row. Require zero-flux error<1e-8 on both and
smaller than its matched coarser error. On the fine box8 require the same
normal<1e-6, moment<1e-3, compatibility<1e-3 and nonradial thresholds as
before. Require fine box4/8 spectral moment-vector difference<1e-3 and
box8 coarse/fine difference<1e-4. Save a separate exclusive report and
full replay, with immediate provenance. This remains one profile, not the
actual source integral, and does not prove full-plane global existence.
