# Rank-width separation

Start with a complete binary tree of height `h`. Replace each vertex with a
clique of `t` qubits and join every pair of qubits across adjacent cliques.
The circuit applies Hadamards to all qubits, one CZ per graph edge, then a T
and a Hadamard to each qubit in two final layers. The graph is the circuit's
sum-of-powers variable graph for the all-zero input and output.

The benchmarks cover heights 1 through 3 and clique sizes 1 through 8, with
`t * (2**(h + 1) - 1)` qubits per circuit. Treewidth is `2*t - 1` and rank-width
stays at 1, so increasing `t` lets us compare how treewidth-based and
rank-width-based simulators scale.

To regenerate the QASM and JSON files, run this from the repository root
with PyZX 0.10.4 installed.

```sh
python scripts/generate_rank_width_separation.py
```

The construction comes from the corollary "A non-Clifford separation family"
in [arXiv:2605.29944](https://arxiv.org/abs/2605.29944).
