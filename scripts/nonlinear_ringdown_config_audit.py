"""Structured, non-executing audit of the pinned author configurations."""
import configparser
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / 'data/raw/nonlinear-ringdown-inventory-v1'


def main():
    receipt = json.loads((RAW / 'receipt.json').read_text())
    configs = {}
    for row in receipt['files']:
        raw = (RAW / row['path']).read_bytes()
        assert hashlib.sha256(raw).hexdigest() == row['sha256']
        if not row['path'].endswith('.ini'):
            continue
        parser = configparser.ConfigParser(interpolation=None)
        parser.read_string(raw.decode())
        configs[Path(row['path']).stem] = {s: dict(parser[s]) for s in parser.sections()}
    base = configs['inference-all4']
    differences = {}
    for name, config in configs.items():
        differences[name] = [dict(section=s, key=k, baseline=base.get(s, {}).get(k), value=config.get(s, {}).get(k))
                             for s in sorted(set(base) | set(config))
                             for k in sorted(set(base.get(s, {})) | set(config.get(s, {})))
                             if base.get(s, {}).get(k) != config.get(s, {}).get(k)]
    for config in configs.values():
        assert config['model']['name'] == 'hierarchical'
        assert config['inspiral__data'] == config['ringdown__data']
        assert config['static_params']['toffset'] == '0.001'
    report = dict(commit=receipt['commit'], differences=differences,
                  shared_data_settings=base['inspiral__data'],
                  sampler=base['sampler'],
                  gate_transforms=base['waveform_transforms-inspiral__t_gate_start+inspiral__t_gate_end+ringdown__t_gate_start+ringdown__t_gate_end'],
                  status='CONFIG_ONLY; plugin semantics and cross-segment noise contract not independently verified')
    dest = ROOT / 'data/derived/nonlinear-ringdown-inventory-v1'
    dest.mkdir(exist_ok=True, parents=True)
    target = dest / 'config_audit.json'
    encoded = json.dumps(report, indent=2)+'\n'
    if target.exists():
        assert target.read_text() == encoded
        print('Exact config audit replay PASS')
    else:
        target.write_text(encoded)
    print('Config count:', len(configs), 'differences:', {k: len(v) for k, v in differences.items()})


if __name__ == '__main__':
    main()
