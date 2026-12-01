---
author: Yin
---

# An exact one-sided finite-coset criterion over a subgroup division ring

## Statement

Let \(H\le G\) be discrete groups, put
\[
 A=\mathbb CH,\qquad R=\mathbb CG,\qquad
 U_H=U(\mathcal N(H)),\qquad U=U(\mathcal N(G)),
\]
and use the canonical subgroup affiliated inclusion.
Assume that the actual division closure
\[
                          D=D_H=\operatorname{Div}_{U_H}(A)
\]
is a division ring.
It is this specified closure in \(U_H\), not an arbitrary abstract skew field containing \(A\).
No Ore hypothesis on \(A\) is imposed.

Define actual affiliated finite right-coset expressions
\[
 \begin{split}
 X&=\left\{\sum_{\nu=1}^k f_\nu g_\nu:
                      f_\nu\in U_H,\ g_\nu\in G,\ k<\infty\right\},\\
 X_D&=\left\{\sum_{\nu=1}^k d_\nu g_\nu:
                      d_\nu\in D,\ g_\nu\in G,\ k<\infty\right\}.
 \end{split}                                                \tag{1}
\]
Suppose an actual complex algebraic tensor identity
\[
 u\otimes_{\mathbb C}1-1\otimes_{\mathbb C}u
   =\sum_{j=1}^N
        (l_jg_j\otimes_{\mathbb C}r_j
                     -l_j\otimes_{\mathbb C}g_jr_j)        \tag{2}
\]
holds, with every \(l_j\in X\), every \(r_j\in U\), \(g_j\in G\), and \(N<\infty\).
Then
\[
                              u\in X_D\subset D_G.         \tag{3}
\]
There is no restriction on the other tensor legs or on the finite number of terms.
Conversely every \(u\in X_D\) has such a finite identity with all first primitive legs in \(D\) itself, when the finitely many group labels may be chosen for that identity.
For a prescribed finite generating set of \(G\), telescoping those labels gives a finite identity on that marking with first legs in \(X_D\subset X\).
Thus the finite-coset first-leg condition is an exact criterion for \(X_D\), at arbitrary finite rank.
It is not claimed to be necessary for every element of \(D_G\) at the fixed subgroup \(H\).
The mirror assertion uses only finite left \(H\)-coset expressions for the second tensor legs and concludes
\[
                   u\in \left\{\sum_\nu g_\nu d_\nu:
                                      d_\nu\in D\right\}\subset D_G.
\]

This extends [C373 v2](../claims/Yin_C_A0373_v2.md#statement) from a cyclic subgroup to any subgroup satisfying the stated actual division-ring hypothesis.
The proof uses a particular tensor injection over \(D\).
It does not assert that \(U_H/D\) or its induced module is flat over \(A\) or \(R\).
For a nonabelian free \(H\), an explicit calculation below shows that \(U_H/D\) is not flat over \(A\).

## Argument

### Actual subgroup inclusion and containment of the rational coefficients

The canonical normal trace-preserving map \(\mathcal N(H)\hookrightarrow\mathcal N(G)\) extends to affiliated rings.
The subgroup regular operators act identically on the right \(H\)-cosets; spectral supports and actual inverses are preserved and reflected, as in the general subgroup observation at the start of [C169](../claims/Yin_C_A0169_v1.md#finite-index-and-free-factors).
In particular \(U_H\) is being used as an actual subring of \(U\).

Moreover \(D\subset D_G\).
Indeed \(D_G\cap U_H\) contains \(A\).
If one of its elements is a unit in \(U_H\), it is a unit in \(U\), and its unique inverse lies both in \(D_G\) and in \(U_H\).
Thus this intersection is inverse-closed relative to \(U_H\), and the defining minimality of \(D\) gives the inclusion.
Consequently every finite sum in \(X_D\) belongs to \(D_G\).
No descent equality \(D_G\cap U_H=D_H\) for arbitrary \(H\) is inferred.

### The noncommutative cutoff gives the induced-module embeddings

Choose representatives of the right cosets \(H\backslash G\).
As a left \(A\)-module,
\[
                              R=\bigoplus_{Hg}Ag.
\]
Multiplication defines a right \(R\)-module map
\[
        U_H\otimes_A R\longrightarrow U,\qquad
                         f\otimes r\longmapsto fr.         \tag{4}
\]
Its domain is the algebraic direct sum of copies of \(U_H\) over those right cosets.
To prove injectivity, take an equation
\[
                  \sum_{\nu=1}^k f_\nu g_\nu=0
\]
with distinct right cosets \(Hg_\nu\).
The correct common left cutoff is
\[
                 q=\left(1+\sum_{\nu=1}^k f_\nu f_\nu^*\right)^{-1/2}
                                  \in\mathcal N(H).        \tag{5}
\]
It is a positive affiliated unit in \(U_H\).
Affiliated positive functional calculus gives
\[
       (qf_\nu)(qf_\nu)^*=qf_\nu f_\nu^*q
          \le q\left(1+\sum_\mu f_\mu f_\mu^*\right)q=1.
\]
Thus each \(qf_\nu\) is bounded, in particular in \(L^2(H)\).
The [finite-trace bounded-denominator reasoning](../claims/Yin_C_A0135_v1.md#transport-of-the-finite-rank-witnesses) justifies these products as affiliated ring products, rather than uncontrolled compositions on operator domains.
There is no assumption that the cutoff belongs to \(D\).

Left multiplication of the relation by \(q\) now gives a zero \(L^2(G)\) vector whose summands belong to mutually orthogonal right-coset subspaces.
Hence every \(qf_\nu=0\), and then every \(f_\nu=0\) because \(q\) is an affiliated unit.
This proves (4) injective and identifies its image with \(X\).

Restricting the first factor gives an injection
\[
       P:=D\otimes_A R\longrightarrow U,\qquad
                         d\otimes r\longmapsto dr,         \tag{6}
\]
with image \(X_D\).
It is a map of left \(D\)-modules and right \(R\)-modules.
In particular its left \(D\)-linearity is part of the actual multiplication map.

For finite left-coset expressions \(\sum g_\nu f_\nu\), use the right cutoff
\[
                    q_{\mathrm r}
                       =\left(1+\sum_\nu f_\nu^*f_\nu\right)^{-1/2}.
\]
Then every \(f_\nu q_{\mathrm r}\) is bounded, and the same argument gives the embeddings of \(R\otimes_A U_H\) and \(R\otimes_A D\).
The two cutoff orders are different in the noncommutative case.
Neither coset argument assumes normality or amenability of \(H\).

### The induced quotient and balancing over the actual division closure

The quotient
\[
                                V=U_H/D
\]
is a right vector space over \(D\).
Its right action is well-defined because \(D\) is stable under its own right multiplication.
Since \(R\) is free as a left \(A\)-module, the sequence
\[
                   0\longrightarrow D\longrightarrow U_H
                                \longrightarrow V\longrightarrow0
\]
stays exact after tensoring on the right with \(R\).
Using (4)--(6), this identifies the right \(R\)-module
\[
                        N:=X/X_D\cong V\otimes_A R.        \tag{7}
\]
No flatness of \(V\) over \(A\) was used: it is the left-free module \(R\) that preserves this sequence.

There is a natural isomorphism
\[
                        V\otimes_A U\cong V\otimes_D U.    \tag{8}
\]
Here \(U\) is a left \(D\)-module through the actual inclusion.
To verify that no additional balancing relations are needed, consider the set of \(d\in D\) such that
\[
                         vd\otimes_A w=v\otimes_A dw
                       \quad(v\in V,\ w\in U).             \tag{9}
\]
This set contains \(A\), is closed under addition and multiplication, and contains the identity.
If \(d\) belongs to it and is a unit in \(U_H\), its inverse lies in \(D\).
Apply (9) with \(v d^{-1}\) and \(d^{-1}w\) in place of \(v,w\).
The resulting equality is
\[
                         v\otimes_A d^{-1}w
                            =vd^{-1}\otimes_A w.
\]
Thus the set is closed under the actual inversions used to define \(D\).
It must contain the entire division closure of \(A\) in \(U_H\), so (9) holds for every \(d\in D\).
The map \((v,w)\mapsto v\otimes_A w\) is therefore \(D\)-balanced and supplies the inverse of the natural quotient map in (8).
This argument uses neither an Ore fraction formula nor commutation of \(d\) with the tensor legs.

### The particular injection that replaces flatness over the group ring

Associativity of tensor products gives
\[
 \begin{split}
 N&\cong V\otimes_D(D\otimes_A R)=V\otimes_D P,\\
 N\otimes_R U&\cong V\otimes_A U
                                  \cong V\otimes_D U.
 \end{split}                                                \tag{10}
\]
The first isomorphism sends \(v\otimes_D(d\otimes_A r)\) to \(vd\otimes_A r\).
Under these identifications, the canonical map
\[
                         N\longrightarrow N\otimes_R U,
                              \qquad n\longmapsto n\otimes1 \tag{11}
\]
is exactly the tensor over \(D\) of the injective left \(D\)-module map (6):
\[
                         V\otimes_D P\longrightarrow V\otimes_D U.
\]
On a representative \(v\otimes_A r\), both routes in (10)--(11) give \(v\otimes_D r\).
A right vector space over the division ring \(D\) is free; tensoring it with an injection of left \(D\)-vector spaces is injective.
Equivalently, choose a left \(D\)-basis of the image of (6), extend it to one of \(U\), and split that particular inclusion before tensoring.
Therefore (11) is injective.

This identifies the actual map required by the proof.
It does not promote (11) to preservation of every injection of left \(R\)-modules by \(N\).
The distinction is necessary even when \(G=H\) is free.

### Return from the actual complex tensor identity

Because \(X\) is a right \(R\)-module, the right side of (2) belongs to \(X\otimes_{\mathbb C}U\).
The inclusion \(X\hookrightarrow U\) gives an injection of these complex vector-space tensor products.
Taking \(U\to U/X\) on the first factor of (2), and using \(1\in X\), yields
\[
                           [u]\otimes_{\mathbb C}1=0.
\]
The nonzero second vector \(1\) forces \([u]=0\), so \(u\in X\).
Thus both sides of (2) are now an equality in \(X\otimes_{\mathbb C}U\).

Quotient its first factor by \(X_D\), then impose balancing over \(R\).
Every boundary on the right vanishes, since
\[
                    [l_j]g_j\otimes_Rr_j
                         =[l_j]\otimes_Rg_jr_j.
\]
The term \(1\otimes u\) vanishes because \(1\in X_D\).
It follows that \([u]\otimes_R1=0\) in \(N\otimes_R U\).
Injection (11) gives \([u]=0\) in \(N\), proving (3).

The hypothesis about the actual first legs is what puts the whole boundary representation in this smaller tensor product.
The proof does not assert that
\[
                      X\otimes_R U\longrightarrow U\otimes_R U
\]
is injective.
One cannot infer the conclusion merely from \(u\in X\) and an arbitrary unrestricted finite-rank certificate whose first primitives lie outside \(X\).

For the mirror statement, the division closure is closed under adjoints because \(A\) is and adjoints preserve unit inversion.
The conjugate-linear flip \(x\otimes y\mapsto y^*\otimes x^*\) sends (2) to the same type of identity for \(u^*\), with boundary terms \(\Psi_{g_j^{-1}}(r_j^*,l_j^*)\).
A finite left-coset expression for \(r_j\) becomes a finite right-coset expression for \(r_j^*\).
The proved assertion gives \(u^*\in D\,\mathbb CG\), and taking adjoints gives \(u\in\mathbb CG\,D\).
This proves the mirror conclusion without imposing a condition on the opposite legs.

### The converse and the exact label scope

Every \(d\in D\) admits an identity
\[
              \delta d=\sum_{\nu=1}^k\Psi_{h_\nu}(p_\nu,q_\nu),
                 \qquad h_\nu\in H,\quad p_\nu,q_\nu\in D,
                        \qquad k<\infty.                  \tag{12}
\]
Here \(\delta d=d\otimes1-1\otimes d\), and the tensor product is over \(\mathbb C\).
To verify this without an Ore fraction formula, take the set of elements of \(D\) having (12).
It contains \(A\): constants have zero differential and \(\delta h=\Psi_h(1,1)\).
It is closed under addition and multiplication by
\[
                    \delta(ab)=(\delta a)b+a\,\delta b,
\]
with outer bimodule actions.
It is closed under every actual unit inverse used to form \(D\), by
\[
                    \delta(a^{-1})=-a^{-1}(\delta a)a^{-1}.
\]
All primitive factors remain in \(D\), and each of these operations preserves finiteness of the list.
The defining minimality of the division closure therefore gives (12) for every \(d\in D\).

For \(d\in D\) and \(g\in G\),
\[
                     \delta(dg)=(\delta d)g+d\,\delta g.
\]
The first part of this identity replaces the second primitive factor \(q_\nu\) of (12) by \(q_\nu g\).
The last part is \(\Psi_g(d,1)\).
Consequently every finite sum \(u=\sum_\nu d_\nu g_\nu\) has a finite identity (2) with every first primitive factor in \(D\).
No square-integrability of these affiliated factors is asserted.

If labels must lie in a fixed finite generating set \(S\) of \(G\), write each of the finitely many labels as a finite word in \(S\cup S^{-1}\).
The exact identities
\[
 \begin{split}
 \Psi_{ab}(l,r)&=\Psi_b(la,r)+\Psi_a(l,br),\\
 \Psi_{s^{-1}}(l,r)&=-\Psi_s(ls^{-1},s^{-1}r)
 \end{split}                                               \tag{13}
\]
reduce the boundaries to labels in \(S\).
Their first factors acquire right group translates, so they remain in the right \(R\)-module \(X_D=D\otimes_A R\).
They need not remain in \(D\) itself on that prescribed marking.
The number of terms may increase; no preservation of the original individual ranks or bound on the new rank is claimed.
The standard common-denominator construction can turn the resulting finite affiliated identity into an original finite-rank witness, with the same inspection limits on where those chosen denominators lie.

Together with (3), this proves the exact normalized-tensor criterion for \(X_D\), and adjoints give the mirrored criterion for \(\mathbb CG\,D\).

### The group-ring quotient really can fail to be flat

Take \(H=F(a,b)\).
Its actual division closure \(D_H\) is a division ring by the accepted [free-group case of Lin93](../audits/literature/Lin93/Yin_U001.md#group-class-and-exact-theorems).
Choose a nontrivial spectral projection \(p\) of the infinite-order unitary \(a\), for example the projection of its Fourier circle onto the upper semicircle.
It belongs to \(U_H\), has trace one half, and cannot belong to a division ring because it is an idempotent different from zero and one.
Thus \(v=p+D_H\) is a nonzero vector in \(V=U_H/D_H\).

The left \(A\)-module map
\[
 A^2\longrightarrow A,\qquad
                  (r,s)\longmapsto r(a-1)+s(b-1)          \tag{14}
\]
is injective.
A finite coefficient solution is a finite edge chain on the free Cayley tree; a leaf of a nonzero finite forest has a nonzero boundary coefficient.
This is the actual [free-pair common-multiple obstruction](../ledger/Yin_L_A0081_v2.md#the-free-face-condition-forbids-a-finite-scalar-row-elimination), at weights one.
The same zero-intersection calculation rules out the nonzero common left multiples required by the Ore condition on \(A\).

Tensoring (14) with the right \(A\)-module \(V\) gives
\[
 V^2\longrightarrow V,\qquad
                    (x,y)\longmapsto x(a-1)+y(b-1).
\]
Both \(a-1\) and \(b-1\) are units in \(D_H\).
The nonzero vector
\[
                    \bigl(v,-v(a-1)(b-1)^{-1}\bigr)
\]
lies in this map's kernel.
Therefore \(V\) is not flat as a right \(A\)-module.
Taking adjoints gives the corresponding left-side failure.
When \(G=H\), the induced quotient \(N\) equals \(V\), so a claim that \(N\) is always flat over \(R\) would also be false.
The valid injection (11) for this same example is a particular injection into the actual affiliated target; it does not contradict the failure at (14).

### Actual outer denominators and the one-sided preservation statement

For an original finite-rank witness, choose
\[
                     T_j=-\sum_k\Theta(x_{jk}\otimes y_{jk}),
                         \qquad x_{jk},y_{jk}\in L^2(G).
\]
The [actual denominator restoration](../claims/Yin_C_A0131_v1.md#balancing-and-ordinary-finite-rank) for \(u=s^{-1}a=bt^{-1}\) gives the first legs \(s^{-1}x_{jk}\) and second legs \(y_{jk}t^{-1}\).
The theorem requires only
\[
                              s^{-1}x_{jk}\in X
\]
for every term.
There is no restriction on the other restored legs beyond their being actual elements of \(U\).

In particular suppose the original first vectors have finite right \(H\)-coset support, with \(L^2(H)\) coefficients, and the actual bounded denominator \(s\) lies in \(\mathcal N(H)\) and is an affiliated unit.
Its inverse belongs to \(U_H\), and \(X\) is stable under left multiplication by \(U_H\).
Thus all the restored first legs belong to \(X\), with no bounded-inverse or further square-integrability assumption.
Conclusion (3) follows.
The opposite denominator \(t\) may be any actual admissible outer denominator.
The mirror result requires only the corresponding finite left-coset second vectors and \(t\in\mathcal N(H)\cap U_H^\times\).

If the restored first legs themselves are square-integrable finite-coset vectors, the complex quotient argument puts \(u\) in that same \(L^2\) subspace.
Uniqueness of its coset expression then puts its coefficients in \(D_H\cap L^2(H)\).
No boundedness conclusion for those coefficients is asserted for a general \(H\).
The boundedness refinement in cyclic C373 used a separate pole property of ordinary rational functions on the circle.

### Non-subgroup denominators still destroy the condition

The obstruction retained in [C373](../claims/Yin_C_A0373_v1.md#a-positive-boundedly-invertible-denominator-that-destroys-the-condition) persists with a nonabelian free subgroup.
Take \(H=F(a,b)\), \(G=H\times\langle x\rangle\), and
\[
 u=(2-x)^{-1},\qquad
 s=t=c=\frac{5-2x-2x^{-1}}9,\qquad
 a_0=b_0=d=\frac{2-x^{-1}}9.
\]
Then \(c\) is a positive contraction with \(1/9\le c\le1\), and
\(cu=uc=d\).
With \(T_x=-\Theta(d\otimes d)\) and the other original witnesses zero, the identity \(dx=2d-c\) gives
\[
                         [\rho_x,T_x]=cP_e d-dP_e c.
\]
Every original primitive vector and every original fraction entry is a group-ring element, hence has finite \(H\)-coset support.
The restored first and second vectors are both \(u\).

The norm-convergent expansion
\[
                         u=\sum_{k\ge0}2^{-k-1}x^k
\]
has nonzero components in infinitely many distinct right \(H\)-cosets.
It is not a finite expression in \(X\), even allowing unbounded \(U_H\) coefficients.
Indeed, a putative finite expression can be multiplied on the left by the common cutoff (5), giving finite right-coset support in \(L^2(G)\).
Multiplying the displayed series by the same nonzero \(q\in\mathcal N(H)\) leaves the nonzero component \(2^{-k-1}q x^k\) in every one of those cosets, a contradiction.
The left-coset argument is identical.

Thus positive group-ring denominators with a uniform bounded inverse do not preserve the required restored-leg condition when they lie outside the subgroup algebra.
The example lies in \(D_G\), and the subgroup \(D_H\) really is a division ring.
It is a restriction on this certificate mechanism, not a nonmember construction.
For the fixed subgroup in this example, no normalized identity with all first legs in \(X\) can exist, because the first complex vector-space step alone would force \(u\in X\).

### Contribution and remaining boundary

The cyclic flat-quotient argument has been replaced by the specific injection (11), obtained from actual coset independence and vector-space tensoring over the subgroup division ring.
This gives an exact arbitrary finite-rank, one-sided normalized-tensor criterion for \(D_H\mathbb CG\), including non-Ore free subgroups.
It preserves the original distinction between bounded witnesses and their restored affiliated tensor legs.

The theorem does not show that arbitrary original witnesses admit such first or second legs for a fixed \(H\).
It does not prove general division-closure descent, a balanced-tensor inclusion outside the stated primitive scope, or the full A0003 contract.
The quotient's demonstrated nonflatness is retained as a reason to use the particular target map rather than a general flatness claim.

All module sides, actual inverse relations, noncommutative cutoffs, tensor identifications, denominator conditions and the nonflatness example have been checked in this development context.

## Assessment history

### Decision candidate

| Field | Value |
| --- | --- |
| date | 2026-12-01T21:18 |
| status | open |
| reason | The arbitrary-subgroup extension, specific division-ring tensor injection, exact converse and nonflatness control await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact one-sided finite-coset tensor criterion over an actual subgroup division ring, its mirror, arbitrary finite rank and precise label scope. |
| argument | [Argument](#argument) | Whole noncommutative embeddings, actual inverse balancing, specific tensor injection, converse, original-denominator scope and explicit nonflatness and denominator controls. |

### Decision reviewed-subgroup-division-criterion

| Field | Value |
| --- | --- |
| date | 2026-12-01T21:33 |
| status | proved |
| reason | Independent review verifies the specific division-ring tensor injection, arbitrary-subgroup criterion and converse, with the nonflatness and denominator limitations preserved. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact one-sided and mirrored criteria for the stated rational coset spaces, including arbitrary finite tensor length and the precise label scopes. |
| argument | [Argument](#argument) | Whole actual embeddings, noncommutative cutoffs, inverse balancing, specific tensor injection, converse, original-witness interface and both controls. |
| review | [Independent whole finding](../audits/reviews/Yin_R_A0275_v1.md#exact-one-sided-criterion-over-the-actual-subgroup-division-ring) | Complete statement and argument, all source interfaces, actual nonflatness and non-subgroup-denominator controls; no general descent conclusion. |

## Current assessment

[Selected decision](#decision-reviewed-subgroup-division-criterion)
