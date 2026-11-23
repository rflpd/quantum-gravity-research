using GeneralizedSasakiNakamura
using TOML

pair(z) = [Float64(real(z)), Float64(imag(z))]
function main()
    folder = "data/derived/direct-wave-gsn-radial-v1"
    report = Dict{String,Any}("rows" => Any[], "module_path" => pathof(GeneralizedSasakiNakamura),
        "scope" => "Independent radial implementation only; unit transmission, no fitted scale")
    radii = [1.8, 2.0, 2.2, 2.5, 3.0, 3.5]
    for omega in (0.5, -0.5), level in (1,2), bc in (IN, UP)
        inner, outer, tolerance = level == 1 ? (-30.0,200.0,1e-10) : (-40.0,400.0,1e-12)
        row = Dict{String,Any}("omega"=>omega,"level"=>level,"bc"=>string(bc),
            "inner"=>inner,"outer"=>outer,"tolerance"=>tolerance,"radii"=>radii)
        try
            sol = Teukolsky_radial(-2,2,2,.7,omega,bc,inner,outer; method="linear",
                tolerance=tolerance,horizon_expansion_order=12,infinity_expansion_order=12)
            data = [sol.Teukolsky_solution(r) for r in radii]
            row["values"] = [pair(v[1]) for v in data]
            row["derivatives"] = [pair(v[2]) for v in data]
            row["lambda"] = pair(sol.mode.lambda)
            row["transmission"] = pair(sol.transmission_amplitude)
            row["incidence"] = pair(sol.incidence_amplitude)
            row["normalization"] = string(sol.normalization_convention)
            row["rstar"] = [rstar_from_r(.7,r) for r in radii]
            row["status"] = "complete"
        catch err
            row["status"] = "failed"
            row["error"] = sprint(showerror,err,catch_backtrace())
        end
        push!(report["rows"],row)
        report["batch_terminal"] = length(report["rows"]) == 8
        open(joinpath(folder,"radial.toml"),"w") do io
            TOML.print(io,report)
        end
        println("completed=",length(report["rows"])," omega=",omega," bc=",bc," status=",row["status"])
        flush(stdout)
    end
end
main()
