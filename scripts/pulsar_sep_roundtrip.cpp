#include <cmath>
#include <cstdio>
#include <cstring>
#include "Fittriple.h"

int main(int argc, char **argv) {
    if (argc != 6) {
        std::fprintf(stderr, "Usage: evaluator model.par data.tim output.tsv native.tsv export.par-or-dash\n");
        return 2;
    }
    FILE *out = std::fopen(argv[3], "wx");
    if (!out) return 3;
    Fittriple model;
    // Reconstruct initializes the pulse turns using fractional residuals.
    model.Reconstruct(argv[1], argv[2], true);
    const double likelihood = model.Compute_lnposterior(0);
    if (!std::isfinite(likelihood) || model.Get_number_of_toas() != 12474) {
        std::fclose(out);
        return 4;
    }
    std::fprintf(out, "index\tsat_mjd\tfrequency_MHz\tturn\tbat_minus_reference_days\tresidual_us\terror_us\n");
    for (long i = 0; i < model.Get_number_of_toas(); ++i) {
        const double residual = model.Get_residual_double(i);
        const double error = model.Get_error_double(i);
        const double toa = model.Get_toa_double(i);
        if (!std::isfinite(residual) || !std::isfinite(error) || error <= 0 || !std::isfinite(toa)) {
            std::fclose(out);
            return 5;
        }
        std::fprintf(out, "%ld\t%.21Lg\t%.17g\t%ld\t%.17g\t%.17g\t%.17g\n",
                     i, model.Get_sat(i), model.Get_frequency(i), model.Get_turn(i), toa, residual, error);
    }
    FILE *native = std::fopen(argv[4], "wx");
    if (!native) return 7;
    for (int i = 0; i < model.parameters.nfitparams; ++i)
        std::fprintf(native, "%d\t%s\t%La\n", i, model.parameters.Get_parameter_name(i), model.parameters.Parameters(i));
    if (std::fclose(native)) return 8;
    if (std::strcmp(argv[5], "-") != 0) model.Save_parfile(argv[5]);
    return std::fclose(out) == 0 ? 0 : 6;
}
