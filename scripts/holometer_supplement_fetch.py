"""Pin publisher-linked supplement and transparent peer review."""
from pathlib import Path
from holometer_source_fetch import main

BASE = ('https://media.springernature.com/original/springer-static/esm/'
        'art%3A10.1038%2Fs41467-025-67313-3/MediaObjects/')

if __name__ == '__main__':
    main(Path('data/raw/holometer-supplement-v1'), {
        'supplement.pdf': BASE + '41467_2025_67313_MOESM1_ESM.pdf',
        'peer_review.pdf': BASE + '41467_2025_67313_MOESM2_ESM.pdf',
    })
