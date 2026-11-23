import json
import sys
import unittest
from pathlib import Path
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from pulsar_sep_nuisance_audit import audit, screen, OUT, PROTOCOL


class NuisanceAuditTest(unittest.TestCase):
    def test_saved_audit(self):
        self.assertEqual(audit(), json.loads((OUT / 'checks.json').read_text()))

    def test_screen(self):
        protocol = json.loads(PROTOCOL.read_text())
        z = np.zeros(4)
        e = np.ones(4)
        steps = [1., .5]
        linear = [e*h for h in steps]
        self.assertTrue(screen(linear, [-x for x in linear], z, e, steps, protocol)['qualified'])
        self.assertFalse(screen([z,z], [z,z], z, e, steps, protocol)['qualified'])
        quadratic_plus = [e*(h+h*h) for h in steps]
        quadratic_minus = [e*(-h+h*h) for h in steps]
        self.assertFalse(screen(quadratic_plus, quadratic_minus, z, e, steps, protocol)['qualified'])
        cubic = [e*(h+h**3) for h in steps]
        self.assertFalse(screen(cubic, [-x for x in cubic], z, e, steps, protocol)['qualified'])
        tiny = [x*1e-5 for x in linear]
        self.assertFalse(screen(tiny, [-x for x in tiny], z, e, steps, protocol)['qualified'])


if __name__ == '__main__':
    unittest.main()
