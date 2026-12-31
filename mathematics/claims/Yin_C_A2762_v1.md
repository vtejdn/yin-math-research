---
author: Yin
---

# A square sum of attainable logarithmic gains on finite columns

For A0006 v2 on S49 and S110, we use the depth in [C2761](Yin_C_A2761_v1.md#a-matrix-of-free-translations) as the independent parameter.
The quantities at each depth require just finite integral columns and group multiplication.
The contribution from a kernel is removed by a second finite column as in C1203.
The criterion works for all inputs without first deciding which ones are injective.

## Statement

### Integral tests

Let \(H\) be any discrete group, \(A\in M_k(\mathbb ZH)\), \(k\ge1\), and take an integer \(c\ge\max(1,\|A\|_{\ell^1})\), where the coefficient norm sums absolute values across all entries.
Use left convolution, regular probability trace summed over the matrix diagonals, denoted by \(\mathrm t\), and the logarithmic integral \(\mathcal P\) with zero omitted.
Use the group \(G=H*\mathbb F(a_1,\ldots,a_l)\) and the \(k\)-square matrix \(P\) of C2761 (1) with \(q=1\).
Thus \(l=2kh\) with \(h\) the least power of two at least \(k\), and the multipliers are signed permutations.
Use the tree rooted at the identity, with depth the number of moves \(g\mapsto a_b^{-1}v a_i g\), \(v\in H\), needed to reach a site, allowing \(a_0=1\).
The depth of a nonzero column is the maximal depth in its support.

For \(n\ge0\), take \(y,w\in(\mathbb ZG)^k\) with \(y\ne0\) of depth at most \(n\).
Use the Euclidean norms of the coefficient vectors.
Let \(g_n\) be the supremum of
\[
            \log^+\frac{c\|y\|_2}{
            (\|APy\|_2^2+c^2\|Py-A^*w\|_2^2)^{1/2}} .                \tag{1}
\]
It suffices to take \(w\) supported on the right \(H\)-cosets meeting the support of \(Py\).
For injective \(A\) one may instead omit the second summand of the denominator and use only \(y\).

### Equivalent bounds

Each denominator in (1) is nonzero and \(g_n\le C(k,c)(n+1)\).
With effective comparison factors depending only on \(k,c\) we have
\[
  \boxed{\quad
       1+\operatorname{rk}(A)\log c-\mathcal P_H(A)
                 \ \asymp\ 1+\sum_{n\ge0}\frac{g_n^2}{(n+1)^2}
                 \ \asymp\ 1+\sum_{j\ge0}\frac{g_{2^j}^2}{2^j} .
  \quad}                                                               \tag{2}
\]
The two sums allow infinity.
They give both the individual and uniform tests of A0006, on any group or family, with the original complexity convention.
For uniform comparisons at a given size and coefficient bound, \(c\) is that common bound increased to one when necessary.
The free product is torsion-free when \(H\) is.
For the last sum it suffices to bound finite sums choosing one pair \(y,w\) independently at each selected depth.
One may replace each value in (1) by the largest positive integer \(b\) for which the displayed ratio exceeds \(2^b\), or zero if none.
Each comparison in this last test uses only integer arithmetic and finitely many group word tests.

In particular, for a single matrix, gains at least \(c_1\sqrt n\) with a fixed \(c_1>0\) at arbitrarily large depths imply \(\mathcal P_H(A)=-\infty\).
Unbounded ratios \(g_n/\sqrt{n+1}\) across a family of fixed complexity imply failure of its uniform bound.
We do not claim necessity of these single-depth conditions.

## Argument

### Recovering the quadratic form

Put \(\pi=\pi_{\ker A}\), \(X=(A^*A/c^2+\pi)^{1/2}\).
Its action is the identity on the kernel and \(|A|/c\) on the orthogonal complement.
It is an injective contraction and
\[
           -\mathrm t\log X=\operatorname{rk}(A)\log c-\mathcal P_H(A).
                                                                         \tag{3}
\]
As in C1203 (9) and C2559, for fixed \(y\) the infimum of \(\|Py-A^*w\|_2^2\) over all Hilbert columns \(w\) equals \(\|\pi Py\|_2^2\), by the orthogonal complement of the closed range of \(A^*\).
The same projection acts on \(G\) by decomposition on right cosets.
It suffices to approximate on the finitely many output cosets meeting \(\operatorname{supp}(Py)\), since \(A^*\) acts separately there.
On each such coset the approximating vector can be taken finitely supported by boundedness.

All the operations preserve the real spaces.
For the quotient \(\|XP y\|_2/\|y\|_2\) the infimum on finite columns of depth at most \(n\) is the same over the reals and the complex numbers by comparing the two components.
Any strict comparison can be retained after rational approximation of both real columns on their supports and clearing one common denominator.
If some coordinates are lost, discard unused cosets of \(w\), which can only decrease the error.
It follows that
\[
             g_n=\sup_{\substack{0\ne y\ \mathrm{finite}\\
                                \mathrm{depth}(y)\le n}}
                     \log^+(\|y\|_2/\|XP y\|_2).                       \tag{4}
\]
The case of injective \(A\) uses \(\pi=0\).

### A linear bound at every depth

Let \([Z]_1\) denote the numerical coefficient at the identity of a bounded matrix over the group von Neumann algebra of \(H\).
We have
\[
                               [X^2]_1\ge c^{-2k} I_k .               \tag{5}
\]
Indeed \(B=[A^*A]_1\) is the numerical integral Gram matrix at the identity.
On \(\ker B\) the corresponding vectors supported at that site lie in \(\ker A\), so \([\pi]_1\) is the identity on this subspace.
On its complement the least nonzero eigenvalue of \(B\), when present, is at least \(c^{-2(k-1)}\).
The product of all nonzero eigenvalues is a positive integer by the characteristic polynomial and all are at most \(c^2\).
This gives (5) since \([\pi]_1\) is positive and preserves the decomposition.

Use \(U=[X^2]_1^{-1}X\) in C2761 (9).
Then \(UX=I+E\) with \([E]_1=0,\ \|U\|\le c^{2k}\) and \(\mathrm t(E^*E)\le k(c^{2k}+1)^2\).
The bounds on the reading \(D\), the scaling \(S\) and the error \(J\) in (9)–(10) there thus depend effectively only on \(k,c\).
There is no need for the error to be small here.
For \(y\) of depth at most \(n\), \(J^{n+1}S y=0\), so
\[
                    S y=\sum_{i=0}^n(-J)^i D U X P y .
\]
This proves the linear bound on \(g_n\) by (4), since \(S^{-1}\) is bounded by the fixed weights of C2761.
It also proves that the denominator in (1) is nonzero.

### Inverting the depth comparison

Let \(N(t)\) be the least depth for \(X\) from C2761.
By (4) it is the first \(n\) for which \(g_n>t\), when \(t>0\).
Thus
\[
 \begin{split}
 \int_0^\infty \min\{1,t/(1+N(t))\}\,dt
   &=\int_0^\infty \int_{\max(t,1+N(t))}^{\infty}t u^{-2}\,du\,dt\\
   &=\int_1^\infty \frac{\min\{u,g_{\lfloor u-1\rfloor}\}^2}{2u^2}\,du .
                                                                    \tag{6}
 \end{split}
\]
Indeed for \(u\ge1\) the condition \(1+N(t)\le u\) is \(g_{\lfloor u-1\rfloor}>t\).
The integrands are nonnegative.
On \(n+1\le u<n+2\) the last integrand is between one eighth and one half of \(\min\{1,g_n/(n+1)\}^2\).
The linear bound lets us remove the cap up to a factor depending only on \(k,c\).
Combining (6) and C2761 (3) with (3) here proves the first comparison of (2).
For the second use monotonicity of \(g_n\) on each dyadic interval of integers, bounding by the two endpoint values and using \(g_0\le g_1\).
All constants can be computed from the displayed bounds and C2761.

Since \(\operatorname{rk}(A)\le k\), the additive term involving \(c\) is bounded at fixed complexity.
Thus (2) has the claimed implications on each group and uniformly, with explicitness preserved.
There is no need to test torsion in a new class of groups, and the free product preserves torsion-freeness by cyclic reduction.
Finite sums on the right can use independent tests by the definition of the suprema.
Taking the strict binary reading changes each tested logarithm by at most \(\log 2\) after rescaling the reading by \(\log 2\).
This changes the square sum comparisons by at most constant factors and an additive constant by summability of \(2^{-j}\).
The comparison for \(b\) uses only squared integer coefficient norms.
For depth one can use the reduced free product expression for each label and its path in the tree, cancelling immediate retracings to obtain the unique path from the root.
Finally if \(g_n\ge c_1\sqrt n\) at arbitrarily large depths, the next dyadic depths have contributions bounded away from zero infinitely often.
The same comparison at a single depth in each test proves the uniform failure criterion.

## Current assessment

[Selected decision](#decision-reviewed-depth-gains)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T15:15 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equivalence (2) for every finite integral square, the full and dyadic sums, strict integer readings and sufficient growth rates for failure. |
| argument | [Argument](#argument) | Finite column realizations, uniform linear bound from the coefficient at the identity, change of integration order and monotonicity on dyadic blocks. |
| dependency | [C2761](Yin_C_A2761_v1.md#decision-reviewed-depth-test) | Tree, depth bound (3), parent reconstruction (9) and the two norm bounds (10). |
| support | [C1203](Yin_C_A1203_v1.md#decision-reviewed-integral-frames) | Finite auxiliary columns in the estimate (9), accounting for the kernel. |
| support | [C2559](Yin_C_A2559_v1.md#decision-reviewed-graph-energies) | Treatment of the zero spectral space in the integral column tests. |

### Decision reviewed-depth-gains

| Field | Value |
| --- | --- |
| date | 2026-12-31T15:19 |
| status | proved |
| reason | The independent review verifies the removal of the kernel, the uniform linear bound, both square sums, finite tests and sufficient failure conditions. I made the common coefficient bound used for uniform comparisons explicit, as in (2). |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equivalence (2) for every finite integral square, the full and dyadic sums, strict integer readings and sufficient growth rates for failure. |
| argument | [Argument](#argument) | Finite column realizations, uniform linear bound from the coefficient at the identity, change of integration order and monotonicity on dyadic blocks. |
| dependency | [C2761](Yin_C_A2761_v1.md#decision-reviewed-depth-test) | Tree, depth bound (3), parent reconstruction (9) and the two norm bounds (10). |
| support | [C1203](Yin_C_A1203_v1.md#decision-reviewed-integral-frames) | Finite auxiliary columns in the estimate (9), accounting for the kernel. |
| support | [C2559](Yin_C_A2559_v1.md#decision-reviewed-graph-energies) | Treatment of the zero spectral space in the integral column tests. |
| review | [R2748](../audits/reviews/Yin_R_A2748_v1.md#finding) | Independent verification of the full statement and argument at fixed size and common coefficient bound for the uniform assertions. |
