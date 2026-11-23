#include <cmath>
#include <cstdlib>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <string>
#include <vector>

static long double readhex(std::istream &in) {
    std::string s;
    in >> s;
    char *end = nullptr;
    long double x = std::strtold(s.c_str(), &end);
    if (!in || !end || *end || !std::isfinite(x)) std::exit(3);
    return x;
}

int main(int argc, char **argv) {
    if (argc != 2) return 2;
    std::ifstream in(argv[1]);
    int fractional, remove_mean;
    long n;
    in >> fractional >> n;
    if (fractional != 0 || n != 12474) return 4;
    long double tref=readhex(in), f=readhex(in), f1=readhex(in), dop=readhex(in);
    long double dphase=readhex(in), period=readhex(in);
    in >> remove_mean;
    std::vector<long double> toes(n), weights(n), residuals(n), expected(n);
    std::vector<long long> turns(n);
    for (long i=0; i<n; ++i) {
        long index; in >> index;
        if (index != i) return 5;
        toes[i]=readhex(in); in >> turns[i]; weights[i]=readhex(in);
        readhex(in);
    }
    for (long i=0; i<n; ++i) {
        std::string tag; long index; in >> tag >> index;
        if (tag != "R" || index != i) return 6;
        expected[i]=readhex(in);
    }
    long double phase0=toes[0]-tref;
    phase0=f/dop*phase0+0.5L*f1/dop*dop*std::pow(phase0,2)+dphase;
    long double mean=0;
    for (long i=0; i<n; ++i) {
        long double phase=toes[i]-tref;
        phase=f/dop*phase+0.5L*f1/std::pow(dop,2)*std::pow(phase,2);
        residuals[i]=(phase-phase0-static_cast<long double>(turns[i]))*period;
        mean+=residuals[i]*weights[i];
    }
    long mismatches=0;
    long double maxdiff=0;
    for (long i=0; i<n; ++i) {
        if (remove_mean) residuals[i]-=mean;
        if (residuals[i]!=expected[i]) ++mismatches;
        maxdiff=std::max(maxdiff,std::abs(residuals[i]-expected[i]));
    }
    std::cout << "{\"native_mismatches\":" << mismatches
              << ",\"max_difference_us\":" << std::setprecision(21) << maxdiff << "}\n";
    return mismatches ? 7 : 0;
}
