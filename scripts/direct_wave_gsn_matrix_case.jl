using GeneralizedSasakiNakamura
using TOML
println("module_loaded")
flush(stdout)
pair(z) = [Float64(real(z)),Float64(imag(z))]
function main(folder, omega, boundary, level)
    @assert boundary in ("IN", "UP")
    @assert level in (1, 2)
    @assert omega in (-.5, .5)
    bc = boundary == "IN" ? IN : UP
    radii = [1.8,2.,2.2,2.5,3.,3.5]
    inner,outer,tolerance = level==1 ? (-30.,200.,1e-10) : (-40.,400.,1e-12)
    started = time()
    println("before_solve omega=",omega," bc=",boundary," level=",level)
    flush(stdout)
    sol = Teukolsky_radial(-2,2,2,.7,omega,bc,inner,outer;method="linear",
        ODE_algorithm=GeneralizedSasakiNakamura.Vern9(), tolerance=tolerance,
        horizon_expansion_order=12,infinity_expansion_order=12)
    elapsed = time()-started
    println("after_solve elapsed=",elapsed)
    flush(stdout)
    data = [sol.Teukolsky_solution(r) for r in radii]
    row = Dict("omega"=>omega,"bc"=>boundary,"level"=>level,"radii"=>radii,
        "inner"=>inner,"outer"=>outer,"tolerance"=>tolerance,"algorithm"=>"Vern9",
        "values"=>[pair(v[1]) for v in data],"derivatives"=>[pair(v[2]) for v in data],
        "lambda"=>pair(sol.mode.lambda),"transmission"=>pair(sol.transmission_amplitude),
        "incidence"=>pair(sol.incidence_amplitude),"normalization"=>string(sol.normalization_convention),
        "rstar"=>[rstar_from_r(.7,r) for r in radii],"solve_seconds"=>elapsed,"status"=>"complete")
    open(joinpath(folder,"radial.toml"),"w") do io
        TOML.print(io,Dict("rows"=>[row],"batch_terminal"=>true,
            "module_path"=>pathof(GeneralizedSasakiNakamura)))
    end
    println("saved")
    flush(stdout)
end
main(ARGS[1], parse(Float64,ARGS[2]), ARGS[3], parse(Int,ARGS[4]))
