"""Exact shortest path from node 0 to node n-1 in a weighted directed graph, or -1.

Each graph: n and m, then m lines of u v w. Weights are positive integers, so Dijkstra
with a binary heap is exact. Reachability and dist arrays are sized once per graph.
"""
import heapq
import os


def shortest(n, edges):
    adj = [[] for _ in range(n)]
    for u, v, w in edges:
        adj[u].append((v, w))
    INF = float("inf")
    dist = [INF] * n
    dist[0] = 0
    heap = [(0, 0)]
    target = n - 1
    while heap:
        d, u = heapq.heappop(heap)
        if d > dist[u]:
            continue
        if u == target:
            return d
        for v, w in adj[u]:
            nd = d + w
            if nd < dist[v]:
                dist[v] = nd
                heapq.heappush(heap, (nd, v))
    return -1


def answers(tokens):
    """One answer per graph in the token stream, scanned without copying the graph."""
    out = []
    i = 0
    total = len(tokens)
    while i + 1 < total:
        n = int(tokens[i])
        m = int(tokens[i + 1])
        i += 2
        adj = [[] for _ in range(n)]
        for _ in range(m):
            u = int(tokens[i])
            v = int(tokens[i + 1])
            w = int(tokens[i + 2])
            i += 3
            adj[u].append((v, w))
        out.append(str(_dijkstra(n, adj)))
    return out


def _dijkstra(n, adj):
    INF = float("inf")
    dist = [INF] * n
    dist[0] = 0
    heap = [(0, 0)]
    target = n - 1
    while heap:
        d, u = heapq.heappop(heap)
        if d > dist[u]:
            continue
        if u == target:
            return d
        for v, w in adj[u]:
            nd = d + w
            if nd < dist[v]:
                dist[v] = nd
                heapq.heappush(heap, (nd, v))
    return -1


def main() -> None:
    src = os.environ.get("INPUT_DIR", "/input")
    dst = os.environ.get("OUTPUT_DIR", "/output")
    name = os.listdir(src)[0]
    stem = name[:-3] if name.endswith(".in") else name
    with open(os.path.join(src, name)) as f:
        tokens = f.read().split()
    with open(os.path.join(dst, stem + ".out"), "w") as f:
        f.write("\n".join(answers(tokens)) + "\n")


if __name__ == "__main__":
    main()
