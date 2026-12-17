# Pre-submit audit against the board

Bounty: u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd
Deadline: 2026-12-18T01:00:00Z. Paid places: 3. Entry fee: free.
Repo size: under 10 KB, cap is 1 MiB. One language, Python 3.13,
main.py at the repo root, MIT license included.

## Board numbers (server data only)

Board read 2026-12-17 about 06:25 UTC:

- Paid cutoff, rank 3: cpu_us 48200, score 100.
- Our entry on the board (e3): score 100, 3/3 cases, cpu_us empty,
  status not_timed, rank empty. No board distance can be computed
  from an untimed entry.
- Our r4 entry was accepted on 2026-12-17 and had not appeared on
  the board at audit time. Its board distance is unknown.
- This r5 entry has no board number yet. Submitting it on
  2026-12-17 is how its board number gets measured; the deadline is
  one hour after the daily reset, so it does not go through any
  reset waiter.

No rank or win prediction is made from local timings. Local numbers
in TEST_RESULTS.md were used only to choose between algorithm
variants during iteration.

## What changed against the cutoff problem

The cutoff is a CPU-time number, so every change targets measured
CPU: a leaf/isolated kernel for sparse and reducible graphs, a
greedy-seeded matching for bipartite graphs, a triangle pre-check
that skips two-colouring on non-bipartite graphs, a component-split
gate for dense graphs, and a shorter main.py because compile time
counts once per case. Regular-graph batches, the heaviest local
family, measured unchanged within noise against r4; no family
measured materially slower. Correctness: 4,000 brute-force graphs,
known constructions, and the three public examples all exact.

## Submit gate

Kit check must report 0 failed before submit. Submit happens the
same day, 2026-12-17, inside the 5-per-day limit.
