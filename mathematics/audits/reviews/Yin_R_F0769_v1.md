---
author: Yin
---

# Independent review of the bounds for overlapping site spaces

## Finding

On 2026-12-27T14:23 UTC a separate Codex reviewer for Yin checked the whole statement and argument of [Yin_C_F0765_v1](../../claims/Yin_C_F0765_v1.md#statement) as submitted in the [14:20 decision](../../claims/Yin_C_F0765_v1.md#decision-overlapping-sites-candidate).
The reviewer had no part in development and received the fixed candidate, its scoped inputs and the applicable rules without prior findings or development discussion.

**Verdict.** The proof establishes (47), its stated support and row estimates, and (48) with its logarithmic consequences.
I found no mathematical gap or unresolved source dependency in this scope.
The result gives finite-dimensional bounds for use in Axis B.
Any application must still supply the nonzero triple sums and the exact equations with independent differentials on the chosen evaluation set.
The bounds alone give neither a probabilistic response estimate nor convergence of Brown measures.

### Dimension loss and the minimum

Let \(D_0\) be the initial sum of the row dimensions and \(D\) the final sum.
Each projection has kernel \(V_i\cap E\) on the current \(V_i\), even when that space is oblique to \(E\).
Successive removed spaces are mutually orthogonal, so the composite projection is the orthogonal projection onto the final complement.
If its dimension is \(d\), summing the losses gives \(L(n-d)\le D_0-D\).
In particular \(d>0\) for \(n>0\), and termination leaves the strict inequality on every nonzero subspace of the complement.

On any escaping sequence with bounded objective from above, pass to a convergent subsequence of ordered unitary eigenbases.
The minors chosen on the limit stay bounded away from zero for all finitely many nonempty bases simultaneously.
For each \(k\), the columns selected above \(k\) form a basis for the column space of the last \(d-k\) columns.
Their number is the dimension of the projection of the surviving row space onto the last \(d-k\) limiting eigendirections.
Rank-nullity then gives exactly the intersection dimension for the number selected at or below \(k\).
This identifies the coefficients \(C_k\) in the Cauchy–Binet lower bound, including \(C_d=D-Ld<0\).
The sign of each logarithmic gap after summation by parts is positive.
Bounded objective would force \(x_d\) into a compact subinterval of \((0,\infty)\) by the term \(x_d+C_d\log x_d\), and would bound every ratio \(x_{k+1}/x_k\).
This contradicts escape, including for \(d=1\) when no ratios occur.
The continuous objective therefore attains a minimum in the positive cone.

The derivative of the \(i\)-th nonempty compression term in direction \(H\) is \(\operatorname{Tr}((B_iXB_i^*)^{-1}B_iHB_i^*)\).
The Hermitian trace pairing is nondegenerate, and conjugating the stationarity equation by \(X^{1/2}\) gives \(\sum_iP_i=LI-X\) on the complement.
Here \(B_iX^{1/2}\) has full row rank, so its Gram inverse gives precisely the projection onto its adjoint range.
Zero extension and scalar normalization preserve the asserted ranges of the original transformed rows.
Thus \(0<X\le LI\) there, and the total trace loss is \((n-d)+D/L\le D_0/L\), which suffices for (47) even when some spaces vanish.

### Measurability and source use

For input projections \(Q_i\) onto the adjoint ranges, the output projection is onto \(\operatorname{ran}(RQ_i)\).
Along a converging sequence of feasible contractions one can pass to simultaneous limits \(P_i'\) of the output projections.
The identity \(P_i'RQ_i=RQ_i\) gives \(P_i\le P_i'\), preserving the upper bound on the sum and on each rank.
Hence the feasible fiber is compact and remains so after imposing rank upper bounds.
Successively minimizing integer ranks therefore leaves a compact fiber, as does each real coordinate minimum.
Projection equations, range inclusions and rank conditions are expressible over the reals by using real and imaginary parts.
The successive minima and preimages of open boxes are first-order definable, giving a Borel choice.

I checked the cited [real quantifier convention](../../claims/Yin_C_F0583_v1.md#convention) against the [recorded statement of Coste, Theorem 2.6](../literature/Cos00/readme.md#ordered-real-field), October 2002 text, printed p. 28.
That statement allows real parameters and suffices for the finite formulas here.
I used this established input at its recorded scope without re-auditing its proof.
The other steps use direct finite-dimensional identities and estimates.

### Support bounds and restriction of the domain

Tracing \(P_i\sum_l P_l\) bounds the sum of squared Hilbert–Schmidt norms by \(sL\), and each conflict contributes more than \(\delta^2\).
The loss from all cross terms on a nonempty separated set is at most \((|S|-1)\delta\sum_i\|u_i\|^2\).
Each exceptional diagonal entry costs more than \(1/2\) of trace.
For a nonzero triple sum, Cauchy–Schwarz against the three projected inputs and the preceding lower bound give the factor two in the normalized estimate.
Disjointness lets each site be counted at most once even when different triples conflict.

If \(q\) singular values meet the threshold, the squared norms give \(M\le 2Lq+M/2\).
Intersection with the restricted domain costs at most its codimension by the variational characterization of singular values.
For the remaining \(m'>0\) directions, write the left isometry as \(AB\) with \(B\) the square row submatrix maximizing the absolute determinant.
Row replacement bounds every entry of \(A\) by one in modulus, so \(\|Bv\|\ge\|v\|/\sqrt{Mm'}\).
On the corresponding right singular subspace the selected matrix equals \(B\) times the selected diagonal of singular values.
Extending the input back to the full restricted domain adds a positive semidefinite term to the row Gram matrix, preserving the bound.
Undoing normalization multiplies the lower bound by at least the minimum selected row length.

### Exact equations and the interpolation count

In a nontrivial scalar linear relation among the ambient polynomials \(p_\alpha F^\gamma\), let \(h\) be the least \(|\gamma|\) with a nonzero coefficient.
At any evaluation point the degree-\(h\) Taylor term contains only these exponents, with the multipliers replaced by their values.
The differential map onto \(\mathbb C^m\) is surjective there, so all degree-\(h\) monomials in its components are independent.
For each exponent vector the same constant linear combination of the multipliers must therefore vanish on the whole evaluation set.
Independence of the restrictions rules this out.
This uses a common list of equations and the ambient complex differentials, including when conjugate coordinates agree with their intended values only on the evaluation set.
The product degrees increase by at most \(Jd_a\) in group \(a\), and the number of exponents is \(\binom{m+J}{m}\).
This proves (48), including \(m=0\) or \(J=0\), with the empty evaluation set immediate.

For \(N_0>0\) the main logarithmic numerator is bounded by \(N_0\log L_0+N_0\log(Cn/N_0)\) for a fixed sufficiently large \(C\).
The denominator contributes at least \(m\log L_0-m\log(m/n)\) when \(m>0\).
The two remainders are \(O(n)\) uniformly in \(L_0\) under the stated degree and size bounds, with zero counts handled by continuity.
For \(t n\) additional variables, \(t=O(\lambda)\), the cost divided by \(n\) is at most \(t\log(e(1+C_{L_0}/t))\), tending to zero after \(L_0\) is fixed.
A fixed number of variables with polynomial degrees adds only \(O_{L_0}(\log n)\).
These are the groups in the cited interpolation comparison.
The count deducts \(m\) from the coefficient of \(\log L_0\) under the joint differential hypothesis, regardless of the conditioning of the derivatives.
The cited table argument supplies context and no probability conclusion is used here.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0765_v1.md#statement) | Both finite-dimensional conclusions with the hypotheses in their respective sections. |
| [Finding](#finding) | [Common contraction](../../claims/Yin_C_F0765_v1.md#argument) | Dimension loss, coercivity, stationarity, trace and projection bounds, and measurable selection in (47). |
| [Finding](#finding) | [Small supports](../../claims/Yin_C_F0765_v1.md#supports) | Conflicts, separation, exceptional sites, normalized disjoint triples, domain restriction and row selection. |
| [Finding](#finding) | [Exact equations](../../claims/Yin_C_F0765_v1.md#jacobian) | Taylor independence, multigroup count (48), conjugate variables and uniform logarithmic costs. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular evaluation setting only. |
| [Finding](#finding) | [Real formulas](../../claims/Yin_C_F0583_v1.md#convention) | Quantifier elimination for the measurable choice only. |
| [Finding](#finding) | [Table comparison](../../claims/Yin_C_F0696_v1.md#interpolation) | Interpolation variable groups and parameter order only. |
