"""Acquire the published detector-calibration source without a parameter fit."""
import hashlib
import json
from pathlib import Path
import subprocess
import urllib.request


def main():
    out = Path('data/raw/xenon-calibration-v1')
    out.mkdir(exist_ok=False)
    url = 'https://publikationen.bibliothek.kit.edu/1000180409/158166183'
    receipt = dict(url=url)
    try:
        with urllib.request.urlopen(url, timeout=45) as response:
            payload = response.read(16000001)
            receipt['final_url'] = response.url
        assert len(payload) <= 16000000 and payload.startswith(b'%PDF-')
        (out/'calibration.pdf').write_bytes(payload)
        receipt.update(bytes=len(payload), sha256=hashlib.sha256(payload).hexdigest())
        subprocess.run(['pdftotext', '-layout', str(out/'calibration.pdf'),
                        str(out/'calibration.txt')], check=True, timeout=30)
    except Exception as error:
        receipt['error'] = str(error)
        raise
    finally:
        receipt['runner_sha256'] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
        (out/'receipt.json').write_text(json.dumps(receipt, indent=2)+'\n')
        print(json.dumps(receipt))


if __name__ == '__main__':
    main()
