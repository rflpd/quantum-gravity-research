#include <array>
#include <cmath>
#include <iomanip>
#include <iostream>
#include <stdexcept>

struct gsl_complex { double dat[2]; };
using Matrix = std::array<std::array<gsl_complex, 3>, 3>;
void gsl_matrix_complex_set(Matrix* m, int i, int j, gsl_complex z) { (*m)[i][j] = z; }

std::array<double, 9> encode(const Matrix& matrix) {
    double m_real[3][3] = {}, m_imag[3][3] = {};
    for (int i=0; i<3; ++i) for (int j=0; j<3; ++j) {
        m_real[i][j] = matrix[i][j].dat[0];
        m_imag[i][j] = matrix[i][j].dat[1];
    }
    std::array<double, 9> components{};
#include "../data/raw/squids-basis-v1/MatrixToSU3.txt"
    return components;
}

Matrix decode(const std::array<double, 9>& components) {
    Matrix result{};
    Matrix* matrix = &result;
#include "../data/raw/squids-basis-v1/SUToMatrix3.txt"
    return result;
}

Matrix evolve(const Matrix& input, bool preset) {
    auto components = encode(input);
    for (int i=0; i<9; ++i) {
        const bool protected_component = i==0 || i==8 || i==(preset ? 3 : 4);
        if (!protected_component) components[i] *= std::exp(-1.);
    }
    return decode(components);
}

double distance(const Matrix& a, const Matrix& b) {
    double error = 0.;
    for (int i=0; i<3; ++i) for (int j=0; j<3; ++j)
        for (int k=0; k<2; ++k) error = std::fmax(error, std::abs(a[i][j].dat[k]-b[i][j].dat[k]));
    return error;
}

int main() {
    Matrix p{};
    p[0][0].dat[0] = 1.;
    Matrix y{};
    y[0][0].dat[0] = y[1][1].dat[0] = .5;
    y[0][1].dat[1] = -.5;
    y[1][0].dat[1] = .5;
    Matrix expected_y = y;
    expected_y[0][1].dat[1] *= std::exp(-1.);
    expected_y[1][0].dat[1] *= std::exp(-1.);
    const auto good = evolve(p, false), bad = evolve(p, true);
    const double roundtrip = std::fmax(distance(decode(encode(p)),p), distance(decode(encode(y)),y));
    const double correct_error = std::fmax(distance(good,p), distance(evolve(y,false),expected_y));
    if (roundtrip>1e-14 || correct_error>1e-14 || distance(bad,p)<.3 || distance(evolve(y,true),y)>1e-14)
        throw std::runtime_error("Unexpected basis control result");
    std::cout << std::setprecision(17)
        << "{\"roundtrip_error\":" << roundtrip
        << ",\"mapped_control_error\":" << correct_error
        << ",\"preset_population\":[" << bad[0][0].dat[0] << ',' << bad[1][1].dat[0] << ',' << bad[2][2].dat[0]
        << "],\"preset_projector_error\":" << distance(bad,p)
        << ",\"preset_preserves_imaginary_coherence_error\":" << distance(evolve(y,true),y)
        << ",\"full_solver_executed\":false}\n";
}
