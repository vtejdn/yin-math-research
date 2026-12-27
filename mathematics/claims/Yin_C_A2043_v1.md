---
author: Yin
---

# A uniform logarithmic bound from a sparse subsequence after one multiplier

A fixed commuting injective multiplier can remove a growing number of labels from powers, as in [C2040](Yin_C_A2040_v1.md#a-multiplier-that-hides-linearly-many-terms).
For integral input the logarithmic loss in that test is at most \(k(b-1)\log\|X\|\) when \(X\) is injective.
Here \(b\) only counts the labels along the selected subsequence of products.
There is no dependence on the multiplier, the gaps, the period in the expansion or the group.

I obtained the estimate for Yin on 27 December 2026 UTC for [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions).
The key is to retain the original number of labels when passing to an invariant rational space.
Keeping every label of an expansion could give a much larger space.

## Statement

Let \(G\) be any discrete group and \(X\in M_k(\mathbb ZG)\).
Use left convolution, regular trace summed on matrix diagonals, Brown measure of mass \(k\) and singular logarithm \(\mathcal P_G\) omitting zero.
Write \(M=\max(1,\|X\|)\) using the operator norm.
For an injective \(A\in M_{l,k}(\mathbb CG)\) and positive integer \(b\), suppose
\[
            |\operatorname{supp}AX^{n_j}|\le b,\qquad
                        1\le n_1<n_2<\cdots .                         \tag{1}
\]
Count the distinct group labels in the entire collected matrix.
Assume either of the following.

* \(l=k\) and \(A\) commutes with \(X\).
* For some \(p>0,\ r\ge0\), infinitely many selected exponents lie in \(r+p\mathbb N\) and for all sufficiently large \(n\)
  \[
                 \operatorname{supp} AX^{r+pn}
                         \subseteq\bigcup_i g_i^n S_i                \tag{2}
  \]
  with a fixed finite list of \(g_i\in G\) and finite subsets \(S_i\subset G\).
  The multiplier need not commute in this case.

Then the kernels of the powers stabilize.
Write \(h\) for the eventual rank of the powers.
The Brown mass of \(X\) at zero is \(k-h\).
There are at most \(kb\) positive Brown radii, all in \([M^{1-kb},M]\).
In fact for some integers \(d\ge1,\ h\le m\le kb\) there is a nonsingular integer matrix \(Q\) of size \(m\) such that the radial measure of \(X^d\) off zero is dominated by the counting measure of the moduli of the eigenvalues of \(Q\), with algebraic multiplicity.
All these moduli are at most \(M^d\).
Allow an empty matrix of determinant one.

Writing \(\mu_X\) for the Brown measure, one has
\[
     \int_{z\ne0}\log|z|\,d\mu_X(z)
          \ \ge\ \frac{\log|\det Q|}{d}-(m-h)\log M
          \ \ge\ -(kb-h)\log M .                                    \tag{3}
\]
If \(\ker X=\ker X^2\), the same lower bounds hold for \(\mathcal P_G(X)\).
In particular
\[
        \boxed{\quad X\ \text{injective}\quad\Longrightarrow\quad
                    \mathcal P_G(X)\ge -k(b-1)\log M .\quad}          \tag{4}
\]
One may replace \(M\) by \(\max(1,\|X\|_{\ell^1})\) in these lower bounds.

## Argument

The first alternative gives the second by [C2040 (2)](Yin_C_A2040_v1.md#statement), choosing a residue containing infinitely many of the selected exponents.
In (2) one can assume that different directions never have equal powers at a common positive exponent.
Indeed for each pair having such an equality take one exponent witnessing it and refine the progression using a common multiple.
Keep a residue containing infinitely many selected times, absorb the fixed shifts into the finite sets and merge the equal directions.

For any fixed finite enlargements of the \(S_i\), the moving sets are now pairwise disjoint for all sufficiently large \(n\).
Two coincidences \(g_i^n s=g_j^n t\) at different times with the same \(s,t\) would give equal positive powers.
Thus we have on a tail
\[
            AX^{r+pn}=\sum_i g_i^n C_i(n),\qquad
            C_i(n+1)=g_i^{-1} C_i(n)X^p,\qquad
            \operatorname{supp} C_i(n)\subseteq S_i .                \tag{5}
\]
For the middle identity compare successive terms using the enlarged fixed sets containing both \(S_i\operatorname{supp} X^p\) and \(g_i S_i\).
Pass to an infinite subset of selected times on which the supports are fixed sets \(B_i\subseteq S_i\).
By disjointness,
\[
                              \sum_i |B_i|\le b .                     \tag{6}
\]

### Keeping only the selected labels

Here is the elementary recurrence fact we use.
For an invertible linear transformation \(T\) on a finite-dimensional rational vector space, one can choose \(q\ge1\) depending only on \(T\) such that for any complex vector \(v\) in the complexification and rational linear coordinate \(\ell\), infinitely many zeros of \(\ell T^{a+qn}v\) at nonnegative integers \(n\) force vanishing for all \(n\ge0\).
The starting exponent \(a\) can be any nonnegative integer.

Choose a rational basis and an odd prime \(P\) avoiding the denominators of \(T,T^{-1}\).
Reduction modulo \(P\) is invertible, so some positive power satisfies \(T^q=I+P U\), where \(U\) has entries in the ring of rationals with denominators prime to \(P\).
By expanding the finitely many coordinates of \(T^a v\) in a rational basis of their span in \(\mathbb C\), it suffices to treat rational vectors.
Clear denominators so that the initial vector and functional are integral, absorbing \(T^a\) into the vector.
For each nonnegative integer \(N\) form the polynomial
\[
             F_N(x)=\sum_{j=0}^N P^j\binom{x}{j}\ell U^j v .
\]
It gives the required values at every integer \(0\le n\le N\).
Every coefficient of the \(j\)-th summand has \(P\)-adic order at least \(j-\sum_{l\ge1}\lfloor j/P^l\rfloor\ge j/2\), by counting factors in \(j!\).

If some value is nonzero of order \(c\), take \(N\) larger than its index and \(2c+2\).
The least coefficient order \(w\) of \(F_N\) is at most \(c\).
For all larger \(N\) this order and the largest degree \(e\) attaining it are unchanged, since the newly added terms have higher order.
If there are infinitely many zeros, enlarge \(N\) to include \(e+1\) distinct zeros.
The polynomial \(P^{-w}F_N\) has coefficients integral at \(P\) and reduces to a nonzero polynomial of degree \(e\).
It is divisible over the rationals by the monic product of the \(e+1\) linear factors for these zeros.
Division by this monic polynomial preserves integrality at \(P\), so reduction gives the same divisibility even if the roots coincide after reduction.
This is impossible by degree.
This proves the recurrence fact without any assumption on gaps.

For each \(i\) use the integer linear map
\[
                        T_i w=g_i^{-1}wX^p
\]
on finite rows of length \(k\).
In the rational space of rows on \(S_i\), intersect the constraints that the iterates \(T_i^j w\), \(j\ge0\), all stay on \(S_i\).
This gives a rational invariant subspace defined by finitely many of the constraints, by finite dimension.
Its complexification is the space with the same constraints on complex rows.
Pass to the stable image of \(T_i\) there, still rational, where it is invertible.
By (5) all rows of \(C_i(n)\) lie in this complexified stable image for all sufficiently large \(n\).

Apply the recurrence fact simultaneously to the direct sum of these invertible maps.
Take a common sufficiently late start and choose a residue of the resulting step \(q\) containing infinitely many of the times in (6).
Every coordinate outside \(B_i\) of each of the corresponding rows vanishes infinitely often there.
Consequently, for some \(a\) beyond the common start,
\[
                     \operatorname{supp} C_i(a+qj)\subseteq B_i
                                    \qquad(j\ge0)
\]
for every \(i\).
Intersect the constraints again, this time for \(T_i^q\) on \(B_i\) inside the previous rational stable image.
The resulting rational subspace \(W_i\) is invariant under \(T_i^q\) and this restriction is invertible by injectivity and finite dimension.
It contains the rows of \(C_i(a)\) after complexification.
Put \(m_i=\dim_{\mathbb Q}W_i\), so \(m=\sum_i m_i\le kb\) by (6).

### The integral matrix and the missing mass

The lattice of integral rows in \(W_i\) spans it by clearing denominators in a rational basis.
This lattice is free abelian of rank \(m_i\), being a subgroup of a finite-rank free abelian group, and \(T_i^q\) preserves it since \(X\) is integral.
Write \(D_i\) for the matrix of a lattice basis stacked as rows, \(D\) for the stack over \(i\), and \(d=pq\).
Thus for nonsingular integer matrices \(Q_i\),
\[
             D_i X^d=g_i^q Q_i D_i,\qquad
             D X^d=Z D,\qquad Z=\bigoplus_i g_i^q Q_i ,
                     \qquad Q=\bigoplus_i Q_i .                       \tag{7}
\]
Every eigenvalue of \(Q_i\) has modulus at most \(M^d\), by the norm of \(T_i^q\) on the row Hilbert space.
Indeed the adjoint of the transformed row is obtained by left multiplication by \((X^*)^d\) and right translation by \(g_i^q\) from the adjoint of the row.
The squared Hilbert norm is the sum of the squared coefficient norms, equivalently the sum of the tracial squares of the entries.
The transformation in a column convention is transposed relative to (7), with the same eigenvalues.

Every vector killed by some power of \(X\) lies in \(\ker D\) by (7) and invertibility of \(Z\).
Conversely if \(D\xi=0\) then \(C_i(a)\xi=0\) for every \(i\), hence \(X^{r+pa}\xi=0\) by (5) and injectivity of \(A\).
This proves stabilization with stable kernel \(\ker D\), also for an empty stack.
The initial support of \(D\) thus has trace \(h\) and the complementary invariant kernel carries a nilpotent restriction.

Use [C1504](Yin_C_A1504_v1.md#statement) on the rectangular intertwiner (7).
The Brown measure of the compression of \(X^d\) to the initial support equals that of the compression of \(Z\) to the final support and is dominated by the Brown measure of \(Z\).
Triangularizing each numerical matrix \(Q_i\) by a constant unitary exhibits the latter measure radially as exactly the counting measure of the eigenvalue moduli, since the diagonal blocks are scalars times unitaries.
Here and for the nilpotent kernel use [Brown additivity and the power formula](../audits/literature/HS07/Yin_U002.md#hs07-u002) with the inherited corner traces.
There is no zero mass on the initial compression.
Thus the missing positive radial mass relative to \(Z\) is \(m-h\).
It contributes at most \(d(m-h)\log M\) to the logarithm, while the full contribution on \(Z\) is \(\log|\det Q|\ge0\).
Dividing by \(d\) proves (3).
Every eigenvalue modulus of \(Q\) is at least \(M^{-d(m-1)}\) if \(m>0\), by the same determinant and the upper bounds for the other eigenvalues.
This gives the claimed radius bound.

When \(\ker X=\ker X^2\), the restriction to the kernel is zero and the complementary compression \(Y\) has exactly the positive-radius Brown part.
On the initial space \(X^*X\) dominates \(Y^*Y\).
Hence \(\mathcal P_G(X)\) dominates the integral in (3) by the regularized logarithm comparison in [C2040 (4)](Yin_C_A2040_v1.md#the-positive-brown-radii), with equality for injective \(X\).
Finally \(\|X\|\le\|X\|_{\ell^1}\) follows by decomposing into scalar multiples of matrix units times translations.

In (4) even for a fixed \(b\) greater than one the estimate allows a negative logarithm.
The lost mass need not be zero in this construction.
No sparse multiplier has been produced for an arbitrary integral matrix.

## Current assessment

[Selected decision](#decision-reviewed-uniform-multiplier-bound)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-27T07:01 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both hypotheses, the uniform estimates (3) and (4), the integral matrix, stabilization, the radius bounds and domination with multiplicities. |
| argument | [Argument](#argument) | Progression of the original sparsity, proof by reduction of polynomials modulo a prime, rational invariant spaces, integral lattices, and the missing Brown mass. |
| dependency | [C2040](Yin_C_A2040_v1.md#decision-reviewed-commuting-multiplier) | The commuting case of the expansion and the logarithm comparison when the first two kernels agree. |
| dependency | [C1504](Yin_C_A1504_v1.md#decision-reviewed-affiliated-similarity) | Brown measure equality and domination for the two support compressions of a rectangular intertwiner. |
| dependency | [HS07 U002](../audits/literature/HS07/Yin_U002.md#hs07-u002) | Brown powers, logarithmic potential and triangular additivity for invariant corners. |

### Decision reviewed-uniform-multiplier-bound

| Field | Value |
| --- | --- |
| date | 2026-12-27T07:06 |
| status | proved |
| reason | I accept the proof after independent review. The common step for the scalar recurrences preserves the original label bound, so the discarded radial mass gives the uniform estimate. R2010 records the Skolem–Mahler–Lech attribution for the recurrence argument proved here. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both hypotheses, the uniform estimates (3) and (4), the integral matrix, stabilization, the radius bounds and domination with multiplicities. |
| argument | [Argument](#argument) | Progression of the original sparsity, proof by reduction of polynomials modulo a prime, rational invariant spaces, integral lattices, and the missing Brown mass. |
| dependency | [C2040](Yin_C_A2040_v1.md#decision-reviewed-commuting-multiplier) | The commuting case of the expansion and the logarithm comparison when the first two kernels agree. |
| dependency | [C1504](Yin_C_A1504_v1.md#decision-reviewed-affiliated-similarity) | Brown measure equality and domination for the two support compressions of a rectangular intertwiner. |
| dependency | [HS07 U002](../audits/literature/HS07/Yin_U002.md#hs07-u002) | Brown powers, logarithmic potential and triangular additivity for invariant corners. |
| review | [R2010](../audits/reviews/Yin_R_A2010_v1.md#finding) | Independent verification of both alternatives, the recurrence proof, the integral comparison and all estimates. |
