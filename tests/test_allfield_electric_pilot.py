"""Replay physical-slot pilot and check nonzero-point stencil and jet controls."""
import hashlib
import json
import unittest

import mpmath as mp
from scripts import allfield_electric_pilot as pilot


class ElectricPilotTest(unittest.TestCase):
    def test_complete_receipt(self):
        payload = json.loads(pilot.OUTPUT.read_text())
        self.assertEqual([row['spec'] for row in payload['rows']], pilot.tasks())
        self.assertEqual(len(payload['rows']), 12)
        for name, digest in payload['hashes'].items():
            self.assertEqual(hashlib.sha256((pilot.ROOT/name).read_bytes()).hexdigest(), digest, name)
        self.assertEqual(pilot.summarize(payload['rows']), payload['checks'])
        self.assertTrue(payload['checks']['pass'])
        self.assertEqual(payload['workers'], 12)

    def test_nonzero_stencil_reconstruction(self):
        payload = json.loads(pilot.OUTPUT.read_text())
        with mp.workdps(60):
            for row in payload['rows']:
                if row['spec']['route'] != 'matrix':
                    continue
                h = mp.mpf(row['spec']['step'])
                a, b, c, d = (mp.mpc(*v) for v in row['samples'])
                reconstructed = (a+d-b-c)/(3*h*h)
                self.assertLess(abs(reconstructed-mp.mpc(*row['value'])), mp.mpf('1e-45'))
            h = mp.mpf('.001')
            f = lambda x: 7+3*x+5*x*x+11*x**3+13*x**4
            self.assertLess(abs((f(-2*h)+f(2*h)-f(-h)-f(h))/(3*h*h)
                                -(10+130*h*h)), mp.mpf('1e-50'))

    def test_gauge_conversion_and_background_strength(self):
        with mp.workdps(50):
            values = pilot.jet(mp.mpf(0))
            self.assertLess(abs(values['F'][2, 3]-mp.mpf('.25')), mp.mpf('1e-45'))
            small = pilot.jet(mp.mpf(0), mp.mpf('.001'))
            for key in ('F', 'D', 'H'):
                self.assertLess(max(abs(v) for v in (small[key]-values[key]*mp.mpf('.001')).flat),
                                mp.mpf('1e-45'))
            self.assertEqual(small['R'].tolist(), values['R'].tolist())

    def test_equal_slots_cancel_field_not_all_derivatives(self):
        with mp.workdps(50):
            modes = pilot.inventory.gravity.modes
            profiles = {name: modes.profile(order) for name, order in modes.FIELDS.items()}
            profiles['p0'][0, 1] = mp.mpf(1)
            profiles['p1'][1, 0] = mp.mpf(1)
            base = modes.mode_primitive('2', '.5', '1', '1', modes.local_profiles([mp.mpf(0)]*5))
            changed = modes.mode_primitive('2', '.5', '1', '1', profiles)
            b, c = (pilot.matrix.jets.covariant_jet(p, pilot.MU) for p in (base, changed))
            self.assertEqual(b['F'].tolist(), c['F'].tolist())
            self.assertGreater(max(abs(v) for v in (b['D']-c['D']).flat), mp.mpf('1e-6'))


if __name__ == '__main__':
    unittest.main()
