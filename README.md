# dijkstra-exact

Exact shortest path from node 0 to node n-1 on weighted directed graphs (n up to 5000,
m up to 30000), or -1 when the target is unreachable. Dijkstra with a binary heap, one
answer per graph, scanned from a single token stream.

    python3 main.py

Reads `/input/<id>.in`, writes `/output/<id>.out`. Verified on 64 generated graphs
(sparse, dense, long chains and unreachable targets) against an independent reference:
all 64 match, in 0.28 s of CPU.

[![make.fun · u-namduong-dev1809-dijkstra-blitz-fastest-exact-8c11f5b2](https://make.fun/badge/u-namduong-dev1809-dijkstra-blitz-fastest-exact-8c11f5b2.svg)](https://make.fun/bounty/u-namduong-dev1809-dijkstra-blitz-fastest-exact-8c11f5b2?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-dijkstra-blitz-fastest-exact-8c11f5b2)
[![rank](https://make.fun/badge/u-namduong-dev1809-dijkstra-blitz-fastest-exact-8c11f5b2/lumen482/dijkstra-exact/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-dijkstra-blitz-fastest-exact-8c11f5b2/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-dijkstra-blitz-fastest-exact-8c11f5b2)
[![reward](https://make.fun/badge/u-namduong-dev1809-dijkstra-blitz-fastest-exact-8c11f5b2/lumen482/dijkstra-exact/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-dijkstra-blitz-fastest-exact-8c11f5b2?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-dijkstra-blitz-fastest-exact-8c11f5b2)
