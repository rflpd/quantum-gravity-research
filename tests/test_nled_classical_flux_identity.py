from pathlib import Path
import sys
import unittest

import mpmath as mp

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import nled_gravity_constraints as gravity


class ClassicalFluxIdentityTests(unittest.TestCase):
    def setUp(self):
        context = mp.workdps(50)
        context.__enter__()
        self.addCleanup(context.__exit__, None, None, None)

    def reconstruct(self, r, chi, omega, R, E, Rx, Ex):
        eta = mp.mpf('.5')
        kappa2 = 2*eta/chi**2
        kappa, c = mp.sqrt(kappa2), mp.sqrt(2)
        f, fp, _ = gravity.metric_functions(r, eta)
        Vgg = f*(6/r**2-3*(1+eta)/r**3+4*eta/r**4)
        Vee = f*(6/r**2+4*eta/r**4)
        Vge = 2*kappa*chi*c*f/r**3
        Rr, Er = Rx/f, Ex/f
        Rrr = ((Vgg-omega**2)*R+Vge*E)/f**2-fp*Rr/f
        Err = ((Vee-omega**2)*E+Vge*R)/f**2-fp*Er/f
        h0, h1 = kappa*f*(R+r*Rr), -1j*omega*kappa*r*R/f
        h0r = kappa*(fp*(R+r*Rr)+f*(2*Rr+r*Rrr))
        h1r = -1j*omega*kappa*((R+r*Rr)/f-r*R*fp/f**2)
        p0, p1 = c*f*Er-chi*h0/r**2, -1j*omega*c*E/f-chi*h1/r**2
        p0r = c*(fp*Er+f*Err)-chi*h0r/r**2+2*chi*h0/r**3
        p1r = -1j*omega*c*(Er/f-E*fp/f**2)-chi*h1r/r**2+2*chi*h1/r**3
        fields = [h0, h1, p0, p1, 0, 0]
        x = fields+[-1j*omega*v for v in fields]+[h0r, h1r, p0r, p1r, 0, 0]
        momenta = []
        for i in range(12, 18):
            def partial(value):
                changed = x.copy()
                changed[i] = value
                return gravity.bulk_action(r, eta, chi, kappa2, changed)
            momenta.append(mp.diff(partial, x[i]))
        flux = -omega/2*mp.im(sum(mp.conj(v)*p for v, p in zip(fields, momenta)))
        q = p0r+1j*omega*p1
        w = h0r+1j*omega*h1-2*h0/r
        self.assertLess(abs(q-6*c*E/r**2), mp.mpf('1e-40'))
        self.assertLess(abs(w-(4*kappa*R/r+2*kappa2*chi*c*E/r**2)), mp.mpf('1e-40'))
        return flux, (Vgg, Vee, Vge)

    def test_finite_radius_total_flux_in_twelve_cases(self):
        R, E = mp.mpc('1', '.2'), mp.mpc('-.4', '.7')
        Rx, Ex = mp.mpc('.3', '-.1'), mp.mpc('.2', '.5')
        for r in map(mp.mpf, ('1.5', '3', '7')):
            for chi in map(mp.mpf, ('2', '-2')):
                for omega in map(mp.mpf, ('.2', '.5')):
                    actual, _ = self.reconstruct(r, chi, omega, R, E, Rx, Ex)
                    expected = 6*omega*mp.im(mp.conj(R)*Rx+mp.conj(E)*Ex)
                    self.assertLess(abs(actual-expected)/max(1, abs(expected)), mp.mpf('1e-40'))

    def test_equal_channel_weight_and_incoming_sign(self):
        r, chi, omega = mp.mpf(3), mp.mpf(2), mp.mpf('.5')
        for channel in (0, 1):
            for direction in (-1, 1):
                values = [mp.mpf(0), mp.mpf(0)]
                values[channel] = mp.mpf(1)
                derivatives = [direction*1j*omega*v for v in values]
                flux, _ = self.reconstruct(r, chi, omega, *values, *derivatives)
                self.assertLess(abs(flux-direction*6*omega**2), mp.mpf('1e-40'))

    def test_current_transfer_is_nonzero_but_total_is_conserved(self):
        R, E, omega = mp.mpc('1', '.2'), mp.mpc('-.4', '.7'), mp.mpf('.5')
        _, (Vgg, Vee, Vge) = self.reconstruct(mp.mpf(3), mp.mpf(2), omega, R, E, 0, 0)
        gravitational = mp.im(mp.conj(R)*((Vgg-omega**2)*R+Vge*E))
        electromagnetic = mp.im(mp.conj(E)*((Vee-omega**2)*E+Vge*R))
        self.assertLess(abs(gravitational+electromagnetic), mp.mpf('1e-40'))
        self.assertGreater(abs(gravitational), mp.mpf('.01'))


if __name__ == '__main__':
    unittest.main()
