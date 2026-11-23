using GeneralizedSasakiNakamura
using LinearAlgebra
using DelimitedFiles
using TOML

println("module_loaded")
flush(stdout)
matrix_for = GeneralizedSasakiNakamura.Solutions.Teukolsky_radial_function_from_Sasaki_Nakamura_function_conversion_matrix
relative(z,ref) = Float64.(abs.(z-ref)./abs.(ref))
pair(z) = [Float64(real(z)),Float64(imag(z))]

function main(input,folder)
    inputs = readdlm(input,'\t',Float64)
    rows = Any[]
    for i in axes(inputs,1)
        omega,lambda,r,vr,vi,dr,di = inputs[i,:]
        reference = ComplexF64[complex(vr,vi),complex(dr,di)]
        ordinary_matrix = Matrix(matrix_for(-2,2,.7,omega,lambda,r))
        levels = Any[]
        rounded_vectors = Any[]
        rounded_matrices = Any[]
        for bits in (128,256)
            setprecision(BigFloat,bits) do
                high_matrix = Matrix(matrix_for(-2,2,BigFloat(.7),BigFloat(omega),BigFloat(lambda),BigFloat(r)))
                @assert eltype(high_matrix)==Complex{BigFloat}
                target = Complex{BigFloat}.(reference)
                high_vector = high_matrix \ target
                rounded_vector = ComplexF64.(high_vector)
                rounded_matrix = ComplexF64.(high_matrix)
                push!(rounded_vectors,rounded_vector)
                push!(rounded_matrices,rounded_matrix)
                rounded_input_high = high_matrix*Complex{BigFloat}.(rounded_vector)
                ordinary = ordinary_matrix*rounded_vector
                ordinary_matrix_high_product = Complex{BigFloat}.(ordinary_matrix)*Complex{BigFloat}.(rounded_vector)
                correctly_rounded_matrix = rounded_matrix*rounded_vector
                sensitivity = vec(sum(abs.(high_matrix).*transpose(abs.(high_vector)),dims=2))./abs.(target)
                roundtrip = relative(high_matrix*high_vector,target)
                row = Dict("bits"=>bits,
                    "roundtrip_error"=>roundtrip,
                    "rounded_input_high_matrix_error"=>relative(rounded_input_high,target),
                    "ordinary_error"=>relative(Complex{BigFloat}.(ordinary),target),
                    "ordinary_matrix_high_product_error"=>relative(ordinary_matrix_high_product,target),
                    "correctly_rounded_matrix_error"=>relative(Complex{BigFloat}.(correctly_rounded_matrix),target),
                    "component_sensitivity"=>Float64.(sensitivity),
                    "matrix_evaluation_relative_error"=>Float64(maximum(abs.(Complex{BigFloat}.(ordinary_matrix)-high_matrix)./abs.(high_matrix))),
                    "rounded_gsn_vector"=>pair.(rounded_vector),
                    "roundtrip_gate_pass"=>maximum(roundtrip)<(bits==128 ? 1e-25 : 1e-60))
                push!(levels,row)
            end
        end
        stable = rounded_vectors[1]==rounded_vectors[2] && rounded_matrices[1]==rounded_matrices[2]
        record = Dict("omega"=>omega,"r"=>r,"gap"=>r-(1+sqrt(1-.7^2)),
            "levels"=>levels,"rounded_inputs_stable"=>stable)
        push!(rows,record)
        println("case=",i," omega=",omega," gap=",record["gap"]," ordinary=",levels[2]["ordinary_error"])
        flush(stdout)
    end
    open(joinpath(folder,"conversion.toml"),"w") do io
        TOML.print(io,Dict("rows"=>rows,"execution_complete"=>true,
            "module_path"=>pathof(GeneralizedSasakiNakamura),
            "scope"=>"Synthetic round-trip decomposition with no ODE solve; not a repaired radial waveform."))
    end
end
main(ARGS[1],ARGS[2])
