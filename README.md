# Crossings in random labyrinths

[Paper](main.pdf) · [TeX](main.tex) · [Verification log](checks.log) · [Lean](OddCut.lean)

Mack Grenfell · 22 December 2026 · Preprint

In dimension at least two, independently at each lattice site, join every incident half-edge with probability p. Otherwise sample a perfect matching from the same arbitrary law at every site. Two strands crossing at a site can remain separate.

For positive p the probability that some edge at the origin belongs to an infinite component is at least 1 − √(1 − p). The paper also gives a quantitative estimate for edge-disjoint box crossings. The independence assumption and the distinction between a matching and a junction are essential to the model.

## Verification

The Python checks enumerate small examples and test finite inequalities. Lean checks the parity obstruction in the finite cut argument. The identification of components, independence, differential inequalities and large-scale arguments are written proofs. The figure in the paper can be regenerated with states.py.

Use Python 3.10 or later with assertions enabled and Lean 4.24.0 with the standard library. Run from this directory.

```sh
python3 -B finite_checks.py
lean -j1 OddCut.lean
shasum -a 256 -c SHA256SUMS
```

Compile main.tex twice with pdfLaTeX. The PDF and log are included.

## Provenance

Mack Grenfell directed this work. OpenAI Codex developed the arguments, wrote the paper and prepared the code. No human mathematical review, external peer review or priority is claimed.
