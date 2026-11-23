"""Positive-free-energy wavepacket test of the retained Dirac dissipator."""
import json
from pathlib import Path
import numpy as np
from scipy.integrate import quad

ROOT = Path(__file__).resolve().parents[1]


def packet(n, length, center=1., width=.3):
    p = 2*np.pi*np.fft.fftfreq(n, d=length/n)
    energy = np.hypot(p, 1.)
    upper = np.sqrt((energy+1)/(2*energy))
    lower = p/np.sqrt(2*energy*(energy+1))
    amplitude = np.exp(-(p-center)**2/(4*width**2))
    momentum = np.stack((upper*amplitude, lower*amplitude))
    momentum /= np.linalg.norm(momentum)
    negative = np.stack(((1-1/energy)*momentum[0]-p/energy*momentum[1],
                         -p/energy*momentum[0]+(1+1/energy)*momentum[1]))/2
    position = np.fft.fftshift(np.fft.ifft(momentum, axis=1, norm='ortho'), axes=1)
    x = (np.arange(n)-n//2)*length/n
    return x, position, float(np.linalg.norm(negative)**2)


def check(n, length, shift=.37, dense=False):
    x, psi, leakage = packet(n, length)
    beta = np.array([1., -1.])[:, None]
    v = (np.exp(-1j*beta*x)*psi).ravel()
    w = (np.exp(-1j*beta*(x+shift))*psi).ravel()
    gram_norm = np.sqrt(max(0., np.vdot(v, v).real**2+np.vdot(w, w).real**2
                            -2*abs(np.vdot(v, w))**2))
    upper = float(np.sum(abs(psi[0])**2))
    analytic = np.sqrt(8*upper*(1-upper))*abs(np.sin(shift))
    result = dict(n=n, length=length, norm=float(np.linalg.norm(psi)),
                  negative_free_energy_weight=leakage, beta_plus_weight=upper,
                  edge_probability=float(np.sum(abs(psi[:, abs(x)>.4*length])**2)),
                  residual_hilbert_schmidt=float(gram_norm), analytic=float(analytic))
    if dense:
        result['dense_norm'] = float(np.linalg.norm(np.outer(w, w.conj())-np.outer(v, v.conj())))
    return result


def main():
    width, center = .3, 1.
    def integrand(p):
        density = np.exp(-(p-center)**2/(2*width**2))/(np.sqrt(2*np.pi)*width)
        return density*(1+1/np.hypot(p, 1))/2
    upper, error = quad(integrand, -np.inf, np.inf, epsabs=1e-13, epsrel=1e-13)
    results = [check(n, length, dense=(n==128)) for n, length in
               [(128, 80.), (512, 80.), (1024, 80.), (1024, 120.)]]
    output = dict(units='hbar=c=m=ell=lambda=1; illustrative generator, not measured parameters',
                  momentum_mean=center, momentum_std=width, origin_shift=.37,
                  continuum_beta_plus=upper, continuum_quadrature_error=error,
                  continuum_residual=float(np.sqrt(8*upper*(1-upper))*abs(np.sin(.37))),
                  runs=results)
    out = ROOT/'data/derived/dirac-packet-gate-v1'
    out.mkdir(exist_ok=False)
    (out/'checks.json').write_text(json.dumps(output, indent=2)+'\n')
    print(json.dumps(output, indent=2))


if __name__ == '__main__':
    main()
