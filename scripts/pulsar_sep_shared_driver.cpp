#include <cmath>
#include <cstdio>
#include <cstring>
#include <fstream>
#include <iterator>
#include <string>
#include <vector>
#include "Fittriple.h"

std::string bytes(const std::string &path) {
    std::ifstream f(path,std::ios::binary);
    if (!f) std::exit(30);
    return std::string(std::istreambuf_iterator<char>(f),{});
}

int main(int argc,char **argv) {
    if (argc!=6) return 2;
    Fittriple model;
    std::ifstream input(argv[4]);
    std::vector<turntype> fixed(12474);
    for (auto &v:fixed) if (!(input>>v)) return 3;
    input>>std::ws;
    if (!input.eof()) return 4;
    model.Reconstruct_noCompute(argv[1],argv[2],true);
    if (model.Get_number_of_toas()!=12474) return 5;
    model.Set_turns(fixed.data());
    const auto &map=model.parameters.fitted_parameters;
    std::vector<value_type> before;
    int selected=-1;
    for (size_t j=0;j<map.size();++j) {
        before.push_back(model.parameters.Parameters(map[j]));
        if (!strcmp(model.parameters.Get_parameter_name(map[j]),"oman")) selected=j;
    }
    if (selected<0) return 6;
    const char *names[]={"zero","oman__1__-1","oman__1__+1","oman__0.5__-1","oman__0.5__+1"};
    const double steps[]={0,-1,1,-.5,.5};
    for (int c=0;c<5;++c) {
        std::vector<double> shifts(map.size(),0.);
        shifts[selected]=steps[c];
        model.Set_fitted_parameter_relativeshifts(shifts);
        const std::string dir=std::string(argv[3])+"/"+names[c];
        FILE *meta=fopen((dir+"/native.tsv").c_str(),"wx");
        if (!meta) return 7;
        for (size_t j=0;j<map.size();++j)
            fprintf(meta,"%zu\t%d\t%s\t%La\t%La\t%La\n",j,map[j],model.parameters.Get_parameter_name(map[j]),
                    before[j],model.parameters.Parameter_scale(map[j]),model.parameters.Parameters(map[j]));
        if (fclose(meta)) return 8;
        if (!std::isfinite(model.Compute_lnposterior(0))) return 9;
        FILE *out=fopen((dir+"/residuals.tsv").c_str(),"wx");
        if (!out) return 10;
        fprintf(out,"index\tsat_mjd\tfrequency_MHz\tturn\tbat_minus_reference_days\tresidual_us\terror_us\n");
        for (long i=0;i<12474;++i) {
            const double r=model.Get_residual_double(i),e=model.Get_error_double(i),t=model.Get_toa_double(i);
            if (!std::isfinite(r)||!std::isfinite(e)||!std::isfinite(t)||e<=0) return 11;
            fprintf(out,"%ld\t%.21Lg\t%.17g\t%ld\t%.17g\t%.17g\t%.17g\n",i,model.Get_sat(i),model.Get_frequency(i),model.Get_turn(i),t,r,e);
        }
        if (fclose(out)) return 12;
        if (c==0 && bytes(dir+"/residuals.tsv")!=bytes(argv[5])) return 13;
        printf("CASE_COMPLETE %s\n",names[c]);fflush(stdout);
    }
    return 0;
}
