"""Replay published aggregate DP radiation bound; not a spectral fit or discovery."""
import hashlib
import json
from pathlib import Path

from scipy.optimize import brentq
from scipy.special import gammainc, gammaincinv
from scipy.stats import poisson


def main():
    source = Path('data/raw/physics-bridge-references/research-direction-v1/donadi_etal_2111.13490v1.pdf')
    n, background = 576, 506
    # PDF pp13,15,31,33: Eq28 gives the less-rounded efficiency coefficient.
    coefficient = 1.756e-29
    cutoff = background + 2 + coefficient / (1e-14)**3
    quantile = float(gammaincinv(n + 1, .95 * gammainc(n + 1, cutoff)))
    independent = brentq(lambda mean: poisson.cdf(n, mean) - .05, n, 2*n)
    assert abs(quantile - independent) < 1e-8
    assert abs(quantile - 617) < 1
    published_replay = (coefficient / (quantile - background - 2))**(1/3)
    assert abs(published_replay / 5.4e-11 - 1) < .02
    # With unknown nonnegative background, total-mean upper limit also bounds
    # signal from above. This does not remove uncertainty in signal efficiency.
    all_signal = (coefficient / independent)**(1/3)
    rows = []
    for b in (0, 400, 506):
        rows.append(dict(fixed_background=b,
                         conditional_radius_lower_m=(coefficient/(independent-b))**(1/3)))
    assert all_signal < published_replay
    report = dict(
        scope='Published aggregate replay and conditional all-counts-as-signal control; no new empirical constraint',
        source=str(source), source_sha256=hashlib.sha256(source.read_bytes()).hexdigest(),
        source_url='https://arxiv.org/pdf/2111.13490v1',
        inputs=dict(observed=n, published_background=background,
                    coefficient_m3=coefficient, roi_kev=[1000, 3800]),
        total_mean_95=quantile, independent_poisson_inversion=independent,
        paper_equation19_radius_lower_m=published_replay,
        no_background_subtraction_radius_lower_m=all_signal,
        fixed_background_sensitivity=rows,
        caveats=['Published coefficient imported, not independently calibrated.',
                 'Paper Eq19 +2 convention retained only in published replay.',
                 'All-signal control uses exact one-sided Poisson mean inversion.',
                 'No background uncertainty distribution or spectral data available locally.',
                 'Neither excess counts nor this reproduction establish gravity-induced collapse.'],
        runner_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    out = Path('data/derived/dp-radiation-count-control-v1')
    out.mkdir(exist_ok=False)
    (out/'report.json').write_text(json.dumps(report, indent=2)+'\n')
    print(json.dumps(report, indent=2))


if __name__ == '__main__':
    main()
