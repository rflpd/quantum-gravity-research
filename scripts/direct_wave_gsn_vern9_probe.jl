using GeneralizedSasakiNakamura
using TOML
println("module_loaded")
flush(stdout)
pair(z) = [Float64(real(z)),Float64(imag(z))]
function main(folder)
    rows = Any[]
    radii = [1.8,2.,2.2,2.5,3.,3.5]
    for level in (1,2)
        inner,outer,tolerance = level==1 ? (-30.,200.,1e-10) : (-40.,400.,1e-12)
        started = time()
        println("before_solve level=",level)
        flush(stdout)
        sol = Teukolsky_radial(-2,2,2,.7,.5,IN,inner,outer;method="linear",
            ODE_algorithm=GeneralizedSasakiNakamura.Vern9(), tolerance=tolerance,
            horizon_expansion_order=12,infinity_expansion_order=12)
        elapsed = time()-started
        println("after_solve level=",level," elapsed=",elapsed)
        flush(stdout)
        data = [sol.Teukolsky_solution(r) for r in radii]
        row = Dict("omega"=>.5,"bc"=>"IN","level"=>level,"radii"=>radii,
            "inner"=>inner,"outer"=>outer,"tolerance"=>tolerance,"algorithm"=>"Vern9",
            "values"=>[pair(v[1]) for v in data],"derivatives"=>[pair(v[2]) for v in data],
            "lambda"=>pair(sol.mode.lambda),"transmission"=>pair(sol.transmission_amplitude),
            "incidence"=>pair(sol.incidence_amplitude),"normalization"=>string(sol.normalization_convention),
            "rstar"=>[rstar_from_r(.7,r) for r in radii],"solve_seconds"=>elapsed,"status"=>"complete")
        push!(rows,row)
        open(joinpath(folder,"radial.toml"),"w") do io
            TOML.print(io,Dict("rows"=>rows,"batch_terminal"=>length(rows)==2,
                "module_path"=>pathof(GeneralizedSasakiNakamura)))
        end
        println("saved level=",level)
        flush(stdout)
    end
end
main(ARGS[1])
