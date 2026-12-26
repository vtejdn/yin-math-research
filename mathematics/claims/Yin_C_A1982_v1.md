---
author: Yin
---

# Comparing positive matrices on permutation extensions of direct sums of free products

Start with a free product of two nontrivial groups other than the infinite dihedral case.
Take copies on a set of sites and let an arbitrary group act faithfully by permuting the sites.
In the reduced group algebra of this semidirect product, strict inequality of support traces for two positive matrices gives Cuntz subequivalence.
This works for direct powers and iterated restricted wreath products with **no amenability assumption** on the acting groups.

I obtained the estimates for Yin on 26 December 2026 UTC for the comparison hypothesis in [C1981 (1)](Yin_C_A1981_v1.md#statement) for [A0003](../tasks/Yin_T_A0003_v3.md#contract) and torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract).
The proof uses the decomposition by sites of [C1896](Yin_C_A1896_v1.md#compression-with-many-sites-at-once) and the two ends of a free translation as in [C1341](Yin_C_A1341_v1.md#testing-a-strict-bound-by-a-positive-matrix).
Here both ends are chosen for the prescribed coefficients, with many translations **in each entry** of a single rectangular matrix.
For context, [AGKP25, Theorems A and B](../audits/literature/AGKP25/Yin_U001.md#agkp25-u001) concern free groups and a class of acylindrically hyperbolic groups with rapid decay.
We use just the comparison convention from that source.

## Statement

Let \(H\) be a discrete group satisfying the following condition on subsets of \(H\).
For every finite \(L\subseteq H\) containing the identity and every positive integer \(m\), choose \(m\) elements \(w_a\in H\) and sets \(D_a^+,D_a^-\subseteq H\) such that
\[
 \begin{split}
      &w_a(H\setminus D_a^-)\subseteq D_a^+,\\
      &g D_a^\pm\cap D_c^\pm=\varnothing
       \quad(g\in L,\ (g,a)\ne(1,c)).
 \end{split}                                                        \tag{1}
\]
The two signs in each disjointness test are the same.
Every free product \(H=J*K\) of two nontrivial groups, at least one of which has more than two elements, satisfies (1).

Let \(Q\) be any discrete group acting faithfully by permutations on a nonempty set \(I\).
Use the restricted direct sum \(H^{(I)}\), with \(Q\) acting by \((q b)_s=b_{q^{-1}s}\), and set
\[
                    G=H^{(I)}\rtimes Q .
\]
This includes \(G=H\) with one site and trivial action group.
Write \(A=C_r^*(G)\), use left convolution, the group trace \(\tau\), and \(\mathrm t\) summed on matrix diagonals.
Use rank equal to the trace of the range projection.
For matrices, the real form of \(A\) means entries in the norm closure of \(\mathbb RG\).

### A bound for the compression

Take \(W,Z\) positive contractions over \(A\) of sizes \(b,k\) respectively, with \(b,k\ge1\).
Let \(E\) be any projection on \(\ell^2(G)^k\) with \(E\le Z\).
For each \(\epsilon>0\) there are matrices \(V\) of size \(b\)-by-\(k\) with
\[
 \begin{split}
           \|V\|&\le\sqrt b+\sqrt k+\epsilon,\\
           \|W^{1/2} V\xi\|
             &\ge\left(\sqrt{\mathrm t(W)}-\sqrt{\mathrm t(Z)}
                                -\epsilon\right)\|\xi\|
                              \qquad(\xi\in\operatorname{ran}E).
 \end{split}                                                        \tag{2}
\]
Each entry of \(V\) can be taken to be \(N^{-1/2}\) times a sum of \(N\) group elements of the base, for every sufficiently large \(N\).
For a finite list of \(W,Z\) in these sizes one \(V\) works for the whole list, and within each test for every allowed \(E\).
One can also take a single matrix for a finite list of leading rectangular submatrices of prescribed sizes, with (2) applied in their own sizes.

### Comparison in the reduced algebra

For \(a\in M_k(A)\), \(b_0\in M_b(A)\) positive,
\[
 \boxed{\quad \operatorname{rk}a<\operatorname{rk}b_0
    \ \Longrightarrow\quad
       a=\lim_{j\to\infty} v_j^* b_0 v_j\quad\text{in norm},
                   \quad v_j\in M_{b,k}(\mathbb CG).\quad}          \tag{3}
\]
For inputs in the real form one may take \(v_j\) over \(\mathbb Q G\).
The assertion uses the group trace on finite matrices, including when exactness of the reduced algebra has not been assumed.
It makes no assertion at equality.

Both conclusions hold for every group obtained from \(H\) by finite iterations of taking nonempty direct powers of finite degree and restricted wreath products with arbitrary discrete groups.
In fact one can iterate the displayed permutation construction itself.
If the initial group and the acting groups are torsion-free, all the resulting groups are torsion-free.

## Argument

### Choosing the subsets in a free product

In \(J*K\), consider an infinite reduced sequence of nonidentity syllables which is not eventually periodic.
For instance use a fixed syllable at every occurrence of one factor, and two choices on the other factor, making the second choice exactly at positions numbered by powers of two among occurrences of that factor.
Multiplication on the left by a nonidentity \(g\) cannot fix this infinite word.
After finitely many cancellations and at most one joining of syllables at the interface, the tail is unchanged up to a shift.
Equality with nonzero shift would give eventual periodicity.
With zero shift the products of equal sufficiently long initial segments before and after the multiplication would agree, forcing \(g=1\).

Write \(D(u)\) for the subset of finite reduced words starting with a finite prefix \(u\).
Take a sufficiently long common initial segment \(u\) of the chosen sequence that \(gD(u)\cap D(u)=\varnothing\) for each \(1\ne g\in L\).
Indeed for each such \(g\) there is a first discrepancy in the infinite word and it is determined on every extension of a prefix longer than the discrepancy position plus the length of \(g\) plus one.
All these tests are finite.
Choose \(2m\) distinct extensions \(u_a^\pm\) of equal length by using additional choices in the larger factor.
These words end in the same factor.
With \(c_0\) a nonidentity syllable of the opposite factor, put
\[
             D_a^\pm=D(u_a^\pm),\qquad
             w_a=u_a^+ c_0 (u_a^-)^{-1}.
\]
Unless an input word starts with \(u_a^-\), multiplication cannot cancel the entire inverse suffix.
Any partial joining at the last remaining syllable leaves a nonidentity element of the same factor there.
Thus the separating syllable and the positive prefix remain, proving (1).

### Choosing the sites

For the moment let \(W,Z\) be positive contractions with finite group support.
Keep the union of their supports, including for every test of a finite list.
Write each label in the form \(c u_q\) with \(c\in H^{(I)}\), \(u_q\) in the acting group.
Choose a finite nonempty \(F\subseteq I\) containing every occupied site of every \(c\).
For each \(q\ne1\) occurring, include also two sites \(s,q s\) with \(q s\ne s\), using faithfulness.
Set \(h=|F|\).
Choose \(L\) in (1) to include the identity and all coordinates of the \(c\)'s.

Use an index \(a=(l,i,j)\) for each row \(l\), column \(i\) and summand \(1\le j\le N\) in the largest rectangle required.
Invoke (1) with different indices \((s,a)\) for all these \(a\) and \(s\in F\), giving \(w_{s,a},D^\pm_{s,a}\).
Write \(w_a\) now for the base element with these coordinates at \(s\in F\) and identity elsewhere.
On the group basis indexed by \(b' u_t\), let \(P^\pm_{s,a}\) be the diagonal projection imposing \(b'_s\in D^\pm_{s,a}\).
Set \(P_a^\pm=\prod_{s\in F}P^\pm_{s,a}\).
For either sign and each tested entry \(z\) of \(W,Z\), one has
\[
              P_a^\pm z P_d^\pm
                    =\mathbf1_{a=d}\tau(z) P_a^\pm .                \tag{4}
\]
For \(q\ne1\), the coordinate at \(qs\) after multiplication by \(c u_q\) belongs to \(c_{qs} D^\pm_{s,d}\), disjoint from \(D^\pm_{qs,a}\) by (1) since the sites differ.
When \(q=1\) and \(c\ne1\), test at a nonidentity coordinate of \(c\).
For the identity label use pairwise disjointness at any one site.
This proves (4) by linearity.

### Estimating both ends

Take \(V_{li}=N^{-1/2}\sum_{j=1}^N w_{(l,i,j)}\).
As in C1896, decompose each translation over subsets \(T\subseteq F\) as the sum of
\[
            w_a R_{T,a},\qquad
      R_{T,a}=\prod_{s\in T}P^-_{s,a}\prod_{s\in F\setminus T}(I-P^-_{s,a}).
\]
Call the resulting matrix for \(T=\varnothing\) the matrix \(C\), and for \(T=F\) the matrix \(D\), including the normalization.
For any other \(T\) the corresponding matrix has norm at most \(N^{-1/2}\).
Indeed for a site in \(T\) the initial projections are pairwise orthogonal in every input column, even across \(j\).
At a site outside \(T\) the final projections are dominated by the corresponding \(P^+_{s,a}\) by (1), so are pairwise orthogonal in every output row.
Thus after squaring and summing the outputs the terms add, and for each input the sum of their squared norms before normalization is at most the squared input norm.

For \(C\) the final space in each summand lies in \(P_a^+\).
By (4), \(C^* W C\) is diagonal, with entries
\[
      (C^*W C)_{ii}=\frac1N\sum_{l,j}\tau(W_{ll})R_{\varnothing,(l,i,j)}
                         \ \ge\ (\mathrm t(W)-h/N)I.                \tag{5}
\]
In fact the weights are at most one, the lost projection at each index is at most the sum of the \(P^-_{s,a}\), and these sum to at most the identity at each fixed site.
For \(D\) the initial projections of all terms are \(P_a^-\).
Now \(D Z D^*\) is diagonal by (4) with
\[
     (D Z D^*)_{ll}
           =\frac1N\sum_{i,j}\tau(Z_{ii})\, w_{(l,i,j)}
                    P^-_{(l,i,j)} w_{(l,i,j)}^*
                 \ \le\ \mathrm t(Z) I .                            \tag{6}
\]
In particular \(\|C\|\le\sqrt b,\ \|D\|\le\sqrt k\) by using the identity matrices in the two calculations.
This gives the norm bound in (2) with error \((2^h-2)/\sqrt N\).
Since \(D E D^*\le D Z D^*\), (5)–(6) give the lower estimate in (2) with error at most
\(\sqrt{h/N}+(2^h-2)/\sqrt N\) by the triangle inequality and \(\|W\|\le1\).

For general inputs choose positive contractions \(W',Z'\) of finite support within \(\delta>0\) in norm, by approximation of the square roots followed by taking Grams and rescaling.
The same construction for the primed pair gives
\[
       C^* W C\ge(\mathrm t(W)-2b\delta-h/N) I,\qquad
       D E D^*\le D Z D^*\le (\mathrm t(Z)+2k\delta) I .
\]
This uses just the norm bounds on \(C,D\) and trace continuity in the fixed sizes.
We do not need \(E\le Z'\).
Choose \(\delta\) small first, fix the finite set of sites and then take \(N\) large.
For a finite list take all approximants at once.
This proves (2), including its assertions about submatrices since distinct indices still give (4) on every chosen rectangle.

### Norm approximation of positive matrices

To prove (3) fix \(u>0\) and let \(E=\mathbf1_{[u,\infty)}(a)\).
Choose continuous functions \(0\le f,g\le1\) on the nonnegative axis with \(f=0\) on \([0,u/2]\), \(f=1\) on \([u,\infty)\), and \(g(v)=\min(1,L v)\) for \(L>0\) sufficiently large.
Then
\[
     E\le Z=f(a),\qquad
     \mathrm t(Z)\le\operatorname{rk}a<\mathrm t(W),\qquad
     W=g(b_0)\le L b_0 ,
\]
where the strict inequality follows by letting \(L\) grow.
Thus (2) gives \(E V^* b_0 V E\ge c E\) for some \(c>0\).
Use \(S=(a-u I)_+^{1/2}\) and \(T=S V^* b_0 V S\ge c S^2\).
For \(s>0\) take \(v=V S(T+s I)^{-1/2}S\) over \(A\).
Then
\[
            S^2-v^* b_0 v=s S(T+s I)^{-1} S,\qquad
              \|S^2-v^* b_0 v\|\le s/c .
\]
Indeed \((T+s I)^{-1/2} S^2(T+s I)^{-1/2}\le c^{-1} I\), which gives the same norm bound after reversing the two factors in the Gram product.
Since \(\|S^2-a\|\le u\), first approximate at this \(u\) and then let \(u\) decrease to zero.
Approximate each resulting rectangular \(v\) in norm by group-ring matrices closely enough for its own norm and \(\|b_0\|\).
In the real form all intermediate continuous real functions are available by real polynomial approximation, and \(V\) has real coefficients.
Density of rational coefficients in the reals gives the last assertion of (3).

### Iterating the action

Suppose \(G=H^{(I)}\rtimes Q\) as above, and \(Q'\) acts faithfully on another nonempty set \(I'\).
Splitting each copy in the restricted direct sum gives
\[
          G^{(I')}\rtimes Q'
       = H^{(I'\times I)}\rtimes \big(Q^{(I')}\rtimes Q'\big).
\]
The rightmost group acts by moving the first coordinate and by the corresponding permutations within the fibers.
An element acting trivially must first have trivial \(Q'\)-component by faithfulness on \(I'\), and then all components in \(Q\) are trivial by faithfulness on \(I\).
Thus the same proof applies to the combined action.
Finite direct powers use trivial actors and a restricted wreath product uses the left regular action of its acting group.
Finally restricted direct sums preserve torsion-freeness by coordinates, and a finite-order element of a semidirect product with torsion-free quotient must lie in the base.
This gives the torsion assertion.

## Current assessment

[Selected decision](#decision-reviewed-permutation-comparison)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-26T17:42 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Condition on translating subsets, free products, (2)–(3) with simultaneous and real choices, and iterations. |
| argument | [Argument](#argument) | Prefix choice, reduction to finitely many sites, the two diagonal estimates, norm approximation and the combined action. |
| support | [C1896](Yin_C_A1896_v1.md#compression-with-many-sites-at-once) | Prior decomposition by sites. The norm estimates for both ends are proved here. |
| support | [C1341](Yin_C_A1341_v1.md#testing-a-strict-bound-by-a-positive-matrix) | Earlier two-part estimate using independent free translations. |
| support | [C1981](Yin_C_A1981_v1.md#statement) | Identifies the finite matrix implication being supplied. |
| support | [AGKP25](../audits/literature/AGKP25/Yin_U001.md#agkp25-u001) | Definition and scope for comparison only. |

### Decision reviewed-permutation-comparison

| Field | Value |
| --- | --- |
| date | 2026-12-26T17:46 |
| status | proved |
| reason | I accept the proof, with disjointness tested separately for the two signs.
The real assertion uses finite matrices in the real form.
For countable groups in this class (3) supplies the whole comparison hypothesis of C1981. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Condition on translating subsets, free products, (2)–(3) with simultaneous and real choices, and iterations. |
| argument | [Argument](#argument) | Prefix choice, reduction to finitely many sites, the two diagonal estimates, norm approximation and the combined action. |
| support | [C1896](Yin_C_A1896_v1.md#compression-with-many-sites-at-once) | Prior decomposition by sites. The norm estimates for both ends are proved here. |
| support | [C1341](Yin_C_A1341_v1.md#testing-a-strict-bound-by-a-positive-matrix) | Earlier two-part estimate using independent free translations. |
| support | [C1981](Yin_C_A1981_v1.md#statement) | Identifies the finite matrix implication being supplied. |
| support | [AGKP25](../audits/literature/AGKP25/Yin_U001.md#agkp25-u001) | Definition and scope for comparison only. |
| review | [R1949](../audits/reviews/Yin_R_A1949_v1.md#finding) | Independent proof check for both ends, all mixed subsets, real approximation, simultaneous choices and iterations, with the roles of the four supporting references. |
