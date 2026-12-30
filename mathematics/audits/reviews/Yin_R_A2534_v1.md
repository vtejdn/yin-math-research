---
author: Yin
---
# Finite coefficient tests and the free pivot approximation criterion

## Finding

At 2026-12-30T14:12 UTC an isolated agent for Yin independently checked the entire [statement](../../claims/Yin_C_A2555_v1.md#statement) and [argument](../../claims/Yin_C_A2555_v1.md#argument) of C2555 v1.
The reviewer had no part in developing the proof and received the fixed mathematics, the specified dependencies, the original [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) and the applicable rules without prior review conclusions or development discussion.
I find the proof valid, including the uniform estimates, the distinction between the two kinds of tests and both directions of (5).
The example has torsion and the equivalence leaves the two torsion-free questions open.

### Length and finite support

In the block induction the squared loss for the nonidentity part is bounded by \(s\rho^2/(1-s\rho^2)\le1/16\).
The first-site trace kills every term containing just one such part, and \(2ab\le a^2+b^2\) suffices for the cubic term in the fourth moment.
In the free product the split by common prefix is exhaustive, including equal words and empty suffixes.
For a merger the position of the surviving syllable determines its factor and both suffixes.
Removing the identity coefficient is an orthogonal projection, and the block estimate bounds each middle product in \(L^2\) by \(\rho^{-2d}\) times the two input \(L^2\) norms.
For fixed prefix length each input occurs once in the sum of squares over prefix, suffix and factor.
The resulting bound and \(2(d+1)^3\le16^d\) for \(d\ge1\) give (3) by interpolation, with equality when \(d=0\).

The [dihedral factors of C1114](../../claims/Yin_C_A1114_v1.md#from-a-matrix-to-one-element) survive the embedding of its unconditional example.
Injectivity makes every two-coordinate compression of \(B_0\) positive definite, so the linear coefficient at \(t\) distinguishes its polynomial from every competitor, including zero.
There are only finitely many exceptional roots to avoid.
The invertible congruence preserves injectivity and zero determinant.
The two infinite cyclic factors preserve finite presentation and torsion.
Their bounded multiplier on the two circles is positive almost everywhere, preserving injectivity and logarithmic divergence.

For almost every \(b>0\) in the spectral law, Fourier slicing gives a Laurent polynomial with a common finite degree bound.
Evenness in the first angle and the positive interior density identify a polynomial on each interval in the proof.
The countable subcover removes the null-set issue for each \(b\), and the intervals starting at zero for different \(b\)'s force one polynomial.
In a quotient layer, projection onto a reduced factor sequence and then onto the finitely many used sites preserves the corresponding closed tensor spaces.
Each coordinate slice has finite support and lies in the required closed span.
Projection onto the finite-dimensional span of these slices fixes the tensor in each coordinate, proving the algebraic tensor assertion even with centering.
Permuting blocks and sites preserves these spaces.

For total degree \(d\), attaining cyclic length \(d\) rules out any lost syllable or cancellation.
The all-positive \(w\) output therefore identifies the monomial, and the same nonzero coefficients of the powers of \(B\) give the \(z\) output with ratio \(R^d\).
Duality in the whole group and in the identity layer after translation gives \(R^d\le M\) and \(\|F_q\|_1\le M\).
Thus \(L^{2d}\le M\) yields (4), also valid for constant and empty layers.

### Passing to the quotient

When applying [C2549's ordered test](../../claims/Yin_C_A2549_v1.md#testing-on-a-group-with-a-two-sided-order) to quotient layers, taking adjoints preserves the identity layer of the selfadjoint majorant.
Halving that layer retains the required real part, and the nonpositive layers form a semigroup.
The two-sided order therefore confines the update error to preceding layers through the norm limits.
The gain is at least \(A/(8D)\ge1/8\) and the overshoot is at most \(M^4\).
The resulting logarithm is bounded by \((4+9\log1025)M<67M\).
Free product normal form identifies the free extension with the stated permutation action, and the [Magnus argument](../../claims/Yin_C_A0568_v1.md#scope-of-the-action-hypothesis) gives the needed bi-order on the two-generator free group.

For general torsion-free \(Q\), the four label choices cost at most \(M^{16}\), their coefficients \(M^4\), and interpolation \(M^2\).
Thus the [difference count](../../claims/Yin_C_A2549_v1.md#a-large-subset-with-few-differences) starts with energy at least \(2n^3/k\).
The subset of size at least \(n/(2k)\) has difference set at most \(L'\) times its size.
The subsequent extraction retains a fraction \(1/(2L')\) before the coset loss, with symmetric covering centres containing the identity in the cube of the approximate group.
Torsion-freeness kills the finite normal subgroup, and the nilpotent subgroup and its conjugates admit the indicated bi-order.
Translation preserves layer masses and restriction to the subgroup preimage cannot increase trace norm, so the ordered test applies with the original \(M\).
Substituting \(k\le3M^{22}\) gives the stated \(400M\) bound apart from the covering exponential, and \((1+\log M)^r\le r^r M\) gives (1).
The [row and column tests](../../claims/Yin_C_A2549_v1.md#matrix-entries-and-the-source-of-the-quantitative-bound) bound each active dimension by \(M^2\) under the summed trace, giving (2) with the extra factor \(M\) per coefficient.

### Tests and quantifiers

The [free basis](../../claims/Yin_C_A1693_v1.md#statement) and bounded inverses of all proper leading compressions keep the pivot operations and their polynomial approximations inside the indicated algebra.
Only finite outputs meeting the coefficient conditions enter (1) or (2).
The [operator norm limit](../../claims/Yin_C_A2021_v1.md#statement) gives zero limiting roots for both normalizations of the divergent input.
Diagonal restriction instead takes coefficient powers.
The bound on \(R\) separates all three lists, so rational interpolation vanishing at zero isolates \(t\).
The extreme coefficients exclude both \(B\) and \(t\) from the one-site algebra.
The subgroup sum has trace norm one and support \(2^j\), giving the stated violations and the zero-multiplier example once \(j\log2\ge2C\).

For (5), the free extension of a torsion-free group remains torsion-free, so [C2549 (1)](../../claims/Yin_C_A2549_v1.md#statement) leaves at least \(\log 2/(2C)\) in trace norm after subtracting the allowed error.
Hence \(\|P_n\|\ge e^{-an}\log 2/(2C)\) on the unbounded set.
For the example with torsion the same lower estimate follows from (1) whenever \(Y_n\) lies in the generated algebra, contradicting the zero limiting roots even after adjoining the independent tensor copies.
The full limit in C2021 gives \(L_0\le a\) separately for each input.
Conversely the summed rank is \(mn\), so both entropy terms in [C1695 (2)](../../claims/Yin_C_A1695_v1.md#statement) vanish and all \(mn\) pivots are injective contractions.
Multiplicativity gives \(-\tau\log|P_n|=nL_0\).
The polar isometry is unitary by finiteness.
The spectral mass below \(e^{-bn}\) is at most \(L_0/b\), so the truncated inverse gives error at most \(2L_0/b\) and norm at most \(2e^{bn}\), including \(L_0=0\).
The prescribed \(b\) works at every \(n\), also with a common upper bound replacing \(L_0\).
The normalization \(L_0=2m\log D-2\mathcal P_{G_0}(A)\) and C2021's injective reduction preserve the separate individual and bounded-complexity quantifiers.

### Sources and limits

I found the direct source support sufficient.
[Gupta v2, Corollary 1.2(1)](../../literature/pdf/Gup26.pdf#page=2) gives the required left-coset bound \(2^{u^{23\,120\,000}}\) for the global group with \(K=129(L')^{10}\).
The precise product formula is [HS07, Proposition 2.5, (2.13)](../../literature/pdf/HS07--author.pdf#page=7).
Bounded operators have integrable positive logarithm, and the injective operators here have no kernel contribution even when their determinant vanishes.
[Haagerup, Lemma 1.4](../literature/DR97/Yin_U005.md#haagerup-inequality-accepted-for-the-analytic-chain) supplies the free-group precedent through [C2228](../../claims/Yin_C_A2228_v1.md#the-scale-and-logarithm-comparisons).
The block merger estimate is proved locally.
I checked these statements and their uses, taking the specified project results as inputs at their cited scopes without re-auditing source proofs or the transitive proof chains of the inputs.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2555 v1 statement](../../claims/Yin_C_A2555_v1.md#statement) | Entire statement, all group and coefficient hypotheses, constants, consequences and limits. |
| [Finding](#finding) | [C2555 v1 argument](../../claims/Yin_C_A2555_v1.md#argument) | Whole proof, direct dependency applications and both directions of (5) with individual and uniform quantifiers. |
