# Jaikin-Zapirain and López-Álvarez on spaces of Sylvester ranks

## Unaudited discovery overview

[Section 2.1, pp. 9–10](../../../literature/pdf/JL20--arxiv-v1.pdf#page=9) describes the ranks on truncated polynomial algebras using multiplication matrices on shorter quotients.
[Proposition 2.2](../../../literature/pdf/JL20--arxiv-v1.pdf#page=9) gives their extreme points and unique convex decompositions.
The [remaining sections](../../../literature/contents/JL20--arxiv-v1.md) include Dedekind domains, simple left Noetherian rings and skew Laurent polynomial rings.

## Yin

These locators use [arXiv:2012.15844v1](https://arxiv.org/abs/2012.15844v1).
The one-variable formulas concern ordinary ring ranks, without a requirement of compatibility across tensor powers.

On 20 December 2026 UTC I checked the statements and proof structure of [Proposition 4.2, pp. 17–18](../../../literature/pdf/JL20--arxiv-v1.pdf#page=17) and [Proposition 5.9, p. 26](../../../literature/pdf/JL20--arxiv-v1.pdf#page=26) in this edition.
The former gives uniqueness of the normalized Sylvester rank on a simple left Noetherian ring, by passage to the classical quotient and an induction on module Krull dimension.
The latter gives a bijection by restriction from polynomials over a simple Artinian ring to polynomials over its center, with an ordinary central variable.
These give prior general rank results for the comparison in [S66](../../strategies/Yin_S_A0066.md#route).
There is a direct tracial proof using finitely many copies of a right kernel in that strategy.
I did not recheck the full classification in Section 5 or the external module theory in Section 4.

[Proposition 4.3 on p. 18](../../../literature/pdf/JL20--arxiv-v1.pdf#page=18) gives rank dimension zero for a finite length module torsion-free over the center in a left Noetherian almost simple ring of left Krull dimension at least one.
The ordinary polynomial case on [p. 26](../../../literature/pdf/JL20--arxiv-v1.pdf#page=26) also records generation of two-sided ideals by central elements.
I checked these statements for comparison with the simple cyclic module and the degree calculation in [C898](../../claims/Yin_C_A0898_v1.md#one-variable).

### Dedekind domains

On 20 December 2026 UTC I read the rank labels and values on [pp. 12–14](../../../literature/pdf/JL20--arxiv-v1.pdf#page=12) and inspected [Theorem 3.5 and the coefficient computation on pp. 15–16](../../../literature/pdf/JL20--arxiv-v1.pdf#page=15) of arXiv v1.
For a Dedekind domain that is not a field, the fraction field rank and the ranks indexed by a maximal ideal and positive integer are extreme.
Each rank has a unique countable convex decomposition into these.
On the quotient by the \(k\)-th power of the chosen ideal, the module dimension for label \(j\) is \(\min(j,k)/j\).
The formula for the weights uses the successive decreases of the increments of these dimensions.
This applies in particular to the polynomial and Laurent polynomial rings over the field \(Z\) when the center of the base ring in [C1016](../../../claims/Yin_C_A1016_v1.md#extreme-points) is a field.
I checked the identification of the labels and their normalization for this comparison, without auditing the classification proof in its full generality.

### The extension question

On 20 December 2026 UTC I read [Question 1 on p. 2](../../../literature/pdf/JL20--arxiv-v1.pdf#page=2) and compared [Proposition 5.9 on p. 26](../../../literature/pdf/JL20--arxiv-v1.pdf#page=26) in arXiv v1.
For a simple von Neumann regular ring complete for a faithful Sylvester rank, the question asks whether every Sylvester rank on the ordinary polynomial ring over the center has exactly one extension to the polynomial ring over the given ring.
It imposes no representation or characteristic hypothesis.
Proposition 5.9 proves the simple Artinian case.
The question covers all central polynomial ranks, including those which do not factor through the rational function field.

### Matrix convention and bounds for the curve calculation

For [C1050](../../../claims/Yin_C_A1050_v1.md#statement) I compared the passages flagged by [R1009](../../reviews/Yin_R_A1009_v1.md#scalar-classification-and-source-coverage).
In the proof following Proposition 1.3, the block at the lower left of the matrix on [p. 5](../../../literature/pdf/JL20--arxiv-v1.pdf#page=5) has \(k\) rows and \(m\) columns by the adjacent blocks and the row convention.
The printed dimensions are reversed.
In the weight calculation of [Theorem 3.5 on p. 16](../../../literature/pdf/JL20--arxiv-v1.pdf#page=16) the relevant bound on the sum is at most one, as in the display.
The prose uses strict inequality, but equality occurs for a rank at one maximal ideal and order.
The matrix convention and non-strict bound suffice for the classification used here.
