using GeneralizedSasakiNakamura
using TOML
using Logging

println("module_loaded")
flush(stdout)
pair(z) = [Float64(real(z)),Float64(imag(z))]

function main(folder,omega,n,nodes_path)
    @assert omega in (.5,-.5)
    @assert n in (32,48)
    warnings = IOBuffer()
    started = time()
    sol,defaults,metadata = with_logger(SimpleLogger(warnings,Logging.Warn)) do
        @assert GeneralizedSasakiNakamura.ISEM._SELECTOR_PAYLOAD[]===nothing
        defaults = (xm=-1.,rhom=1.,N=n,tol=1e-12,sfe=false,lfe=false,
                    TSinInf=false,TSoutInf=false,TSinHor=false,TSoutHor=false)
        println("before_explicit_direct_solve omega=",omega," N=",n)
        flush(stdout)
        sol,metadata = GeneralizedSasakiNakamura.ISEM._build_teukolsky_function(
            -2,2,omega>0 ? 2 : -2,.7,abs(omega),IN;defaults...,return_metadata=true)
        if omega<0
            sol = GeneralizedSasakiNakamura.ISEM._conjugate_teukolsky_radial_function(sol,2,omega)
        end
        @assert GeneralizedSasakiNakamura.ISEM._SELECTOR_PAYLOAD[]===nothing
        sol,defaults,metadata
    end
    @assert !ismissing(sol.P_solution)
    @assert ismissing(sol.GSN_solution)
    @assert sol.normalization_convention==UNIT_TEUKOLSKY_TRANS
    println("direct_solve_complete elapsed=",time()-started)
    flush(stdout)
    rp = 1+sqrt(1-.7^2)
    radii = parse.(Float64,readlines(nodes_path))
    @assert all(3.5 .< radii .< 3.55)
    values = with_logger(SimpleLogger(warnings,Logging.Warn)) do
        [sol.Teukolsky_solution(r) for r in radii]
    end
    controls = Dict(string(k)=>(v isa Enum ? string(v) : v) for (k,v) in pairs(defaults))
    result = Dict("omega"=>omega,"N"=>n,"tolerance"=>1e-12,"method"=>"ISEM-explicit-controls",
        "radii"=>radii,"values"=>[pair(v[1]) for v in values],
        "derivatives"=>[pair(v[2]) for v in values],
        "reported_local_errors"=>[string(v[end]) for v in values],
        "lambda"=>pair(sol.mode.lambda),"incidence"=>pair(sol.incidence_amplitude),
        "transmission"=>pair(sol.transmission_amplitude),"normalization"=>string(sol.normalization_convention),
        "direct_P_present"=>true,"GSN_solution_missing"=>true,
        "explicit_controls"=>controls,"selector_used"=>false,
        "matching_metadata"=>Dict("N"=>metadata.N,"N_candidates"=>metadata.N_candidates,
                                  "xsplit"=>metadata.xsplit,"split_mismatch"=>metadata.split_mismatch),"warnings"=>String(take!(warnings)),
        "module_path"=>pathof(GeneralizedSasakiNakamura),"status"=>"complete",
        "solve_seconds"=>time()-started)
    open(joinpath(folder,"radial.toml"),"w") do io
        TOML.print(io,result)
    end
    println("saved")
    flush(stdout)
end
main(ARGS[1],parse(Float64,ARGS[2]),parse(Int,ARGS[3]),ARGS[4])

