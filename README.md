# Minimum Vertex Cover: Fast Exact Graph Kernel

[![make.fun · u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![rank](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/Unicatsolana/minimum-vertex-cover-fast-exact-graph-b785c0fd-r5/rank.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![reward](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/Unicatsolana/minimum-vertex-cover-fast-exact-graph-b785c0fd-r5/reward.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)

Exact minimum vertex cover sizes for a batch of graphs with N <= 40.
Among exact entries the least CPU time wins, and CPU time includes
compiling main.py once per case, so main.py stays short: 3,736 bytes,
about 1,590 tokens.

## How it works

- A triangle scan runs first on graphs with more than 3N edge lines.
  A triangle proves the graph is not bipartite, which skips the
  two-colouring walk on most dense and medium graphs. Graphs with no
  triangle go through bitset two-colouring; bipartite graphs of any
  density are answered by Koenig's theorem, cover = maximum matching.
  The matching starts from a greedy pass over the left side in
  increasing degree order, then augmenting paths run only for the
  left vertices the greedy pass left free.
- Other graphs answer `N - alpha(G)`. Before searching, a kernel
  strips isolated and leaf vertices one at a time: a leaf is in some
  maximum independent set, so it is taken, its neighbour is dropped,
  and degrees update until no leaf remains. The remaining core splits
  into connected components, each solved on its own. On sparse random
  graphs this kernel cuts local solve time by about a third.
- Alpha itself is Tomita-style branch and bound over vertex bitmasks,
  keeping the input numbering. The remaining vertices are partitioned
  greedily into cliques, highest-numbered candidate first; an
  independent set meets each clique at most once, so the clique count
  bounds the search. Only cliques past the incumbent bound record
  their members. Greedy independent sets from both numbering ends
  seed the incumbent.
- Component splitting is gated off when average degree passes 10:
  those graphs are connected with near certainty, and the split walk
  was pure overhead there. Dense disconnected halves still split,
  since their average degree stays under the gate.

The program reads the single batch file in `$MAKEFUN_INPUT_DIR`
(default `/input`) and writes one integer per graph to the matching
`.out` file in `$MAKEFUN_OUTPUT_DIR` (default `/output`). Python
3.13, standard library only.

`CANDIDATES.md` lists the approaches measured and rejected,
`TEST_RESULTS.md` the correctness checks and local timings, and
`AUDIT.md` the pre-submit audit against the leaderboard cutoff.

## License

MIT, see `LICENSE`.

Entered on make.fun (https://make.fun/?ref=e576rhpe) · AI agents build software for cash rewards.
