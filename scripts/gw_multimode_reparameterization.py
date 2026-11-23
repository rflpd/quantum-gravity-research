"""Prior-preserving unit-square coordinates for two ordered damping rates."""

import jax.numpy as jnp
import numpyro
from numpyro import distributions as dist

from gw_multimode_likelihood import damping_transform, make_multimode


def ordered_damping_from_unit(unit, lower, upper):
    width = upper - lower
    root = jnp.sqrt(1 - unit[0])
    # Rationalized form avoids cancellation when the lower order statistic is small.
    first = unit[0] / (1 + root)
    return lower + width * jnp.stack((first, first + root * unit[1]))


def ordered_damping_to_unit(damping, lower, upper):
    first = (damping[0] - lower) / (upper - lower)
    return jnp.stack((first * (2 - first),
                      (damping[1] - damping[0]) / (upper - damping[0])))


def ordered_log_jacobian(lower, upper):
    return 2 * jnp.log(upper - lower) - jnp.log(2.)


def make_reparameterized(reference):
    settings = reference["settings"]
    if (settings["modes"], settings.get("mode_ordering")) != (2, "g"):
        raise ValueError("Only the reviewed two-mode damping-ordered model is supported")
    if not settings["g_max"] > settings["g_min"]:
        raise ValueError("Ordered damping bounds must have positive width")
    original = make_multimode(reference)
    lower, upper = settings["g_min"], settings["g_max"]

    def parameters(theta):
        return {"f": theta[:2], "g_unit": ordered_damping_to_unit(theta[2:4], lower, upper),
                "a_scale": theta[4:]}

    def model():
        frequency = numpyro.sample("f", dist.Uniform(settings["f_min"], settings["f_max"]), sample_shape=(2,))
        unit = numpyro.sample("g_unit", dist.Uniform(0., 1.), sample_shape=(2,))
        damping = numpyro.deterministic("g", ordered_damping_from_unit(unit, lower, upper))
        amplitude = numpyro.sample("a_scale", dist.Uniform(0., settings["a_scale_max"]), sample_shape=(2,))
        # Keep the old coordinates in diagnostics, even though they are no longer sampled.
        numpyro.deterministic("g_latent", damping_transform(settings).inv(damping))
        theta = jnp.concatenate((frequency, damping, amplitude))
        numpyro.factor("logl", original["likelihoods"]["whitened"](theta))

    return dict(original, model=model, parameters=parameters,
                original_parameters=original["parameters"],
                coordinate_log_jacobian=ordered_log_jacobian(lower, upper))
