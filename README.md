# A six-colour Schur partition of {1, …, 545}

**Onur Eşer** · [ORCID `0009-0006-1294-8677`](https://orcid.org/0009-0006-1294-8677) · Bandırma Onyedi Eylül University · Preprint v1 · 12 December 2026 · Not peer reviewed

[Read and verify online](https://hephaestus-zero.github.io/schur-545/) · [Türkçe özet ve doğrulama](https://hephaestus-zero.github.io/schur-545/tr/)

[Read the paper](Schur545-v1.pdf) · [Download the PDF](https://github.com/Hephaestus-Zero/schur-545/releases/download/v1/Schur545-v1.pdf) · [Get the LaTeX and verification files](https://github.com/Hephaestus-Zero/schur-545/releases/download/v1/Schur545-v1-source.zip) · [Reproduce the results](anc/README.md)

## Independent External Verification Status

[![Verify Certificates](https://github.com/Hephaestus-Zero/schur-545/actions/workflows/verify.yml/badge.svg)](https://github.com/Hephaestus-Zero/schur-545/actions/workflows/verify.yml)
[![Leaps in Bounds](https://img.shields.io/badge/Leaps%20in%20Bounds-10%2F10%20Checked%20Construction-166534)](https://github.com/daniel-munro/leaps-in-bounds/pull/488)
[![Ramsey Graph Repository](https://img.shields.io/badge/Ramsey%20Graph%20Repository-K546%20VERIFIED%20OFFLINE-166534)](https://www.ramseygraphs.org/coloring/3-3-3-3-3-3-546-1)
[![Lean 4.36.0](https://img.shields.io/badge/Lean%204.36.0-10%20Bounds%20Certified-1e3a8a)](https://github.com/Hephaestus-Zero/schur-545/releases/tag/v1)
[![ORCID](https://img.shields.io/badge/ORCID-0009--0006--1294--8677-4b5563)](https://orcid.org/0009-0006-1294-8677)

| Independent Audit | Date | Verified Scope | Permanent Link |
|---|---|---|---|
| **Leaps in Bounds (PR #488)** | 2026-12-13 | **10/10 bounds merged as `Checked construction`** ($S(6) \ge 545$, $R_6(3) \ge 547$, $S(11..13)$, $WS(7,10,12,13,14)$) | [Merged PR #488 (`a4d6508`)](https://github.com/daniel-munro/leaps-in-bounds/pull/488) · [`schur-6`](https://leapsinbounds.org/constants/schur-6/) |
| **Ramsey Graph Repository** | 2026-12-18 | **`[VERIFIED OFFLINE]`** via exhaustive `pcheck.c` clique search (148,785 edges of $K_{546}$, 273 vertex orbits, 0 monochromatic $K_3$); listed as new best construction beating 539 | [Record `3-3-3-3-3-3-546-1`](https://www.ramseygraphs.org/coloring/3-3-3-3-3-3-546-1) · [Cell `3-3-3-3-3-3`](https://www.ramseygraphs.org/mcell/3-3-3-3-3-3) |
| **Lean 4.36.0 Kernel Proof** | 2026-12-12 | Standalone, zero-dependency certification of all 10 bounds (`anc/Schur545.lean`, `anc/Nine.lean`; standard 3 axioms `[propext, Classical.choice, Quot.sound]`; word SHA-256 `71267cc6cd7dc2faa3fb641ea6339fa4936ad3c8876781df8dbe5e9586da4725`) | [Immutable v1 Release](https://github.com/Hephaestus-Zero/schur-545/releases/tag/v1) · [Browser Verifier](https://hephaestus-zero.github.io/schur-545/) |
| **Upstream $S(6) \le 545$ Obstructions** | 2026-12-18 / 12-19 | Two merged upstream PRs in `mysticflounder/schur-numbers-research`: five-split closure at 546 & Lean 4.37.0 four-split 18-support reduction removing `RamseyFive307` (assuming only $S(5) \le 160$; 4 review rounds, Lean CI passing) | [PR #1 (`d1a9579`)](https://github.com/mysticflounder/schur-numbers-research/pull/1) · [PR #2 (`96c4153`)](https://github.com/mysticflounder/schur-numbers-research/pull/2) |

*Verification scope note:* Lean 4.36.0 certifies all 10 lower bounds (applying published transfer templates by Rowley, Ageron et al., and Masbatin to the 545 base colouring). Theorem 2 (distance $\ge 50$ local separation on a connected 539-family) is proved by a separate finite Python enumeration (`anc/Distance.py`, 120,120 choices) and is not formalized in Lean. This work proves the lower bound $S(6) \ge 545$; the exact value of $S(6)$ and the upper bound $S(6) \le 545$ remain open. The v1 preprint is currently in preliminary editorial checks at the *Bulletin of the London Mathematical Society* (not yet peer reviewed). All files inside `anc/` remain byte-identical to the immutable `v1` release (`anc/SHA256SUMS`); post-submission external verification dates are recorded here on `main`.

---

Colour the integers 1 through 545 with six colours so that no two integers of the same colour have a sum of that colour. This includes adding a number to itself. The [545 digits](anc/S6-545.txt) give such a colouring and prove **S(6) ≥ 545**, improving [McKenna's lower bound of 538](https://doi.org/10.5281/zenodo.23937655) by seven.

Colouring each edge of the complete graph on 546 vertices by the colour of its length gives **R₆(3) ≥ 547**. Published constructions give eight further lower bounds from the same word.

| Ordinary Schur | Lower bound | Weak Schur | Lower bound |
|:---|---:|:---|---:|
| S(6) | 545 | WS(7) | 2,182 |
| S(11) | 207,248 | WS(10) | 76,336 |
| S(12) | 677,426 | WS(12) | 828,994 |
| S(13) | 2,233,525 | WS(13) | 2,709,706 |
| | | WS(14) | 8,934,102 |

## Check the main result

From the repository root or the extracted source archive, run these commands with Python 3.9 or later. No extra packages are needed.

```sh
python3 -B anc/Verify545.py
python3 -B anc/Square545.py
python3 -B anc/CrossCheck.py
```

The first check visits every one of the 74,256 unordered pairs, including the 272 doubles. The second checks the same assertion using a single integer square. The third matches the digit string against both Lean files and all 148,785 edge colours. The [supplement](anc/README.md) gives the commands for Lean 4.36.0 and all further checks.

## What happens at 546?

Section 4 considers the connected component of the 539-term prefix under single-site recolourings that preserve validity. Two common suffixes extend every member to 545. Any valid six-colouring of length 546 would have to change at least 50 of the first 539 entries of each member, even after colour relabelling. This local result leaves the exact value of S(6) open. [Distance.py](anc/Distance.py) checks the finite calculation. The Lean proofs cover the ten numerical bounds.

## Provenance

Onur Eşer initiated the search. An OpenAI Codex agent found the colouring. AI agents also developed the proof and verification code, carried out the calculations and literature search, and drafted the article and figures. See Section 1.1 for the methodology. All ten numerical certificates were independently verified and merged into [Leaps in Bounds (PR #488, commit `a4d6508`, `10/10 Checked construction`)](https://github.com/daniel-munro/leaps-in-bounds/pull/488), and the resulting six-colouring of $K_{546}$ was independently verified offline (`[VERIFIED OFFLINE]`, `pcheck.c`, 2026-12-18) in the [Ramsey Graph Repository (`3-3-3-3-3-3-546-1`)](https://www.ramseygraphs.org/coloring/3-3-3-3-3-3-546-1).

## Cite this version

Onur Eşer (2026). *A six-colour Schur partition of {1, …, 545}*. [Preprint, version 1](https://github.com/Hephaestus-Zero/schur-545/releases/tag/v1).

The manuscript can be rebuilt with `tectonic main.tex`. The release includes the six-page PDF, the source archive with the complete supplement, and SHA-256 digests for both.

## License

Dual-licensed under [LICENSE](LICENSE): **MIT** for code, verification scripts, and Lean 4 formal proofs; **CC BY 4.0** for the manuscript, figures, web text, and certificate data.
