# Snellman's Perron-root problem for Kozlov transfers with positive gaps

Haobo Ma and Wenlin Zhang. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

Build with Tectonic 0.17.0 using `tectonic note.tex` or run `pdflatex note.tex` twice. The bibliography is inline.

Theorem 1 proves the sharp length for entrywise comparison. Corollary 2 resolves the Perron-root clause of [Snellman, §10, item 2](https://arxiv.org/pdf/2611.26110v1#page=52). The [Lean declaration positive_gap_perron_root_ratio](https://github.com/the-omega-institute/trureturing/blob/ab04478fab0c4b57a8c1962571964c375848dfb0/D5/S3/Combinatorics/Kozlov/PositiveGapPerronRatio.lean#L306) proves positivity and strict ordering of the full proper and lattice spectral radii and the ratio inequality below one. The explicit upper bound and Corollary 3 on fill rates follow by the written arguments.

Run `python3 verify.py` with Python 3.9 or later. The script enumerates downward-closed families on four and five vertices and deduplicates their vectors. It lists lattice points using the decreasing normalized coordinates of Snellman III, Proposition 2. At these sizes gaps at least n−1 give identical matrices because the first deficiency is at least two. The script checks all 243 and 4096 classes of gap lists of length n+1, respectively, and equality at (n,1) for shorter unit-gap products.

For each single gap class the minimum and maximum of (Mx)ᵢ/xᵢ for x = M⁴⁰ 1 enclose the Perron root. Their weighted average, with weights proportional to xᵢ times the corresponding left Perron coordinate, equals that root. The ratio intervals use exact fractions and outward rounding to six decimal places. The output SHA-256 is 909d89425332340bdb3f82cbedd3a5282fce556b836ee0c2ae618f7dcea12527.
