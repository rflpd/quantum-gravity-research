import sys
from pathlib import Path
import unittest
from mpmath import iv,mp

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_cap_mass_certificate as certificate


class CertificateRoundingTests(unittest.TestCase):
    def test_outward_rational_export(self):
        old=iv.dps
        try:
            iv.dps=30
            lower,upper=certificate.outward(iv.mpf(1)/3)
            with mp.workdps(70):
                exact=mp.mpf(1)/3
                self.assertLess(mp.mpf(lower),exact)
                self.assertGreater(mp.mpf(upper),exact)
        finally:
            iv.dps=old

    def test_integer_cutoff_bound_dominates_high_precision(self):
        mass=.06366747292040159
        with mp.workdps(70):
            ell=mp.mpf('.16')
            gap=mp.tanh(mp.mpf('.25'))
            d2=mp.e/mp.mpf('.6')**2*(2*(2/mp.e)**2+8*(3/mp.e)**3+4*(4/mp.e)**4)
            for q in (48,96,768,1024,3072):
                factor=min(mp.mpf(1),(16/gap+1/(mp.sqrt(2)*ell))/q)
                reference=mp.mpf(mass)/ell**2*(mp.mpf(24)/q**5+
                         2*(2+1/(2*ell**2)+d2/4)/q**3)*factor
                upper=certificate.combined_tail(q,mass)['combined_upper']
                self.assertGreater(mp.mpf(upper),reference)
