# dlx4sop

[dlx4sop](https://github.com/gaperez64/dlx4sop) computes an amplitude by turning the circuit into a quadratic sum-of-powers and evaluating it over a tree, rank or branch decomposition of its variable graph, in floating point with a rigorous error bound. `run.sh` imports the QASM file with `qasm2sop`, which pins every qubit to 0 at input and output, and prints the amplitude from `sop-solve --format amplitude` as a Python complex.

`bin/` holds `qasm2sop`, `sop-solve` and the MIT licence from the [v1.6 release](https://github.com/gaperez64/dlx4sop/releases/tag/v1.6). The release workflow built them from commit `f3d6d9b937d19e97b3784dde8fb8bee86e55f485`. To check that they are unmodified:

```sh
curl -fsSLO https://github.com/gaperez64/dlx4sop/releases/download/v1.6/dlx4sop-v1.6-linux-x86_64.tar.gz
sha256sum dlx4sop-v1.6-linux-x86_64.tar.gz   # 7961930b03b845e176aa76ca390661e25be74eff2954201fa3224965b38eba7b
tar -xzf dlx4sop-v1.6-linux-x86_64.tar.gz
cmp dlx4sop-v1.6-linux-x86_64/qasm2sop bin/qasm2sop
cmp dlx4sop-v1.6-linux-x86_64/sop-solve bin/sop-solve
```

The binaries are for Linux x86-64 and need glibc 2.38 or newer (Ubuntu 24.04 or later). They pick SIMD kernels at run time, so any x86-64 CPU works. To build from source instead: `meson setup build --buildtype=release && meson compile -C build`.
