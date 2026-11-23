"""Exact support-volume control, not a reproduction of an event analysis."""
import hashlib
import json
from pathlib import Path
import sys
from scipy.integrate import quad
from scipy.optimize import brentq

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data/derived/coupling-support-prior-v1/report.json"


def volume(ell):
    return max(0., min(1., 2.-ell))


def main():
    cases = []
    # Uniform ell in [0,2], independent nuisance m in [1,2], valid ell<m.
    # All data likelihoods equal one: every change below comes from the prior.
    for n in (1, 2, 5):
        norm = quad(lambda ell: volume(ell)**n, 0, 2, points=[1])[0]
        assert abs(norm-(1+1/(n+1))) < 1e-12
        cdf = lambda x: quad(lambda ell: volume(ell)**n, 0, x,
                             points=[1] if x > 1 else None)[0]/norm
        numerical = brentq(lambda x: cdf(x)-.9, 0, 2, xtol=1e-13)
        target = .9*norm
        exact = target if target <= 1 else 2-(1-(n+1)*(target-1))**(1/(n+1))
        assert abs(numerical-exact) < 1e-11
        # Normalizing the conditional nuisance prior preserves a flat ell prior.
        for ell in (0., .5, 1., 1.5, 1.9):
            lo = max(1.,ell)
            marginal = quad(lambda m: 1/volume(ell), lo, 2)[0]
            assert abs(marginal-1) < 1e-12
        cases.append(dict(events=n, global_support_normalization=norm,
                          joint_truncation_ell90=numerical,
                          analytic_ell90=exact, conditional_nuisance_ell90=1.8))
    result = dict(status="KNOWN_PRIOR_VOLUME_EFFECT_NOT_DATA_CONSTRAINT",
                  specification=dict(ell_range=[0,2], mass_range=[1,2], valid="ell < m",
                                     likelihood="constant one, dimensionless synthetic parameters"),
                  script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                  cases=cases,
                  caveat="Both prior constructions are mathematically valid but represent different models")
    if "--verify" in sys.argv:
        assert json.loads(OUT.read_text()) == result
    else:
        OUT.parent.mkdir(parents=True,exist_ok=True)
        with OUT.open("x") as stream:
            stream.write(json.dumps(result,indent=2)+"\n")
    print(json.dumps(cases,indent=2))


if __name__ == "__main__":
    main()
