# A six-colour Schur partition of {1, …, 545}

**Onur Eşer** · [ORCID](https://orcid.org/0009-0006-1294-8677) · Preprint v1 · 12 December 2026 · Not peer reviewed

[Read and verify online](https://hephaestus-zero.github.io/schur-545/) · [Türkçe özet ve doğrulama](https://hephaestus-zero.github.io/schur-545/tr/)

[Read the paper](Schur545-v1.pdf) · [Download the PDF](https://github.com/Hephaestus-Zero/schur-545/releases/download/v1/Schur545-v1.pdf) · [Get the LaTeX and verification files](https://github.com/Hephaestus-Zero/schur-545/releases/download/v1/Schur545-v1-source.zip) · [Reproduce the results](anc/README.md)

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

Onur Eşer initiated the search. An OpenAI Codex agent found the colouring. AI agents also developed the proof and verification code, carried out the calculations and literature search, and drafted the article and figures. See Section 1.1 for the methodology. The [ten certificates submitted to Leaps in Bounds](https://github.com/daniel-munro/leaps-in-bounds/pull/488) are available for independent checking.

## Cite this version

Onur Eşer (2026). *A six-colour Schur partition of {1, …, 545}*. [Preprint, version 1](https://github.com/Hephaestus-Zero/schur-545/releases/tag/v1).

The manuscript can be rebuilt with `tectonic main.tex`. The release includes the six-page PDF, the source archive with the complete supplement, and SHA-256 digests for both.
