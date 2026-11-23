"""Conditional RAR prediction in the published velocity coordinate."""
import numpy as np
from astropy import units as u


def predict_velocity(data, distance_ratio, inclination_deg, reference_inclination_deg,
                     disk_ml=.5, bulge_ml=.7, a0=1.2e-10):
    data = np.asarray(data, dtype=float)
    parameters = np.array([distance_ratio, inclination_deg, reference_inclination_deg,
                           disk_ml, bulge_ml, a0])
    if not np.isfinite(parameters).all() or min(distance_ratio, disk_ml, bulge_ml, a0) <= 0:
        raise ValueError('Invalid physical parameter')
    if not (0 < inclination_deg <= 90 and 0 < reference_inclination_deg <= 90):
        raise ValueError('Invalid inclination')
    if data.ndim != 2 or data.shape[1] != 8 or not np.isfinite(data).all() or np.any(data[:, 0] <= 0):
        raise ValueError('Invalid rotation data')
    components = data[:, 3:6]
    numerator = np.sum(components*np.abs(components)*[1., disk_ml, bulge_ml], axis=1)
    gbar = numerator/data[:, 0]*((u.km/u.s)**2/u.kpc).to(u.m/u.s**2)
    if np.any(gbar <= 0):
        raise ValueError('RAR undefined for nonpositive baryonic radial acceleration')
    gtotal = gbar / (-np.expm1(-np.sqrt(gbar/a0)))
    radius_m = data[:, 0]*distance_ratio*u.kpc.to(u.m)
    circular_kms = np.sqrt(gtotal*radius_m)/1000.
    return circular_kms*np.sin(np.deg2rad(inclination_deg))/np.sin(np.deg2rad(reference_inclination_deg))
