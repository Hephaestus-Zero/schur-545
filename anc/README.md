# Certificates for S(6) ≥ 545 and R₆(3) ≥ 547

This directory accompanies Onur Eşer, *A six-colour Schur partition of {1, …, 545}* (preprint v1, 12 December 2026). The ten public witnesses are in [Leaps in Bounds submission 488](https://github.com/daniel-munro/leaps-in-bounds/pull/488), commit [361827d](https://github.com/Hephaestus-Zero/leaps-in-bounds/commit/361827dd047f7acd8dd6855d3bc2f93fc18723df). Submission does not imply verification by a maintainer or acceptance by a journal.

The primary certificate is S6-545.txt. Each digit gives the color of one integer, starting at 1. The labels are 0 through 5. The file ends with one newline. The SHA-256 digest of the digits alone is
`71267cc6cd7dc2faa3fb641ea6339fa4936ad3c8876781df8dbe5e9586da4725`.
SHA256SUMS covers the exact files, including line endings.

## Quick check

Run these commands in the extracted directory. Python 3.9 or later is sufficient, with no third-party packages. The first command needs only the text file and Verify545.py.

```sh
python3 -B Verify545.py
python3 -B Square545.py
python3 -B CrossCheck.py
sha256sum -c SHA256SUMS
```

For every z from 2 to 545, Verify545.py tests all x from 1 to floor(z/2), with y = z - x. These are all 74,256 unordered pairs of positive integers with sum at most 545, including 272 equal pairs. No triple has one color. This proves a lower bound. The certificate makes no assertion about the nonexistence of longer colorings.

Square545.py checks Section 2 by a single integer square. It uses the six ternary tags to isolate same-colour sums. The direct check and the one-square check both include equal addends.

For the Ramsey bound, color each edge i < j on vertices 0 through 545 by the digit in position j - i. For i < j < k, the two successive gaps sum to the third gap. A monochromatic triangle would therefore violate the Schur condition. K546-six-colors.g6 is a single line with six comma-separated graph6 strings in color order. CrossCheck.py matches all 148,785 edge colors and both sets of Lean masks to the digit string.

## Reconstruction and local obstruction

Run these from this directory with assertions enabled. They use only the Python standard library.

```sh
python3 -B Reflection.py
python3 -B Distance.py
python3 -B Templates.py
```

**Section 3.** Reflection.py checks the exact sequence of repairs. It recovers the partial word by undoing the six changes on the lower half, reflecting and multiplying indices by 401 modulo 546. In the partial word the two blank positions are 182 and 364. All fully assigned triples are checked.

For the original list constraints at 1 ≤ i ≤ 273, set f = (5, 11, 4, 43, 79) and d = (35, 31, 22, 22, 12). A label a from 0 through 4 is initially available when the distance from f[a]·i to the nearest multiple of 161 is at least d[a]. Add label 5 for i ≥ 155. Replace the list by {5} for i = 161 or i > 236. Then admit all six colours if |3i − 546| ≤ 19. Leave 182 blank. Copy by reflection. These lists constrain the precursor only. They are unnecessary for direct verification.

**Section 4.** Distance.py recomputes the fixed sets on 539 positions, checks the two common suffixes, and exhausts 120,120 choices for the additional disjoint pairs. Expected stable class sizes are 90, 71, 59, 68, 65, 90. Minimum additional counts are 16, 17, 21, 17, 18, 19. The resulting row totals are 58, 52, 50, 50, 50, 62. This is a local separation result proved by a finite Python check. It places no upper bound on S(6). The Lean files do not claim the distance-50 result.

**Section 5.** Templates.py reconstructs all nine Schur words from the main word and the five t-files and compares them with the supplied files, decompressing the .xz files as needed. It prints digests of digits alone. Symbols a through d denote colours 10 through 13. Each template consists of an initial segment of b positions and a repeating block of q positions. For q = 4, 140, 380, 1242, 4095, the corresponding b values are 2, 35, 0, 0, 0. In the j-th copy of the block, replace the largest label a by a + g(j), where g is the input word indexed from 1. After the last full copy, append the part of the repeating block before its first occurrence of a.

For an independent arithmetic audit of the expanded words, Convolution.py uses gmpy2 (tested with 2.3.2). The coefficient base is 2^24. Its command below uses shell wildcards. The largest word has 8,934,102 symbols, so this optional check can take longer than the direct certificate check.

```sh
python3 -B Convolution.py S*.txt* WS*.txt*
```

## Formal verification

With Lean 4.36.0 and its bundled library, run each file separately. The files are self-contained. No search software, GPU or project checkout is required.

```sh
lean -j1 Schur545.lean
lean -j1 Nine.lean
```

The first file proves AstraSchur545.schur6_ge_545 and SchurTransfer.ramsey6_ge_547. The latter constructs a triangle-free coloring in the sense that each color class is triangle-free. The second file includes its own copy of the base proof and derives the following lower bounds by applying finite templates. The weak condition excludes monochromatic sums only for unequal summands.

| Lean theorem in SchurTower | Lower bound | Construction |
| --- | ---: | --- |
| S6 | 545 | S6-545.txt |
| S11 | 207248 | 380 × 545 + 148 |
| S12 | 677426 | 1242 × 545 + 536 |
| S13 | 2233525 | 4095 × 545 + 1750 |
| WS7 | 2182 | 4 × 545 + 2 |
| WS10 | 76336 | 140 × 545 + 36 |
| WS12 | 828994 | 4 × 207248 + 2 |
| WS13 | 2709706 | 4 × 677426 + 2 |
| WS14 | 8934102 | 4 × 2233525 + 2 |

## Provenance

An OpenAI Codex agent found the coloring. AI agents also derived and checked the distance bound, wrote the checking code and formal proofs, and drafted the manuscript and supplementary notes. A reader can verify the results without rerunning the original GPU search.

Earlier six-color constructions include H. Fredricksen and M. M. Sweet (https://doi.org/10.37236/1510), Z. Chen, L. Zhu and F. Long (https://arxiv.org/abs/2610.31362) and A. McKenna (https://doi.org/10.5281/zenodo.23937655).

The auxiliary templates use earlier work. The width-4 construction comes from F. Rowley (https://arxiv.org/abs/2011.11292). The width-380 construction follows R. Ageron et al. (https://arxiv.org/abs/2112.03175), using the first block of the 11-color witness listed at https://leapsinbounds.org/constants/schur-11/. See L. Masbatin (https://doi.org/10.5281/zenodo.24688855) for the width-140, 1242 and 4095 constructions. The width-4095 table uses the first block of the 5845-term witness listed at https://leapsinbounds.org/constants/schur-8/. The numerical consequences use the new 545-term input.
