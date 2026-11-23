using Pkg
Pkg.activate(".local-tools/orca-env-v1")
Pkg.develop(path="data/raw/orca-propagation-sources-v1")
Pkg.instantiate()
Pkg.status()
