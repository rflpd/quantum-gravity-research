using GeneralizedSasakiNakamura
using TOML
using Logging

println("module_loaded")
flush(stdout)
pair(z) = [Float64(real(z)),Float64(imag(z))]

function main(folder,omega,n)
    @assert omega in (.5,-.5)
    @assert n in (32,48)
    warnings = IOBuffer()
    started = time()
    sol,defaults = with_logger(SimpleLogger(warnings,Logging.Warn)) do
        # The direct implementation handles negative real omega by flipping m.
        defaults = GeneralizedSasakiNakamura.ISEM.matching_controls(-2,2,omega>0 ? 2 : -2,.7,abs(omega);boundary_condition=IN)
        println("before_direct_solve omega=",omega," N=",n)
        flush(stdout)
        sol = Teukolsky_radial(-2,2,2,.7,omega,IN;method="ISEM",N=n,tol=1e-12)
        sol,defaults
    end
    @assert !ismissing(sol.P_solution)
    @assert ismissing(sol.GSN_solution)
    @assert sol.normalization_convention==UNIT_TEUKOLSKY_TRANS
    println("direct_solve_complete elapsed=",time()-started)
    flush(stdout)
    rp = 1+sqrt(1-.7^2)
    radii = [rp+1e-5,rp+1e-4,rp+1e-3,rp+.01,1.8]
    values = with_logger(SimpleLogger(warnings,Logging.Warn)) do
        [sol.Teukolsky_solution(r) for r in radii]
    end
    controls = Dict(string(k)=>(v isa Enum ? string(v) : v) for (k,v) in pairs(defaults))
    result = Dict("omega"=>omega,"N"=>n,"tolerance"=>1e-12,"method"=>"ISEM",
        "radii"=>radii,"values"=>[pair(v[1]) for v in values],
        "derivatives"=>[pair(v[2]) for v in values],
        "reported_local_errors"=>[string(v[end]) for v in values],
        "lambda"=>pair(sol.mode.lambda),"incidence"=>pair(sol.incidence_amplitude),
        "transmission"=>pair(sol.transmission_amplitude),"normalization"=>string(sol.normalization_convention),
        "direct_P_present"=>true,"GSN_solution_missing"=>true,
        "defaults_before_N_tol_override"=>controls,"warnings"=>String(take!(warnings)),
        "module_path"=>pathof(GeneralizedSasakiNakamura),"status"=>"complete",
        "solve_seconds"=>time()-started)
    open(joinpath(folder,"radial.toml"),"w") do io
        TOML.print(io,result)
    end
    println("saved")
    flush(stdout)
end
main(ARGS[1],parse(Float64,ARGS[2]),parse(Int,ARGS[3]))
