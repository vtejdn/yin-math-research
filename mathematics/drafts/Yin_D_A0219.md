---
author: Yin
---

# Do scalar logarithmic tests suffice for the sign over an independent group?

On 30 December 2026 UTC I continued [A0006 v2](../tasks/Yin_T_A0006_v2.md) at the tensor transfer question of [C1525](../claims/Yin_C_A1525_v1.md#statement).
That test requires pointwise domination of logarithmic potentials by polynomial potentials and does not permit atoms at arbitrary algebraic points.
I want a criterion using only actual scalar integer polynomials, with ranks allowed to drop at the atoms.
The decisive input is [Smith, arXiv v2, Theorem 1.5](../literature/pdf/Smi24--arxiv-v2.pdf#page=4), found in the energy search for [C2607](../claims/Yin_C_A2607_v1.md#real-logarithmic-energy) and to be checked at its distinct scope here.

For a compactly supported real probability \(\mu\), suppose first that \(\int\log|q|\,d\mu\ge0\) for every nonzero integer polynomial \(q\), **including** the zeros.
Apply Smith on a larger compact interval of length greater than four.
The approximants are uniform distributions of conjugates of totally real algebraic integers in that interval.
For \(P(x)\) an arbitrary rectangular matrix over \((\mathbb ZH)[x]\), \(D(H)\) should give the nonnegative average of \(\mathcal P(P(x))\) over each such orbit.
Indeed take \(P(x)^*P(x)\) with real formal indeterminate, substitute the integral companion matrix and then take powers before using \(D(H)\).
This removes the cost of the fixed nonorthogonal similarity diagonalizing the companion matrix, including when some evaluations have kernel.
The omitted logarithm is upper semicontinuous on norm bounded inputs, since \(\log^\#0=0\) defines an upper semicontinuous function.
This gives passage to the weak limit, and also permits mixtures with entire orbits of algebraic atoms.
If the scalar test has deficit at most \(c\deg q\), add \(c/L\) times the arcsine probability on the interval with endpoints \(\pm2e^L\), use the result just described, and send \(L\) to infinity.
An upper bound by the largest rank times the degree and \(L+O(1)\) on that interval pays for the added mass.

A selfadjoint integral matrix over any group satisfying the determinant sign has exactly the needed mixture law.
For the continuous part use \(F(T)q(T)^j\) with \(F\) killing a fixed finite set of algebraic orbits including all atomic zeros of \(q\).
For a rational regular selfadjoint with \(\log^+\) integrable but unbounded spectrum, direct use of Smith needs a replacement by compact approximants whose loss in the integral tests is small **uniformly** in the polynomial.
This would allow transfer from the full regular closure at a finite cost.
For an independent arbitrary torsion-free coefficient group, the missing sign at the growing companion dimensions remains a genuine obstacle.
Tests should distinguish exact transfer of signs from transfer of finiteness alone.

## A different route covering complex laws

In the search for the complex extension I found the existing local [Orloski and Talebizadeh Sardari v2](../literature/pdf/OS23--arxiv-v2.pdf#page=3).
Theorem 1.2 extends the approximation by distinct orbits to compact conjugation-invariant probability measures satisfying all integer logarithm tests.
The coefficients of a polynomial in complex variables cannot in general be conjugated by the same number-field embedding as the variables in a product with its adjoint.
I will use the separate variables of [C1525](../claims/Yin_C_A1525_v1.md#removing-the-corner).

For the first-coordinate potential of [C1524](../claims/Yin_C_A1524_v1.md#integrating), the only step using the hypothesis on the comparison measure is the passage from lower bounds on \(L_p(u)\) to the same lower bound on \(\int u\,d\mu\).
Use all monic irreducible integer polynomials as tests.
At a fixed \(w\) the correction \(\log^\#|p(w)|\) at zero matters for at most one polynomial in a sequence with distinct orbits.
For the remaining polynomials the average \(\log|p(w)|/\deg p\) is the potential of the orbit, so its upper limit is bounded by the potential of the weak limit, by truncation from below.
All roots stay bounded, so the normalized potentials have a common upper bound even at infinity.
Reverse Fatou now gives the needed inequality.
The induction of C1524 uses each tuple of tests separately, with constants dependent on those tests.
For nonzero deficits use the mixture with a large circle and the upper bound at infinity.
For noncompact normal laws with integrable positive logarithm replace the tail by its mass on the unit circle.
The potential drops by at most the integral of \(\log(1+|z|)\) on that tail, uniformly at every evaluation point.

## Distinguishing actual coefficients, normality and ranks

For an integral square \(T\) over a group satisfying \(D\), apply [C1514 (1)](../claims/Yin_C_A1514_v1.md#statement) to the polynomial \(q(T)-zI\).
Its triangular sections are integral, so the circular intercept is nonnegative.
By factorization and logarithmic multiplicativity the intercept is exactly the integral of \(\log|q|\) **omitting its zeros** against the Brown law.
Remove finite sets of algebraic atoms by the preceding product trick.
The atom theorem of [C347 v7](../claims/Yin_C_A0347_v7.md#statement), [C469](../claims/Yin_C_A0469_v1.md#statement) and real conjugation then give the full integral tests on the remaining measure.
For a tensor product polynomial in independent integral matrices with coefficients over another group satisfying \(D\), separate the continuous and orbit choices in the Brown laws.
If the resulting square operator is injective, fixing any subset at atoms must leave full generic rank, by restriction to the product of the actual eigenspaces and the upper rank bound of [C1512](../claims/Yin_C_A1512_v1.md#statement).
Substitute the integral companion matrices in these atomic coordinates and treat the other coordinates by the complex atomless theorem.
Similarity is harmless on full logarithms.
For normal inputs any algebraic atom \(\lambda\) obeys \(\sigma(\bar\lambda)=\overline{\sigma\lambda}\) for every embedding of the pair, by applying rank invariance to the joint kernel of \(T-\lambda I,T^*-\bar\lambda I\).
This permits alternating powers with adjoints on those coordinates.
It should also allow an omitted-zero estimate at all ranks, with a cost from the leading coefficient for normal rational regular inputs.

## Arbitrary ranks on the algebraic orbits

The delegated argument of [D220](Yin_D_A0220.md) removes the restriction on the action of conjugation.
Write \(A(z)\) for the matrix polynomial after algebraic specialization and keep \(z\) for the continuous coordinates.
In a Galois field with conjugation \(c\), set \(B=A^\sharp(w)A(z)\) using independent variables \(w,z\).
For \(s\ge1\), the maximum scalar rank of \(B^s\) is the maximum \(r\) for \(A\), attained at \(w=\bar z\) above any maximizing \(z\).
All these maxima are invariant under the embeddings by the coefficient multiplication estimate [C1512 (3)](../claims/Yin_C_A1512_v1.md#statement) and [C469](../claims/Yin_C_A0469_v1.md#statement).
At an embedding \(\gamma\), the two factors are \((A_{c\gamma c})^\sharp(w)\) and \(A_\gamma(z)\).
Their ranks agree with that of the product power at almost every independent continuous tuple by C1512.
The equal-rank product estimate [C1523 (2)](../claims/Yin_C_A1523_v1.md#products-of-equal-rank) thus survives at every embedding without the condition \(\gamma c=c\gamma\).

If \(I\) clears the coefficients of \(A\) in its number field \(K\), use the balanced lattice multiplier \(u_s\in I^s\) from [C475](../claims/Yin_C_A0475_v1.md#a-multiplier-balanced-at-the-embeddings) with equal side lengths.
Then \(u_sc(u_s)B^s\) has algebraic integer coefficients in the normal closure.
Restriction of scalars and [C2609](../claims/Yin_C_A2609_v1.md#statement) for the enlarged square polynomial give the lower bound with \(r\log[\mathcal O_K:I]/[K:\mathbb Q]\) per original orbit average after division by \(2s\).
No term counting the support from [C471](../claims/Yin_C_A0471_v1.md#statement) remains.
For \(\lambda\in K\) the denominator ideal has exactly the normalized logarithmic index \(\log a_\lambda/[\mathbb Q(\lambda):\mathbb Q]\), by applying the lattice limit of [C2294](../claims/Yin_C_A2294_v1.md#short-integral-maps-on-scalar-trajectories) to \(\mathcal O_K\) and computing the same growth by local principality.

## The remaining comparison in an independent tracial factor

The extension of [C1521 (1)](../claims/Yin_C_A1521_v1.md#statement) to unbounded commuting coordinates follows from the boundedness in measure of all diagonal compressions in [C1508](../claims/Yin_C_A1508_v1.md#passing-to-an-ideal).
A unitary polar correction for the normal substitution lives in the tensor product of the coefficient algebra and the diagonal algebra of the flag.
Approximate it by sums of coefficient operators times step projections on the same flag, in trace square norm.
Their commutators with each triangular error have diagonal tending to zero in measure, by the uniform bound in measure.
The resulting comparison controls the logarithms of the largest singular values up to the integral of the scalar ranks, even if the actual rank is larger.

For single substitutions without generalized eigenvectors beyond ordinary ones, the Brown projections for each atomic value are the corresponding eigenspace projections.
Split by finite sets of these values and use the upper rank bound of C1512 on each summand, with remaining variables unconstrained.
Take the limit to get rank equality.
For an injective substitution one only needs a nonzero common eigenspace of the prescribed atoms, obtained directly for independent tensor factors.
The maximum rank at every partial specialization must then be full, even if the given atoms have generalized chains.
These cases should transfer the entire omitted logarithm.
In the remaining case identify whether a fixed set of chain lengths or a uniform bound on the rank denominator can control the excess rank contribution.
