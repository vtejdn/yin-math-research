# Positive primitive formulas and the Choquet simplex of ranks

## Unaudited discovery overview

Zhichao Liu and Tao Zhang, [The space of Dimension functions on a \(C^*\)-algebra](https://arxiv.org/abs/2611.12518v1), study dimension functions and prove a general theorem on Sylvester ranks.
For an associative unital ring, [Theorem C, p. 2](../../../literature/pdf/LZ26--arxiv-v1.pdf#page=2) gives the vector lattice of differences of ranks ordered by the cone of nonnegative unnormalized Sylvester ranks.
The normalized space with the pointwise topology is therefore empty or a Choquet simplex.
This cone order is stronger than pointwise order on matrix values.

## Yin

On 20 December 2026 UTC I read the statement, the definitions of the ranks and formulas on pp. 6–8, the valuation construction and the positive part argument on pp. 9–13 in arXiv v1.
[Definition 4.4](../../../literature/pdf/LZ26--arxiv-v1.pdf#page=8) writes the formula as \(By=Cx\).
[Lemma 4.9](../../../literature/pdf/LZ26--arxiv-v1.pdf#page=10) gives its dimension as \(n\rho(1)-\rho([C\ B])+\rho(B)\).
This is the dimension in [C982](../../../claims/Yin_C_A0982_v1.md#dimensions-of-projected-equations) with the coefficient order switched and one sign changed.
That claim was developed and reviewed before this comparison was located.
It proves the required formula facts directly and uses them for greatest extensions over arbitrary bases.
The definition and valuation themselves are established material.

For [Theorem C](../../../literature/pdf/LZ26--arxiv-v1.pdf#page=13), the lattice positive part is computed on finite chains in the modular lattice of formulas.
The two coordinate intervals and the valuation identity give direct sum compatibility in Lemma 4.12.
The argument returns to ranks via images of matrices and applies Proposition 2.7.
I checked the statement and its applicability to the normalized rank topology, without a new full source audit of the lattice or Choquet theory.
No simplex conclusion about a fixed restriction fiber is inferred from Theorem C.

### Recovering a summand by finite chains

On 20 December 2026 UTC I checked the order and positive part in [Theorem 4.7, p. 9](../../../literature/pdf/LZ26--arxiv-v1.pdf#page=9), [Lemma 4.9, p. 10](../../../literature/pdf/LZ26--arxiv-v1.pdf#page=10) and the [proof of Theorem C, p. 13](../../../literature/pdf/LZ26--arxiv-v1.pdf#page=13) for [S93](../../strategies/Yin_S_A0093.md#route).
For a difference \(f\) of unnormalized ranks and the signed valuation \(v_f\) of projected equations, the positive part of \(f\) on a matrix is the positive part of \(v_f\) on its image formula.
The latter is the supremum along finite chains from zero to the image of the sum of the positive increments.
This uses the valuation order, requiring nonnegative increments of the difference on every inclusion.
Theorem 4.7 attributes that lattice formula to Birkhoff, Theorem 17.
I accept the stated formula in the normalization of this paper, without auditing Birkhoff's original or the full lattice proof again.
