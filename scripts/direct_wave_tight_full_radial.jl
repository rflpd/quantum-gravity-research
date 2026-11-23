using GeneralizedSasakiNakamura
using TOML
using Logging

println("module_loaded")
flush(stdout)
pair(z) = [Float64(real(z)),Float64(imag(z))]

function main(folder,omega,n,nodes_path)
    @assert omega in (.5,-.5)
    @assert n in (64,80)
    warnings = IOBuffer()
    started = time()
    sol,defaults,metadata = with_logger(SimpleLogger(warnings,Logging.Warn)) do
        @assert GeneralizedSasakiNakamura.ISEM._SELECTOR_PAYLOAD[]===nothing
        defaults = (xm=-1.,rhom=1.,N=n,tol=1e-14,sfe=false,lfe=false,
                    TSinInf=false,TSoutInf=false,TSinHor=false,TSoutHor=false)
        println("before_explicit_direct_solve omega=",omega," N=",n)
        flush(stdout)
        sol,metadata = GeneralizedSasakiNakamura.ISEM._build_teukolsky_function(
            -2,2,omega>0 ? 2 : -2,.7,abs(omega),IN;defaults...,return_metadata=true)
        @assert GeneralizedSasakiNakamura.ISEM._SELECTOR_PAYLOAD[]===nothing
        sol,defaults,metadata
    end
    @assert !ismissing(sol.P_solution)
    @assert ismissing(sol.GSN_solution)
    @assert sol.normalization_convention==UNIT_TEUKOLSKY_TRANS
    println("direct_solve_complete elapsed=",time()-started)
    flush(stdout)
    rp = 1+sqrt(1-.7^2)
    entries = split.(readlines(nodes_path))
    modes = [entry[1] for entry in entries]
    coordinates = [parse(Float64,entry[2]) for entry in entries]
    @assert length(coordinates)==5424
    @assert all(mode in ("radius","gap") for mode in modes)
    kappa,epsilon,tau,_ = GeneralizedSasakiNakamura.ISEM._isem_parameters(-2,2,omega>0 ? 2 : -2,.7,abs(omega))
    T,Tp,_ = GeneralizedSasakiNakamura.ISEM.Matching.TeukolskyTransformation.Tx(-2,epsilon,kappa,tau)
    values = with_logger(SimpleLogger(warnings,Logging.Warn)) do
        map(zip(modes,coordinates)) do entry
            mode,coordinate = entry
            if mode=="radius"
                @assert 1.8<coordinate<3.55
                value = sol.Teukolsky_solution(coordinate)
                return omega<0 ? (conj(value[1]),conj(value[2]),0,value[end]) : value
            end
            gap = coordinate
            @assert 0<gap<.1
            x = -gap/(2*kappa)
            pv,px,_,err = sol.P_solution(x)
            rv = T(x)*pv
            drv = -(Tp(x)*pv+T(x)*px)/(2*kappa)
            omega<0 ? (conj(rv),conj(drv),0,err) : (rv,drv,0,err)
        end
    end
    if omega<0
        sol = GeneralizedSasakiNakamura.ISEM._conjugate_teukolsky_radial_function(sol,2,omega)
    end
    controls = Dict(string(k)=>(v isa Enum ? string(v) : v) for (k,v) in pairs(defaults))
    result = Dict("omega"=>omega,"N"=>n,"tolerance"=>1e-14,"method"=>"ISEM-explicit-controls",
        "coordinates"=>coordinates,"coordinate_modes"=>modes,"coordinate"=>"mixed-radius-explicit-gap","values"=>[pair(v[1]) for v in values],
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



