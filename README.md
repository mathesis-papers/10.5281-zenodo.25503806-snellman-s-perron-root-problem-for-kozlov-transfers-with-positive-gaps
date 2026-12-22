# Snellman's Perron-root problem for Kozlov transfers with positive gaps

**Authors:** Haobo Ma, Wenlin Zhang

We prove Snellman's Perron-root inequality (arXiv:2611.26110v1, §10, item 2, p. 52) by counting paths through a lattice point with one triple and only two pairs. On n ≥ 4 vertices the proper Perron root is strictly smaller than the lattice Perron root for every positive integer gap. Even when the gaps vary, every product of n + 1 proper transfers is strictly smaller in every entry than its lattice counterpart. This length is best possible and gives uniform geometric decay of the fill rate.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.25503807](https://doi.org/10.5281/zenodo.25503807)
- Concept DOI: [https://doi.org/10.5281/zenodo.25503806](https://doi.org/10.5281/zenodo.25503806)
- License: CC-BY-4.0
- Version: 2
- Mathesis record: [snellman-positive-gap-kozlov-perron-ratio](https://mathesis-omega-research.apps.chrono-ai.fun/papers/snellman-positive-gap-kozlov-perron-ratio?version=2)

## How to cite

Haobo Ma, Wenlin Zhang (2026). Snellman's Perron-root problem for Kozlov transfers with positive gaps. Mathesis, version 2. https://doi.org/10.5281/zenodo.25503807

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/ab04478fab0c4b57a8c1962571964c375848dfb0/D5/S3/Combinatorics/Kozlov/PositiveGapPerronRatio.lean#L306) | No public receipt |
| Corollary (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/ab04478fab0c4b57a8c1962571964c375848dfb0/D5/S3/Combinatorics/Kozlov/PositiveGapPerronRatio.lean#L306) | No public receipt |
| Corollary (s3) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/ab04478fab0c4b57a8c1962571964c375848dfb0/D5/S3/Combinatorics/Kozlov/PositiveGapPerronRatio.lean#L306) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
