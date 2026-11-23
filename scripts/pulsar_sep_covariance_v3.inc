    if (integrator_type != 3 || x0.size() != 18 || states.size() < 17) exit(80);
    const char *path = getenv("PULSAR_COVARIANCE_FILE");
    if (!path) exit(81);
    FILE *cov = fopen(path, "wx");
    if (!cov) exit(82);
    value_type scale = 0;
    for (int index : parameters.fitted_parameters)
        if (strcmp(parameters.Get_parameter_name(index), "oman") == 0)
            scale = parameters.Parameter_scale(index);
    if (!(scale > 0)) exit(83);
    const value_type ra = parameters.RA, dec = parameters.DEC;
    const value_type axis[3] = {cos(ra)*cos(dec), sin(ra)*cos(dec), sin(dec)};
    fprintf(cov, "H\t%.21Le\t%.21Le\t%.21Le\n", ra, dec, scale);
    for (size_t k=0;k<18;++k) fprintf(cov,"X\t%zu\t%.21Le\n",k,x0[k]);
    auto rotate = [&](const state_type &v, value_type angle) {
        state_type r = v;
        const value_type c = cos(angle), s = sin(angle);
        for (size_t j=0;j<v.size();j+=3) {
            value_type dot=0;
            for (int k=0;k<3;++k) dot+=axis[k]*v[j+k];
            for (int k=0;k<3;++k) {
                const int a=(k+1)%3,b=(k+2)%3;
                r[j+k]=c*v[j+k]+s*(axis[a]*v[j+b]-axis[b]*v[j+a])+(1-c)*axis[k]*dot;
            }
        }
        return r;
    };
    const value_type shifts[] = {-1,1,-.5L,.5L};
    for (value_type shift : shifts) {
        for (size_t e=0;e<17;++e) {
            const size_t index=e*(states.size()-1)/16;
            const state_type x=states[index];
            state_type dx(18),dr(18),rx=rotate(x,shift*scale);
            rhs_GR_nbody(x,dx,ts[index]);
            rhs_GR_nbody(rx,dr,ts[index]);
            const state_type rd=rotate(dx,shift*scale);
            for (size_t k=0;k<18;++k)
                fprintf(cov,"R\t%zu\t%.1Lf\t%zu\t%.21Le\t%.21Le\n",index,shift,k,dr[k],rd[k]);
        }
    }
    if (fclose(cov)) exit(84);
