# dlx4sop (rank-width)

The same [dlx4sop](https://github.com/gaperez64/dlx4sop) binaries as `methods/dlx4sop`, restricted to the rank-width backend. `methods/dlx4sop` lets the solver's cost model choose between rank-width, treewidth and branching for each part of the problem. This method always uses rank-width, so the two entries show what that backend does on its own.

`run.sh` runs `sop-solve --backend rankwidth --solve-mode auto`. The solver evaluates one Fourier mode in floating point over a rank decomposition it picks itself, and reports a rigorous error bound. If that bound cannot rule out a zero amplitude, it recounts exactly on the same decomposition within a small work budget.

The binaries live in `../dlx4sop/bin`; that method's README gives the release, source commit and checksum.
