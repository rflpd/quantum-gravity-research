#include <float.h>
#include <math.h>
#include <stddef.h>
#include <stdlib.h>

int split_mantissa(void) { return LDBL_MANT_DIG; }

static inline void accumulate(long double term, long double *sum,
                              long double *correction) {
    long double updated = *sum + term;
    if (fabsl(*sum) >= fabsl(term))
        *correction += (*sum - updated) + term;
    else
        *correction += (term - updated) + *sum;
    *sum = updated;
}

int split_product(size_t rows, size_t inner, size_t columns,
                  const long double *ah, const long double *al,
                  const long double *bh, const long double *bl,
                  long double *output) {
    long double *correction = calloc(rows * columns, sizeof(long double));
    if (!correction) return -1;
    for (size_t r = 0; r < rows; ++r)
        for (size_t j = 0; j < columns; ++j)
            output[r * columns + j] = 0;
    for (size_t k = 0; k < inner; ++k) {
        for (size_t r = 0; r < rows; ++r) {
            long double hi = ah[r * inner + k];
            long double lo = al[r * inner + k];
            for (size_t j = 0; j < columns; ++j) {
                size_t out = r * columns + j;
                size_t in = k * columns + j;
                accumulate(hi * bh[in], &output[out], &correction[out]);
                accumulate(hi * bl[in], &output[out], &correction[out]);
                accumulate(lo * bh[in], &output[out], &correction[out]);
                accumulate(lo * bl[in], &output[out], &correction[out]);
            }
        }
    }
    for (size_t r = 0; r < rows; ++r)
        for (size_t j = 0; j < columns; ++j)
            output[r * columns + j] += correction[r * columns + j];
    free(correction);
    return 0;
}
