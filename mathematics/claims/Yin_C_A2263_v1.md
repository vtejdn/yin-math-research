---
author: Yin
---

# Rank estimates from finitely many orders of amalgamated freeness

I obtained this result for Yin on 29 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route) and [S3](../strategies/Yin_S_A0003.md#route).
It addresses the rank part of the local tests in [C2261](Yin_C_A2261_v1.md#decision-reviewed-free-restrictions) for [A0004](../tasks/Yin_T_A0004_v2.md#contract) and torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract).
The bound uses no spectral tail hypotheses, integrality, norm bounds uniform in the data or finite dimension of the base.

## Statement

Let \(M_1,\ldots,M_m\), \(m\ge2\), be unital von Neumann subalgebras of a finite von Neumann algebra \(M\) with faithful normal trace \(\mathrm t\) of mass \(n\in(0,\infty)\).
Let \(B\) be a common unital von Neumann subalgebra and \(E\) the trace-preserving expectation onto \(B\).
Suppose we also have trace-preserving normal copies of these algebras in a finite tracial von Neumann algebra \(\widehat M\) in which they agree on \(B\) and are free over \(B\).
Use hats for this comparison and the same trace convention on both sides.
Assume in \(M\) that
\[
  E(a_1\cdots a_j)=0\quad
  (1\le j\le 2L,\quad a_k\in M_{i_k},\quad E(a_k)=0,\quad i_k\ne i_{k+1})         \tag{1}
\]
with \(L\ge1\) integral.

Take a stack \(Z\) of measurements \(X_i\) with \(A_i=X_i^*X_i\in M_i\).
Only bounded positive Grams are needed, since we can take their square roots.
Matrix algebras with summed traces are allowed throughout.
Write \(\nu\) for the trace of the kernel projection of \(Z\), \(\hat p\) for the kernel projection of \(\widehat Z\), \(\hat\nu=\mathrm t(\hat p)\) and \(W=s(\widehat E(\hat p))\) for the support of its expectation.
Then
\[
      0\le \nu-\hat\nu\le
      \frac{\mathrm t(1-W)+(m-1)\mathrm t(W)}{L+1}.                     \tag{2}
\]
In particular the bound is \(n/(L+1)\) for two algebras, and also for any number of algebras when the free stack is injective.
For two algebras it bounds the excess trace of the meet of **any** two projections over their free value.
The order in \(L\) is sharp.

Consider also \(K\) variables and finitely many homogeneous linear constraints, each row over some one \(M_i\), with no restriction on the number of rows.
Project the solution space to a fixed list of coordinates and take closure.
For two algebras the absolute difference of dimensions between the two models is at most \(Kn/(L+1)\).
This applies to the ranks of any fixed matrix expressions built from entries in the individual algebras by sums, products, adjoints, block matrices and Moore–Penrose inverses in the affiliated rings.
Here \(K\) counts all coordinates in a linear description including witnesses.
There is no uniform bound required on the coefficients or on any of the inverses.

Specifically take two infinite order group elements \(g,h\) admitting no freely nontrivial relation of at most \(2L\) powers of the two, including arbitrary exponents.
For a matrix
\[
        P=\sum_\lambda B_\lambda w_\lambda,\qquad
        B_\lambda\in M_{b,a}(\mathbb C)
\]
where \(w_\lambda\) uses \(k_\lambda\) such powers, let \(r_F\) be the regular rank on the free pair and \(r_G\) that on \(g,h\).
Then
\[
       0\le r_F(P)-r_G(P)\le
       \frac{a+b+\sum_\lambda \operatorname{rank}(B_\lambda)(k_\lambda-1)_+}{L+1}.       \tag{3}
\]
One may replace each power by any bounded measurable function of its own generator, using Haar measure, with the same estimate.
Thus for the pairs of C2261 one may use \(L=\lfloor m_j/8\rfloor\) once positive, even with complex coefficients varying with \(j\).

## Argument

### Influence of a kernel on the first layers

First assume \(\hat\nu=0\).
For \(s>0\) choose
\[
  C=\widehat E\big((\textstyle\sum_i\hat A_i+s1)^{-1}\big)^{-1},\qquad
  s1\le H_i\le C,\quad H_i\in B,\qquad
  E((A_i+H_i)^{-1})=C^{-1},\quad \sum_i H_i=(m-1)C+s1
\]
by [C1613 (4)](Yin_C_A1613_v1.md#the-easy-direction-and-the-common-metric) in the free model.
The individual expectations agree by trace preservation.
Put
\[
  R_i=C^{-1/2}(A_i+H_i)C^{-1/2},\qquad
  D_i=C^{-1/2}H_i C^{-1/2},\qquad d=s C^{-1}.
\]
Thus \(0\le D_i\le1,\ E(R_i^{-1})=1,\ \sum_i(1-D_i)=1-d\).
By the spectral theorem \(\mathrm t(d)\to\hat\nu=0\) as \(s\downarrow0\).
All inverses above are bounded for each fixed \(s>0\).

In \(L^2(M,\mathrm t)\) let \(Y_w\) be the closed span of products of centered elements with alternating index word \(w\) of length at most \(L\), and \(Y_\varnothing=L^2(B)\).
These are \(B\)-bimodules and are pairwise orthogonal.
Indeed in the inner product cancel equal initial indices by splitting the middle product into its expectation and centered part.
The centered term vanishes by (1), and the expectation can be absorbed in the neighboring factors.
Different remaining initial indices or just one word empty give zero by (1).
The same reasoning works against a base element at the empty word.

For \(|w|<L\) and \(i\) different from its first index, with all \(i\) allowed at the empty word, \(Y_w\oplus Y_{iw}\) reduces the left action of \(M_i\).
On \(Y_w\) multiplication by a centered element of \(M_i\) goes into \(Y_{iw}\).
On \(Y_{iw}\) split the product of the first two factors as above.
In particular the compression of any element of \(M_i\) to \(Y_w\) acts by its expectation.

Let \(P\) be the kernel projection of the actual stack \(Z C^{-1/2}\).
The invertible change of variables preserves its nullity by polar decomposition, so \(\mathrm t(P)=\nu\).
Write \(z_w\) for the orthogonal projection of the vector \(P\) onto \(Y_w\).
As \((R_i-D_i)P=0\), reduction gives \((R_i-D_i)(z_w+z_{iw})=0\).
Use Cauchy–Schwarz on the pairing of \(R_i^{-1/2}z_w\) and \(R_i^{1/2}(z_w+z_{iw})\).
The first vector has norm \(\|z_w\|_2\) by compression and the pairing is \(\|z_w\|_2^2\).
Consequently
\[
    \|z_w\|_2^2\le
       \|R_i^{1/2}(z_w+z_{iw})\|_2^2
       =\|D_i^{1/2}z_w\|_2^2+\|D_i^{1/2}z_{iw}\|_2^2 .               \tag{4}
\]
The two terms are orthogonal after applying \(D_i^{1/2}\) because it belongs to \(B\).

Set
\[
  F_0=\|z_\varnothing\|_2^2,\qquad
  F_j=\sum_{|w|=j}\|D_{w_1}^{1/2}z_w\|_2^2 \quad(1\le j\le L).
\]
Summing (4) over the possible new first indices gives
\[
        F_{j+1}\ge F_j-\sum_{|w|=j}\|d^{1/2}z_w\|_2^2.
\]
At a nonempty word the sum of \(1-D_i\) over allowed indices is \(D_{w_1}-d\).
At the empty word it is \(1-d\).
All error terms together are bounded by \(\|d^{1/2}P\|_2^2=\mathrm t(dP)\le\mathrm t(d)\), since the projections onto the layers commute with \(d^{1/2}\).
Finally \(F_0\ge\nu^2/n\) by pairing with \(1\), and
\[
       \nu=\|P\|_2^2\ge\sum_{j=0}^L F_j
             \ge (L+1)(\nu^2/n-\mathrm t(d)).
\]
Letting \(s\) tend to zero proves the injective case.

### Splitting at the free kernel

Put \(Q_i=s(W A_i W)\) and let \(U_i\) be the range projection of \(X_iW\).
We use \(X_i=A_i^{1/2}\) here.
Then \(\mathrm t(U_i)=\mathrm t(Q_i)\).
In the free model \(\hat p\le W\) by faithfulness, and
\[
            \hat\nu=\mathrm t(W)-\sum_i\mathrm t(Q_i).                \tag{5}
\]
For \(m=2\) this is [C7 v13 (4)](Yin_C_A0007_v13.md#two-rows-on-the-support-of-their-common-kernel), whose [free projection assertion](Yin_C_A0007_v13.md#free-vertex-projections-with-a-common-kernel-of-full-expected-support) applies over the present base.
For more summands group the first \(m-1\) into one algebra and retain the last.
These algebras are free over \(B\) by expanding centered products in the first algebra in reduced words and then using separate normality.
Apply the two-row identity with the stack of the first \(m-1\) rows and the last row.
On \(W\) the common kernel of the first \(m-1\) rows contains \(\hat p\), so its expected support is all of \(W\) in the corner.
Thus by induction the restricted stack of those rows has rank \(\sum_{i<m}\mathrm t(Q_i)\), proving (5).
Throughout, a corner by a base projection preserves the expectations by restriction and preserves freeness or (1), since centered corner elements are centered in the original algebra.
To work with a rectangular restriction to a corner take its Gram there.
Zero corners contribute nothing.

In either model use the decomposition \(W,1-W\) on the input and \(\bigoplus_i U_i,\bigoplus_i(1-U_i)\) on the output, with hats as appropriate.
The stack is upper triangular in these blocks.
Its rank is at least the sum of the diagonal ranks and at most \(\sum_i\mathrm t(Q_i)+\mathrm t(1-W)\).
Indeed projecting the closed range onto the second output block has kernel containing the closed range of the first diagonal block and has dense image in the closed range of the second.
Polar decomposition gives the lower bound.
The intersection of the closed range with the first block has dimension at most the dimension of that block, and the second diagonal rank is at most its input dimension.
This gives the upper bound by the same polar decomposition.
In the free case the upper bound is attained by (5), and the first diagonal already has rank \(\mathrm t(W)-\hat\nu=\sum_i\mathrm t(Q_i)\).
Thus the second diagonal is injective there, and in the actual model its deficiency is at most \(\mathrm t(1-W)/(L+1)\) by the injective case applied to the rows \((1-U_i)X_i(1-W)\).

On the first diagonal the rank equals \(\mathrm t(\bigvee_i Q_i)\) by the common kernel formula for projections.
Its deficit from \(\sum_i\mathrm t(Q_i)\) is precisely the dimension of the space of tuples
\[
       z_i\in\operatorname{ran} Q_i,\qquad \sum_i z_i=0
\]
by polar decomposition of the summation map.
Eliminate the last variable.
This gives a stack on \(m-1\) copies of the \(W\)-corner with rows \((W-Q_i)z_i\) for \(i<m\) and \((W-Q_m)\sum_{i<m}z_i\).
The graph identification with the tuples is bounded with bounded inverse.
The stack is injective in the free model by (5), so its nullity is at most \((m-1)\mathrm t(W)/(L+1)\) by the injective case after amplification.
Amplification preserves (1) by expansion in entries, and likewise preserves freeness.
The two deficits give (2), including its sign.
Taking \(X_i\) to be the complements of two projections gives the assertion on meets.

For sharp order take the dihedral group of order \(2(L+1)\) generated by two distinct reflections \(u,v\) with \(uv\) of order \(L+1\).
Over the scalar base the centered elements of their two cyclic algebras are multiples of the reflections themselves.
Alternating words of odd length are reflections and even ones through length \(2L\) are nonidentity rotations.
The infinite dihedral group gives the free model by the same test at all lengths.
The common kernel of \(1-u,1-v\) consists of the constants in the finite regular representation and vanishes in the infinite one.
The excess is \(1/(2L+2)\) with \(n=1\).
This example concerns (2) in general and uses torsion.

### Removing auxiliary variables

For the coordinate assertion group all rows by algebra to form a stack \(Z\), and let \(D\) select the desired coordinates.
The dimension sought is
\[
           \nu(Z)-\nu\binom{Z}{D}
\]
by polar decomposition on \(\ker Z\).
The extra rows may be included in the first algebra.
The two nullity excesses belong to the same interval \([0,Kn/(L+1)]\) by (2), so their difference has the asserted absolute bound.

For completeness use the [graph equations of C158 v2](Yin_C_A0158_v2.md#coordinate-projections-of-finite-systems) over the actual affiliated rings.
For any affiliated rectangular matrix \(T\) the image on columns over the ring is the right module of its left support by the relative inverse identities.
The same is true for its adjoint and the right support.
Thus \(y=T^\dagger x\) means exactly
\[
                 y=T^*w\ \text{for some }w,\qquad T^*(Ty-x)=0 .
\]
The first condition selects the initial support and the second specifies \(Ty\) as the range projection applied to \(x\).
These formulas work in the finite tracial setting by spectral calculus and polar decomposition, taking the inverse on the positive support and zero on the kernel.
Move adjoints inside each expression using also \((T^\dagger)^*=(T^*)^\dagger\).
Introduce variables for every input and output in sums, compositions and these inverse equations.
All terminal rows then use bounded coefficients in one algebra at a time, with scalar rows for the wiring.
With arbitrary input, the output module of this system is the image of the expression.
If \(p\) projects onto the kernel of the terminal system, its affiliated solutions are exactly the module of \(p\), by the same support identities.
Their output module has projection the left support of \(Dp\), also the projection onto the closure of the Hilbert space coordinate image.
This proves the assertion even for unbounded intermediate expressions.

For (3) the infinite cyclic von Neumann algebras satisfy (1) over the scalars by testing nonzero powers and then using separate normality and weak star density of centered Laurent polynomials.
The two generators of the free group give the comparison by the identical test at all lengths.
Factor each coefficient as \(B_\lambda=C_\lambda D_\lambda\) through its rank.
In \(P x=0\) start each term with \(D_\lambda x\).
For \(k_\lambda>1\) record a new vector after each of the rightmost \(k_\lambda-1\) letters, using one algebra per equation.
Apply the last letter and \(C_\lambda\) in the final equation, where scalar matrices commute with scalar letters.
Assign constant terms to the first algebra.
The final equation is the sum of two rows of blocks from the respective algebras.
Set the first contribution equal to a new \(b\)-vector and the other to its negative.
All auxiliary variables are uniquely determined with bounded dependence on \(x\).
Projection to \(x\) identifies the kernel of the resulting stack with \(\ker P\), preserving dimension.
The stack has the input size in the numerator of (3).
Applying (2) with the amplified trace proves (3), and [C2261 part 1](Yin_C_A2261_v1.md#a-sequence-of-generating-pairs) supplies the indicated value of \(L\).

## Current assessment

[Selected decision](#decision-reviewed-finite-freeness)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T05:59 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Bounds (2) and (3), sharp order, meets, coordinate images and regular expressions. |
| argument | [Argument](#argument) | Orthogonal layers, support splitting, graph equations, dihedral example and two-generator application. |
| dependency | [C1613](Yin_C_A1613_v1.md#decision-reviewed-free-thresholds) | Identity (4) and its positive bounds over an arbitrary tracial base. |
| dependency | [C7 v13](Yin_C_A0007_v13.md#decision-vertex-graph-ranks) | Free projection identity (3) and two-row identity (4) over the common base. |
| dependency | [C158 v2](Yin_C_A0158_v2.md#decision-reviewed-exact-subgroup-supports) | Graph description in the affiliated ring and support of the coordinate image. |
| dependency | [C2261](Yin_C_A2261_v1.md#decision-reviewed-free-restrictions) | Only for the application to generating pairs with no short relations among powers. |

### Decision reviewed-finite-freeness

| Field | Value |
| --- | --- |
| date | 2026-12-29T06:05 |
| status | proved |
| reason | I accept (2) and (3) and their stated applications after R2230. The layer projections commute with the base even in a diffuse corner, so the error is paid once. The meet uses one projection from each of the two algebras. Sharp order is established with torsion for the general estimate. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Bounds (2) and (3), sharp order, meets, coordinate images and regular expressions. |
| argument | [Argument](#argument) | Orthogonal layers, support splitting, graph equations, dihedral example and two-generator application. |
| dependency | [C1613](Yin_C_A1613_v1.md#decision-reviewed-free-thresholds) | Identity (4) and its positive bounds over an arbitrary tracial base. |
| dependency | [C7 v13](Yin_C_A0007_v13.md#decision-vertex-graph-ranks) | Free projection identity (3) and two-row identity (4) over the common base. |
| dependency | [C158 v2](Yin_C_A0158_v2.md#decision-reviewed-exact-subgroup-supports) | Graph description in the affiliated ring and support of the coordinate image. |
| dependency | [C2261](Yin_C_A2261_v1.md#decision-reviewed-free-restrictions) | Only for the application to generating pairs with no short relations among powers. |
| review | [R2230](../audits/reviews/Yin_R_A2230_v1.md#finding) | Independent check of the layer and corner arguments, linear descriptions, dihedral example and four inputs at their uses. |
