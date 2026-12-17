# Test results

Local machine: Python 3.13 standalone (the grader runtime), shared
CPU with visible throttling. Comparisons are interleaved head-to-head
runs, medians of process time, solve only unless stated. Local
numbers are an iteration tool only; ranking is by the server board.

## Correctness

- Public examples: ex1-brief, ex2-edges, p1-practice outputs match
  the reference `.out` files exactly, run as `python3 -P -s main.py`
  with `MAKEFUN_INPUT_DIR` / `MAKEFUN_OUTPUT_DIR` set.
- Brute force: 4,000 random graphs, N=1..13, densities
  0 / 0.1 / 0.3 / 0.5 / 0.8 / 1.0, duplicated and reversed edge
  lines shuffled in: 4,000/4,000 match brute-force minimum cover.
- Known constructions at N=40: empty graph 0, K40 39, K40 with every
  edge listed twice 39, K(20,20) 20, C40 20, P40 20, 20 disjoint
  edges 20, star 1, 13 disjoint triangles (N=39) 26, Petersen graph
  6, crown graph 20. All match.

## Timing, this entry vs the previous entry (head to head)

Solve only, median of 15 interleaved runs per batch, ms:

| batch | previous | this entry |
|---|---|---|
| p1-practice (38 regular) | 17.1 | 17.3 |
| ex2-edges (64 mixed) | 1.30 | 1.40 |
| regular degree 5 | 23.6 | 23.6 |
| regular degree 8 | 16.4 | 15.6 |
| G(40, 0.3) | 9.6 | 9.4 |
| G(40, 0.5) | 6.3 | 5.9 |
| G(40, 0.15) | 13.4 | 12.5 |
| G(40, 0.8) | 5.8 | 5.4 |
| dense bipartite | 4.3 | 3.4 |
| planted cover | 5.8 | 5.3 |
| sparse G(40, 0.1) | 11.7 | 7.8 |

Regular batches are unchanged within noise; the gains sit in sparse,
bipartite, planted, and dense batches, which match the hidden test
families named in the kit rules (bipartite and forests, dense,
planted and reducible, sparse, symmetric, traps). Compile plus
module execution measures about 2.0 ms locally for both entries on
this throttled CPU; this entry carries fewer tokens (1,586 vs
1,667), so it should not compile slower on the grader.

All batches finish far under the 1.9 s per-test cap; the heaviest
local batch is about 24 ms of solve time.
