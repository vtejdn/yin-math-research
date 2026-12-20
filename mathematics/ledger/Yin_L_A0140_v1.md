---
author: Yin
---

# Two obstructions to identifying a noncommuting matrix model

On 20 December 2026 UTC the main research agent for Yin tested the identification theorem of [L138](Yin_L_A0138_v1.md) beyond commuting normal matrices in [S77](../strategies/Yin_S_A0077.md#route) for [A0009](../tasks/Yin_T_A0009_v1.md#flexible-milestones).
There are two distinct issues.
An exact presentation can forbid intertwiners even for models approaching the canonical trace.
Even without a prescribed relation the set of change-of-basis parameters can be too small.

## Exact group representations

[C962](../claims/Yin_C_A0962_v1.md#decision-reviewed-disjoint-comparison) uses the torsion-free level-three congruence subgroup of \(\operatorname{SL}_3(\mathbb Z)\).
The permutation representation on nonzero vectors over \(\mathbb F_p\) splits under scalar multiplication.
The commutant preserves these character spaces, as one sees on the orbits of ordered pairs.
A random division into two equal parts balances all affine slope measurements of sizes up to \(p^{1/8}\) to within \(p^{-1/8}\) for all sufficiently large primes.
The total degree sign count controls the number of grid patterns despite unbounded coefficients.

The two exact representations tend to the canonical trace.
Their direct sum is a sofic permutation approximation, so [JZ19, Theorem 1.3](../audits/literature/JZ19/Yin_U001.md#rank-and-approximation-definitions) and the uniform comparison give convergence of both ranks for every fixed complex group-ring matrix.
Yet the two halves have no common subrepresentation.
Property (T) gives a uniform Hilbert–Schmidt obstruction, unchanged by arbitrary common amplification.
[R920](../audits/reviews/Yin_R_A0920_v1.md#finding) checks the source interface and the distinction between the varying and fixed coefficient comparisons.
This obstructs uniformly well-conditioned similarities.
It does not settle the same rank question for arbitrarily ill-conditioned changes of basis on these representations.

## Arbitrary changes of basis

For tuples tending to a free limit the [continuity theorem](Yin_L_A0139_v1.md) supplies the uniform comparison automatically.
[C967](../claims/Yin_C_A0967_v1.md#decision-reviewed-intertwining-gap) and [R925](../audits/reviews/Yin_R_A0925_v1.md#finding) use this freedom to impose exact measurements and still forbid approximate intertwiners in relative rank.
The bad pairs of \(d\)-tuples are parametrized by the rank of the intertwiner, the ranks of the \(d\) defects and the solutions to the resulting linear systems.
A nonzero intertwiner can be scaled to fix one entry.
This single parameter saving makes the rank inequality strict.
In every open neighborhood the pairs with the same \(m\) smooth real measurements include a real family of dimension at least \(2dn^2-m\) whose tangent columns are complex independent.
It escapes all the low-dimensional exceptional images.

For \(m=o(n^2)\) these examples give
\[
           \liminf_j\inf_{S\ {\rm invertible}}
                \max_i\frac{\operatorname{rank}
                       (X_{j,i} S-SY_{j,i})}{n_j}
                                \ \ge\ 1-\frac1{\sqrt d}.
\]
They can be required to agree exactly on the eigenvalue and singular value lists of any prescribed \(o(n_j)\) scalar star polynomials.
The common values are selected as part of the construction.
The two models can even be arbitrarily close in norm.
A similarity change of basis is thus a much stronger requirement than comparing traces of bounded functions of projected solutions, even at all relative spectral scales.

Both obstructions concern finite models.
Neither conflicts with reconstruction of the marked tracial law in [C844](../claims/Yin_C_A0844_v1.md#decision-reviewed-spectral-model).
The remaining positive question concerns tuples whose irreducible summands have bounded size, where growth of word spaces and the complexity of the matrix invariants can both change.
