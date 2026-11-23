using GeneralizedSasakiNakamura
using TOML
println("module_loaded")
flush(stdout)
pair(z) = [Float64(real(z)),Float64(imag(z))]
function main(folder, omega, nodes_path)
    radii = parse.(Float64, readlines(nodes_path))
    @assert all((1+sqrt(1-.7^2)) .< radii .< 1.8)
    @assert all(-40. .< [rstar_from_r(.7,r) for r in radii] .< 400.)
    @assert omega in (-.5,.5)
    started = time()
    sol = Teukolsky_radial(-2,2,2,.7,omega,IN,-40.,400.;method="linear",
        ODE_algorithm=GeneralizedSasakiNakamura.Vern9(),tolerance=1e-12,
        horizon_expansion_order=12,infinity_expansion_order=12)
    println("solve_complete elapsed=",time()-started)
    flush(stdout)
    data = [sol.Teukolsky_solution(r) for r in radii]
    result = Dict("omega"=>omega,"radii"=>radii,"bc"=>"IN",
        "values"=>[pair(v[1]) for v in data],"derivatives"=>[pair(v[2]) for v in data],
        "lambda"=>pair(sol.mode.lambda),"incidence"=>pair(sol.incidence_amplitude),
        "transmission"=>pair(sol.transmission_amplitude),
        "normalization"=>string(sol.normalization_convention),
        "module_path"=>pathof(GeneralizedSasakiNakamura),"status"=>"complete",
        "inner"=>-40.,"outer"=>400.,"tolerance"=>1e-12,"algorithm"=>"Vern9")
    open(joinpath(folder,"radial.toml"),"w") do io
        TOML.print(io,result)
    end
    println("saved nodes=",length(radii))
    flush(stdout)
end
main(ARGS[1],parse(Float64,ARGS[2]),ARGS[3])
