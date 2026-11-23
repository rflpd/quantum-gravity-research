"""Archive versioned sources and check the spectral posterior measure contract."""
import argparse
import hashlib
import json
from pathlib import Path
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data/raw/edgb-spectral-qualification-v1"
OUT = ROOT / "data/derived/edgb-spectral-qualification-v1/report.json"
SOURCES = ["2512.03713v2", "2207.11267v2"]


def digest(data):
    return hashlib.sha256(data).hexdigest()


def acquire():
    RAW.mkdir(parents=True, exist_ok=False)
    receipt = []
    for source in SOURCES:
        url = f"https://arxiv.org/html/{source}"
        with urlopen(Request(url, headers={"User-Agent": "LocalResearchAudit/1.0"}),
                     timeout=45) as response:
            payload = response.read(4 * 1024 * 1024 + 1)
            assert len(payload) <= 4 * 1024 * 1024
            assert source.encode() in payload
            assert "html" in response.headers.get("Content-Type", "")
            path = RAW / f"{source}.html"
            path.write_bytes(payload)
            receipt.append(dict(url=url, resolved_url=response.url,
                                path=str(path.relative_to(ROOT)), bytes=len(payload),
                                sha256=digest(payload),
                                server_date=response.headers.get("Date")))
    (RAW / "receipt.json").write_text(json.dumps(receipt, indent=2) + "\n")


def audit():
    receipt_path = RAW / "receipt.json"
    receipt = json.loads(receipt_path.read_text())
    assert len(receipt) == len(SOURCES)
    for item, source in zip(receipt, SOURCES):
        assert item["url"] == f"https://arxiv.org/html/{source}"
        payload = (ROOT / item["path"]).read_bytes()
        assert digest(payload) == item["sha256"]
        assert len(payload) == item["bytes"]

    # A constant likelihood isolates prior/Jacobian effects, not detector physics.
    lo, hi = 0.0005, 0.020
    prior_tau = 1 / (hi - lo)
    points = []
    for tau in (0.002, 0.004, 0.008):
        gamma = 1 / tau
        prior_gamma = prior_tau / gamma**2
        posterior_gamma = prior_gamma  # normalized constant-likelihood posterior
        recovered = posterior_gamma / prior_gamma
        assert abs(recovered - 1) < 1e-14
        points.append(dict(tau_seconds=tau, gamma_per_second=gamma,
                           posterior_gamma=posterior_gamma,
                           recovered_likelihood=recovered))
    spurious_ratio = points[-1]["posterior_gamma"] / points[0]["posterior_gamma"]
    assert abs(spurious_ratio - 16) < 1e-12
    # Independently integrate the transformed density using its antiderivative.
    gmin, gmax = 1 / hi, 1 / lo
    norm = prior_tau * (1 / gmin - 1 / gmax)
    assert abs(norm - 1) < 1e-14
    return dict(
        status="QUALIFICATION_ONLY_NO_EVENT_FIT", sources=receipt,
        receipt_sha256=digest(receipt_path.read_bytes()),
        script_sha256=digest(Path(__file__).read_bytes()),
        control="constant likelihood with uniform damping-time prior",
        tau_prior_seconds=[lo, hi], points=points,
        transformed_prior_normalization=norm,
        uncorrected_posterior_ratio=spurious_ratio,
        corrected_likelihood_ratio=1.0,
        limitations=["Known change-of-variables identity, not new physics",
                     "No author code executed; no event bias measured",
                     "No EdGB coefficient table implemented or mode-rank test run",
                     "Marginal likelihood reuse requires matching nuisance priors"])


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--acquire", action="store_true")
    parser.add_argument("--verify", action="store_true")
    args = parser.parse_args()
    if args.acquire:
        acquire()
    report = audit()
    if args.verify:
        assert json.loads(OUT.read_text()) == report
    else:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        with OUT.open("x") as stream:
            stream.write(json.dumps(report, indent=2) + "\n")
    print(json.dumps({"verified": args.verify, "status": report["status"],
                      "uncorrected_ratio": report["uncorrected_posterior_ratio"]}))


if __name__ == "__main__":
    main()
