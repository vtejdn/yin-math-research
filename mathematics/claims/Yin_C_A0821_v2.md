---
author: Yin
---

# Detecting a rank denominator on subgroups with finite abelianization

The [rank comparison of C814](Yin_C_A0814_v1.md#statement) uses **integer** ranks on the subgroups that admit no cyclic quotient onto \(\mathbb Z\).
For [A0005](../tasks/Yin_T_A0005_v1.md#contract) we must allow a denominator.
We adjoin a free factor containing a finite group of the prescribed order and work in a corner of its normal closure.
The resulting coefficient ring is a division ring and the group indexing the new crossed product is still the **original group**.
The [greatest rank on a coproduct](Yin_C_A0820_v1.md#statement) keeps comparisons with arbitrary Sylvester ranks through this construction.

## Statement

Let \(G\) be a discrete group, \(L\) a positive integer and \(r\) the regular rank on \(\mathbb CG\).
Use left convolution and the sum of the group traces on the matrix diagonal.
Write \(\mathcal F(G)\) for the finitely generated subgroups with finite abelianization.
Assume that for every \(P\in\mathcal F(G)\),
\[
                       r(\mathbb CP\text{ matrices})\subseteq L^{-1}\mathbb Z .
                                                                                \tag{1}
\]
There is no torsion-free assumption.

1. All finite matrices over \(\mathbb CG\) have rank in \(L^{-1}\mathbb Z\).
   If \(s\) is any normalized Sylvester rank on \(\mathbb CG\) with \(s\ge r\) and the same restriction as \(r\) on every \(\mathbb CP\), \(P\in\mathcal F(G)\), then \(s=r\).
   The comparison concerns all finite rectangular matrices.
2. In the [denominator convention of C399](Yin_C_A0399_v4.md#rings-rank-groups-and-filtrations), with \(d=\infty\) for a rank group of unbounded denominator or containing irrational values,
   \[
                     d(G)=\operatorname{lcm}_{P\in\mathcal F(G)} d(P).            \tag{2}
   \]
   The right side is infinite if there is no finite common multiple.
   For bounded torsion it is enough to test A0005 on the subgroups in \(\mathcal F(G)\), even allowing the common denominator \(\ell(G)\) on those subgroups.
   In particular, every violation on a given \(G\) gives a violation by a matrix on such a subgroup **inside \(G\)** even with this larger allowed denominator.
3. Under (1), for each \(X\) and \(\varepsilon>0\) there are finitely many matrices \(Y_j\), each over one of the indicated subgroups, and \(\eta>0\) such that
   \[
      s\ge r,\qquad s(X)\ge r(X)+\varepsilon
               \quad\Longrightarrow\quad
                     s(Y_j)\ge r(Y_j)+\eta\quad\text{for some }j .              \tag{3}
   \]
   Consequently the two sequence comparisons of [C811](Yin_C_A0811_v1.md#statement) for complex coefficients, allowing all marked groups or the tracial approximations there, pass to \(G\) from all the \(P\)'s.
   For either comparison and a fixed marking in \(G\), a positive upper rank jump gives a positive upper jump on a fixed word tuple in such a subgroup.
   For marked groups the subgroups on the substituted tuple also have finite abelianization eventually.
   No lattice assumption on the approximants is needed.

The conclusion about a denominator is separate from deciding whether the finite-abelianization subgroups satisfy A0005.
The theorem concerns the complex group algebra.

## Argument

### Adjoining a free factor and comparing the two ranks

For part 1 we can assume that \(G\) is finitely generated.
Both conclusions can be checked one matrix at a time on a finitely generated subgroup by restriction and the right coset decomposition.
In particular the groups used in the cyclic comparison below are countable.

For \(L>1\) take \(B=C_L*C_L*C_L\) with cyclic factors of order \(L\).
For \(L=1\) take \(B=1\).
Put
\[
                     W=G*B,\qquad N=\ker(W\longrightarrow G),
\]
where the map kills \(B\) and fixes \(G\).
Thus \(W=N\rtimes G\).
The kernel \(N\) is the free product of copies \(B_x=x B x^{-1}\) indexed by \(x\in G\), with \(G\) acting by left translation of this index.
Indeed the semidirect product built from such an abstract family maps to \(W\) by those conjugates.
The reverse map takes \(G\) identically and \(B\) to the copy at 1.
They are inverse on all generators.

Write \(r_W\) for the regular complex rank.
For the denominator assertion alone set \(s=r\).
Otherwise use the given \(s\) from part 1.
By [C820](Yin_C_A0820_v1.md#statement) extend \(s\) and the regular rank of \(B\) to their greatest extension \(s_W\) on \(\mathbb CW\).
Monotonicity and the analytic specialization give
\[
                                 s_W\ge r_W .                                   \tag{4}
\]
On each \(N\rtimes P\), \(P\in\mathcal F(G)\), these ranks agree and lie in \(L^{-1}\mathbb Z\).
To see this, use
\[
                 N\rtimes P\ \cong\ P*\underset{x\in P\backslash G}{*} B_x      \tag{5}
\]
with a chosen representative for each orbit.
In the reverse map, the copy at \(p x\) goes to \(p B_x p^{-1}\), well defined because the action on indices is free.
The two maps are again inverse on generators.
On the factors in (5) the ranks agree by hypothesis and conjugation invariance.
The lower rank restricts to the regular rank by right coset decomposition, and this is the greatest extension from those factors by C820.
Together with (4) this proves equality.
The regular rank of \(C_L\) is in \(L^{-1}\mathbb Z\) by the ordinary matrix representation on \(L\) points, so the lattice conclusion follows by C820 and (1).
In particular both conclusions hold on \(N\), taking \(P=1\).

### The coefficient ring and its corner

Let \(D\) be the division closure of \(\mathbb CN\) in its [faithfully ranked affiliated algebra](../audits/literature/JZLA20/Yin_U001.md#rank-and-closures).
It is stable under adjoints since the generators are and taking adjoints preserves units and their inverses.
All ranks on matrices over \(D\) are in \(L^{-1}\mathbb Z\) by the [fraction calculation of C814](Yin_C_A0814_v1.md#realizing-full-matrices-by-units).
In particular, a formula using actual scalar inverses has a bordered matrix over the original ring whose rank exceeds the expression rank by the size of an invertible square pivot.
This uses only ordinary algebraic inversions in the affiliated algebra.

For \(L>1\) let \(e\) average the first cyclic group in the identity copy of \(B\), and otherwise put \(e=1\).
It has trace \(1/L\).
Every nonzero element of \(E=eDe\) has rank \(1/L\), so is invertible in the affiliated corner by faithfulness and regularity.
Adding \(1-e\) before inversion and cutting back shows that \(E\) is a division ring.

For \(L>1\) all nonidentity conjugacy classes in \(N\) are infinite.
In a reduced word on the cyclic factors choose a factor different from the first and last.
Conjugate by reduced words of increasing lengths ending in this chosen factor.
The resulting reduced lengths are unbounded.
Thus the group von Neumann algebra is a factor, since the Fourier coefficients of a central element are square summable and constant on conjugacy classes.
The [corner construction of C779](Yin_C_A0779_v1.md#trace-and-the-minimal-corner) applies to \(D\).
For clarity, from any nonzero remaining projection \(p\in D\) choose \(g\in N\) with \(a=pge\ne0\), using that the join of the translates of \(e\) is central and nonzero.
Then \(b=(a^*a)^{-1}a^*\), using the inverse in \(E\), satisfies \(ba=e\) and \(ab\) is a projection of trace \(1/L\) under \(p\).
Start with \(a_1=b_1=e\) and subtract these projections successively.
Including the trivial case, we get
\[
              b_i a_j=\delta_{ij}e,\qquad \sum_{i=1}^L a_i b_i=1,\qquad
                              D\simeq M_L(E),                                   \tag{6}
\]
where the matrix entries of \(x\) are \(b_i x a_j\).
The formulas in (6) work over every larger ring containing \(D\).
Under any rank giving \(e\) value \(1/L\), the rank of the entrywise block expansion of a matrix is its original rank, since the two matrices factor through each other by (6).
With the corner rank normalized to one, the expanded matrix therefore has \(L\) times the original rank.

Inside the affiliated algebra of \(W\) take the ring
\[
                    T=\sum_{g\in G} Dg,\qquad T_H=\sum_{g\in H} Dg
                                                   \quad(H\le G)
\]
of finite sums.
These sums are direct.
Indeed conjugation normalizes \(D\), and finitely many affiliated coefficients \(d_g\) can be made bounded on the left by the same injective multiplier \((1+\sum_g d_g d_g^*)^{-1/2}\) in the group von Neumann algebra of \(N\).
The resulting terms have disjoint Fourier supports in \(Ng\), as in [C513](Yin_C_A0513_v1.md#division-by-the-height-variable-after-cancelling-the-constant).

For each \(g\) choose a unit \(c_g\in D\) conjugating \(geg^{-1}\) to \(e\).
Indeed the two idempotents in \(M_L(E)\) have rank one over \(E\), by (6), the trace calculation and elimination over the division ring.
They are conjugate by matching bases of images and kernels.
Take \(c_1=1\).
Then \(w_g=c_g g\) commutes with \(e\), and \(u_g=e w_g\) is a homogeneous unit of the corner with inverse \(e w_g^{-1}\).
It follows that
\[
                              eTe=E*G,\qquad eT_H e=E*H                         \tag{7}
\]
are crossed products.
Each homogeneous term in the corner is an \(E\)-multiple of \(u_g\), and the products of these units give the required twisting units in \(E\).
No action of \(G\) on \(E\) by an untwisted homomorphism is needed.


### Extending the comparison

Realize \(s_W\) in a faithfully ranked ring \(U\) in which square matrices of full rank are units, by [C814](Yin_C_A0814_v1.md#realizing-full-matrices-by-units).
The image of \(\mathbb CW\) is faithful by (4).
The inclusion of \(\mathbb CN\) into \(U\) extends to a rank preserving map from \(D\).
Indeed at each scalar inversion in a formula for an element of \(D\), the argument has full rank and so is invertible in \(U\) as well.
For the induction on inversions, all matrices in the previous expressions have equal ranks by the bordered matrix calculation over \(\mathbb CN\), starting from the equality on \(N\).
One more inversion preserves this since one can include the bordered matrix of the inverted expression as a new full pivot.
Equal formulas have difference of rank zero and so have equal values in \(U\).
Conjugating by \(g\in G\) commutes with this extension by applying conjugation throughout a formula.
Thus (7) and the direct sum description give a map \(T\to U\) by evaluating finite sums of the products \(d_g g\).

Write \(r_T,s_T\) for the ranks from the affiliated algebra and \(U\).
Every matrix over \(T_H\) is assembled by sums and products from \(\mathbb C(N\rtimes H)\) and the formulas above for \(D\).
It has a common bordered matrix over \(\mathbb C(N\rtimes H)\) with the same full pivot in both evaluations.
Here addition uses a block diagonal pivot and multiplication uses a triangular one as in C814.
Consequently
\[
              r_T\le s_T,\qquad
              r_T|_{T_P}=s_T|_{T_P}\ \text{with values in }L^{-1}\mathbb Z
                                        \quad(P\in\mathcal F(G)).              \tag{8}
\]
Use \(r_0=L r_T\) and \(s_0=L s_T\) on matrices over \(eTe\).
These are normalized Sylvester ranks, since the corner unit has value \(1/L\) in both original ranks.
They agree and take integer values on every \(E*P\).

### Cyclic comparison after taking the corner

For a finitely generated subgroup \(H\le G\) with infinite abelianization choose an epimorphism \(\chi:H\to\mathbb Z\) by the [structure theorem](../literature/pdf/Hun74.pdf#page=102).
Write \(K=\ker\chi\) and extend \(\chi\) to \(N\rtimes H\) by zero on \(N\).
For a fixed group-ring matrix \(Y\) and a lift \(t\in H\) of one, let \(J\) be the subgroup generated by \(t\) and the supports of the entries of \(Y\).
This is a finitely generated indicable group with cyclic quotient by \(J\cap(N\rtimes K)\).
By [JZLA20, Proposition 3.11](../audits/literature/JZLA20/Yin_U001.md#hughes-free), its regular rank is the natural extension over this kernel.
Writing a term of degree \(j\) as its coefficient times \(t^j\) uses a coefficient from the kernel, and conjugation by \(t\) preserves that kernel.
Thus \(Y\) and every finite matrix in its truncation formula have unchanged ranks when computed in \(N\rtimes H\) and \(N\rtimes K\), respectively, by right coset decomposition.
This proves the natural extension formula on \(N\rtimes H\) although that group need not be finitely generated.
The right multiplication convention there gives the same ranks as left convolution by the adjoint and entrywise involution argument in [C815](Yin_C_A0815_v1.md#finitely-many-comparisons-on-words).

For precision, give \(T_H((z))\), with \(z\) central, the rank of [C814, (4)](Yin_C_A0814_v1.md#a-laurent-series-realization) using \(r_T\).
That construction of a series rank needs only the rank axioms.
The homomorphism
\[
             \sum_h d_h h\ \longmapsto\ \sum_h d_h h z^{\chi(h)}
\]
preserves rank on the group ring by the natural extension just cited.
Indeed for a polynomial in a lift \(t\in H\) of one, multiplying block row \(i\) of the series truncation by \(t^i\) and column \(j\) by \(t^{-j}\) gives the natural extension truncation in C814 (3).
Multiplication by a power of the lift handles Laurent polynomials.
The homomorphism fixes \(D\), so the bordered matrices from (8) show that it preserves rank on all of \(T_H\).

Restrict to the corner and multiply ranks by \(L\).
For \(X=\sum_{j=0}^d C_j u_t^j\) with matrix coefficients in \(E*K\), we obtain
\[
          r_0(X)=\lim_{n\to\infty}\frac1n
             r_0\big((C_{j-i}u_t^{j-i})_{0\le i,j<n}\big),
\]
with omitted coefficients zero.
Left multiplication on block rows by \(u_t^i\) and right multiplication on block columns by \(u_t^{-j}\) give the blocks \(\operatorname{Ad}_{u_t}^i(C_{j-i})\).
Thus \(r_0\) has the required cyclic extension property over the division ring \(E\).

By [C814](Yin_C_A0814_v1.md#decision-reviewed-rank-comparison) and (8), \(r_0=s_0\) everywhere and both are integer-valued.
Expanding matrices by (6) and undoing the normalization proves equality and the lattice conclusion on \(\mathbb CW\), hence on \(\mathbb CG\).
This proves part 1.

### Denominators and finite witnesses

For a positive integer \(L\), containment of \(\Lambda(G)\) in \(L^{-1}\mathbb Z\) is equivalent to \(d(G)\) being finite and dividing \(L\), since \(\Lambda(G)\) contains 1.
Part 1 and restriction to subgroups show that the possible \(L\)'s are exactly the common multiples in (2).
In the finite case this also gives \(\Lambda(G)=\sum_{P\in\mathcal F(G)}\Lambda(P)\) by the elementary greatest common divisor identity in \(d(G)^{-1}\mathbb Z\).
For A0005 take \(L=\ell(G)\), the least common multiple of the finite subgroup orders.
Then \(\ell(P)\mid L\), so even a failure with the larger allowed denominator violates the asserted lattice for \(P\).

For (3) take the compact space of normalized Sylvester ranks on \(\mathbb CG\) as in [C814](Yin_C_A0814_v1.md#finite-tests).
On its closed subset specified by the two inequalities on the left in (3), some subgroup matrix has a strict increase at every point by part 1.
The open sets where one increase exceeds \(1/m\) for a positive integer \(m\) thus admit a finite subcover.
Use the smallest selected tolerance, or any positive one for the empty subset.

Apply (3) on the subgroup generated by the limiting tuple.
Represent the finitely many matrices there on fixed word tuples generating the corresponding subgroups.
If the original positive jump persists along a subsequence, take a cluster rank on all matrices of the free group on the given letters, using compactness again.
The [moment bounds and relator condition of C811](Yin_C_A0811_v1.md#the-two-sequence-comparisons) imply that this rank dominates the limiting regular rank and assigns zero to every true relator difference.
It therefore descends to the marked subgroup since the ideal generated by those differences has rank zero, as in [C815](Yin_C_A0815_v1.md#finitely-many-comparisons-on-words).
Choose \(\varepsilon\) below the jump and take the subsequence above that tolerance.
Then (3) gives a strict increase on one fixed substituted matrix at the cluster rank, hence a positive upper jump on that tuple.
Substitution preserves both approximation conditions, and in a marked group sequence finitely many true relators whose exponent vectors span the full rational space persist eventually.
They force finite abelianization on the substituted tuple.
This proves part 3.

## Current assessment

[Selected decision](#decision-reviewed-common-denominator)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-16T18:54 |
| status | open |
| reason | The comparison with the finite-support reduction for each cyclic quotient, and all conclusions, await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All parts for arbitrary positive integer denominators over the complex numbers. |
| argument | [Argument](#argument) | The two ranks on the free product, the coefficient ring, the corner, the cyclic property, descent and compactness. |
| dependency | [C820](Yin_C_A0820_v1.md#decision-reviewed-coproduct-ranks) | Greatest extensions, monotonicity, the regular complex rank on free products and common lattices. |
| dependency | [C814](Yin_C_A0814_v1.md#decision-reviewed-rank-comparison) | Full pivots, series and comparison on a crossed product, compactness. |
| dependency | [C779](Yin_C_A0779_v1.md#decision-reviewed-corner-transfer) | The construction using a minimal corner in a factor. |
| dependency | [JZLA20](../audits/literature/JZLA20/Yin_U001.md#rank-and-closures) | Affiliated rank, regularity and [Proposition 3.11](../audits/literature/JZLA20/Yin_U001.md#hughes-free) applied to a finitely generated indicable subgroup for each matrix. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Clearing affiliated coefficients to use disjoint Fourier supports. |
| dependency | [Hun74](../literature/pdf/Hun74.pdf#page=102) | Theorem II.2.1 for the cyclic quotient. |
| dependency | [C399 v4](Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) | Rank group and denominator conventions. |
| dependency | [C815](Yin_C_A0815_v1.md#decision-reviewed-word-tuples) | Rank conventions, descent through a marking and the exponent-vector test. |
| dependency | [C811](Yin_C_A0811_v1.md#decision-reviewed-stabilizer-jumps) | The two sequence hypotheses, moment bounds and word substitutions. |

### Decision reviewed-common-denominator

| Field | Value |
| --- | --- |
| date | 2026-12-16T18:59 |
| status | proved |
| reason | The additional free factor gives a full system of equivalent minimal projections. The cyclic calculation on the corner uses just one finitely generated subgroup for each group-ring matrix and all its truncations. The resulting comparison gives the exact denominator formula and finite witnesses. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All parts for arbitrary positive integer denominators over the complex numbers. |
| argument | [Argument](#argument) | The two ranks on the free product, the coefficient ring, the corner, the cyclic property, descent and compactness. |
| dependency | [C820](Yin_C_A0820_v1.md#decision-reviewed-coproduct-ranks) | Greatest extensions, monotonicity, the regular complex rank on free products and common lattices. |
| dependency | [C814](Yin_C_A0814_v1.md#decision-reviewed-rank-comparison) | Full pivots, series and comparison on a crossed product, compactness. |
| dependency | [C779](Yin_C_A0779_v1.md#decision-reviewed-corner-transfer) | The construction using a minimal corner in a factor. |
| dependency | [JZLA20](../audits/literature/JZLA20/Yin_U001.md#rank-and-closures) | Affiliated rank, regularity and [Proposition 3.11](../audits/literature/JZLA20/Yin_U001.md#hughes-free) applied to a finitely generated indicable subgroup for each matrix. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Clearing affiliated coefficients to use disjoint Fourier supports. |
| dependency | [Hun74](../literature/pdf/Hun74.pdf#page=102) | Theorem II.2.1 for the cyclic quotient. |
| dependency | [C399 v4](Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) | Rank group and denominator conventions. |
| dependency | [C815](Yin_C_A0815_v1.md#decision-reviewed-word-tuples) | Rank conventions, descent through a marking and the exponent-vector test. |
| dependency | [C811](Yin_C_A0811_v1.md#decision-reviewed-stabilizer-jumps) | The two sequence hypotheses, moment bounds and word substitutions. |
| review | [R775](../audits/reviews/Yin_R_A0775_v1.md#finding) | All three conclusions, both free products, comparison and cyclic calculation on the corner, the finite-support step and the compactness argument. |
