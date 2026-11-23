        static int integral_capture_call = 0;
        if (++integral_capture_call == 2) {
            if (ntis != 458938 || sizeof(value_type) != 16) exit(79);
            const char *directory = getenv("PULSAR_PHASE_DIR");
            if (!directory) exit(80);
            char name[4096];
            snprintf(name, sizeof(name), "%s/integral.bin", directory);
            FILE *capture = fopen(name, "wx");
            if (!capture) exit(81);
            if (fwrite(tis, sizeof(value_type), ntis, capture) != size_t(ntis) ||
                fwrite(deindt, sizeof(value_type), ntis, capture) != size_t(ntis) ||
                fwrite(splineein.y2, sizeof(value_type), ntis, capture) != size_t(ntis) ||
                fwrite(delay, sizeof(value_type), ntis, capture) != size_t(ntis) || fclose(capture)) exit(82);
            snprintf(name, sizeof(name), "%s/integral-meta.txt", directory);
            capture = fopen(name, "wx");
            if (!capture) exit(83);
            fprintf(capture, "%ld\t%ld\t%La\t%zu\n", ntis, nt0, t0, sizeof(value_type));
            if (fclose(capture)) exit(84);
        }
