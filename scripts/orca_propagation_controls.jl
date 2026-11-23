using Neurthino, LinearAlgebra, Test, TOML, SHA
BLAS.set_num_threads(1)
out = "data/derived/orca-propagation-controls-v1"
ispath(out) && error("Output already exists")
mkpath(out)
osc = OscillationParameters(3)
mixingangle!(osc, 1=>2, 0.59)
mixingangle!(osc, 1=>3, 0.15)
mixingangle!(osc, 2=>3, 0.84)
cpphase!(osc, 1=>3, 234*pi/180)
masssquareddiff!(osc, 2=>3, -2.523e-3)
masssquareddiff!(osc, 1=>2, -7.39e-5)
U, H = PMNSMatrix(osc), Hamiltonian(osc)
mat(p) = Array(p)[1,1,:,:]
results = Dict{String,Any}()
@testset "Propagation controls" begin
    @test U * U' ≈ Matrix{ComplexF64}(I,3,3) atol=1e-12
    zero = mat(oscprob(U,H,1.,0.))
    @test zero ≈ Matrix{Float64}(I,3,3) atol=1e-12
    vacuum = mat(oscprob(U,H,1.,10000.))
    zeromatter = mat(oscprob(U,H,1.,Neurthino.Path(0.,10000.)))
    @test vacuum ≈ zeromatter atol=1e-11
    anti_vacuum = mat(oscprob(conj.(U),H,1.,10000.))
    anti_zero = mat(oscprob(U,H,1.,Neurthino.Path(0.,10000.); anti=true))
    @test anti_vacuum ≈ anti_zero atol=1e-11
    @test anti_vacuum ≈ transpose(vacuum) atol=1e-11
    matter = mat(oscprob(U,H,1.,Neurthino.Path(13.,10000.)))
    split = mat(oscprob(U,H,1.,Neurthino.Path(fill(13.,4),fill(2500.,4))))
    @test matter ≈ split atol=1e-11
    expected = [.834 .110 .055; .079 .054 .867; .083 .836 .077]
    @test maximum(abs.(matter - expected)) < .01
    results["constant_matter_max_reference_error"] = maximum(abs.(matter - expected))
    maximum_defect = 0.
    for anti in [false,true], energy in [1.,10.,100.], cosine in [-.99,-.5,0.,.9]
        path = Neurthino.prempath(acos(cosine),2.; samples=100)
        p = mat(oscprob(U,H,energy,path; anti=anti))
        @test all(isfinite,p)
        @test minimum(p) >= 0 && maximum(p) <= 1+1e-12
        defect = max(maximum(abs.(sum(p,dims=1).-1)), maximum(abs.(sum(p,dims=2).-1)))
        @test defect < 1e-10
        maximum_defect = max(maximum_defect,defect)
    end
    results["maximum_stochasticity_defect"] = maximum_defect
    include(joinpath(pwd(),"data/raw/orca-propagation-sources-v1/test/path_tests.jl"))
end
results["julia_version"] = string(VERSION)
results["runner_sha256"] = bytes2hex(sha256(read(@__FILE__)))
results["manifest_sha256"] = bytes2hex(sha256(read(".local-tools/orca-env-v1/Manifest.toml")))
results["scope"] = "Local solver controls, not full upstream suite, external validation or event fit"
results["passed"] = true
open(joinpath(out,"report.toml"),"w") do io
    TOML.print(io,results)
end
println(results)
