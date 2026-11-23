using Neurthino, LinearAlgebra, DelimitedFiles, TOML, SHA
BLAS.set_num_threads(1)
out = ARGS[1]
edges = vec(readdlm(joinpath(out,"energy_edges.csv"),','))
cosines = vec(readdlm(joinpath(out,"cosines.csv"),','))
osc = OscillationParameters(3)
mixingangle!(osc,1=>2,deg2rad(33.44))
mixingangle!(osc,1=>3,deg2rad(8.57))
mixingangle!(osc,2=>3,deg2rad(45.57299599919429))
cpphase!(osc,1=>3,deg2rad(197.))
masssquareddiff!(osc,1=>2,-7.42e-5)
masssquareddiff!(osc,1=>3,-2.18e-3)
U,H = PMNSMatrix(osc),Hamiltonian(osc)
configs = length(ARGS)>1 && ARGS[2]=="refine" ? [(200,8),(200,16),(400,16)] : [(100,4),(100,8),(200,8)]
for (samples,order) in configs
    # Gauss-Legendre quadrature with normalized weights for a uniform dE average.
    b = [k/sqrt(4*k*k-1) for k in 1:order-1]
    eig = eigen(SymTridiagonal(zeros(order),b))
    nodes,weights = eig.values,eig.vectors[1,:].^2
    table = zeros(2*40*80,12)
    started = time()
    Threads.@threads for job in 1:160
        signindex = div(job-1,80) + 1
        c = (job-1)%80+1
        anti = signindex == 2
        path = Neurthino.prempath(acos(cosines[c]),2.; samples=samples)
        for e in 1:40
            energies = (edges[e]+edges[e+1])/2 .+ (edges[e+1]-edges[e])/2 .* nodes
            probabilities = Array(oscprob(U,H,energies,path; anti=anti))
            p = dropdims(sum(probabilities .* reshape(weights,:,1,1,1),dims=1),dims=(1,2))
            @assert all(isfinite,p) && minimum(p)>=0 && maximum(p)<=1+1e-10
            @assert maximum(abs.(sum(p,dims=1).-1)) < 1e-9
            @assert maximum(abs.(sum(p,dims=2).-1)) < 1e-9
            row = (signindex-1)*3200+(c-1)*40+e
            table[row,1:3] = [anti ? -1 : 1,e,c]
            table[row,4:12] = [p[i,j] for i in 1:3 for j in 1:3]
        end
    end
    name = "probabilities_$(samples)_$(order).csv"
    writedlm(joinpath(out,name),table,',')
    println(name," complete in ",time()-started," seconds; threads=",Threads.nthreads())
    flush(stdout)
end
open(joinpath(out,"grid_receipt.toml"),"w") do io
    TOML.print(io,Dict("julia_version"=>string(VERSION),"threads"=>Threads.nthreads(),
        "runner_sha256"=>bytes2hex(sha256(read(@__FILE__))),
        "manifest_sha256"=>bytes2hex(sha256(read(".local-tools/orca-env-v1/Manifest.toml"))),
        "theta23_deg"=>45.57299599919429,"dm31_ev2"=>2.18e-3,
        "energy_average"=>"uniform dE Gauss-Legendre; publication weighting equivalence unverified"))
end
