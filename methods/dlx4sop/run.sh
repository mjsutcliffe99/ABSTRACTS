#!/bin/bash
# Prints <0...0|C|0...0> for the OpenQASM 2 circuit in $1.
# bin/ holds the qasm2sop and sop-solve binaries of a dlx4sop release; see README.md.
set -euo pipefail

BIN="$(cd "$(dirname "$0")" && pwd)/bin"

"$BIN/qasm2sop" "$1" \
    | "$BIN/sop-solve" --format amplitude - \
    | awk '/^amplitude_re:/ { re = $2 }
           /^amplitude_im:/ { im = $2 }
           END {
               if (re == "" || im == "") exit 1
               if (im !~ /^-/) im = "+" im
               printf "(%s%sj)\n", re, im
           }'
