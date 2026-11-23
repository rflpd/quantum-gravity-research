            if (i == 0 || i == ntoas/2 || i == ntoas-1) {
                char name[4096];
                const char *directory = getenv("PULSAR_PHASE_DIR");
                if (!directory) exit(76);
                snprintf(name, sizeof(name), "%s/spline-%d-%ld.tsv", directory, fractional, i);
                FILE *capture = fopen(name, "wx");
                if (!capture) exit(77);
                fprintf(capture, "%ld\t%La\t%La\t%La\n", ntisaround, ta,
                        delay_geom_i(ta, 0, -1),
                        delay_geom_i(ta, ntisaround/2-marginmin, ntisaround/2+marginmin));
                for (long ci=0; ci<ntisaround; ++ci)
                    fprintf(capture, "%La\t%La\n", tinterp[firsttis+ci], delay_geom[ci]);
                if (fclose(capture)) exit(78);
            }
