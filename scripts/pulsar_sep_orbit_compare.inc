    // Separate one-day integrators sharing only the frozen force law and inputs.
    static bool orbit_checked = false;
    if (!orbit_checked) {
        orbit_checked = true;
        if (integrator_type != 3 || x0.size() != 18) exit(85);
        const char *directory = getenv("PULSAR_PHASE_DIR");
        if (!directory) exit(86);
        char name[4096];
        snprintf(name, sizeof(name), "%s/orbit.tsv", directory);
        FILE *f = fopen(name, "wx");
        if (!f) exit(87);
        fprintf(f, "# length_m=%La timescale_s=%La tolerance=%La dt0=%La\n", length, timescale, tolint, dt0);
        fprintf(f, "epoch\tcomponent\ttime_internal\tbs\trk78\tdifference_si\n");
        typedef runge_kutta_fehlberg78<state_type, value_type, deriv_type, value_type> RK;
        auto control = make_controlled(tolint, tolint, RK());
        state_type rk = x0, bs = x0;
        value_type time = 0, step = dt0;
        Stepper reference(tolint, tolint, 1., 1., true);
        reference.initialize(x0, value_type(0), dt0);
        unsigned long trials = 0;
        for (int epoch = 1; epoch <= 16; ++epoch) {
            const value_type target = value_type(epoch) * daysec / (16 * timescale);
            while (reference.current_time() < target) {
                if (++trials > 100000) exit(88);
                reference.do_step(rhs_GR_nbody);
            }
            reference.calc_state(target, bs);
            while (time < target) {
                if (++trials > 100000) exit(89);
                if (step > target - time) step = target - time;
                if (!(step > 0) || time + step == time) exit(90);
                control.try_step(rhs_GR_nbody, rk, time, step);
            }
            for (size_t c = 0; c < x0.size(); ++c) {
                const value_type scale = c < 9 ? length : length / timescale;
                if (!std::isfinite(bs[c]) || !std::isfinite(rk[c])) exit(91);
                fprintf(f, "%d\t%zu\t%La\t%La\t%La\t%.21Le\n", epoch, c, target, bs[c], rk[c], (rk[c] - bs[c]) * scale);
            }
        }
        if (fclose(f)) exit(92);
    }
