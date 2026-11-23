"""Artifact integrity audit; not a recomputation of the trace field."""
import json
import numpy as np

from entropy_remainder_bounds import ROOT, sha


if __name__ == '__main__':
    folder = ROOT/'data/derived/holographic-bulk-weyl-trace-field-v1'
    report = json.loads((folder/'report.json').read_text())
    for path, expected in report['provenance'].items():
        assert sha(ROOT/path) == expected, path
    assert sha(folder/'fields.npz') == report['field_sha256']
    config = report['config']
    size, length = config['size'], config['length']
    with np.load(folder/'fields.npz', allow_pickle=False) as arrays:
        coords = arrays['coordinates']
        np.testing.assert_allclose(coords, np.arange(size)*length/size-length/2, atol=1e-14)
        sigma = np.exp(-(coords[:,None]**2+coords[None,:]**2)/(2*.5**2))
        reflection = (-np.arange(size))%size
        for key, pairing in report['pairings'].items():
            value = arrays[key]
            assert value.shape == (size,size) and np.all(np.isfinite(value)), key
            np.testing.assert_allclose(value, value[:,reflection], atol=1e-12)
            np.testing.assert_allclose(np.sum(sigma*value)*(length/size)**2, pairing, atol=1e-14)
        np.testing.assert_allclose(arrays['identity_trace'],
                                   -(arrays['heat']+arrays['covariance'])/(2*np.sqrt(2)), atol=1e-14)
        np.testing.assert_allclose(arrays['curvature_trace'],
                                   arrays['identity_trace']+arrays['reference']/(2*np.sqrt(2)), atol=1e-14)
    print('Five input hashes, field hash, dimensions, finiteness, reflection, pairings and trace conventions pass; not full replay.')
