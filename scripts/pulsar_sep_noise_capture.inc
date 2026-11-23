        const char *capture_dir = getenv("PULSAR_NOISE_DIR");
        if (!capture_dir || fractional != 0 || parameters.quadrupole.size() != 8) exit(73);
        char capture_name[4096];
        snprintf(capture_name, sizeof(capture_name), "%s/noise.tsv", capture_dir);
        FILE *capture = fopen(capture_name, "wx");
        if (!capture) exit(74);
        fprintf(capture, "H\t%ld\t%La\t%La\t%La\t%La\t%La\t%La\t%d\n",
                ntoas, parameters.treference, spinfreq, spinfreq1,
                parameters.DopplerF, parameters.dphase0, spinPeriodmicrosec, int(remove_mean));
        for (size_t ci = 0; ci < parameters.quadrupole.size(); ++ci)
            fprintf(capture, "Q\t%zu\t%La\n", ci, parameters.quadrupole[ci]);
        for (long ci = 0; ci < ntoas; ++ci)
            fprintf(capture, "B\t%ld\t%La\t%La\n", ci, toes[ci], toas[ci]);
