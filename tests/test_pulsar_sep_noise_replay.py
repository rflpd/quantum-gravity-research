import json
import sys
import unittest
from pathlib import Path
import mpmath as mp
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
from pulsar_sep_noise_replay import OUT, centered_response, hexmp, replay
from pulsar_sep_stage import ROOT, digest


class NoiseReplayTest(unittest.TestCase):
    def test_exact_hex(self):
        with mp.workdps(90):
            self.assertEqual(hexmp('-0xa.8p-2'), -mp.mpf('2.625'))

    def test_independent_absolute_polynomial(self):
        with mp.workdps(90):
            header = list(map(mp.mpf, ['2','30000000','-.00002','1.03','.4','2700']))
            times = list(map(mp.mpf, ['12','123','2456']))
            deltas = list(map(mp.mpf, ['1e-14','-2e-14','3e-14']))
            weights = list(map(mp.mpf, ['.2','.3','.499999999']))
            tref,f,f1,dop,dphase,period = header

            def absolute(ts):
                t0 = ts[0]-tref
                p0 = f/dop*t0+mp.mpf('.5')*f1/dop*dop*t0*t0+dphase
                raw = [(f/dop*(t-tref)+mp.mpf('.5')*f1/dop**2*(t-tref)**2-p0)*period for t in ts]
                mean = mp.fsum(r*w for r,w in zip(raw,weights))
                return [r-mean for r in raw]

            a = absolute(times)
            b = absolute([t+d for t,d in zip(times,deltas)])
            stable = centered_response(times,deltas,weights,header)
            self.assertLess(max(abs(x-(y-z)) for x,y,z in zip(stable,b,a)), mp.mpf('1e-70'))

    def test_saved_vectors(self):
        result = json.loads((OUT/'checks.json').read_text())
        self.assertEqual(result['status'], 'REPLAYED_DIAGNOSTIC_ONLY')
        self.assertFalse(result['previous_qualification_replaced'])
        for name,sha in result['hashes'].items():
            self.assertEqual(digest(ROOT/name),sha)
        for name,sha in result['outputs'].items():
            self.assertEqual(digest(OUT/name),sha)
        vectors,_ = replay(60)
        with np.load(OUT/'responses_us.npz',allow_pickle=False) as saved:
            self.assertEqual(set(saved.files),set(vectors))
            for name,values in vectors.items():
                np.testing.assert_array_equal(saved[name], np.array([float(v) for v in values]))


if __name__ == '__main__':
    unittest.main()
