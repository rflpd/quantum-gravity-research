using Pkg
Pkg.activate(".local-tools/direct-wave-gsn-env-v1")
Pkg.develop(path="data/raw/direct-wave-gsn-runtime-v1/package")
Pkg.instantiate(; allow_autoprecomp=false)
Pkg.status()
