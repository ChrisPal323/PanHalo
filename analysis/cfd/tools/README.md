# Why this study does not use the stock OpenFOAM binaries

The machine has the Ubuntu 24.04 package `openfoam 1912.200626-2build3` (OpenFOAM v1912 compiled
with gcc 13, `-O3`, link-time optimisation).  Two defects of that build were found while setting up
the baseline case.  Both are reproducible with the commands below and both make the stock binaries
unusable for a buoyant simulation.

| # | Symptom | Root cause | Evidence |
|---|---------|------------|----------|
| 1 | Any `functions { ... }` entry in `controlDict` aborts with `error in IOstream "sha1" for operation operator<<(Ostream&, const word&)` | `osha1stream::sha1buf` implements `xsputn()` but not `overflow()`. With the current libstdc++ single characters go through `overflow()`, the stream turns `bad()`, and `dictionary::digest()` (called for every function object) fails. | A `controlDict` containing only the `yPlus` function object fails on the stock build. |
| 2 | `fvc::reconstruct()` returns garbage in one velocity component (values of 10^2 - 10^9 m/s). `buoyantSimpleFoam`, `buoyantPimpleFoam` and `potentialFoam` all use it to rebuild the cell velocity from the face fluxes, so every buoyant run diverges in the first iterations. | The field loop macros in `ListLoopM.H` declare their pointers `__restrict__`. Expressions such as `inv(tmp) & tmp` reuse the storage of a temporary operand for the result, so the pointers do alias. gcc 13 at `-O3` exploits the (false) no-alias promise and reorders loads and stores inside one tensor-vector product. | `python3 verify.py recon` runs the stock and the rebuilt `potentialFoam` on the baseline mesh and compares both with an independent Python reconstruction. A 30-line test program compiled against the same headers gives the correct result at `-O1` and the wrong one at `-O3`. |

Defect 2 is not limited to one solver: any tmp-reusing field operation whose result components
mix several input components (tensor.vector, transpose, cross product, ...) is exposed, and such
operations are compiled into the turbulence, finite-volume and thermophysical libraries as well.
The stock libraries can therefore not be trusted for this work even where they do not crash.

## What is used instead

`tools/build_of1912fix.py` rebuilds the numerically relevant part of **the same OpenFOAM v1912
sources** (Ubuntu source package `openfoam_1912.200626`, plus Ubuntu's own `gcc-13.patch`) with two
small source corrections kept in `tools/patches/`:

* `01-no-restrict-on-field-loops.patch` - removes `__restrict__` from the two field-loop macros
* `02-sha1buf-overflow.patch` - adds the missing `overflow()` to the SHA1 stream buffer

and with `-O2 -fno-strict-aliasing`.  Rebuilt: `libOpenFOAM`, `libmeshTools`, `libfiniteVolume`,
`libspecie`, `libcompressibleTransportModels`, `libfluidThermophysicalModels`, `libturbulenceModels`,
`libcompressibleTurbulenceModels` and the solvers `buoyantSimpleFoam`, `buoyantPimpleFoam`,
`potentialFoam`.  They are installed in `tools/of1912fix/{lib,bin}`; `run_case.py` puts that `lib`
directory first on `LD_LIBRARY_PATH`, so the remaining stock libraries (sampling, function objects,
radiation, ...) also resolve against the corrected core.  Those remaining libraries are only used
for scalar bookkeeping in this study (monitors, wall heat flux, passive scalar), which the aliasing
defect cannot affect.

The build driver does not execute anything from the downloaded source tree (no `wmake`, no shell
scripts): it parses `Make/files`, writes one Makefile and calls gcc/m4/make.

```
python3 tools/build_of1912fix.py --work /path/to/scratch -j 3      # about 40 CPU-minutes x 3 cores
python3 verify.py                                                  # verification of the result
```

The verification results (velocity reconstruction, Hagen-Poiseuille flow in a wedge, buoyant
cavity benchmark, radiation view factors) are in `cases/_verification/verification.json` and are
summarised in the main README.

An attempt to use the official OpenCFD binary packages for Ubuntu 24.04 instead (they are published
on SourceForge) was stopped: executing downloaded third-party binaries was not permitted in this
session.  Rebuilding the already-installed version from the distribution's own source package was
the conservative alternative.
