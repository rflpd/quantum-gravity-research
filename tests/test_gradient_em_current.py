"""Off-shell fixed-metric variational check; not a black-hole model."""
import unittest
import mpmath as mp


class GradientCurrentTest(unittest.TestCase):
    def residual(self, t, x, lam, gamma, omit=False):
        # E = d_t A_x - d_x A_t; independent polynomial variation.
        at = lambda t, x: t**3*x**2 + t*x**5
        ax = lambda t, x: t**6*x + t**2*x**4
        vt = lambda t, x: t**2*x**3 + x**2
        vx = lambda t, x: t**4*x**2 + t*x
        e = lambda t, x: mp.diff(ax, (t, x), (1, 0))-mp.diff(at, (t, x), (0, 1))
        v = lambda t, x: mp.diff(vx, (t, x), (1, 0))-mp.diff(vt, (t, x), (0, 1))
        d = lambda t, x: (e(t, x)-lam*mp.diff(e, (t, x), (2, 0))
                          + lam*mp.diff(e, (t, x), (0, 2))
                          + gamma*mp.diff(e, (t, x), (4, 0)))
        theta_t = lambda t, x: (d(t, x)*vx(t, x)
                                + (lam*mp.diff(e, (t, x), (1, 0))
                                   - gamma*mp.diff(e, (t, x), (3, 0)))*v(t, x)
                                + (0 if omit else gamma*mp.diff(e, (t, x), (2, 0))
                                   *mp.diff(v, (t, x), (1, 0))))
        theta_x = lambda t, x: -d(t, x)*vt(t, x)-lam*mp.diff(e, (t, x), (0, 1))*v(t, x)
        direct = (e(t, x)*v(t, x)
                  + lam*(mp.diff(e, (t, x), (1, 0))*mp.diff(v, (t, x), (1, 0))
                         - mp.diff(e, (t, x), (0, 1))*mp.diff(v, (t, x), (0, 1)))
                  + gamma*mp.diff(e, (t, x), (2, 0))*mp.diff(v, (t, x), (2, 0)))
        reconstructed = (mp.diff(d, (t, x), (0, 1))*vt(t, x)
                         - mp.diff(d, (t, x), (1, 0))*vx(t, x)
                         + mp.diff(theta_t, (t, x), (1, 0))
                         + mp.diff(theta_x, (t, x), (0, 1)))
        return abs(direct-reconstructed)/max(1, abs(direct), abs(reconstructed))

    def test_retained_orders(self):
        with mp.workdps(50):
            for lam, gamma in ((0, 0), (mp.mpf('0.2'), 0), (mp.mpf('0.2'), mp.mpf('0.03'))):
                for t, x in ((mp.mpf('0.7'), mp.mpf('1.3')), (mp.mpf('1.2'), mp.mpf('-0.4'))):
                    with self.subTest(lam=lam, gamma=gamma, t=t, x=x):
                        self.assertLess(self.residual(t, x, lam, gamma), mp.mpf('1e-40'))

    def test_omitted_boundary_term_detected(self):
        with mp.workdps(50):
            self.assertGreater(self.residual(mp.mpf('0.7'), mp.mpf('1.3'),
                                             mp.mpf('0.2'), mp.mpf('0.03'), True), mp.mpf('1e-6'))


if __name__ == '__main__':
    unittest.main()
