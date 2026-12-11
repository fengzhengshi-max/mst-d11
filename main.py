"""Minimum Spanning Tree Blitz: fastest exact MST solver.

Reads one undirected weighted graph and writes the total weight of its
minimum spanning tree, or -1 when the graph is not connected.

Input format: first line n (vertices) and m (edges); then m lines, each
u v w -- an undirected edge between 0-based vertices u and v of integer
weight w (0 <= w < 2**62). Loops and repeated edges may occur.

Where the input comes from: under the make.fun program/v1 harness the
graph is the single .in file in /input and the answer goes to the matching
.out file in /output (stdin is closed there). Run anywhere else, the
program reads stdin and prints the answer to stdout.

Algorithm: Kruskal. Edges are sorted by weight with the C-level sort and
scanned once through a union-find with path halving and union by size.
All weights stay exact Python ints (answers can pass 2**63), never floats.
"""

import os
import sys

INPUT_DIR = "/input"
OUTPUT_DIR = "/output"


def mst_total(data):
    """Return the MST total weight of the graph in `data`, or -1."""
    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1]
    if n <= 1:
        return 0
    # Fewer edges than a tree needs: disconnected, no sorting required.
    if m < n - 1:
        return -1
    # Triples start at index 2: (u, v, w) -> sort key is the weight.
    # Slicing + zip + the C sort keeps edge building out of Python loops.
    edges = sorted(zip(nums[4::3], nums[2::3], nums[3::3]))
    par = list(range(n))
    sz = [1] * n
    total = 0
    taken = 0
    need = n - 1
    for w, u, v in edges:
        # Find with path halving, inlined on locals: no call overhead,
        # and the loop below is the hot path on dense inputs.
        a = u
        while par[a] != a:
            par[a] = par[par[a]]
            a = par[a]
        b = v
        while par[b] != b:
            par[b] = par[par[b]]
            b = par[b]
        if a != b:
            if sz[a] < sz[b]:
                a, b = b, a
            par[b] = a
            sz[a] += sz[b]
            total += w
            taken += 1
            if taken == need:
                break
    return total if taken == need else -1


def main():
    data = None
    out_path = None
    try:
        names = os.listdir(INPUT_DIR)
    except OSError:
        names = []
    if names:
        in_name = names[0]
        in_path = os.path.join(INPUT_DIR, in_name)
        with open(in_path, "rb") as f:
            data = f.read()
        stem = in_name[:-3] if in_name.endswith(".in") else in_name
        out_path = os.path.join(OUTPUT_DIR, stem + ".out")
    else:
        data = sys.stdin.buffer.read()
    answer = str(mst_total(data)).encode() + b"\n"
    if out_path is not None:
        os.makedirs(OUTPUT_DIR, exist_ok=True)
        with open(out_path, "wb") as f:
            f.write(answer)
    else:
        sys.stdout.buffer.write(answer)


if __name__ == "__main__":
    main()
