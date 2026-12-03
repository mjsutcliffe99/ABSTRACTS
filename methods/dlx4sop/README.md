# dlx4sop

[dlx4sop](https://github.com/gaperez64/dlx4sop) computes an amplitude by turning the circuit into a quadratic sum-of-powers and evaluating it over a tree, rank or branch decomposition of its variable graph, in floating point with a rigorous error bound. `run.sh` imports the QASM file with `qasm2sop`, which pins every qubit to 0 at input and output, and prints the amplitude from `sop-solve --format amplitude` as a Python complex.

`bin/` holds `qasm2sop`, `sop-solve` and the MIT licence from the [v1.3 release](https://github.com/gaperez64/dlx4sop/releases/tag/v1.3). The release workflow built them from commit `48d9c42c1d0877007c282225c999d458b12a8c7e`. To check that they are unmodified:

```sh
curl -fsSLO https://github.com/gaperez64/dlx4sop/releases/download/v1.3/dlx4sop-v1.3-linux-x86_64.tar.gz
sha256sum dlx4sop-v1.3-linux-x86_64.tar.gz   # ddcbe67049b4fc73c66e189fb296fec341b1af52a531981869566951a963b0f2
tar -xzf dlx4sop-v1.3-linux-x86_64.tar.gz
cmp dlx4sop-v1.3-linux-x86_64/qasm2sop bin/qasm2sop
cmp dlx4sop-v1.3-linux-x86_64/sop-solve bin/sop-solve
```

The binaries are for Linux x86-64 and need glibc 2.38 or newer (Ubuntu 24.04 or later). They pick SIMD kernels at run time, so any x86-64 CPU works. To build from source instead: `meson setup build --buildtype=release && meson compile -C build`.
