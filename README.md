# The limiting Ptolemaic gap for triangle decompositions

Mack Grenfell · 16 December 2026

[Read the 14-page preprint](paper/main.pdf) · [LaTeX source](paper/main.tex) · [Citation](#citation)

**Primarily AI-generated and unrefereed.** OpenAI Codex developed the arguments, verification programs and manuscript. Separate AI sessions checked the proof and computations. The paper has not undergone external peer review. The tests below verify specific finite calculations. The proofs of rigidity and the limiting coefficient are written arguments without formal certification.

## What the paper proves

Let $c_t$ be the smallest possible deficit for a graph without a proper three-colouring whose edges split into exactly $t$ triangles, under the Ptolemy and mass constraints on page 1. Then

$$
c_t=\frac34-\frac1t+o(1/t).
$$

[Theorem 9](paper/main.pdf#page=12) also determines the scale of the best partition triangle. In any sequence attaining this expansion, its deficit is asymptotic to $1/t^2$. [Corollary 10](paper/main.pdf#page=14) shows that after omitting the four largest deficits, the sum of absolute deviations from $1/t^2$ is $o(1/t)$. The upper construction gives $3/4-1/(t+1)$ exactly. The expansion leaves the exact value of $c_t$ at a general finite size undetermined.

[Proposition 8](paper/main.pdf#page=10) describes the obstruction to three colours. If no single edge deletion makes the graph three-colourable, its deficit exceeds $3/4$ by an absolute positive amount for all sufficiently large $t$. The proof uses the largest sum of normalized deficits on at most four partition triangles.

[Theorem 1](paper/main.pdf#page=1) gives finite bounds and a sharp deficit of at least $3/4$ if any triple has perimeter $9/4$. The minimum over all sizes occurs at some $4\le t\le654$ and lies in $(7/20,11/20]$. Its exact value remains open.

For line graphs of simple class-two cubic graphs, [Theorem 5](paper/main.pdf#page=6) gives a lower bound of $1-O(1/t)$. [Theorem 7](paper/main.pdf#page=8) gives strict lower bounds of $7/20$ for the general problem at $t\ge7$ and $\min\{(t+14)/40,7/10\}$ for the cubic problem at $t\ge10$. The extensions to all sizes use the small-order results in [Lepiarz’s triangle paper](https://hexagonmath.org/2612.01641v2) and [cubic paper](https://hexagonmath.org/2612.02049v1). The results concern the geometric optimization. No tensor exponent bound is claimed.

## Reproduce the checks

Run from the folder containing this README with Python 3.10 or later. Both scripts use the standard library.

```sh
python3 -B verification/rounding.py
python3 -B verification/margins.py
```

| Check | Expected result |
|---|---|
| [Coordinate inequalities](verification/rounding.py) | 972 general and 324 same-colour corner tests |
| Scalar checks in the same script | Endpoint inequalities, the meeting surplus and reference cap identities, the cutoff calculation, 100 scale examples and 997 construction examples |
| [Matching certificates](verification/margins.py) | 6 and 9 leaves, with 96 and 144 positive leading minors |

The first script compares the 48 words in the TeX source with its own table and checks every required product of corners by integer arithmetic. Separate affinity gives the continuous inequalities. For the two polynomial identities the checker uses three nodes in each variable of degree at most two. The sampled examples are arithmetic checks. The general normalization, graph arguments and formulas are proved in the text.

The second script uses the two compressed integer files in the same directory. They contain the branch conditions, mass vectors and nonnegative multipliers for Theorem 7. The verifier derives the full residual matrix and proves positive definiteness for every leaf. The witnesses were obtained by rounding multipliers from an earlier internal semidefinite search, then checking the new integers exactly. No solver, external data or stored Gram matrix is required. Theorems 1, 5 and 9, Corollaries 6 and 10 and Proposition 8 are independent of these files.

## Rebuild the paper

From the same directory, use a TeX distribution with the packages listed in the source. Run three passes in a temporary directory to resolve the cross-references.

```sh
set -e
out="$(mktemp -d)"
for pass in 1 2 3; do
  pdflatex -no-shell-escape -halt-on-error -interaction=nonstopmode \
    -output-directory="$out" paper/main.tex
done
printf 'Rebuilt paper in %s/main.pdf\n' "$out"
```

The source contains the diagram, the table and the references. Prior works are linked from the paper. The package includes no copies of those works.

## Citation

[Mack Grenfell](https://orcid.org/0009-0009-6690-5121) (contributor). *The limiting Ptolemaic gap for triangle decompositions*. Preprint, 2026. [hexagon:2612.03155v1](https://hexagonmath.org/2612.03155v1).

The text is primarily AI-generated. The [citation file](CITATION.cff) lists names for contributor credit only.

[GitHub v1](https://github.com/macklpgr/ptolemy-gaps/releases/tag/v1) · [Source and checks at `51b657c80223`](https://github.com/macklpgr/ptolemy-gaps/tree/51b657c802232707082c945070ad0280d9cd360d) · [Original release PDF](https://github.com/macklpgr/ptolemy-gaps/releases/download/v1/ptolemy-gaps.pdf)

SHA-256 of the release PDF

`3b7a452159fb13c68d6061d80189caad1252aa1bfd33657db36320965bb63b23`
