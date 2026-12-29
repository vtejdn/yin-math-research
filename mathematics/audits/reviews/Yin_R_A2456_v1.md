---
author: Yin
---

# Fixed group supports at all prime-power precisions

## Finding

At 2026-12-29T23:47 UTC I independently reviewed the whole statement and argument of [C2484 v1, initial decision](../../claims/Yin_C_A2484_v1.md#decision-initial) for Yin.
I was an isolated agent with no role in developing the proof.
I received the fixed proposal and checked its cited inputs at their uses, without development discussions, author defenses or prior findings.
The argument establishes (1)–(2) with the stated order of quantifiers.

At \(V_u\) two distinct points on a common line have distinct first coordinates, so their \(y\)-difference divided by their \(t\)-difference determines \(\alpha_v\), and then the intercepts are forced.
This excludes four-cycles.
In a six-cycle adjacent lines must have different \(v\)'s because each direction partitions the points.
The three nonzero first-coordinate differences would give a dependence among the three Vandermonde columns, impossible even in characteristic two.
At \(W_v\) the same test uses \(x\) and \(u\).
The legs at \(O\) determine the point and both directions, so this link is simple bipartite.
The connected finite complex with all edge generators and the stated integral face weights therefore meets C787 (2), including its convention of imposing no tree relations.
This supplies torsion-freeness and the infinite central generator.

Distinct residues give unit differences in \(R\), also after adjoining the truncated variables.
The interpolation error in (6) is divisible by a monic polynomial of degree \(qm\) and has smaller degree, forcing it to vanish even over this ring.
On a line the lifted intercepts are constant, so a single polynomial of degree at most \(10(sm-1)\le qm-2\) accounts for all evaluations of the product.
This gives the required zero matrix sum.
On the marked grid, both sides of (8) have rank \(s^5m^5\).
Modulo \(p\), first-variable interpolation leaves four polynomial variables over \(k[T]/(T^m)\).
Translating by \(T\alpha_u\) preserves the separate degree bounds and has inverse translation by \(-T\alpha_u\) before the four remaining interpolations.
Thus the determinant lifts to a unit.
The complementary monomial pairing is perfect and multiplication by \(d_t^{-1}\) preserves perfection.
These checks include \(m=1\) and require no factorial inverses.

For a fixed point, the constant error in each shifted coordinate lies in \(pR\) and depends only on the corresponding direction.
Every term of its full displacement raised to \(3m\) contains either \(p^m\), \(T^m\) or the \(m\)-th power of that coordinate's variable.
In the expansion of \(g_x\) and \(f_y\), the coefficients at \(\widehat x,\widehat y\) are independent of both directions.
Consequently the \(X\)-coefficient uses only the row direction and the \(Y\)-coefficient only the column direction.
For each of the \((3m)^4\) pairs, the final scalar is the dot product of the coefficients of \(l\) with the reversed coefficients of \(r/d_t\) in the \(m\)-term basis of \(\mathcal B\).
This checks the simultaneous factorization across all blocks, giving width \(81q^5m^5\) over \(R\) after summing over points.

With \(\delta={\bf1}_{u=v}{\bf1}_{z\in S^5}\), (4) gives \(\lambda^{-1}\rho=\zeta^\delta\xi\).
Subtracting the zero line sums thus gives exactly (9).
The left multiplier is
\[
 -E_u^{-1}\operatorname{diag}_{z\in S^5}
       (J_t^{-1}\xi_{i(z),u,u}^{-1})(E_u^{\mathsf T})^{-1}.
\]
It leaves \(1-\zeta\) by centrality and introduces only an inverse diagonal line label before each original left label.
Even counting all \(q^4\) intercept pairs per \(u\), the left set has size at most \(q\cdot q^4\cdot q^5\) and the right set at most \(q^6\).
Both lists of words are fixed before \(m\).
The regular representation of the free rank-\(e\) coefficient algebra multiplies both dimensions by \(e\) and leaves these lists unchanged.
All scalar operations and word lists are effective, and \(s\ge q/40\) gives the claimed ratio bound as \(e\) increases at fixed \(p\).
The bit count is the worst-case storage for a residue among \(p^m\) possibilities.

The cited inputs suffice at the stated scope.
C642 keeps the widths fixed for sufficiently large primes, with the fixed target in its enlarged group.
C2176 gives exponential support growth for its specified fixed right factor since its weighted count is bounded by the support size.
Neither comparison is used in the proof.
I found no missing substantive source at these interfaces and did not re-audit the underlying inputs or their literature.
This finding covers no subsequent rank test, fixed integral matrix or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2484_v1.md#statement) | All parameters, fixed group and supports, precision, dimensions, product and effectivity. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2484_v1.md#argument) | Whole proof including link tests, interpolation, simultaneous factorization, normalization and restriction of scalars. |
| [Finding](#finding) | [C787](../../claims/Yin_C_A0787_v1.md#a-central-element-for-prescribed-triangular-relations) | Presentation, face weights and link conditions for the torsion-free central extension. |
| [Finding](#finding) | [C642](../../claims/Yin_C_A0642_v1.md#statement) | Comparison only with the fixed widths at increasing precision. |
| [Finding](#finding) | [C2176](../../claims/Yin_C_A2176_v1.md#products-of-cyclic-subgroups) | Comparison only with the support bound for the specified fixed right factor. |
