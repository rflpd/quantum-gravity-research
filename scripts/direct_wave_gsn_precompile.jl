println("before_pkg")
flush(stdout)
using Pkg
println("before_precompile")
flush(stdout)
Pkg.precompile(["GeneralizedSasakiNakamura"]; strict=true)
println("after_precompile")
flush(stdout)
