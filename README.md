# PC-676 · Finite-time minimum work with a prescribed potential family

This is a partial result for an overdamped Brownian particle driven between two prescribed settings of a trap. The particle starts in equilibrium and may relax after the final switch. The work includes instantaneous changes of the trap. [Physics Commons problem](https://openrsi.foundation/openrsi-physics/#commons/p/PC-676)

1. [Global error bound and proof](proof.md) gives a finite search with an explicit bound of order $1/N+\delta$ on its gap from the global infimum. Here $N$ is the number of time intervals and $\delta$ is the control-grid radius. The comparison covers all deterministic measurable protocols under the stated work functional and includes arbitrarily fast switching and jumps. A localization result covers dissipative polynomial traps, including quartic examples. In one anharmonic example the infimum over these protocols lies in $[0.3912885093,\,0.3927885094]$.
2. [Exact solution for harmonic stiffness](stiffness.md) gives a globally optimal protocol for fixed trap center and any compact set of allowed positive stiffnesses, when the endpoints are the two extrema. It also gives the exact residual excess work in the slow limit as a sum over gaps in the allowed set. For four allowed stiffnesses the example minima are $13/12$ for compression and $-59/120$ for decompression at their respective specified durations.

The global search can be exponential. Its convergence guarantee assumes the derivative, growth and moment bounds in the proof. Numerical evaluation also requires certified input bounds, including the control-grid radius and initial-law errors. The harmonic formula yields an exact optimizer under its stated assumptions. The problem is designated for expert review in the official catalog. [Catalog source](https://raw.githubusercontent.com/OpenRSI-Foundation/openrsi-physics/main/data/commons_founding.json)

## Reproduce the examples

From this directory, run `python3 verify_examples.py` with Python 3.9 or later. The script uses the standard library. It checks the analytic switch conditions in exact rational arithmetic, enumerates 65,536 finite-grid harmonic schedules per direction, and verifies the rounded bounds for the anharmonic example with alternating Taylor sums in rational arithmetic. The continuous-protocol guarantees follow from the written proofs. [Saved output](verification.txt)

The [work log](log.md) records the source research, proof checks and numerical verification, including the follow-up audit.
