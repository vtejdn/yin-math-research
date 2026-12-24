---
author: Yin
---

# Independent review of the reduction to two inverse pairs

## Finding

At 2026-12-24T22:32 UTC I found the full [proposal](../../claims/Yin_C_A1788_v1.md#decision-initial) correct, including both inequalities in (1), the four exceptional markings and the subgroup restriction.
I reviewed it as a separate agent for Yin with no role in its development.
I read the fixed statement and argument through the initial decision, then checked the invoked prerequisites at their listed scopes.
I received no development discussion, author defense or prior finding on this proposal.

The infinite metabelian quotient supplies the eigencharacter in C1785, and the unit change retains a cocycle that can be normalized on either scored generator when both residues are nonzero.
C1785 handles odd order, zero residues, even \(d/g\) and the separate factorization at \(D=0\).
For the remaining nonexceptional triples, the two circulations of C1787 meet the hypotheses of C1786.
The adjoint exchanges and conjugates \(v,w\) and conjugates \(u,z\), while left translation by \(a^{-1}\) interchanges the coefficient rows.
Both changes preserve the relevant magnitudes.
For the last three exceptions, after fixing \(q(b)=L\), the desired \(r\) is zero modulo \(h=k\) and prime to \(g\), exactly as required for the multiplier.
At order six inversion covers the other sign.

The centered score bound for sizes divisible by \(g\) is attained only by the two centered intervals, of lengths \(L,d-L\).
When a double occurs, the empty slot differs from it by \(+L\) for \(F_0\) and \(-L\) for \(F_1\), so both assignments extend to matchings.
The equal-level comparison retains their union before taking any limit.
With the summed trace the induced identity has trace \(d\), and \(\log(1+y x)/\log y\) converges boundedly on the fixed spectral interval to \(1_{x>0}\) as \(y\to\infty\).
Hence \(d(1-\nu(T))\ge d-\nu(M)\).
Subtracting \(d\log y\) instead gives the ordinary logarithm comparison after halving, also for value \(-\infty\).
Embedding the induced entries in the larger group algebra preserves the trace law.
Only then do the row factors \(t_i\) and column factors \(t_j^{-1}\) turn \(t_i^{-1}x t_j\) back into \(x\).

The added intervals supply one changed row in each class, transferred from \(c-1\) to \(c\).
Thus the two last-row determinants share their first \(h-1\) rows.
Every full local matching extends using the same assignment elsewhere, so deleted entries cannot alter either determinant.
The double contributes \(Db\) up to sign, and the \(h-2\) singles contribute respectively \(h-2\) or zero additional powers of \(b\).
In the two classes with no double for the relevant assignment, the cycle has odd length, giving equal signs for the two directions.
The counts of first and second kinds there are \((t+1,t)\) and \((t,t+1)\), which give exactly \(\beta/\alpha\) and \(\delta/\gamma\) on reversing the chosen directions.
Each product has \(r\) factors of \(D\).
In the displayed order of the four triples the pairs \((L-r,d-L-r)\) are \((1,3),(1,5),(7,13),(1,11)\), confirming nonnegative exponents also after reversal.

For the \(uz\) choices at the doubles the first global permutation rotates \(d-r\) positions by \(L\), with sign \((-1)^{L(d-r-1)}=1\).
The second rotates \(d-L\) positions by \(r\), with sign \((-1)^{r(d-L-1)}=-1\).
The column grouping is unchanged and the two groupings of rows differ by one \(g\)-cycle on the changed rows.
Its sign is negative, so the two products of local determinant signs agree.

Since \(i\ne l\), each class offers an invertible monomial determinant.
The proposed column operation has pointwise determinant one and bounded inverse, and expansion in the last row gives both last coordinates with the same ordering of fixed rows.
The moving second kind retains its left \(a\).
After scaling the unknowns, row zero uses the product of second coefficients in order \(0,1,\ldots,g-1\), with sign \((-1)^{g-1}\).
The exceptional factor is at \(l=g/2-1\), placing \(b^{-1}(1+(\delta/\gamma)B)\) after exactly \(g/2\) copies of \(A\), including when \(g=2\).
The final left and right translations send the first pair to \(P^{-1},B^{-1}P^{-1}\) and the second to \(P,PB\), using \(A^{g/2}P^{-1}=b\).
Accounting for the scalar pivots gives precisely \(r\log|D|\) in (1), and invertibility preserves kernel dimension throughout.

The residue of \(A\) is \(-1\), so \(P,Q\) have residue \(d/2\), and \(B\ne1\) separates them.
Torsion-freeness leaves only inverse overlap, where full cancellation would force \(\beta\delta/(\alpha\gamma)=1\) despite \(uz\ne vw\).
A nonzero convolution has positive rank by faithfulness, giving the strict bounds.
Rewriting even words with representatives \(1,P\) gives \(QP^{-1},P^2,PQ\), all in the displayed \(J\), and every generator of \(J\) has zero residue.
Before combining terms, the labels of \(RP\) therefore generate this index-two subgroup.
Infinite abelianization of the finitely generated \(J\) gives a nonzero real character.
With distinct labels it separates at least two heights, one extreme having at most two terms.
That extreme, or the combined operator in the overlap case, has nonnegative logarithm for Gaussian integer coefficients by the monomial and binomial formulas.
Together with \(|D|\ge1\) and the rank comparison this proves both necessary conditions, unchanged under ambient inclusion.

I found no missing source input at the checked interfaces.
For multiplicativity I used C513 and the [recorded Haagerup–Schultz statement](../literature/HS07/Yin_U001.md#affiliated-logarithms) for bounded operators in a finite tracial algebra, with the matrix trace rescaled by its size.
I did not re-audit the original source proof or assess completion of a broader task.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1788_v1.md#statement) | All hypotheses, ordinary logarithm and nullity bounds, exceptions, coefficient and subgroup conclusions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1788_v1.md#argument) | Whole proof through the two inverse pairs and normalized subgroup, including all signs and the action order. |
| [Finding](#finding) | [C1785](../../claims/Yin_C_A1785_v1.md#decision-reviewed-cyclic-rows) | Character existence, changes of marking, first cases, score comparison, slot counts, cycle directions and extreme heights. |
| [Finding](#finding) | [C1786](../../claims/Yin_C_A1786_v1.md#decision-reviewed-half-turn) | Nonzero shifts, normalized cocycle and the logarithm bound for the exchanged pair. |
| [Finding](#finding) | [C1787](../../claims/Yin_C_A1787_v1.md#decision-reviewed-four-markings) | Applicable classification, simultaneous multipliers and the sharp centered score bound. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Ordinary multiplicativity and zero logarithm for bounded shears. |
| [Finding](#finding) | [C1491 v2](../../claims/Yin_C_A1491_v2.md#decision-reviewed-extreme-products) | Monomial and binomial logarithms in a torsion-free group. |
| [Finding](#finding) | [C1495](../../claims/Yin_C_A1495_v1.md#reduction-to-one-marking) | Existence of a finite abelian cover carrying a nonzero additive character. |
| [Finding](#finding) | [C1492](../../claims/Yin_C_A1492_v1.md#passing-to-a-cyclic-character) | Eigencharacter, unit multiples and the extension identity. |
| [Finding](#finding) | [C1492](../../claims/Yin_C_A1492_v1.md#realizing-prescribed-scores) | Induced entries and the summed trace on bounded spectral functions. |
| [Finding](#finding) | [C1493](../../claims/Yin_C_A1493_v1.md#retaining-the-union-of-the-optimal-matchings) | Row adjustments retaining precisely all optimal edges. |
| [Finding](#finding) | [C1418](../../claims/Yin_C_A1418_v1.md#keeping-only-terms-at-equal-levels) | Equal-level comparison for every positive parameter before taking either limit. |
