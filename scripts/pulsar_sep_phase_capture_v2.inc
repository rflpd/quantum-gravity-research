        static unsigned capture_call = 0;
        char capture_name[4096];
        const char *capture_dir = getenv("PULSAR_PHASE_DIR");
        if (!capture_dir) exit(73);
        snprintf(capture_name, sizeof(capture_name), "%s/phase-%u.tsv", capture_dir, ++capture_call);
        FILE *capture = fopen(capture_name, "wx");
        if (!capture) exit(74);
        fprintf(capture, "%d\t%ld\t%La\t%La\t%La\t%La\t%La\t%La\t%d\n",
                fractional, ntoas, parameters.treference, spinfreq, spinfreq1,
                parameters.DopplerF, parameters.dphase0, spinPeriodmicrosec, int(remove_mean));
        for (long ci = 0; ci < ntoas; ++ci)
            fprintf(capture, "%ld\t%La\t%lld\t%La\t%La\n", ci, toes[ci],
                    (fractional == 0 ? static_cast<long long>(turns[ci]) : 0LL), static_cast<long double>(weights[ci]),
                    static_cast<long double>(errors[ci]));
