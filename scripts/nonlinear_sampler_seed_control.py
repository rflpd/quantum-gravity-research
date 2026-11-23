"""Check RNG semantics locally; do not import the upstream waveform."""
import json
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[1]


def main():
    np.random.seed(123456)
    first = np.random.default_rng(None).normal(size=16)
    np.random.seed(123456)
    second = np.random.default_rng(None).normal(size=16)
    # Collision probability for these continuous draws is negligible; this is
    # a runtime smoke test, not a proof about the entropy implementation.
    unseeded_differ = not np.array_equal(first, second)
    explicit_repeat = np.array_equal(np.random.default_rng(42).normal(size=16),
                                    np.random.default_rng(42).normal(size=16))
    assert unseeded_differ and explicit_repeat
    report = dict(numpy_version=np.__version__, legacy_seed_does_not_replay_default_rng=unseeded_differ,
                  explicit_generator_seed_replays=explicit_repeat,
                  scope='RNG semantics only; no real waveform or likelihood evaluated')
    target = ROOT / 'data/derived/nonlinear-ringdown-inventory-v1/seed_control.json'
    encoded = json.dumps(report, indent=2)+'\n'
    if target.exists():
        assert target.read_text() == encoded
    else:
        target.write_text(encoded)
    print(encoded)


if __name__ == '__main__':
    main()
