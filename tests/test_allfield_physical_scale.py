"""Scale conversions test arithmetic, not an empirical black-hole model."""
import hashlib
import json
import math
import unittest

from scripts import allfield_physical_scale as run


class PhysicalScaleTest(unittest.TestCase):
    def setUp(self):
        self.constants = json.loads(run.CONFIG.read_text())['constants']
        self.fixture = json.loads(run.FIXTURE.read_text())['fixture']
        self.result = run.scales(self.constants, self.fixture)
        self.v = {k: float(v) for k, v in self.result['values'].items()}

    def test_independent_float_routes_and_negative_controls(self):
        c, g, hbar = (float(self.constants[k]) for k in ('c', 'G', 'hbar'))
        eta = float(self.fixture['eta'])
        mu = float(self.fixture['mass_radius'])
        q = float(self.fixture['chi_h'])*mu**2/float(self.fixture['coupling'])
        radius = math.sqrt(4*math.pi*g*hbar*q*q/(eta*c**3))
        mass = c*c*radius*(1+eta)/(2*g)
        frequency = .2*c/(2*math.pi*radius)
        for name, expected in [('rplus_m', radius), ('adm_mass_kg', mass),
                               ('frequency_Hz_at_x_0.2', frequency)]:
            self.assertLess(abs(self.v[name]/expected-1), 1e-12)
        self.assertGreater(abs(self.v['frequency_Hz_at_x_0.2']/(.2*c/radius)-1), .8)
        self.assertGreater(abs(self.v['adm_mass_kg']/(c*c*radius/(2*g))-1), .4)
        self.assertLess(abs(self.v['frequency_Hz_at_x_0.5']/frequency-2.5), 1e-12)

    def test_rescaling_changes_benchmark(self):
        changed = dict(self.fixture, mass_radius='2000', chi_h='.5')
        v = {k: float(v) for k, v in run.scales(self.constants, changed)['values'].items()}
        self.assertAlmostEqual(v['particle_mass_kg']/self.v['particle_mass_kg'], 1)
        self.assertAlmostEqual(v['rplus_m']/self.v['rplus_m'], 2)
        self.assertAlmostEqual(v['canonical_charge']/self.v['canonical_charge'], 2)
        fixed_chi = run.scales(self.constants, dict(self.fixture, mass_radius='2000'))
        self.assertAlmostEqual(float(fixed_chi['values']['particle_mass_kg'])/self.v['particle_mass_kg'], .5)

    def test_invalid_inputs(self):
        for key, value in [('eta', '1'), ('eta', '0'), ('coupling', '-.3'),
                           ('chi_h', 'nan'), ('mass_radius', 'inf')]:
            with self.assertRaises(ValueError):
                run.scales(self.constants, dict(self.fixture, **{key: value}))

    def test_receipt_and_hashes(self):
        saved = json.loads(run.OUTPUT.read_text())
        self.assertEqual(saved['values'], self.result['values'])
        self.assertEqual(saved['relative_checks'], self.result['relative_checks'])
        self.assertTrue(saved['arithmetic_pass'])
        self.assertFalse(saved['physical_control_established'])
        self.assertFalse(saved['empirical_source_established'])
        for path, digest in saved['hashes'].items():
            self.assertEqual(hashlib.sha256((run.ROOT/path).read_bytes()).hexdigest(), digest)


if __name__ == '__main__':
    unittest.main()
