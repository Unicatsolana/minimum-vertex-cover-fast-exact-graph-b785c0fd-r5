# Candidates considered

Scoring is least CPU time among exact entries, net of a null entry,
so compiling main.py counts once per case. Every candidate below was
measured head to head, interleaved, against the previous entry on the
public batches (p1-practice: 38 random-regular graphs, N=40, degree
4-13; ex2-edges: 64 edge cases) plus synthetic families of 38 graphs
at N=40: random regular degree 5 and 8, random G(40,p) at p=0.15,
0.3, 0.5, 0.8, dense bipartite, planted cover, sparse G(40,0.1).
Local numbers are an iteration tool only; the server board is the
only ranking evidence.

## Chosen changes over the previous entry

1. **Leaf/isolated kernel.** Iteratively take a vertex of degree
   <= 1 into the independent set and drop its closed neighbourhood,
   updating degrees through a stack. The core then splits into
   components. Sparse G(40,0.1): 11.7 -> 7.8 ms per batch locally.
   Regular graphs pay one `min(degs)` scan and nothing else.
2. **Greedy-seeded matching.** Left side in increasing degree order,
   greedy matching first, augmenting paths only for free left
   vertices, visited stamps instead of a fresh boolean list per
   augment. Dense bipartite batch: 4.3 -> 3.4 ms.
3. **Triangle pre-check.** Above 3N edge lines, scan for a triangle
   with bitmask intersections before two-colouring. A triangle ends
   the bipartite question in a few intersections on medium and dense
   graphs; bipartite graphs pay the full scan, which the matching
   change more than covers.
4. **Component split gate.** Skip the split walk above average
   degree 10. Dense and medium batches dropped about 5-8% locally;
   disconnected dense halves (average degree 8) still split.
5. **Shorter main.py.** The sparse-only leaf search loop is gone
   (the kernel covers its cases; keeping it measured slower on
   regular batches), the split walk is one shared function, and the
   file is written compactly: 7,764 -> 3,736 bytes, 1,667 -> 1,586
   tokens, with the algorithm description moved to this README.

## Rejected, with measurements

- **Minimum-degree greedy seed.** Incumbent gap to alpha drops from
  about 2 to about 0-1 on every family, but the seed scan costs more
  than the search nodes it saves: p1-practice 16.8 -> 17.9 ms.
  The first branch dive finds a near-optimal incumbent on its own.
- **Maximum-degree clique picks.** Root clique-cover bound improves
  by about 1 clique, but scanning candidates at every pick makes
  p1-practice five times slower. Root-only versions also lost: the
  branch order they produce explores worse subtrees.
- **Best-of-5 rotated clique covers at the root.** Bound improves by
  about 1 clique on regular families, total time still rises
  (p1-practice 16.9 -> 21.4 ms) because the winning cover's branch
  order is worse than the plain highest-first cover.
- **Degree and degeneracy relabelling.** Relabelling cost plus worse
  search on most families; degree-ascending order helped only sparse
  and p=0.15 random graphs and hurt dense ones threefold.
- **Lowest-numbered clique picks.** Same bound on paper, slower in
  practice on every family (p1-practice 17.5 -> 22.4 ms). The
  highest-first order aligns with the greedy seed and branch order.
- **Segment-list cover recording** instead of packing vertex and
  clique index into one int: slower. **Popcount prune at node
  entry** and **empty-child inlining**: neutral to slower.
- **Leaf checks inside the search at average degree 4:** slower on
  regular batches, as in the previous entry. The root kernel
  replaces this idea.
