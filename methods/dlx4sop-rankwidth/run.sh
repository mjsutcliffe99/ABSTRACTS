#!/bin/bash
# Prints <0...0|C|0...0> for the OpenQASM 2 circuit in $1, using only dlx4sop's rank-width backend.
# Uses the binaries in ../dlx4sop/bin; see README.md.
set -euo pipefail

BIN="$(cd "$(dirname "$0")/../dlx4sop" && pwd)/bin"

"$BIN/qasm2sop" "$1" \
    | "$BIN/sop-solve" --backend rankwidth --solve-mode auto --format amplitude - \
    | awk '/^amplitude_re:/ { re = $2 }
           /^amplitude_im:/ { im = $2 }
           END {
               if (re == "" || im == "") exit 1
               if (im !~ /^-/) im = "+" im
               printf "(%s%sj)\n", re, im
           }'
