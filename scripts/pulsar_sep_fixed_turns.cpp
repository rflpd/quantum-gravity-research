#include <cmath>
#include <cstdio>
#include <cstring>
#include <fstream>
#include <vector>
#include "Fittriple.h"

int main(int argc, char **argv) {
    if (argc != 5) {
        std::fprintf(stderr, "Usage: evaluator model.par data.tim output.tsv turns.txt\n");
        return 2;
    }
    FILE *out = std::fopen(argv[3], "wx");
    if (!out) return 3;
    Fittriple model;
    std::ifstream input(argv[4]);
    std::vector<turntype> fixed(12474);
    for (auto &value : fixed) if (!(input >> value)) return 7;
    input >> std::ws;
    if (!input.eof()) return 8;
    // Check the input row count before the existing Set_turns memcpy.
    model.Reconstruct_noCompute(argv[1], argv[2], true);
    if (model.Get_number_of_toas() != fixed.size()) return 9;
    model.Set_turns(fixed.data());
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
    return std::fclose(out) == 0 ? 0 : 6;
}
