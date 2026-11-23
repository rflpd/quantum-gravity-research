    // Fixed full-span checkpoints; diagnostic states never replace model states.
    static bool orbit_checked = false;
    if (!orbit_checked) {
        orbit_checked = true;
        if (integrator_type != 3 || x0.size() != 18 || tneg.empty() || tpos.empty()) exit(85);
        const char *directory = getenv("PULSAR_PHASE_DIR");
        if (!directory) exit(86);
        char name[4096];
        snprintf(name, sizeof(name), "%s/initial.tsv", directory);
        FILE *initial = fopen(name, "wx");
        if (!initial) exit(87);
        fprintf(initial, "length %La\ntimescale %La\nmass %La\ntolerance %La\ndt0 %La\nSEP_D %La\nM0 %La\nM1 %La\nM2 %La\n", length, timescale, mass, tolint, dt0, int_SEP_D, int_M0, int_M1, int_M2);
        for (size_t c = 0; c < x0.size(); ++c) fprintf(initial, "x0_%zu %La\n", c, x0[c]);
        for (int a = 0; a < 3; ++a) for (int b = 0; b < 3; ++b) {
            fprintf(initial, "Gg_%d_%d %La\ngammabar_%d_%d %La\n", a, b, int_Gg[a][b], a, b, int_gammabar[a][b]);
            for (int c = 0; c < 3; ++c) fprintf(initial, "betabar_%d_%d_%d %La\n", a, b, c, int_betabar[a][b][c]);
        }
        if (fclose(initial)) exit(88);
        snprintf(name, sizeof(name), "%s/orbit.tsv", directory);
        FILE *f = fopen(name, "wx");
        if (!f) exit(89);
        fprintf(f, "# length_m=%La timescale_s=%La tolerance=%La dt0=%La negative_extent=%La positive_extent=%La\n", length, timescale, tolint, dt0, tneg.front(), tpos.back());
        fprintf(f, "direction\tepoch\tcomponent\ttime_internal\tbs\trk78\tdifference_si\n");
        typedef runge_kutta_fehlberg78<state_type, value_type, deriv_type, value_type> RK;
        unsigned long trials = 0;
        for (int direction = -1; direction <= 1; direction += 2) {
            auto force = direction < 0 ? retro_rhs_GR_nbody : rhs_GR_nbody;
            const value_type extent = direction < 0 ? tneg.front() : tpos.back();
            if (!(extent > 0)) exit(90);
            auto control = make_controlled(tolint, tolint, RK());
            state_type rk = x0, bs = x0;
            value_type time = 0, step = dt0;
            Stepper reference(tolint, tolint, 1., 1., true);
            reference.initialize(x0, value_type(0), dt0);
            for (int epoch = 1; epoch <= 64; ++epoch) {
                const value_type target = extent * value_type(epoch) / 64;
                while (reference.current_time() < target) {
                    if (++trials > 5000000) exit(91);
                    reference.do_step(force);
                }
                reference.calc_state(target, bs);
                while (time < target) {
                    if (++trials > 5000000) exit(92);
                    if (step > target - time) step = target - time;
                    if (!(step > 0) || time + step == time) exit(93);
                    control.try_step(force, rk, time, step);
                }
                for (size_t c = 0; c < x0.size(); ++c) {
                    const value_type scale = c < 9 ? length : length / timescale;
                    if (!std::isfinite(bs[c]) || !std::isfinite(rk[c])) exit(94);
                    fprintf(f, "%d\t%d\t%zu\t%La\t%La\t%La\t%.21Le\n", direction, epoch, c, target * direction, bs[c], rk[c], (rk[c] - bs[c]) * scale);
                }
            }
        }
        if (fclose(f)) exit(95);
    }
