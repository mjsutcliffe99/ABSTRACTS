#!/usr/bin/env python3

import json
from collections import Counter
from itertools import combinations, product
from pathlib import Path

import pyzx as zx


CIRCUIT_CLASS = "rank_width_separation"


def checked_treewidth(qubits, cliques, parents, edges):
    # Root bag plus one bag per tree edge, attached to its parent's bag.
    bags = {0: cliques[0]}
    bags.update({child: cliques[parent] | cliques[child] for child, parent in parents.items()})

    def depth(node):
        return 0 if node == 0 else 1 + depth(parents[node])

    covered_vertices = set()
    covered_edges = set()
    for node in sorted(bags, key=depth):  # parents before children
        bag = bags[node]
        if node and (bag & covered_vertices) - bags[parents[node]]:
            raise ValueError("Tree decomposition violates the running intersection property")
        covered_vertices.update(bag)
        covered_edges.update(combinations(sorted(bag), 2))
    if covered_vertices != set(range(qubits)) or edges - covered_edges:
        raise ValueError("Tree decomposition does not cover the graph")

    largest_bag = max(bags.values(), key=len)
    if set(combinations(sorted(largest_bag), 2)) - edges:
        raise ValueError("Largest bag is not a clique")
    return len(largest_bag) - 1


def checked_rank_width(qubits, cliques, edges):
    neighbors = [set() for _ in range(qubits)]
    for u, v in edges:
        neighbors[u].add(v)
        neighbors[v].add(u)

    # A true-twin and pendant-vertex deletion sequence certifies rank-width <= 1.
    for clique in cliques:
        representative = min(clique)
        for twin in clique - {representative}:
            if neighbors[twin] | {twin} != neighbors[representative] | {representative}:
                raise ValueError(f"{twin} and {representative} are not true twins")
            for neighbor in neighbors[twin]:
                neighbors[neighbor].remove(twin)
    for clique in reversed(cliques[1:]):
        leaf = min(clique)
        if len(neighbors[leaf]) != 1:
            raise ValueError(f"{leaf} is not a pendant vertex")
        (neighbor,) = neighbors[leaf]
        neighbors[neighbor].remove(leaf)

    # An edge gives a singleton cut of rank 1.
    return int(bool(edges))


def build_circuit(h, t):
    qubits = t * (2 ** (h + 1) - 1)
    cliques = [set(range(start, start + t)) for start in range(0, qubits, t)]
    parents = {child: (child - 1) // 2 for child in range(1, len(cliques))}
    edges = {edge for clique in cliques for edge in combinations(sorted(clique), 2)}
    for child, parent in parents.items():
        edges.update(product(cliques[parent], cliques[child]))

    treewidth = checked_treewidth(qubits, cliques, parents, edges)
    rank_width = checked_rank_width(qubits, cliques, edges)

    circuit = zx.Circuit(qubits)
    for qubit in range(qubits):
        circuit.add_gate("HAD", qubit)
    for u, v in sorted(edges):
        circuit.add_gate("CZ", u, v)
    for qubit in range(qubits):
        circuit.add_gate("T", qubit)
    for qubit in range(qubits):
        circuit.add_gate("HAD", qubit)

    graph = circuit.to_graph()
    t_count = zx.tcount(graph)
    graph.apply_state("0" * qubits)
    graph.apply_effect("0" * qubits)
    zx.simplify.full_reduce(graph)
    gate_counts = Counter(type(gate).__name__ for gate in circuit.gates)

    name = f"rws_h{h}_t{t}"
    metadata = {
        "display_name": name,
        "file": f"{name}.qasm",
        "circuit_class": CIRCUIT_CLASS,
        "benchmark_set": CIRCUIT_CLASS,
        "provenance": {
            "generator": "scripts/generate_rank_width_separation.py",
            "version": zx.__version__,
            "parameters": {"h": h, "t": t},
            "description": f"Complete binary tree of height {h} with a clique of {t} qubits per vertex.",
        },
        "metrics": {
            "qubits": qubits,
            "depth": circuit.depth(),
            "t_count": t_count,
            "pyzx_reduced_t_count": zx.tcount(graph),
            "gate_count": len(circuit.gates),
            "cnot_count": gate_counts["CNOT"],
            "had_count": gate_counts["HAD"],
            "cz_count": gate_counts["CZ"],
            "treewidth": treewidth,
            "rank_width": rank_width,
        },
        "amplitude": {"real": "TBC", "imag": "TBC"},
    }
    return circuit.to_qasm(), metadata


def main():
    output = Path(__file__).resolve().parents[1] / "circuits" / CIRCUIT_CLASS
    output.mkdir(parents=True, exist_ok=True)
    for h, t in product(range(1, 4), range(1, 9)):
        qasm, metadata = build_circuit(h, t)
        (output / metadata["file"]).write_text(qasm, encoding="utf-8")
        (output / f"{metadata['display_name']}.json").write_text(
            json.dumps(metadata, indent=4) + "\n", encoding="utf-8"
        )


if __name__ == "__main__":
    main()
