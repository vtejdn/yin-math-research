---
author: Yin
---

# Which finite tensors in a diagonal orbit can come from the group algebra?

A common left translate in two variables is still a simple tensor.
Closing the span of those translates in Hilbert norm can allow infinitely many coefficients.
For the complementary projections below the tensors of finite length in that closed span are exactly the finite sums of translates.
Their coefficient supports admit a linear bound in the tensor length.
The construction uses a single free letter in a real change of coordinates.

## Statement

### A projection and its translates

Let \(K\) be a countable torsion-free discrete group, \(0<p_0<I\) a projection in \(\mathcal N(K)\) with real matrix entries on the group basis, and let
\[
       G=K*\langle u\rangle,\qquad |\langle u\rangle|=\infty,\qquad
       v=(u-tI)(I-tu)^{-1},\quad 0<t<1,\qquad
       p=v p_0 v^*,\qquad q=I-p .
\]
Use the group trace and left convolution in \(M=\mathcal N(G)\).
Choose **any** bounded positive \(\zeta,\gamma\in M\) with supports \(p,q\) respectively.
Use also \(\zeta,\gamma\) for the corresponding identity columns in \(H=\ell^2(G)\).
In the convention of [C936](Yin_C_A0936_v1.md#finite-rank-boundaries) put
\[
       a(h)=\zeta(h^{-1}),\qquad b(h)=\overline{\gamma(h^{-1})},
       \quad w=a\otimes b,\qquad
       J\delta_g=(\lambda_g\otimes\lambda_g)w .
\]
The following assertions hold.

1. \(J\) extends to a bounded operator \(H\to H\otimes_2 H\) bounded below by a positive constant, which may depend on the data.
2. If \(Jh\) has finite complex tensor rank \(m>0\), then
   \[
                         |\operatorname{supp}h|\le 6m-2 .           \tag{1}
   \]
   In particular the algebraic tensors in the closed span of the \(J\delta_g\) are exactly the finite linear combinations of those vectors.
3. Put \(F=\mathcal D(w)\) over the Gaussian tracial algebra \(\mathcal Q\) of [C936 (1)](Yin_C_A0936_v1.md#two-gaussian-fields).
   As subsets of \(L^0(\mathcal Q)\),
   \[
         \{Z\in L^0(M): ZF\in\mathcal D(H\otimes_{\mathbb C} H)\}
                          =\mathbb C G .                            \tag{2}
   \]
   The first algebra is embedded as deterministic fields.
   For any \(Z\in L^0(\mathcal Q)\) with \(ZF\) in the indicated algebraic image, either \(Z\in\mathbb CG\) or
   \[
                \liminf_{t'\to\infty}
                t'\,\tau_{\mathcal Q}\big((|d Z e|-t'I)_+\big)>0
                     \quad\text{for all } d,e\in L^0(M)^\times .    \tag{3}
   \]
   Infinite values are allowed.
   For \(Z\in\mathbb CG\), (1) bounds its coefficient support when \(m\) is the tensor rank of \(\mathcal D^{-1}(ZF)\ne0\).

## Argument

### A norm identity and a spectral gap

Let \(\mathcal I\delta_k=\delta_{k^{-1}}\) be complex linear, \(h^\vee(k)=h(k^{-1})\) and \(M_f\) multiplication on sites by \(f\).
Read the two tensor coordinates as row and column of a Hilbert–Schmidt operator, with the entries unchanged.
Then
\[
                 Jh=\mathcal I\,\zeta M_{h^\vee}\gamma\,\mathcal I .
                                                                      \tag{4}
\]
Indeed \(h=\delta_g\) inserts the column \(\zeta\delta_{g^{-1}}\) and the adjoint of the column \(\gamma\delta_{g^{-1}}\) by self-adjointness.
Inversion of the two indices gives exactly \((\lambda_g a)\otimes(\lambda_g b)\).
This proves (4) first on finite supports, and the bound \(\|\zeta\|\|\gamma\|\) permits extension in Hilbert–Schmidt norm.
Tensor rank is the ordinary operator rank.

Write \(p_s=p(s,e)\).
The series
\[
          v=\sum_{i\ge0} v_i u^i,\qquad
          v_0=-t,\qquad v_i=(1-t^2)t^{i-1}\quad (i\ge1)
\]
converges absolutely and defines a unitary, since its scalar function has modulus one on the circle.
The projection \(p\) is real.
For \(k\in K\setminus\{e\}\) and \(i,j\ge0\), the nonidentity coefficient at \(u^i k u^{-j}\) is
\[
                          v_i v_j\,p_0(k,e).                       \tag{5}
\]
All nonidentity coefficients occur at such words.
Indeed the scalar part of \(p_0\) is unchanged and the remaining words are distinct by free product normal form.
The computation holds by square norm expansion of \(p_0\) and absolute convergence of the two outer series.
Choose \(g\ne e\) in \(K\) with \(p_0(g,e)\ne0\), possible since \(p_0\) is a nontrivial projection.
The two words \(g,ug\) have nonzero coefficients and freely generate a group of rank two.
Indeed \(g,u\) do so by infinite order and the normal form, and the change to \(g,ug\) has inverse given by \(u=(ug)g^{-1}\).

For \(f\in H\), the two off-diagonal blocks of \(M_f\) relative to \(p,q\) are transposes because \(p,q\) are real orthogonal projections.
Thus
\[
          2\|pM_f q\|_{\rm HS}^2
             =\|[p,M_f]\|_{\rm HS}^2
             =\sum_s |p_s|^2\,\|\lambda_s f-f\|_2^2
             \ \ge\ c\|f\|_2^2                                      \tag{6}
\]
for some \(c>0\).
The entry at \((k,l)\) is \(p_{kl^{-1}}(f(l)-f(k))\) for the commutator.
For the inequality use the two free generators just exhibited.
On every right coset their undirected graph is a tree of degree four.
A finite set of vertices has at least twice as many edges leaving it as vertices, since each internal edge counts twice in the degree sum and there are at most as many internal edges as vertices.
For a finitely supported \(f\) integrate this edge inequality over superlevel sets of \(|f|^2\).
Then
\[
  2\|f\|_2^2\le
            \sum_{\{k,l\}} \big||f(k)|^2-|f(l)|^2\big|
     \le\Big(\sum_{\{k,l\}}|f(k)-f(l)|^2\Big)^{1/2}\sqrt8\,\|f\|_2.
\]
The last squared difference sum is the sum for the two generators, each edge counted once.
The result extends by density.

The two positive weights can have unbounded inverses on their supports.
Let \(p_\epsilon,q_\epsilon\) be their respective spectral projections on \([\epsilon,\infty)\).
For a group projection \(D\),
\[
                 \|D M_f\|_{\rm HS}=\|M_f D\|_{\rm HS}
                                  =\sqrt{\tau(D)}\,\|f\|_2
\]
by the constant diagonal.
Consequently replacing \(p,q\) in the left norm of (6) by \(p_\epsilon,q_\epsilon\) changes that norm by at most
\[
          \big(\sqrt{\tau(p-p_\epsilon)}
                 +\sqrt{\tau(q-q_\epsilon)}\big)\|f\|_2 .
\]
Fix a small enough \(\epsilon>0\) that the compressed norm retains a positive lower bound times \(\|f\|_2\).
Since
\(\|\zeta M_f\gamma\|_{\rm HS}\ge\epsilon^2\|p_\epsilon M_f q_\epsilon\|_{\rm HS}\)
by inverse multiplication on the two cuts, (4) proves assertion 1.

### A finite rank commutator cannot see infinitely many sites

Let \(f=h^\vee\) and suppose (4) has rank \(m\).
Then \(pM_f q\) has the same rank.
Indeed \(\gamma H\) is dense in \(qH\), and \(\zeta\) is injective on \(pH\).
Finite rank of \(\zeta M_f\gamma\) first implies that \(pM_f\gamma H\) has dimension \(m\).
It is closed and equals \(pM_f qH\) by density.
Taking the transpose, \(qM_f p\) also has rank \(m\).
Its input and output corners are both orthogonal to the corresponding ones of \(pM_f q\), so
\[
                             \operatorname{rank}[p,M_f]=2m=:r .
\]

First at most \(r\) distinct cosets \(U k\), \(U=\langle u\rangle\), can meet the support of \(f\).
In fact take finitely many sites \(k_i\) in that support from distinct such cosets.
In the column \(k_i\), rows \(g u^{-n}k_i\) for all sufficiently large \(n\) have nonzero commutator entry by (5), since \(f\) tends to zero away from finite sets.
The same rows have zero entries in all the other chosen columns when \(n\) is large enough.
Indeed \(k_i k_j^{-1}\notin U\) for \(j\ne i\).
The reduced form of \(g u^{-n}k_i k_j^{-1}\) then has at least two nontrivial \(K\)-syllables for large \(n\), excluded by (5).
Thus the chosen columns are independent.

Let \(d\), \(1\le d\le r\), count the cosets that meet the support.
Use the tree with vertices the cosets \(U k,K k\), and each site \(k\) an edge between them.
This is the free product tree with right cosets, obtained by inverting indices in the usual tree.
Alternatively, successive steps between sites multiply on the left by letters from alternating factors, so a reduced closed path is impossible and the graph is connected.
Let \(\mathcal T\) be the smallest subtree joining the \(d\) marked \(U\)-vertices.
The total number of its edges incident at marked vertices is at most \(2d-2\).
For \(d=1\) it has no edges.
Otherwise all leaves are marked and summing degree minus two over the finite tree gives \(-2\), with nonnegative terms at the unmarked vertices.

Call a site \(k\) in the support good if its edge from \(U k\) is outside \(\mathcal T\).
There are at most \(2d-2\) other sites.
For a good site, the row \(g k\) is at an unmarked \(U\)-vertex reached by two edges from \(U k\) through \(K k\).
The path starts outside \(\mathcal T\), and \(g\ne e\).
In particular \(f(g k)=0\).
The distance from \(U g k\) to any other marked \(U\)-vertex is at least four.
A nonzero matrix coefficient in (5) connects \(U\)-vertices at distance two, so this row is zero on columns at the other marked vertices.

For good sites on a common coset write \(k_i=u^{n_i}k_0\) with the \(n_i\) in strictly increasing order on any finite sublist.
The row at \(g k_i\) and column at \(k_j\) use the coefficient at \(g u^{n_i-n_j}\).
By (5) it vanishes for \(n_i>n_j\) and equals \(v_0^2p_0(g,e)\ne0\) when the indices coincide.
The column factor in the commutator is \(f(k_j)\ne0\).
These triangular blocks thus have full rank, simultaneously on any finite list of good sites.
There are at most \(r\) such sites.
The total is at most \(r+2d-2\le3r-2=6m-2\), as desired.

### Equality in the deterministic algebra

The left cyclic spaces of \(\zeta,\gamma\) on the trace Hilbert space are \(Hp,Hq\) in the right multiplication convention, by [C157](Yin_C_A0157_v1.md#rank-one-commutator-sums-on-one-fixed-marking).
Here \(Hp\) is the space of square integrable vectors fixed by right multiplication by \(p\), whereas \(pH\) above uses the left multiplication.
The two spaces in the right convention are orthogonal and complementary.
Thus [C936 (3)](Yin_C_A0936_v1.md#two-gaussian-fields) gives \(FF^\dagger=I\) and a deterministic input support, since \(G\) is torsion-free by free product normal form.

For any \(Z\in L^2(M)\) write \(h=Z\delta_e\) in the tracial vector convention.
We have
\[
                        ZF=\mathcal D(Jh).                         \tag{7}
\]
Indeed [the two isometries of C936](Yin_C_A0936_v1.md#the-two-isometries) prove it on finite supports, and the right side is continuous in square norm by assertion 1.
For the left side, convergence in measure of \(Z\) suffices for convergence in measure of the product with the fixed \(F\).
Uniqueness of the measure limit proves (7).
In particular \(\|ZF\|_2\ge c'\|Z\|_2\) for some \(c'>0\).

Now take any deterministic affiliated \(Z\) with \(ZF\) square integrable.
Use the bounded operators \(Z_n=1_{[0,n]}(|Z^*|)Z\).
Then \(c'\|Z_n\|_2\le\|Z_n F\|_2\le\|ZF\|_2\).
Increasing the cut proves \(Z\in L^2(M)\), so (7) applies.
If \(ZF\) is the image of an algebraic tensor, injectivity gives that very tensor as \(Jh\).
By (1) and the lower bound on \(J\), \(h\) has finite support, including when it is zero.
Thus \(Z\in\mathbb C G\).
The converse follows immediately on finite supports.
This proves (2).

Finally, if \(Z\) is any affiliated operator with \(ZF\) in the algebraic image, the numerator \(ZF\) is a complex Gaussian linear row supported on the input support of \(F\).
The ratio obtained by right multiplication by \(F^\dagger\) is \(Z\).
By [C940](Yin_C_A0940_v1.md#decision-reviewed-gaussian-tail), failure of (3) for a single deterministic pair implies \(Z\in L^0(M)\), hence \(Z\in\mathbb CG\) by (2).
For a group polynomial, identity weights give zero liminf, so the two cases are disjoint.

## Current assessment

[Selected decision](#decision-reviewed-finite-diagonal-orbit)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T12:13 |
| status | open |
| reason | Identify precisely the deterministic part of the constrained equation after a real free conjugation and bound the size of the surviving finite tensors. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Any nontrivial real projection on the given subgroup, one free letter, arbitrary positive bounded weights on the complementary supports, a uniform lower bound for each fixed choice, the linear support estimate and exact deterministic and tail alternatives. |
| argument | [Argument](#argument) | Two free coefficients give the gap, the transpose gives both corners, and right cosets and the finite joining tree count the support. Affiliated truncations identify the deterministic algebra. |
| dependency | [C157](Yin_C_A0157_v1.md#rank-one-commutator-sums-on-one-fixed-marking) | The two left cyclic subspaces using the right supports of the positive elements. |
| dependency | [C936](Yin_C_A0936_v1.md#decision-reviewed-boundary-differential) | Tensor convention, isometries and shift law, full output and deterministic input support. |
| dependency | [C940](Yin_C_A0940_v1.md#decision-reviewed-gaussian-tail) | The criterion for a Gaussian row ratio after fixed deterministic weights. |
| dependency | [FK86](../audits/literature/FK86/Yin_U001.md#measure-topology-interface) | Uniqueness of tracial measure limits and continuity of products. |
| support | [C399 v3](Yin_C_A0399_v3.md#classes-and-tree-actions) | Tree convention. The free product tree and counting argument used here are also verified directly. |

### Decision reviewed-finite-diagonal-orbit

| Field | Value |
| --- | --- |
| date | 2026-12-20T12:18 |
| status | proved |
| reason | Real transposition recovers the other off-diagonal block. Counting the occupied sites at the two kinds of vertices forces finite support, and the gap passes through the positive weights by spectral cuts. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Any nontrivial real projection on the given subgroup, one free letter, arbitrary positive bounded weights on the complementary supports, a uniform lower bound for each fixed choice, the linear support estimate and exact deterministic and tail alternatives. |
| argument | [Argument](#argument) | Two free coefficients give the gap, the transpose gives both corners, and right cosets and the finite joining tree count the support. Affiliated truncations identify the deterministic algebra. |
| dependency | [C157](Yin_C_A0157_v1.md#rank-one-commutator-sums-on-one-fixed-marking) | The two left cyclic subspaces using the right supports of the positive elements. |
| dependency | [C936](Yin_C_A0936_v1.md#decision-reviewed-boundary-differential) | Tensor convention, isometries and shift law, full output and deterministic input support. |
| dependency | [C940](Yin_C_A0940_v1.md#decision-reviewed-gaussian-tail) | The criterion for a Gaussian row ratio after fixed deterministic weights. |
| dependency | [FK86](../audits/literature/FK86/Yin_U001.md#measure-topology-interface) | Uniqueness of tracial measure limits and continuity of products. |
| support | [C399 v3](Yin_C_A0399_v3.md#classes-and-tree-actions) | Tree convention. The free product tree and counting argument used here are also verified directly. |
| support | [BKW15](../audits/literature/BKW15/readme.md#yin) | Cheeger estimate on the four-regular tree in (6), by the coarea argument of Lemmas 3.4 and 3.5 in the intrinsic metric of edge length one half. |
| review | [R899](../audits/reviews/Yin_R_A0899_v1.md#finding) | All hypotheses and conclusions, including the linear bound without an optimality claim. The separate attribution question for the tree estimate is resolved by the BKW15 source inspection. |
