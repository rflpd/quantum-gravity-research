"""Exercise only inspected functions from pinned upstream source via AST."""
import ast
import hashlib
import io
from pathlib import Path
from types import SimpleNamespace
import unittest
import zipfile

import numpy as np

ROOT = Path(__file__).resolve().parents[1]


def source_function(filename, name, expected_sha):
    data = (ROOT / 'data/raw/pta-method-sources-v1' / filename).read_bytes()
    assert hashlib.sha256(data).hexdigest() == expected_sha
    nodes = [n for n in ast.walk(ast.parse(data))
             if isinstance(n, ast.FunctionDef) and n.name == name]
    assert len(nodes) == 1
    node = nodes[0]
    node.returns = None
    for arg in node.args.args:
        arg.annotation = None
    node.decorator_list = []
    namespace = {'np': np, 'const': SimpleNamespace(fyr=1/(365.25*86400))}
    exec(compile(ast.fix_missing_locations(ast.Module(body=[node], type_ignores=[])),
                 filename, 'exec'), namespace)
    return namespace[name]


class EvaluatorContractTests(unittest.TestCase):
    def setUp(self):
        with zipfile.ZipFile(ROOT / 'data/raw/pta-kde-source-v1/ceffyl_data.zip') as z:
            prefix = 'ceffyl_data/30f_fs{hd}_ceffyl /'
            def read(name):
                return np.load(io.BytesIO(z.read(prefix+name)), allow_pickle=False)
            self.grid = read('log10rhogrid.npy')
            self.density = read('density.npy')
            self.freqs = read('freqs.npy')
        self.evaluate = source_function('Ceffyl.py', 'ln_likelihood',
            '279831d320114eecd3ae6c60f90826858312ece6f01542c8dcffdb948a424202')

    def evaluate_logrho(self, values):
        nfreq = len(self.freqs)
        db = self.grid[1]-self.grid[0]
        edges = self.grid-0.5*db
        edges = np.append(edges, edges[-1]+0.5*db)
        signal = SimpleNamespace(pmap=[], params=[], ixgrid=np.s_[:, :],
            freq_idxs=np.arange(nfreq), get_rho=lambda *args, **kwargs: 10.**(2*np.asarray(values)))
        fixture = SimpleNamespace(N_psrs=1, N_freqs=nfreq, red_signals=[],
            cp_signals=[signal], reshaped_freqs=self.freqs[:, None],
            Tspan=1/self.freqs[0], binedges=edges, rho_grid=self.grid,
            density=self.density.copy(), db=db, _I=np.zeros(nfreq, dtype=int), _J=np.arange(nfreq))
        return self.evaluate(fixture, np.array([]))

    def test_conditional_vector_evaluator(self):
        from scripts.pta_conditional_baseline import evaluate, log_rms
        self.freqs = self.freqs[:14]
        self.density = self.density[:, :14]
        values = log_rms(np.array([-18., -14.2, -11.]),
                         np.array([0., 3.25, 7.]), self.freqs)
        actual = evaluate(values, self.grid, self.density[0])
        expected = [self.evaluate_logrho(v) for v in values]
        np.testing.assert_allclose(actual, expected, rtol=1e-13, atol=1e-12)

    def test_grid_lookup(self):
        index = 4000
        expected = self.density[0, :, index].sum()+30*np.log(self.grid[1]-self.grid[0])
        self.assertAlmostEqual(self.evaluate_logrho(np.full(30, self.grid[index])), expected)

    def test_joint_spatial_vector_evaluator(self):
        with zipfile.ZipFile(ROOT / 'data/raw/pta-kde-source-v1/ceffyl_data.zip') as z:
            prefix = 'ceffyl_data/30f_fs{hd+mp+dp+cp}_ceffyl_hd-only/'
            def read(name):
                return np.load(io.BytesIO(z.read(prefix + name)), allow_pickle=False)
            self.grid = read('log10rhogrid.npy')
            self.density = read('density.npy')
            self.freqs = read('freqs.npy')
        self.test_conditional_vector_evaluator()

    def test_lower_clamp_and_upper_rejection(self):
        lower = self.evaluate_logrho(np.full(30, self.grid[0]))
        self.assertEqual(self.evaluate_logrho(np.full(30, self.grid[0]-1)), lower)
        self.assertEqual(self.evaluate_logrho(np.full(30, self.grid[-1]+1)), -np.inf)

    def test_powerlaw_units(self):
        powerlaw = source_function('models.py', 'powerlaw',
            '8894e8c2ce6574d88452e17fd7c6c289d2dfdd94ee339d3bf4bce1b08abfd6d3')
        fyear = 1/(365.25*86400)
        span = 1/self.freqs[0]
        amplitude, gamma = 1e-15, 13/3
        strain = amplitude*(self.freqs/fyear)**((3-gamma)/2)
        expected = strain**2/(12*np.pi**2*self.freqs**3*span)
        np.testing.assert_allclose(powerlaw(self.freqs, span, -15, gamma), expected, rtol=2e-14)


if __name__ == '__main__':
    unittest.main()
