---
author: Yin
---

# Affine actions and smaller zero divisors at equality in the pair test

This gives two ways to descend from a possible counterexample to [A0002](../tasks/Yin_T_A0002_v2.md#contract).
The first produces a zero product in a subgroup of infinite index.
The second retains the coefficients of part of one original factor and reduces its support by at least half.
In both conclusions the other factor may change.

## Statement

Use [C795, (3)–(4)](Yin_C_A0795_v1.md#statement) at equality.
Thus \(H\) is torsion-free and amenable, \(A,B\) are the normalized supports of an inclusion-minimal complex zero product \(\alpha\beta=0\), every product occurs twice, and \(\mu_A+\mu_B=0\).
For the mate \((h,l)\) of \((i,j)\), call \(h\) a neighbor of \(i\) and \(l\) a neighbor of \(j\) on the respective sides.

1. There is a real orthogonal representation \(\rho\) and an affine isometric action
   \(\Phi(t)z=b(t)+\rho(t)z\) of \(H\) without a fixed point.
   With \(U_i=\rho(a_i)\), \(V_j=\rho(b_j)\) there are four lists of unit vectors
   \[
       X_i=X_1+b(a_i),\qquad D_j=D_1-b(b_j^{-1}),\qquad
       P_i=U_i^*X_i,\qquad Y_j=V_jD_j.                              \tag{1}
   \]
   Each list sums to zero, and
   \[
       X_h=U_iY_j,\qquad D_l=V_j^*P_i,\qquad
       \Phi(a_i b_j)D_1=X_i+X_h-X_1.                               \tag{2}
   \]
   If for some \(i\) the \(X_h\) at its neighbors span the full real span of the \(X\) list, the action can be taken finite dimensional and some point stabilizer of infinite index has complex group algebra with zero divisors.
   In particular it suffices that one row has every other row as a neighbor.
   The corresponding column assertions hold with \(D\) in place of \(X\).

2. If \(m=n\) and one row has every other row as a neighbor, take the action on the span of \(X\).
   Then \(X,Y\) have the same set of values \(\Omega\), \(\rho(H)\) permutes this set transitively, and \(P,D\) take values there as well.
   The affine image is infinite and virtually abelian.
   The same holds after reversal when the hypothesis is on a column.

3. Suppose in part 2 that \(\Omega\) has a partition into two nonempty parts permuted by \(\rho(H)\).
   This includes \(|\Omega|=2\).
   Then on at least one side, **both** restrictions of the original factor to the parts are nonzero zero divisors in \(\mathbb CH\), using \(P\) on the row side and \(Y\) on the column side.
   In particular one of them has support at most \(m/2\).
   Hence such a partition is impossible when \(m=n\) is the smallest support of a nonzero factor of any scalar zero product with nonzero factors in \(\mathbb CH\).

The [two-part argument](#splitting-one-factor-in-half) also applies directly to tables with a suitable coloring, without spectral hypotheses or equal side lengths.

## Argument

### The affine action

Use the [Gram limit in C795](Yin_C_A0795_v1.md#two-lists-of-differences), writing the spectral input triple as \((f_s,h_s,g_s)\) and the norm of its image as \(\epsilon_s\).
Take real parts of inner products and use the common constant rescaling to unit entry norms from [C795, (9)–(10)](Yin_C_A0795_v1.md#when-every-product-occurs-twice).
Absorb that rescaling in the denominator \(\epsilon_s\), so the two lists before the limit are
\[
      X_i^s=(f_s-\lambda(a_i)h_s)/\epsilon_s,\qquad
      Y_j^s=(h_s-\lambda(b_j)g_s)/\epsilon_s.
\]
The four zero sums follow from (6) there with \(w=0\), and the first two equations of (2) are its swap identities.
Put
\[
                     b_s(t)=(1-\lambda(t))h_s/\epsilon_s.
\]
Then \(b_s(a_i)=X_i^s-X_1^s\) and \(b_s(b_j^{-1})=D_1^s-D_j^s\), where \(D_j^s=\lambda(b_j)^*Y_j^s\).
The cocycle identity expresses each \(b_s(t)\) as a fixed finite sum of translates of list differences, using inverses by \(b_s(t^{-1})=-\lambda(t^{-1})b_s(t)\).
Thus the same Gram limit defines \(b(t)\), with
\(b(tu)=b(t)+\rho(t)b(u)\).
This gives (1), and \(b(b_j)+V_jD_1=Y_j\) gives the last equality of (2).

If \(b(t)=z-\rho(t)z\), then
\[
                    (X,Y)=\mathcal L(X_1+z,z,z-D_1)
\]
in the notation of C795, contradicting orthogonality to that range and the unit lengths.
There is no fixed point, hence no finite orbit by taking barycenters.

### Finite rank and point stabilizers

Write \(W_X,W_Y\) for the spans.
For every \(i\), (2) gives
\[
                 U_i W_Y=\operatorname{span}\{X_h:h\sim i\}
                       \subseteq W_X .                             \tag{3}
\]
Equality somewhere gives equal dimensions, so (3) is an equality everywhere.
In particular \(W_Y=W_X\) by \(a_1=1\).
Since \(A\) generates \(H\) by [C103, (4)](Yin_C_A0103_v1.md#statement), \(W_X\) is invariant and contains the whole cocycle by (1).
If only \(X_i\) is omitted by the neighbors, the zero sum supplies it.
For the column version use \(V_j^*\operatorname{span} P\) and \(\operatorname{span}D\), the generating set \(B^{-1}\) and (1).
Equivalently one can reverse the table using \(\beta^*\alpha^*=0\) and replace \(b\) by \(-b\).

The affine image on this finite-dimensional space is a finitely generated real linear group in homogeneous coordinates.
It is amenable since an invariant mean passes to the quotient by pullback of functions, as in [BHV08, Proposition G.2.2(i)](../literature/pdf/BHV08--draft-2007.pdf#page=457).
It is virtually solvable by [Breuillard and Gelander, Theorem 1.1, pp. 1–2](../literature/pdf/BG08--arxiv-v1.pdf#page=1), applied with a finite symmetric generating set containing the identity.
Indeed otherwise it contains a free group on two generators, which would be amenable by [BHV08, Corollary G.3.4](../literature/pdf/BHV08--draft-2007.pdf#page=463).
For the impossibility in [BHV08, Example G.2.4(ii)](../literature/pdf/BHV08--draft-2007.pdf#page=458) and [Corollary G.3.5](../literature/pdf/BHV08--draft-2007.pdf#page=463), the four sets of reduced words beginning with the respective generator letters or their inverses are disjoint.
Left multiplication by each positive letter carries the complement of its inverse's set onto its own set.
An invariant mean would therefore give mass 1 to each of the two disjoint unions for the two generators.
Taking the normal core of a solvable subgroup of finite index and using its derived series shows that the image is elementary amenable.

By [C1 v2](Yin_C_A0001_v2.md#finite-scalar-descent-and-a-complete-conditional-kernel-witness), integer matrix ranks are equivalent to the domain property for the amenable groups here, including subgroups without finite generation.
If the preimage of each finite subgroup of the affine image had the domain property, [C456, (3)](Yin_C_A0456_v1.md#ranks-over-an-elementary-amenable-quotient) with denominator 1 would give integer ranks on \(H\), a contradiction.
One such preimage therefore has a zero product of nonzero factors.
It fixes the barycenter of a finite orbit of that finite subgroup and is contained in the corresponding point stabilizer.
This stabilizer has infinite index by the absence of finite \(H\)-orbits.

### A finite permutation action

Suppose \(m=n\) and row \(i\) has every other row as a neighbor.
The \(m\) cells in it give every other index once and exactly one extra occurrence of an index \(i^*\).
Since \(R_A X=0\) by C795 and \(\sum_h X_h=0\), one has \(X_{i^*}=X_i\).
Hence \(U_i\) maps the \(Y\) multiset onto the \(X\) multiset.
For any row \(s\), \(U_s\) maps the set of values of \(Y\) into that of \(X\) by (2).
The cardinalities agree, so these are bijections, and \(U_1=I\) identifies the two sets.
Thus \(H\) permutes their common value set \(\Omega\), which spans \(W_X\).
The formulas for \(P,D\) place their entries in the same set.
The linear image is finite, so the translation subgroup in the affine image has finite index, and the latter image is infinite by the absence of a fixed point.

For any orbit in \(\Omega\) use its indicator on \(X_i\) and \(Y_j\).
The sum of these two numbers is constant on a matched pair, since \(X_h=U_iY_j\) and \(X_i=U_hY_l\).
By the [finite grading in C103, (2)](Yin_C_A0103_v1.md#statement), both lists of indicators are constant, as subtracting their initial values would give a homomorphism from a finite group to \(\mathbb R\).
This proves transitivity.

### Splitting one factor in half

Here is a direct version.
Let a normalized minimal zero product in an amenable group have pair fibers, with arbitrary side lengths.
Use three two-valued color lists \(x_i,p_i,y_j\), with both colors occurring in each of \(x,y\).
Suppose
\[
                    p_i=y_j\quad\Longleftrightarrow\quad x_i=x_h    \tag{4}
\]
at every cell with mate \((h,l)\).
In part 3 use the parts of \(X_i,P_i,Y_j\), respectively.
The common permutation \(U_i\) sends \(P_i,Y_j\) to \(X_i,X_h\), so (4) holds.

Index colors by \(+,-\) and put
\[
       A_{s,t}=\sum_{x_i=s,\ p_i=t}c_i a_i,\qquad
       A_t=\sum_s A_{s,t},\qquad B_t=\sum_{y_j=t}d_j b_j .
\]
Each nonzero entry here is the sum over a nonempty set of distinct labels.
The condition in (4) is preserved on passing to the mate and so is \(x_i\) whenever the condition holds.
Cancellation on pairs therefore gives
\[
        A_{s,+}B_+ + A_{s,-}B_-=0,\qquad A_+ B_+ + A_- B_-=0.      \tag{5}
\]
If \(p\) were constant the second identity would give \(\alpha B_t=0\) for just one color, contrary to minimality.
Thus both \(A_t\) are nonzero.

Work in the affiliated algebra of the subgroup generated by the table.
Assume some \(A_t\) and some \(B_u\) are units.
If \(t=u\), (5) makes the other product a unit, so its right factor also has to be a unit.
Otherwise [C1 v2, (4)](Yin_C_A0001_v2.md#finite-scalar-descent-and-a-complete-conditional-kernel-witness) gives a nonzero right annihilator of that factor and hence of the product.
We may therefore name the colors so that \(A_+\) and \(B_-\) are units.
Writing \(T=B_+B_-^{-1}\), (5) gives
\[
         A_{s,-}=-A_{s,+}T,\qquad \alpha=A_+(1-T).
\]
It follows from \(\alpha\beta=0\) that \((1-T)\beta=0\).
Consequently \((A_{s,+}+A_{s,-})\beta=0\) for each \(s\).
These are group-ring identities with nonzero proper row restrictions, again impossible.

Thus both \(A_t\) fail to be units or both \(B_t\) fail to be units.
By [C1 v2, (3)–(4)](Yin_C_A0001_v2.md#finite-scalar-descent-and-a-complete-conditional-kernel-witness) each such element has a nonzero right annihilator of finite support, and applying the same result to its adjoint gives a left one as well.
The smaller part on that side uses at most half its labels.
There is no assertion that its new annihilator is supported on the original opposite side.

## Current assessment

[Selected decision](#decision-reviewed-affine-descent)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-16T15:56 |
| status | open |
| reason | The two descents and their distinct hypotheses await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The affine action, stabilizer conclusion, permutation action and two-color descent. |
| argument | [Argument](#argument) | The cocycle, rank transfer, permutation argument and factorization including the direct coloring criterion. |
| dependency | [C795](Yin_C_A0795_v1.md#decision-reviewed-spectral-tests) | The Gram construction, equality conditions and swap identities under the normalized minimal pair assumptions. |
| dependency | [C103](Yin_C_A0103_v1.md#decision-minimal-support-degree) | Common generating subgroup and finite grading of a geometrically minimal table. |
| dependency | [BG08](../literature/pdf/BG08--arxiv-v1.pdf#page=1) | Theorem 1.1 on pp. 1–2 of arXiv v1 for a finitely generated real linear group that is not virtually solvable. |
| dependency | [BHV08](../literature/pdf/BHV08--draft-2007.pdf#page=463) | Corollary G.3.4 for subgroups of a discrete amenable group. |
| dependency | [C1 v2](Yin_C_A0001_v2.md#decision-reviewed-complete-localization) | The domain criterion and scalar finite-support extraction for amenable groups. |
| dependency | [C456](Yin_C_A0456_v1.md#decision-reviewed-elementary-actions) | The elementary amenable quotient calculation (3) with denominator 1. |

### Decision reviewed-affine-descent

| Field | Value |
| --- | --- |
| date | 2026-12-16T16:02 |
| status | proved |
| reason | The translated Gram limit gives the required cocycle. The rank transfer applies to the stabilizer preimages, and the two-color cancellation only needs the indicated cross pair of affiliated units. The smaller annihilator has no prescribed opposite support. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The affine action, stabilizer conclusion, permutation action and two-color descent. |
| argument | [Argument](#argument) | The cocycle, rank transfer, permutation argument and factorization including the direct coloring criterion. |
| dependency | [C795](Yin_C_A0795_v1.md#decision-reviewed-spectral-tests) | The Gram construction, equality conditions and swap identities under the normalized minimal pair assumptions. |
| dependency | [C103](Yin_C_A0103_v1.md#decision-minimal-support-degree) | Common generating subgroup and finite grading of a geometrically minimal table. |
| dependency | [BG08](../literature/pdf/BG08--arxiv-v1.pdf#page=1) | Theorem 1.1 on pp. 1–2 of arXiv v1 for a finitely generated real linear group that is not virtually solvable. |
| dependency | [BHV08](../literature/pdf/BHV08--draft-2007.pdf#page=463) | Corollary G.3.4 for subgroups of a discrete amenable group. |
| dependency | [C1 v2](Yin_C_A0001_v2.md#decision-reviewed-complete-localization) | The domain criterion and scalar finite-support extraction for amenable groups. |
| dependency | [C456](Yin_C_A0456_v1.md#decision-reviewed-elementary-actions) | The elementary amenable quotient calculation (3) with denominator 1. |
| review | [R753](../audits/reviews/Yin_R_A0753_v1.md#finding) | All three conclusions, the reversal, the general coloring test and the supporting rank and amenability results. |
