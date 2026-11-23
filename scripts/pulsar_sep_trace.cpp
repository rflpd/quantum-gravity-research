#include <cstdio>
#include <cstdlib>
#include "tempo2.h"

extern "C" void __real_formBatsAll(pulsar *, int);
extern "C" void __real_updateBatsAll(pulsar *, int);

static void trace(pulsar *psr, int count, const char *call) {
    static FILE *out = nullptr;
    static int invocation = 0;
    if (!out) {
        const char *path = std::getenv("PULSAR_TRACE_PATH");
        if (!path || !(out = std::fopen(path, "wx"))) std::exit(71);
    }
    ++invocation;
    for (int p = 0; p < count; ++p) {
        for (int i = 0; i < psr[p].nobs; ++i) {
            const observation &o = psr[p].obsn[i];
            std::fprintf(out, "%d\t%s\t%d\t%d\t%s\t%s\t%.21Lg\t%.21Lg\t%.17g\t%.17g\t%d\t%d",
                         invocation, call, p, i, o.fname, o.telID, o.sat, o.bat,
                         o.freq, o.toaErr, o.clockCorr, o.deleted);
            std::fprintf(out, "\t%d", o.nFlags);
            for (int j=0; j<o.nFlags; ++j)
                std::fprintf(out, "\t%s\t%s", o.flagID[j], o.flagVal[j]);
            std::fprintf(out, "\t%d", o.nclock_correction);
            for (int j=0; j<o.nclock_correction; ++j)
                std::fprintf(out, "\t%s\t%.17g", o.correctionsTT[j].corrects_to, o.correctionsTT[j].correction);
            std::fputc('\n', out);
        }
    }
    if (std::fflush(out)) std::exit(72);
}

extern "C" void __wrap_formBatsAll(pulsar *p, int n) {
    __real_formBatsAll(p, n);
    trace(p, n, "formBatsAll");
}
extern "C" void __wrap_updateBatsAll(pulsar *p, int n) {
    __real_updateBatsAll(p, n);
    trace(p, n, "updateBatsAll");
}
