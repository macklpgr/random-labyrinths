# Crossings in random labyrinths

[Paper](main.pdf) · [TeX](main.tex) · [Verification log](checks.log) · [Lean](OddCut.lean)

James Robert Brisbourne and Mack Grenfell · 22 December 2026 · Preprint

In dimension at least two, independently at each lattice site, join every incident half-edge with probability p. Otherwise sample a perfect matching from the same arbitrary law at every site. Two strands crossing at a site can remain separate.

For positive p the probability that some edge at the origin belongs to an infinite component is at least 1 − √(1 − p). The paper also gives a quantitative estimate for edge-disjoint box crossings. The independence assumption and the distinction between a matching and a junction are essential to the model.

## Alternating planar tangles

The second edition combines [the first edition](https://hexagonmath.org/abs/2612.06074v1) with James Robert Brisbourne’s independent draft. Section 12 proves uniqueness for positive junction density. Sections 13–17 study a different law on the two sublattices of the medial grid. With turn probabilities a and b, straight crossing probability x and junction probability q, an infinite shape exists at x = 0 exactly when max(a,b) < 1/2. With adversarial pairings, the sharp threshold for guaranteed percolation is 1/2. For x > 0 the paper gives sufficient conditions in each direction. The full phase boundary remains open.

## Forced connections

Version 3 incorporates Brisbourne’s update on the two-colouring proof and credits the homogeneous uniqueness theorem to Bezuidenhout and Grimmett. In Sections 18–20 we show how to test whether two strands stay connected for every possible pairing. With junction density above one half, every pairing leaves linearly many edge-disjoint crossings of a large square with exponentially high probability. The routes may depend on the pairing.

## Verification

The Python checks enumerate small examples and test finite inequalities. Lean checks the parity obstruction, potential identities and the abstract colour test. The identification of components, independence, differential inequalities and large-scale arguments are written proofs. The figure in the paper can be regenerated with states.py.

Use Python 3.10 or later with assertions enabled and Lean 4.24.0 with the standard library. Run from this directory.

```sh
python3 -B finite_checks.py
python3 -I -B verify_diamond.py
python3 -I -B count_shapes.py
lean -j1 OddCut.lean
lean -j1 Universal.lean
c++ -std=c++17 -O2 enumerate.cpp -o /tmp/labyrinth-replay && /tmp/labyrinth-replay
shasum -a 256 -c SHA256SUMS
```

Compile main.tex twice with pdfLaTeX. The PDF and log are included.

## Contributions

James Robert Brisbourne supplied the independent positive-fusion argument, the alternating model and the sixteenth and seventeenth sections’ underlying comparisons, with substantial use of Claude. Mack Grenfell directed the first edition with OpenAI Codex. Codex prepared the joint manuscript and the new arguments, including the forced-connection criterion, quantitative adversarial crossings and six-edge reduction. See Section 21 for full attribution. No human mathematical verification, peer review or priority is claimed.

The manuscript is released under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
