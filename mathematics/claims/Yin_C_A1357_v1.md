---
author: Yin
---
# A lower bound on the rank across a finite set for a zero divisor of least support

A scalar zero divisor gives a range projection whose matrix has rows and columns indexed by the group.
How small can the rank from a finite set of columns to the rows outside that set be?
The kernel of this block records finite vectors in both the range and its orthogonal complement.
Minimizing the rank in the presence of such a vector forces lower and upper bounds on every nonempty intersection of a minimizing set with a distinct right translate.
In the half-rank sign case, deleting coordinates from this set gives simultaneous restrictions on a family of denominators.

This project deduction was developed by a delegated researcher for Yin on 23 December 2026 UTC for [the amenable zero-divisor question](../tasks/Yin_T_A0002_v2.md#contract).

## Statement

### Finite sets and the rank of the exterior block

Let \(G\) be a torsion-free amenable discrete group.
Suppose \(x\) has least support size among the nonzero elements of \(\mathbb C[G]\) with a nonzero right annihilator in \(\mathbb C[G]\).
Translate and scale \(x\) so its coefficient at the identity \(1\) is one.
Put
\[
 S=\operatorname{supp}x,\qquad m=|S|,\qquad H=\langle S\rangle,
 \qquad R=\mathbb C[H],\qquad A=\overline{xR}\subseteq\ell^2(H).
\]
Use left convolution, let \(\pi\in\mathcal N(H)\) be the orthogonal projection onto \(A\), and write \(\rho=\tau(\pi)\) for its group trace at \(1\).
For a scalar convolution \(b\) let \(r(b)\) denote the trace of its range projection.
For a finite \(E\subset H\) denote the coordinate projection by \(P_E\).
For subspaces \(U\subseteq\ell^2(H)\) use the notation
\[
 U[E]=U\cap\mathbb C[E],\qquad
 d(E)=\dim A[E],\qquad d'(E)=\dim A^\perp[E],\qquad
 \lambda(E)=\operatorname{rank}\big((1-P_E)\pi P_E\big).
\]
Here \(\mathbb C[E]\) is the space of vectors supported in \(E\), and the dimensions and the block rank are ordinary complex ones.
Then
\[
 \lambda(E)=|E|-d(E)-d'(E),\qquad
 d(E)+d'(E)>0\quad\Longrightarrow\quad
 \lambda(E)\ge\left\lceil\frac{2m-1}{3}\right\rceil .             \tag{1}
\]
For every integer \(t\ge1\) such that \(m>32(t+3)^6\), the same implication holds with lower bound
\[
                   \left\lceil\frac{2m-1}{3}+\frac{t}{9}\right\rceil . \tag{2}
\]

Among the sets with \(d(E)+d'(E)>0\) choose \(F\) minimizing \(\lambda(E)\), then of least size among the minimizers.
Write
\[
 N=|F|,\qquad \ell=\lambda(F),\qquad d=d(F),\qquad d'=d'(F),
 \qquad k=d+d'=N-\ell .
\]
Then
\[
 \begin{split}
 &m\le N\le 2\ell,\qquad \ell\le m-1,\qquad
 k\ge 2(m-1-\ell),\\
 & k\le |F\cap Fg|\le \ell
           \qquad (g\in F^{-1}F\setminus\{1\}),\\
 & k\big(|F^{-1}F|-1\big)\le N(N-1).
 \end{split}                                                       \tag{3}
\]
If \(k=1\), then \(N=m\) and \(\ell=m-1\).
If \(k>1\), then \(d,d'>0\) and \(\ell\ge k+1\).

### Deleting coordinates

Set \(h=m-1-\ell\).
Whenever \(D\subset F\) and \(|D|<h\), there exists \(a\in R\) of rank one with \(|\operatorname{supp}a|<m\) such that \(\pi a\) and \((1-\pi)a\) are both supported in \(F\setminus D\).
Their range closures are \(A\) and \(A^\perp\), respectively.
In particular
\[
              \langle(F\setminus D)(F\setminus D)^{-1}\rangle=H .   \tag{4}
\]
If \(F\setminus D\) is covered by \(s\) distinct left cosets of a subgroup \(L<H\), then
\[
                s\min\{\rho,1-\rho\}\ge1                         \tag{5}
\]
with strict inequality when the union of the cosets is proper in \(H\).
This deletion assertion has no instances when \(h=0\).

### The half-rank sign case

Assume in addition that a sign character \(\chi:H\rightarrow\{1,-1\}\) satisfies \((x^\chi)^*x=0\), where \(b^\chi\) denotes coefficientwise multiplication by \(\chi\).
Then \(\rho=1/2\), \(d=d'\), \(k=2d\), and \(\ell\le\lambda(S)=m-2\).
Use \(F_\epsilon=\{f\in F:\chi(f)=\epsilon\}\) for \(\epsilon=\pm1\), and \(u=2\pi-1\).
The conclusions about \(F\setminus D\) in (4) and (5) hold for **every** \(D\subset F\) with \(|D|\le d-1\).
Each parity has at least \(d+2\) elements.
Put
\[
 J_F=\bigcap_{\epsilon=\pm1}
       \bigcap_{\substack{D\subset F_\epsilon\\ |D|=d-1}}
       \left\langle(F_\epsilon\setminus D)(F_\epsilon\setminus D)^{-1}\right\rangle .
                                                                    \tag{6}
\]
For some odd \(g\) in the support of \(u\delta_1\), the subgroup \(J_F\cap gJ_Fg^{-1}\) contains a finitely generated noncyclic subgroup.

If \(\ell<m-2\), then \(d\ge2\) and
\[
 N\le 2m-6,\qquad |F^{-1}F|\le 1+\frac{m(m+1)}4 .                  \tag{7}
\]
In this case every nonempty intersection \(F\cap Tg\), for \(g\in H\) and \(T\) the support of any nonzero finite vector in \(A\), has at least three elements.
In particular this holds for \(T=S\).
Also \(F\) contains no right translate of an \(m\)-element set \(B\) for which each \(g\in B^{-1}B\setminus\{1\}\) has exactly two representations \(g=b^{-1}b'\) with \(b,b'\in B\).
If \(d=2\) and \(\ell<m-2\), then \(N=m+1\) and deleting any single element of \(F\) gives the support of a zero divisor of least support in \(A\).

## Argument

### Finite vectors and restrictions

The subgroup \(H\) is countable, torsion-free and amenable.
Decomposing a nonzero right annihilator by right \(H\)-cosets and translating a nonzero component back into \(H\) gives one in \(R\).
Thus \(0<\rho<1\), and the [least support argument in C1092](Yin_C_A1092_v1.md#the-least-support-argument) gives
\[
                        \langle\operatorname{supp}(\pi\delta_1)\rangle=H .
                                                                    \tag{8}
\]
The support of \((1-\pi)\delta_1\) has the same nonidentity elements.
By [the finite kernel criterion in C1092](Yin_C_A1092_v1.md#densities-of-finite-solutions-and-outputs), every nonzero \(b\in R\) supported on fewer than \(m\) elements has \(r(b)=1\).
Here amenability ensures that a nonzero Hilbert space kernel would contain a nonzero finite vector.
Rank one means dense range and also injectivity, by equality of the traces of the initial and final projections.
A finite vector in \(A\) or \(A^\perp\) has its entire right orbit in the same space, hence has rank less than one.
Consequently any nonzero such vector has support size at least \(m\).
In particular \(m\ge2\), as a single nonzero monomial is invertible.

For \(v\in\mathbb C[E]\), the equation \((1-P_E)\pi v=0\) says exactly that both terms in \(v=\pi v+(1-\pi)v\) are supported in \(E\).
This gives the identity in (1).
The set \(S\) is admissible for the minimization since \(x\in A[S]\), giving \(\ell\le m-1\).
We have \(N\ge m\) and
\[
                    d,d'\le N-m+1 .
\]
Indeed restriction to any \(N-m+1\) coordinates of \(F\) is injective on each of the two spaces.
Adding these bounds gives \(k\ge2(m-1-\ell)\).
If \(k=1\), the bounds \(N\ge m\) and \(\ell\le m-1\) force \(N=m\).
If \(k>1\) and only one space is nonzero, removing a single point leaves a space of dimension at least \(k-1>0\), without increasing \(\lambda\), contrary to the choice of \(F\).

For any nonempty \(I\subseteq F\), let \(a_I,b_I\) be the ranks of restriction to \(I\) on \(A[F]\) and \(A^\perp[F]\), respectively.
Then
\[
 a_I+b_I=k-d(F\setminus I)-d'(F\setminus I)
         =|I|+\lambda(F\setminus I)-\ell .
\]
If \(F\setminus I\) is admissible its \(\lambda\) is strictly greater than \(\ell\).
Otherwise both restrictions are injective.
In particular
\[
                 |I|<k\quad\Longrightarrow\quad a_I+b_I>|I|.        \tag{9}
\]
Right translation preserves both spaces in the ambient Hilbert space, so the same conclusions hold with \(Fg\) in place of \(F\).

### Overlaps and differences

For either \(U=A\) or \(A^\perp\), the dimension of \(U[E]\) is supermodular in \(E\).
Indeed the intersection of two such spaces is the space on the intersection, and the sum lies in the space on the union.
Thus \(\lambda\) is submodular.
For \(g\ne1\) with \(I=F\cap Fg\ne\varnothing\), the intersection is proper in \(F\), since a nonempty finite set cannot be invariant under right translation by an element of infinite order.
The union is admissible, so
\[
              \lambda(I)\le2\ell-\lambda(F\cup Fg)\le\ell .
\]
Minimality of \(N\) forces \(d(I)=d'(I)=0\), proving \(|I|\le\ell\).

If \(|I|<k\), apply (9) to \(F\) and \(Fg\).
The four ranks sum to more than \(2|I|\).
However \(A[F]\) and \(A^\perp[Fg]\) have orthogonal restrictions to \(I\), because the inner product of any such two vectors is entirely on \(I\).
The same holds for \(A^\perp[F]\) and \(A[Fg]\).
The four ranks thus sum to at most \(2|I|\), a contradiction.
For \(k=1\) the lower bound is automatic from nonemptiness.

Each representation \(g=f^{-1}f'\) with distinct \(f,f'\in F\) contributes the point \(f'\in F\cap Fg\), and conversely.
There is at least one such pair since \(N\ge2\).
This gives \(k\le\ell\), hence \(N\le2\ell\), and counting all ordered pairs proves (3).

### Applying the product set inequalities

The set \(F\) cannot be contained in a right coset of a cyclic subgroup.
Otherwise a nonzero vector in \(A[F]\) or \(A^\perp[F]\), translated back, would be supported in a cyclic subgroup.
For an infinite cyclic subgroup convolution by a nonzero Laurent polynomial is injective on finite vectors on each of its right cosets, and the trivial subgroup gives the monomial case.
This would contradict the finite kernel criterion.
Consequently \(F^{-1}\) is in no left coset of a cyclic subgroup.

We use two established product set inequalities as stated by Böröczky, Pálfy and Serra in [arXiv:1009.6140v1, p. 2, (5)](../literature/pdf/BPS12--arxiv-v1.pdf#page=2) and [p. 3, Theorem 2 and its remark](../literature/pdf/BPS12--arxiv-v1.pdf#page=3).
The statements and thresholds in this edition were checked for this application, also following [the coset orientations in C103 v2](Yin_C_A0103_v2.md#torsion-free-product-sets-and-coset-regularity).
We accept these inputs at the stated scope without a review of the original proofs.

For \(k>1\), we have \(N=\ell+k\ge2k\ge4\).
Apply the Hamidoune–Lladó–Serra inequality (5) there to the ordered pair \(F^{-1},F\) in the torsion-free group \(H\).
The first factor lies in no left cyclic coset, and the second has at least four elements.
Thus \(|F^{-1}F|\ge2N+1\).
By (3), \(2k\le N-1\), so \(\ell\ge k+1\).
Together with \(k\ge2(m-1-\ell)\) this gives \(3\ell\ge2m-1\).
The same bound for \(k=1\) follows from \(\ell=m-1\) and \(m\ge2\).

If \(m>32(t+3)^6\) then \(N\ge m\) exceeds the threshold of Theorem 2 for the same ordered pair.
Hence \(|F^{-1}F|>2N+t\), and (3) gives \(k(2N+t)\le N(N-1)\) by integrality.
Therefore
\[
              \ell\ge k+1+\frac{kt}{N},\qquad
              3\ell\ge2m-1+\frac{kt}{N}.
\]
This suffices for (2) when \(k\ge N/3\).
Otherwise \(\ell>2k\ge4(m-1-\ell)\), so \(\ell>4(m-1)/5\).
This exceeds \((2m-1)/3+t/9\) since \(6m>21+5t\) under the size hypothesis.
The minimum \(\ell\) controls all the sets in (1) and (2).

### Dense ranges after a deletion

Let \(|D|<h\).
We have \(N-m+1=k-h\ge h\), so choose \(D\subseteq B\subseteq F\) with \(|B|=N-m+1\).
In the \(k\)-dimensional direct sum \(A[F]\oplus A^\perp[F]\) impose on \((w,z)\) the equations
\[
                        (w+z)|_B=0,\qquad w|_D=0 .
\]
There are at most \(k-h+h-1=k-1\) equations, so choose a nonzero solution.
Then \(a=w+z\ne0\) has support size at most \(m-1\), hence rank one.
As vectors \(w=\pi a\) and \(z=(1-\pi)a\) vanish on \(D\).
These same identities hold as convolution operators since both sides commute with right translations and agree on \(\delta_1\).
Density of the range of \(a\) now gives the asserted range closures.

For clarity, let \(Y\subseteq F\) support two finite vectors \(w,z\) whose convolution ranges have closures \(A,A^\perp\), respectively.
Each of their supports generates \(H\) by its left differences.
For instance, put \(K=\langle(\operatorname{supp}w)(\operatorname{supp}w)^{-1}\rangle\).
Right translating \(w\) by the inverse of an element of its support gives a vector supported in \(K\) with the same range closure.
Its convolution preserves each \(\ell^2(Kg)\), as does its adjoint, so its range projection \(\pi\) has \(\pi\delta_1\) supported in \(K\).
Apply (8), and use \(1-\pi\) for \(z\).
This gives (4) for \(Y=F\setminus D\).

Suppose that \(Y\) is contained in the union of a set \(\mathcal E\subset H/L\) of \(s\) left cosets, with \(L<H\) proper.
Each of \(w,z\) meets at least two of these cosets, since the left differences of a subset of a single \(bL\) lie in \(bLb^{-1}\).
As \(N\le2m-2\), at least one nonzero coset component of \(w\) has support size less than \(m\).
Convolution by this component is injective.
On inputs in \(\ell^2(L)\) it is exactly the component of convolution by \(w\) in the corresponding output coset.
Hence the restriction of \(w\) to these inputs is injective and has range in the part of \(A\) supported over \(\mathcal E\).

In the left coset coordinates of [C1098](Yin_C_A1098_v1.md#strict-compression-estimates), the restricted operator is a column over \(\mathcal N(L)\).
By polar decomposition its range projection has summed \(L\)-trace one.
Write \(\pi_{\mathcal E}\) for the compression to the indicated cosets.
It is a positive contraction of summed trace \(s\rho\), and the column's range projection lies under \(\mathbf 1_{\{1\}}(\pi_{\mathcal E})\).
If \(\mathcal E\ne H/L\), [the same compression calculation](Yin_C_A1098_v1.md#strict-compression-estimates) gives
\[
 \operatorname{tr}_L(\pi_{\mathcal E}-\pi_{\mathcal E}^2)
 =\sum_{b\in H}|(\pi\delta_1)_b|^2\,|b\mathcal E\setminus\mathcal E|>0
\]
by (8) and transitivity.
Thus \(s\rho\ge1\), strictly for a proper union, since the spectral projection at one is bounded above by \(\pi_{\mathcal E}^2\).
Using \(z\) and \(1-\pi\) gives the other half of (5).
This argument for (4) and (5) only needs the two vectors with the stated range closures on \(Y\).

### Simultaneous parity denominators

Under the sign hypothesis, [C1092](Yin_C_A1092_v1.md#consequences-of-least-support) gives \(\rho=1/2\) and \(\pi^\chi=1-\pi\), where the twist is implemented by the diagonal unitary of multiplication by \(\chi\).
Thus \(A^\chi=A^\perp\), \(d=d'\), and \(x,x^\chi\) witness \(\lambda(S)\le m-2\).
The selfadjoint unitary \(u=2\pi-1\) satisfies \(u^\chi=-u\).

Take any \(0\ne w\in A[F]\), and write \(w=w_++w_-\) for its parity components.
Since \(uw=w\) and \(u\) interchanges the parities,
\[
                     uw_+=w_-,\qquad uw_-=w_+ .
\]
Both components are nonzero.
At least one is supported on fewer than \(m\) points since \(N<2m\), so it has rank one.
Multiplication by \(u\) shows that the other has rank one as well.
Hence both are denominators in the sense of [C1098](Yin_C_A1098_v1.md#the-two-parity-supports), meaning that each has rank one and its product with \(u\) on the left is finite.
The identities
\[
               w=2\pi w_+,\qquad w^\chi=2(1-\pi)w_+
\]
give range closures \(A,A^\perp\), respectively.

For \(|D|\le d-1\) a nonzero \(w\in A[F]\) can be chosen to vanish on \(D\).
The preceding argument with \(Y=F\setminus D\) applies to \(w,w^\chi\), proving (4) and (5).
Each parity restriction on \(A[F]\) is injective, so \(|F_\epsilon|\ge d\).
For each parity and each deletion of \(d-1\) points from that parity, choose such a \(w\) and keep the denominator \(w_\epsilon\).
These are finitely many denominators.
The intersection \(J_0\) of the subgroups generated by the left differences of their actual supports is contained in \(J_F\), since a chosen component may vanish at further points.
By [C1098 on common denominators](Yin_C_A1098_v1.md#the-two-parity-supports), for some odd \(g\in\operatorname{supp}(u\delta_1)\) the subgroup \(J_0\cap gJ_0g^{-1}\) is not locally cyclic.
This gives the assertion for \(J_F\) by inclusion.
If either parity had at most \(d+1\) elements, one of the sets left after deletion in (6) would have at most two elements and its left differences would generate a cyclic subgroup.
This is impossible, proving \(|F_\epsilon|\ge d+2\).

### The case below the bound attained on the original support

On \(S\) each finite space has dimension one by the restriction bound on a set of size \(m\) and the two witnesses \(x,x^\chi\).
Thus \(\lambda(S)=m-2\).
If \(\ell<m-2\), then \(k=2d\ge4\) by (3), and \(N\le2\ell\le2m-6\).
The difference count in (3) gives
\[
 |F^{-1}F|-1\le\frac{N(N-1)}k
 \le\frac{(m-3+k)(m-4+k)}k\le\frac{m(m+1)}4 .
\]
Indeed \(4\le k\le\ell-1\le m-4\), and the function of \(k\) in the middle is \(k+2m-7+(m-3)(m-4)/k\), decreasing on this interval.
For the set \(B\) in the statement, \(|B^{-1}B|-1=m(m-1)/2>m(m+1)/4\), as \(m\ge8\) here.
Right translation conjugates its difference set and preserves this cardinality.
This proves the exclusion following (7).

For \(I=F\cap Tg\) of size one or two, the two ranks in (9) coincide by the sign twist, so the restriction of \(A[F]\) onto \(I\) is surjective.
If \(T=\operatorname{supp}v\) with \(0\ne v\in A\) finite, that restriction is orthogonal to the nonzero restriction of \(v^\chi g\in A^\perp\), a contradiction.
Finally \(d=2\) forces \(\ell\ge m-3\) by (3), hence \(\ell=m-3\) and \(N=m+1\) in the case under consideration.
A nonzero \(w\in A[F]\) vanishing at a prescribed point must use all remaining \(m\) points by minimality.
Its rank is less than one, so it is a zero divisor by the finite kernel criterion.

## Scope for the zero-divisor question

The example of [C1135](Yin_C_A1135_v1.md#decision-reviewed-sign-model) has no nonzero finite vector in either space, so no finite set qualifies for the minimization.
For a genuine sign pair we have not ruled out \(\ell<m-2\), nor would equality alone preclude the original pair.
The subgroup conclusion in (6) concerns some odd element and a simultaneous family of finite denominators.
It does not assert that every set left after a deletion is the exact support of a denominator.

## Current assessment

[Selected decision](#decision-reviewed-exterior-ranks)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-23T05:36 |
| status | open |
| reason | The proposed rank bound, multiplicity estimates and simultaneous deletion arguments await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exterior ranks, minimizing sets and their differences, deletions, parity denominators and the case below the rank on the original sign support. |
| argument | [Argument](#argument) | Restriction ranks, orthogonality on overlaps, small product sets, full range after deletions and the parity argument. |
| argument | [Limits](#scope-for-the-zero-divisor-question) | Outstanding cases and limits of the denominator conclusion. |
| dependency | [C1092](Yin_C_A1092_v1.md#decision-reviewed-exact-products) | Finite kernel criterion, generation by the support of the projection and the half-rank sign alternative. |
| dependency | [C1098](Yin_C_A1098_v1.md#decision-reviewed-sign-cosets) | Coset compression and its boundary term, and the subgroup conclusion for a finite nonempty family of denominators. |
| dependency | [BPS12, p. 2](../literature/pdf/BPS12--arxiv-v1.pdf#page=2) | Hamidoune–Lladó–Serra inequality (5) for the ordered pair of the inverse set and the minimizing set. |
| dependency | [BPS12, p. 3](../literature/pdf/BPS12--arxiv-v1.pdf#page=3) | Theorem 2 and its following threshold estimate for the same pair. |
| support | [C103 v2](Yin_C_A0103_v2.md#torsion-free-product-sets-and-coset-regularity) | Orientation and thresholds of the external product set estimates. |
| support | [C1135](Yin_C_A1135_v1.md#decision-reviewed-sign-model) | Comparison with the sign example having no nonzero finite vectors. |

### Decision reviewed-exterior-ranks

| Field | Value |
| --- | --- |
| date | 2026-12-23T05:47 |
| status | proved |
| reason | I accept the bounds and the restrictions on both parity supports. The overlap count uses the two complementary invariant spaces, and the argument requires nonzero finite vectors. It leaves the zero-divisor question open. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exterior ranks, minimizing sets and their differences, deletions, parity denominators and the case below the rank on the original sign support. |
| argument | [Argument](#argument) | Restriction ranks, orthogonality on overlaps, small product sets, full range after deletions and the parity argument. |
| argument | [Limits](#scope-for-the-zero-divisor-question) | Outstanding cases and limits of the denominator conclusion. |
| dependency | [C1092](Yin_C_A1092_v1.md#decision-reviewed-exact-products) | Finite kernel criterion, generation by the support of the projection and the half-rank sign alternative. |
| dependency | [C1098](Yin_C_A1098_v1.md#decision-reviewed-sign-cosets) | Coset compression and its boundary term, and the subgroup conclusion for a finite nonempty family of denominators. |
| dependency | [BPS12, p. 2](../literature/pdf/BPS12--arxiv-v1.pdf#page=2) | Hamidoune–Lladó–Serra inequality (5) for the ordered pair of the inverse set and the minimizing set. |
| dependency | [BPS12, p. 3](../literature/pdf/BPS12--arxiv-v1.pdf#page=3) | Theorem 2 and its following threshold estimate for the same pair. |
| support | [C103 v2](Yin_C_A0103_v2.md#torsion-free-product-sets-and-coset-regularity) | Orientation and thresholds of the external product set estimates. |
| support | [C1135](Yin_C_A1135_v1.md#decision-reviewed-sign-model) | Comparison with the sign example having no nonzero finite vectors. |
| review | [R1312](../audits/reviews/Yin_R_A1312_v1.md#finding) | Independent verification of the full statement and proof, including both product bounds, the coset orientation, and the simultaneous deletions. |
