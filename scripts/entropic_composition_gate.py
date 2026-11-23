"""Conditional composition test for the published momentum-kick generator."""
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import urllib.request

import numpy as np

ROOT = Path(__file__).resolve().parents[1]


def parameters(mass, sigma):
    """Dimensionless units hbar=g=1; arbitrary positive reference mass."""
    if mass <= 0 or sigma <= 0:
        raise ValueError('Positive mass and sigma required')
    x0 = (1/(2*mass**2))**(1/3)
    return mass*x0*sigma, 1/(x0*sigma)


def exponent(mass, sigma, separation):
    rate, kick = parameters(mass, sigma)
    return rate*np.expm1(-1j*kick*separation)


def main():
    out = ROOT/'data/derived/entropic-composition-v1'
    out.mkdir(exist_ok=False)
    url = 'https://arxiv.org/html/2012.10626v2'
    with urllib.request.urlopen(url, timeout=35) as response:
        data = response.read(4*1024**2+1)
    if len(data) > 4*1024**2:
        raise ValueError('Source cap exceeded')
    (out/'source.html').write_bytes(data)
    receipt = dict(url=url, utc=datetime.now(timezone.utc).isoformat(),
                   bytes=len(data), sha256=hashlib.sha256(data).hexdigest())
    (out/'receipt.json').write_text(json.dumps(receipt, indent=2)+'\n')
    n, sigma = 8, 500.
    rate, kick = parameters(1., sigma)
    whole_rate, whole_kick = parameters(n, sigma)
    separations = np.array([0.1, 1., 10., 100.])
    fixed_difference = exponent(n, sigma, separations)-n*exponent(1., sigma, separations)
    scaled_difference = exponent(n, n**(2/3)*sigma, separations)-n*exponent(1., sigma, separations)
    masses = np.array([1., 2., 5.])
    constituent = sum(exponent(m, sigma*m**(2/3), separations) for m in masses)
    total = exponent(float(sum(masses)), sigma*sum(masses)**(2/3), separations)
    result = dict(assumptions=['uniform external g', 'independent constituent jump channels',
                              'COM reduction, no source backreaction', 'common reference sigma'],
                  constituent_count=n, sigma_reference=sigma,
                  fixed_sigma_force_ratio=whole_rate*whole_kick/(n*rate*kick),
                  fixed_sigma_momentum_variance_rate_ratio=whole_rate*whole_kick**2/(n*rate*kick**2),
                  fixed_sigma_exponent_max_difference=float(np.max(abs(fixed_difference))),
                  mass_scaled_sigma_exponent_max_difference=float(np.max(abs(scaled_difference))),
                  unequal_partition_scaled_sigma_max_difference=float(np.max(abs(total-constituent))),
                  scope='Conditional generator comparison; no data, novelty or universal no-go claim')
    (out/'checks.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
