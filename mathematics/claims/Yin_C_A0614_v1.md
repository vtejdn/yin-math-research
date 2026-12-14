---
author: Yin
---

# Growth forced by successive denominators in one group

The main researcher for Yin developed this deduction on 14 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract), [S25](../strategies/Yin_S_A0025.md#relations-over-the-completion-at-a-prime) and [S32](../strategies/Yin_S_A0032.md#finite-presentations-and-the-remaining-product-question).
We apply the [denominator count of C473](Yin_C_A0473_v1.md#a-bound-on-the-number-of-denominators) to the [rings of C604](Yin_C_A0604_v1.md#statement).
Keeping track of the translates at each precision gives a lower bound for growth.
In two applications we construct all the required divided sums inside a single finitely generated subgroup of the sofic radical.
This avoids any assumption on its distortion in the ambient group.

## Statement

Let \(G\) be a discrete group satisfying \(D(G)\), meaning nonnegativity of the omitted-zero logarithmic determinant on all square matrices over \(\mathbb ZG\) in the left regular representation, with the regular trace summed on the diagonal.
Let \(S\) be the intersection of kernels of homomorphisms from \(G\) to sofic groups.
For a prime \(p\) take the [evaluation map of C587](Yin_C_A0587_v1.md#two-evaluations-of-an-inverse)
\[
 \theta_G:R_p(G)\to L^0(\mathcal N(G)),\qquad
 R_p(G)\subseteq\varprojlim_j (\mathbb Z/p^j\mathbb Z)G,\qquad
 I=\{\bar x:x\in\ker\theta_G\}\subseteq\mathbb F_pG .
\]
The bar denotes reduction modulo \(p\).
The map evaluates expressions \(BA^{-1}C\) in the affiliated algebra, where \(A\) is a square integral group-ring matrix invertible modulo \(p\) and \(B,C\) are an integral row and column.

For a finite symmetric set \(D\) containing the identity, write \(D^n\) for the corresponding ball and \(D^0=\{1\}\).
In the conclusions about growth, \(\log\) is natural.

1. If for every finite symmetric \(D\subseteq G\) containing the identity
   \[
                       \liminf_{n\to\infty}
                        \frac{\log |S\cap D^n|}{\sqrt n}=0,               \tag{1}
   \]
   then \(\theta_G\) is injective at every prime.
2. Suppose (1) is required only for \(D\subseteq S\).
   No square matrix with entries in \(I\) fixes a nonzero column over \(\mathbb F_pG\).
   In particular **\(kG\) is stably finite for every field \(k\) of positive characteristic**.
   This means that each one-sided inverse of a square matrix over that group ring is two-sided.
3. At \(p=2\), use [C604](Yin_C_A0604_v1.md#the-case-of-an-involution) to put
   \[
        K=\{g\in G:1-g\in I\},\qquad
        H=\{s\in S:\{s u s^{-1}u^{-1}:u\in K\}\text{ is finite}\}.
   \]
   For \(1\ne g\in K\), put \(P_g=(1-g)/2\) and take any \(b\in\mathbb ZG\) with
   \[
             P_g-b\in2O,\qquad
             O=\theta_G(R_2(G))\cap\mathbb Z[1/2]G .
   \]
   Such \(b\) exist.
   The group \(F=\langle g,\operatorname{supp}(b|_H)\rangle\), where restriction retains just the terms in the subgroup, has
   \[
                    \liminf_{n\to\infty}\frac{\log |D^n|}{\sqrt n}>0     \tag{2}
   \]
   for every finite symmetric generating set \(D\) of \(F\) containing the identity.
   In particular if (1) holds for every \(D\subseteq H\) then \(K\) is trivial and \(I\) has no element supported on exactly two labels.

Even when \(S\) is locally finite, its intersections in (1) can involve successively larger finite subgroups.
The statements with generating sets inside \(S\) or \(H\) use intrinsic growth only.
We give quantitative estimates below.
These results use no determinant hypothesis on higher direct powers, and leave the general comparison and the lower bounds of A0006 open.

## Argument

### A lower bound from translates

Let \(U\) be a discrete group and \(\mathcal A\) a subring of \(\mathbb Z[1/p]U\) containing \(\mathbb ZU\), with nonnegative logarithmic determinant on every scalar in the ring.
Let \(E_j\) be finite subsets of \(U\) for \(j\ge1\).
Assume there are \(h_j\in\mathbb Z U\) supported on \(E_j\) with
\[
           p^{-j}h_j\in\mathcal A,\qquad
           \bar h_j=v\ne0 \quad(j\ge1),\qquad
           s=|\operatorname{supp}v| .                                  \tag{3}
\]
For every finite nonempty \(\Omega\subset U\) we have
\[
     \sum_{j\ge1}|\{u\in U:E_j u\subseteq\Omega\}|
                             \le s|\Omega|\log_p|\Omega|.                 \tag{4}
\]
In particular suppose \(B_n\subset U\) are increasing finite sets, \(B_0=\{1\}\), \(B_iB_j\subseteq B_{i+j}\) and \(E_j\subseteq B_j\).
Then
\[
             \liminf_{n\to\infty}\frac{\log|B_n|}{\sqrt n}
                                  \ \ge\ \sqrt{\frac{2\log p}{s}} .      \tag{5}
\]
Also if \(T\subset U\) is finite nonempty and \(|B_nT|\le C|T|\), then \(n\le sC\log_p(C|T|)\) by (4) with \(\Omega=B_nT\).

To prove (4), for \(r=|\Omega|\) use
\[
     V_j=\{\bar x:x\in\mathbb Z^\Omega,\ p^{-j}x\in\mathcal A\}
                       \subseteq\mathbb F_p^\Omega .
\]
As in [C473 (4)](Yin_C_A0473_v1.md#a-bound-on-the-number-of-denominators),
\[
                             \sum_{j\ge1}\dim V_j\le r\log_p r .
\]
Indeed the additive quotient \((\mathcal A\cap\mathbb Q^\Omega)/\mathbb Z^\Omega\) has order at most \(r^r\).
Two distinct representatives in the same box of side \(1/r\) of the half-open unit cube would have a nonzero difference of coefficient norm strictly less than one.
Its regular operator has norm less than one and its support projection has positive trace, contradicting the logarithmic determinant bound.
The subgroup killed by \(p^j\) maps onto \(V_j\) by sending the class of \(x/p^j\) to \(\bar x\), with kernel killed by \(p^{j-1}\) and equal to that entire preceding subgroup.
This gives the dimension sum.

For each eligible \(u\) in (4), \(vu\in V_j\) by (3).
The union of the supports of these translates has size at least the number of eligible elements, by fixing one label in \(\operatorname{supp}v\).
Any basis of their span chosen from the translates covers that union with sets of size \(s\).
Thus the number of eligible elements is at most \(s\dim V_j\), giving (4).

Write \(b_n=|B_n|\), \(C_n=\sum_{i=0}^{n-1}b_i\) and \(\gamma=(\log p)/s>0\).
For \(1\le j\le n\), all \(u\in B_{n-j}\) qualify with \(\Omega=B_n\).
Consequently \(b_n\log b_n\ge\gamma C_n\).
Since \(C_n\to\infty\), for all large \(n\)
\[
             \frac{b_n}{C_n}\ge\frac{\gamma}{\log C_n}.
\]
This follows from the preceding inequality when \(b_n\le C_n\) and from the left side exceeding one otherwise.
Hence
\[
    (\log C_{n+1})^2-(\log C_n)^2
                  \ge 2\log C_n\log(1+\gamma/\log C_n)=2\gamma+o(1).
\]
Summing and using \(nb_n\ge C_n\) proves (5).

### Ambient word lengths

For \(U=G,S\) put \(O=\theta_G(R_p(G))\cap\mathbb Z[1/p]G\) and let \(\mathcal A_U\) be the ring generated by all \(a|_U\) with \(a\in O\).
By [C604 (1)](Yin_C_A0604_v1.md#the-determinant-bound-and-finite-subgroups) each such ring has nonnegative logarithmic determinant on all of its elements.
If \(\theta_G\) fails to be injective, divide a nonzero element of its kernel by the largest common power of \(p\) in its coefficients.
The [division property of C587](Yin_C_A0587_v1.md#rational-operations-and-powers-of-a-prime) keeps it in \(R_p(G)\) and its evaluation is still zero.
Translate on the left to have a unit coefficient at the identity.
Write the result as \(x=B(I-pZ)^{-1}C\) with integral data by the normalization there.
Take
\[
                  h_j=\left.\left(\sum_{i=0}^{j-1}p^i BZ^i C\right)
                                   \right|_S .
\]
The unreduced polynomial represents \(x\) modulo \(p^j\), so \(p^{-j}h_j\in\mathcal A_S\) by C604 (1).
All reductions are \(v=\bar x|_S\ne0\).
Each label is a product of length at most \(j+1\) from a fixed finite symmetric set \(D_0\) containing the identity and the labels of the three matrices, as in [C597 (7)](Yin_C_A0597_v1.md#support-of-a-rational-expression-and-the-normal-subgroup).
Take \(D=D_0^2\), \(E_j=B_j=S\cap D^j\) and \(U=S\).
Formula (5) contradicts (1).

### Fixed columns and intrinsic lengths

Let \(X\in M_m(I)\) and let \(Xw=w\) for a nonzero column over \(\mathbb F_pG\).
Use representatives of the cosets \(uS\) to write the group algebra as a free right \(\mathbb F_pS\)-module.
Retain only the finite list of positions of \(w\), each indexed by a component and a representative.
The matrix \(Y\) on this list, obtained by cutting both input and output to those positions, still fixes the column \(w'\) of retained coefficients.
Its entries have the form
\[
                        (u^{-1} X_{ab} t)|_S .
\]
The element inside the restriction belongs to \(I\), since the latter is a two-sided ideal by [C587](Yin_C_A0587_v1.md#two-evaluations-of-an-inverse) and surjectivity of reduction from \(R_p(G)\).
By [C604 (1)](Yin_C_A0604_v1.md#the-determinant-bound-and-finite-subgroups) at \(j=1\), for any integral lift \(Y_0\) over \(S\), each entry of \(Y_0/p\) belongs to \(\mathcal A_S\).
This follows first by lifting the unrestricted element and then restricting, and arbitrary lift changes add integral elements after division.

Choose an integral lift \(w_0\) over \(S\).
Fix a nonzero component \(v\) of \(w'\), and let \(h_j\) be the corresponding component of \(Y_0^j w_0\).
The divided sums in (3) lie in \(\mathcal A_S\) since \(p^{-j}Y_0^j=(Y_0/p)^j\).
Their numerators have the same reduction \(v\) since \(Y^jw'=w'\).
Now \(D_0\) can be taken inside \(S\), containing the labels of \(Y_0,w_0\), their inverses and the identity.
With \(D=D_0^2\), \(E_j=B_j=D^j\), (5) contradicts the condition in part 2.

This excludes in particular nonzero idempotent matrices over \(I\), since any nonzero column of such a matrix is fixed.
For matrices \(A,B\) over \(\mathbb F_pG\) with \(AB=I_m\), take integral lifts \(A_0,B_0\).
The matrix
\[
                        I_m-B_0(A_0B_0)^{-1}A_0
\]
vanishes in the affiliated algebra by [the argument of C604](Yin_C_A0604_v1.md#finite-subgroups-and-idempotents).
Its reduction \(I_m-BA\) is an idempotent matrix with entries in \(I\), hence zero.
The [specialization of C587](Yin_C_A0587_v1.md#the-bordered-test-and-stable-finiteness) passes this to all fields of characteristic \(p\).

### The two projections for an involution

Use \(p=2\) and take \(g,b,F\) from part 3.
By [C604](Yin_C_A0604_v1.md#the-case-of-an-involution), \(K\) is a normal elementary abelian \(2\)-subgroup contained in \(H\).
The ring \(\mathcal A_H\) has the required determinant bound and contains every \(P_u\) for \(u\in K\).
It also contains \((P_g-b|_H)/2\) by restricting an element of \(O\).

The subgroup \(A\le K\) generated by the \(F\)-conjugates of \(g\) is **finite**, even if \(F\) is infinite.
Indeed, in additive notation for \(K\), each generator \(r\) of \(F\) acts by a linear map with \((\operatorname{Ad}r-I)K\) finite dimensional by the definition of \(H\).
The sum of these spaces over a finite symmetric generating set, together with the span of \(g\), is finite dimensional and invariant under every generator.
Thus \(A\) is finite, nontrivial, normal in \(F\) and contained in \(F\).

Form the central projection of \(\mathbb Q F\)
\[
                      Q=|A|^{-1}\sum_{a\in A}a .
\]
It is the product of \(1-rP_g r^{-1}\) over one representative \(r\in F\) for each element of the conjugacy orbit.
Indeed the averaging projections for the generating involutions commute and their product averages over the subgroup they generate, with equal multiplicity by the homomorphism from a product of groups of order two.
Using the same order of the factors, put \(c=\prod_r(1-r(b|_H)r^{-1})\in\mathbb ZF\).
Then \(Q\in\mathcal A_H\) and \(Q-c\in2\mathcal A_H\), by replacing one factor at a time.
In particular
\[
                 \frac{(1-c)Q}{2},\qquad
                 \frac{c(1-Q)}2\qquad\text{belong to }\mathcal A_H .
\]
Take a nontrivial sign character \(\psi\) of \(A\) and put
\[
                         V=\sum_{a\in A}a,\qquad W=\sum_{a\in A}\psi(a)a .
\]
We have \(QV=V\) and \(QW=0\), the second by the zero sum of a nontrivial character.
For each \(j\ge1\) let \(m\) be the least power of two at least \(j\), and set
\[
                       h_j=(1-c)^m V+c^m W .
\]
Because \(Q\) commutes with \(c\), the preceding two divided elements raised to the \(m\)-th power and multiplied by \(V,W\), respectively, give \(2^{-m}h_j\) upon addition.
In particular \(2^{-j}h_j\in\mathcal A_H\).
Modulo two, \(V=W\) and \((1-c)^m+c^m=1\) since \(m\) is a power of two.
Thus the common reduction is the nonzero sum of the elements of \(A\), without any commutation requirement between \(W\) and \(c\).

For a finite symmetric generating set \(D\) of \(F\) containing the identity, choose an integer \(a\ge1\) with \(A\cup\operatorname{supp}c\subseteq D^a\).
Since \(m<2j\), the sets \(E_j=B_j=D^{2aj}\) meet (3) in \(U=H\).
By (5) and monotonicity between multiples of \(2a\) this gives (2).
The last assertion follows from the [two-term classification of C598](Yin_C_A0598_v1.md#bordered-matrices-and-two-term-residues).

## Current assessment

[Selected decision](#decision-reviewed-growth-at-one-prime)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-14T14:04 |
| status | open |
| reason | Counting all precisions together gives a growth restriction. The two complementary sign sums allow estimates inside the subgroup generated by an integral representative. The proof and applications await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All three implications, quantitative translate and growth bounds (4)–(5) and the finite set expansion consequence. |
| argument | [Argument](#argument) | Whole proof including the change between ambient and intrinsic word lengths, the fixed vector over the radical and the two sign sums. |
| dependency | [C473](Yin_C_A0473_v1.md#a-bound-on-the-number-of-denominators) | Additive denominator count (4) there, rederived under the scalar hypothesis here. |
| dependency | [C604](Yin_C_A0604_v1.md#the-determinant-bound-and-finite-subgroups) | Ring estimates for the radical, for [the subgroup at an involution](Yin_C_A0604_v1.md#the-case-of-an-involution) and the finite column and defect arguments. |
| dependency | [C587](Yin_C_A0587_v1.md#rational-operations-and-powers-of-a-prime) | Evaluation, normalization and division, and [finite-field specialization](Yin_C_A0587_v1.md#the-bordered-test-and-stable-finiteness). |
| dependency | [C598](Yin_C_A0598_v1.md#bordered-matrices-and-two-term-residues) | Two-term classification in the kernel residue. |
| support | [C597](Yin_C_A0597_v1.md#support-of-a-rational-expression-and-the-normal-subgroup) | Length of the labels in the geometric series after normalizing a pivot. |

### Decision reviewed-growth-at-one-prime

| Field | Value |
| --- | --- |
| date | 2026-12-14T14:31 |
| status | proved |
| reason | The translated supports give a dimension sum at all precisions, yielding the growth estimate with its stated constant. The fixed columns and the two sign sums admit lifts in intrinsic balls without an assumption about distortion. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All three implications, quantitative translate and growth bounds (4)–(5) and the finite set expansion consequence. |
| argument | [Argument](#argument) | Whole proof including the change between ambient and intrinsic word lengths, the fixed vector over the radical and the two sign sums. |
| dependency | [C473](Yin_C_A0473_v1.md#a-bound-on-the-number-of-denominators) | Additive denominator count (4) there, rederived under the scalar hypothesis here. |
| dependency | [C604](Yin_C_A0604_v1.md#the-determinant-bound-and-finite-subgroups) | Ring estimates for the radical, for [the subgroup at an involution](Yin_C_A0604_v1.md#the-case-of-an-involution) and the finite column and defect arguments. |
| dependency | [C587](Yin_C_A0587_v1.md#rational-operations-and-powers-of-a-prime) | Evaluation, normalization and division, and [finite-field specialization](Yin_C_A0587_v1.md#the-bordered-test-and-stable-finiteness). |
| dependency | [C598](Yin_C_A0598_v1.md#bordered-matrices-and-two-term-residues) | Two-term classification in the kernel residue. |
| support | [C597](Yin_C_A0597_v1.md#support-of-a-rational-expression-and-the-normal-subgroup) | Length of the labels in the geometric series after normalizing a pivot. |
| review | [Independent finding R564](../audits/reviews/Yin_R_A0564_v1.md#finding) | All three results, the finite expansion estimate, the constant in (5), the distinction between the two lengths and the complementary terms at an involution. |
