        static unsigned shared_calls = 0;
        static std::vector<state_type> shared_states;
        static state_type shared_x0;
        static std::vector<value_type> shared_invariants;
        static value_type shared_oman;
        if (++shared_calls > 5 || integrator_type != 3 || parameters.nextra != 0 ||
            x0.size() != 18 || extrashift != 0 || roemer_second_order != -1 || !remove_mean) exit(90);
        std::vector<value_type> invariants = {value_type(integrator_type),value_type(parameters.nextra),
            length,timescale,mass,tolint,dt0,t0,value_type(ntneg),int_M0,int_M1,int_M2,int_SEP_D,
            value_type(ninterp),value_type(treference_in_interp),parameters.RA,parameters.DEC,
            parameters.RA1,parameters.DEC1,parameters.distance,parameters.distance1,parameters.posepoch,
            spinfreq,spinfreq1,spinPeriodmicrosec,parameters.DopplerF};
        for (int a=0;a<3;++a) for (int b=0;b<3;++b) {
            invariants.push_back(int_Gg[a][b]); invariants.push_back(int_gammabar[a][b]);
            for (int c=0;c<3;++c) invariants.push_back(int_betabar[a][b][c]);
        }
        for (const auto &grid : {ts,tneg,tpos}) {
            invariants.push_back(value_type(grid.size()));
            invariants.insert(invariants.end(),grid.begin(),grid.end());
        }
        for (long k=0;k<ninterp;++k) invariants.push_back(tinterp[k]);
        const size_t cache_bytes = size_t(ninterp)*(18*sizeof(value_type)+sizeof(state_type))+
                                  invariants.size()*sizeof(value_type)+18*sizeof(value_type);
        if (cache_bytes > size_t(512)*1024*1024) exit(91);
        value_type max_initial_error = 0;
        if (shared_calls == 1) {
            Integrate_Allways();
            shared_states = states;
            shared_x0 = x0;
            shared_invariants = invariants;
            shared_oman = parameters.oman;
        } else {
            if (invariants != shared_invariants || states.size() != shared_states.size()) exit(92);
            const value_type angle = parameters.oman-shared_oman;
            const value_type ra=parameters.RA,dec=parameters.DEC;
            const value_type axis[3]={cos(ra)*cos(dec),sin(ra)*cos(dec),sin(dec)};
            const value_type c=cos(angle),s=sin(angle);
            auto rotate = [&](state_type &v) {
                for (size_t j=0;j<v.size();j+=3) {
                    const value_type old[3]={v[j],v[j+1],v[j+2]};
                    const value_type dot=axis[0]*old[0]+axis[1]*old[1]+axis[2]*old[2];
                    for (int k=0;k<3;++k) {
                        const int a=(k+1)%3,b=(k+2)%3;
                        v[j+k]=c*old[k]+s*(axis[a]*old[b]-axis[b]*old[a])+(1-c)*axis[k]*dot;
                    }
                }
            };
            state_type expected=shared_x0;
            rotate(expected);
            for (int block=0;block<2;++block) {
                value_type diff=0,norm=0;
                for (int k=block*9;k<(block+1)*9;++k) {
                    diff+=(x0[k]-expected[k])*(x0[k]-expected[k]); norm+=expected[k]*expected[k];
                }
                if (!(norm>0)) exit(93);
                const value_type error=sqrt(diff/norm);
                if (!std::isfinite(error) || error>1e-12L) exit(94);
                max_initial_error=std::max(max_initial_error,error);
            }
            states=shared_states;
            for (auto &state : states) rotate(state);
        }
        fprintf(stdout,"SHARED_CONTROL %u %zu %.21Le\n",shared_calls,cache_bytes,max_initial_error);
