# MST Blitz Solver

[![make.fun bounty](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/c/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![Entry rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/didinska21/mst-blitz-solver-0012/rank.svg)](https://make.fun/c/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![Entry reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/didinska21/mst-blitz-solver-0012/reward.svg)](https://make.fun/c/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

An exact minimum-spanning-tree solver entered in the [make.fun competition](https://make.fun/c/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa), Python 3.13 standard library only.

`main.py` reads the graph from `/input/<id>.in` (first line `n m`, then `m` lines `u v w`, 0-based, `0 <= w < 2^62`) and writes the exact MST total — or `-1` when disconnected — to `/output/<id>.out`. Standard input is only a local fallback; grading always takes the file branch.

## Design

Chosen by benchmarking against a plain tuple-sort Kruskal baseline, not by guessing:

- **C-level parse**: the input bytes are translated (space/LF to comma) and parsed as a flat JSON integer list by the `_json` C scanner — about 2x faster than `map(int, data.split())`, without importing the heavier `json` module.
- **Packed edges**: each edge becomes one integer `(w << 32) | (u << 16) | v` (endpoints fit 16 bits at `n <= 50000`), so sorting and decoding are single-integer operations and totals stay exact past 2^63.
- **Adaptive bucketing**: weights up to 255 go into exact per-weight buckets (no sort at all — the many-equal-weights shape); larger weights are distributed into 1024 buckets by their top 10 bits, each bucket sorted only when reached, so a dense graph can finish before the heavy buckets are ever sorted.
- **Union-find**: single negative-size parent list, inline path halving, union by size, early exit the moment `n - 1` edges are taken. `os._exit(0)` after the output file is written and closed skips interpreter teardown.

## Verification

- All 7 kit examples byte-identical to the reference answers, including the practice test (17,600 vertices / 50,600 edges, answer 16852277187083699135348).
- Differential stress: 3,000 random graphs (equal weights, weights up to 2^62-1, boundary weights 255/256/511/512/1023/1024, 2^53..2^54 weights, loops, parallel edges, disconnected) against an independent reference Kruskal — 0 mismatches.
- Local benchmark (CPython 3.12, best of 7, eight synthetic shapes mirroring the hidden suite plus the real practice input): total ~841 ms vs ~1,871 ms for the plain baseline — about 2.2x faster on every shape.
