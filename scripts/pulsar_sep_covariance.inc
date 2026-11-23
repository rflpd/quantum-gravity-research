    if (std::fclose(out)) return 6;
    if (model.integrator_type != 3 || model.x0.size() != 18 || model.states.size() < 17) return 20;
    FILE *cov = std::fopen(std::getenv("PULSAR_COVARIANCE_FILE"), "wx");
    if (!cov) return 21;
    value_type scale = 0;
    for (size_t j = 0; j < map.size(); ++j)
        if (std::strcmp(model.parameters.Get_parameter_name(map[j]), "oman") == 0)
            scale = model.parameters.Parameter_scale(map[j]);
    if (!(scale > 0)) return 22;
    const value_type ra = model.parameters.RA, dec = model.parameters.DEC;
    const value_type axis[3] = {cos(ra)*cos(dec), sin(ra)*cos(dec), sin(dec)};
    auto rotate = [&](const state_type &v, value_type angle) {
        state_type r = v;
        const value_type c = cos(angle), s = sin(angle);
        for (size_t j = 0; j < v.size(); j += 3) {
            value_type dot = 0;
            for (int k = 0; k < 3; ++k) dot += axis[k]*v[j+k];
            for (int k = 0; k < 3; ++k) {
                int a = (k+1)%3, b = (k+2)%3;
                r[j+k] = c*v[j+k] + s*(axis[a]*v[j+b]-axis[b]*v[j+a]) + (1-c)*axis[k]*dot;
            }
        }
        return r;
    };
    std::fprintf(cov, "kind\tepoch\tshift\tcomponent\tactual\texpected\n");
    const value_type shifts[] = {-1, 1, -.5L, .5L};
    for (value_type shift : shifts) {
        auto p = model.parameters;
        p.oman += shift*scale;
        std::valarray<value_type> rp(3),vp(3),ri(3),vi(3),ro(3),vo(3);
        std::valarray<std::valarray<value_type>> extra_r,extra_v;
        p.Compute_state_vectors(rp,vp,ri,vi,ro,vo,extra_r,extra_v);
        state_type changed(18), expected = rotate(model.x0,shift*scale);
        for (int k=0;k<3;++k) {
            changed[k]=rp[k]/model.length; changed[k+3]=ri[k]/model.length; changed[k+6]=ro[k]/model.length;
            changed[k+9]=vp[k]*model.timescale/model.length; changed[k+12]=vi[k]*model.timescale/model.length; changed[k+15]=vo[k]*model.timescale/model.length;
        }
        for (int k=0;k<18;++k)
            std::fprintf(cov,"initial\t0\t%.1Lf\t%d\t%.21Le\t%.21Le\n",shift,k,changed[k],expected[k]);
        for (size_t e=0;e<17;++e) {
            const size_t index=e*(model.states.size()-1)/16;
            state_type x=model.states[index], dx(18), dr(18);
            state_type rx=rotate(x,shift*scale);
            model.rhs_GR_nbody(x,dx,model.ts[index]);
            model.rhs_GR_nbody(rx,dr,model.ts[index]);
            state_type rd=rotate(dx,shift*scale);
            for (int k=0;k<18;++k)
                std::fprintf(cov,"rhs\t%zu\t%.1Lf\t%d\t%.21Le\t%.21Le\n",index,shift,k,dr[k],rd[k]);
        }
    }
    return std::fclose(cov) ? 23 : 0;
