---
author: Yin
---

# Determinant loss from concentration on a short interval of character ratios

I developed this comparison on 15 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [the strategy of detecting a rare set of characters](../strategies/Yin_S_A0039.md#current-question).
In [C649](Yin_C_A0649_v1.md#statement) there are many independent cyclic coordinates.
Here two cyclic coordinates suffice, and the error allowed outside the event has the same order as the event itself, with an arbitrary fixed constant.
The main issues are that the proposed projection need not commute with the coordinates and the small singular values can be concentrated on very few central characters.
We use [C7 v13](Yin_C_A0007_v13.md#two-rows-on-the-support-of-their-common-kernel) to obtain two diagonal bounds and choose the commutator in a finite Heisenberg group only after locating the useful characters.

## Statement

Let \(p\) be prime and \(1\le k<p\).
Take \(A=\langle x,z\rangle\cong C_p^2\), use the uniform measure on its characters, and put \(I=\{0,\ldots,k-1\}\subset\mathbb F_p\).
Let \(Q\in\mathbb CA\) be the projection of
\[
           z\ne1,\qquad x=z^i\quad\text{for some }i\in I
\]
on this character space.
Thus \(\tau Q=k(p-1)/p^2\).
Use the left regular representation, canonical trace and its unnormalized matrix extension.
For a bounded matrix \(T\) write
\[
      L(T)=\int_{(0,1]}-\log u\,d\mu_{|T|}(u)
\]
for the negative logarithmic integral, with zero omitted.
All inclusions of group algebras and affiliated rings below are the canonical trace-preserving ones.

Let \(G\) be any discrete overgroup of \(A\), and \(F\) any projection in its group von Neumann algebra.
Fix \(0<c\le1\) and \(C\ge1\).
Assume
\[
           \tau(F\wedge Q)\ge c\,k/p,\qquad
           \tau F\le C\,k/p .                                         \tag{1}
\]
There are positive constants \(\gamma,\kappa\) and \(k_0\) depending only on \(c,C\) with the following property.
When \(k\ge k_0\) and \(k/p\le\kappa\), in an overgroup obtained by a bounded number of amalgamations there is a contraction \(T\) with
\[
                          L(T)\ge \gamma\,(k/p)\log k .             \tag{2}
\]
Its expression uses only copies of \(F\), group labels, products, adjoints, meets and joins, in one fixed formula depending only on \(c,C\).
The projection \(Q\) is used only in the proof.
In particular the formula uses no increasing list of character tests, scalar roots of unity or projections onto central characters.

Suppose that along a sequence with \(k/p\to0\) and \((k/p)\log p\to\infty\), (1) holds for a single fixed expression for \(F\) built from group labels and rational numbers by sums, products, adjoints and relative inverses.
The group and labels may vary.
Then there is a fixed square integral word matrix whose omitted-zero logarithms are unbounded below, and a single finitely generated discrete group with an injective positive integral Gram matrix of logarithm \(-\infty\).
This is a sufficient condition with torsion allowed.
The construction of such \(F\) remains open.

The proof includes the exact loss for the product of two full interval projections and a general comparison (4) for arbitrary projections over an amalgam.
In the special case \(F=Q\) the exact loss is
\[
                     \frac{k(p-k)}{2p^2}\log p .                     \tag{3}
\]
Here the expression for that particular product uses two copies of \(Q\).
No assertion of fixed complexity for \(Q\) is implicit in this formula.

## Argument

### Diagonal bounds from finitely many copies

Let \(A\le G\) for the moment be any subgroup, let \(Q\in\mathcal N(A)\) and \(F\in\mathcal N(G)\) be projections, and put \(\theta=\tau(F\wedge Q)\).
Take a power of two \(M\ge2\).
There are a projection \(R\) given by meets and joins of \(4M\) copies of \(F\) in the amalgam of that many copies of \(G\) over \(A\), and projections \(S,U\in\mathcal N(A)\) with
\[
 \begin{gathered}
    S\le R\le U,\qquad \tau(S\wedge Q)\ge
                     \frac{M\theta-\tau Q}{M-1},\\
    \tau U\le4M\tau F,\qquad
    \tau U-\tau(U\wedge Q)\le4M(\tau F-\theta).                       \tag{4}
 \end{gathered}
\]
Neither \(F\) nor \(R\) needs to commute with \(A\).
For \(A\) abelian we can regard \(S,U\) as sets of characters.

In an amalgam of two groups over \(A\), take one projection \(P_i\) in each vertex algebra and let \(W\) be the support of the expectation of \(P_1\wedge P_2\) onto \(\mathcal N(A)\).
Then
\[
                P_1\wedge P_2\le W\le P_1\vee P_2 .
\]
The first inclusion follows by faithfulness on the compression by \(1-W\).
For the second, apply [C7 v13 (4)](Yin_C_A0007_v13.md#two-rows-on-the-support-of-their-common-kernel) to the rows \(1-P_i\).
The rank of \((1-P_i)W\) is \(\tau W-\tau(P_i\wedge W)\).
Thus
\(\tau(P_1\wedge P_2)=\tau(P_1\wedge W)+\tau(P_2\wedge W)-\tau W\).
The dimension formula for projections gives \(W=(P_1\wedge W)\vee(P_2\wedge W)\).

Use \(4M\) disjoint copies with the common subgroup.
All vertex groups embed by [amalgam normal form](../literature/pdf/Rob96.pdf#page=203).
Within any list let \(J_m\) denote the join of its first \(m\) projections.
Separate disjoint lists form the two sides of an amalgam over \(A\), by the defining universal property.
For two length-\(M\) lists let \(S\) be the support of the expectation of \(J_M\wedge J'_M\).
Then \(S\le J_{2M}\), the join of the full two lists.
The second pair of lists gives the very same \(S\) since the isomorphism identifying lists fixes \(A\) pointwise.
Put \(R=J_{2M}\wedge J'_{2M}\).
Now \(S\le R\le U\le J_{4M}\), where \(U\) is the support of the expectation of \(R\).
The two upper bounds in (4) follow because joins are subadditive for trace and the dimension off \(Q\) is the rank of the projection to \(1-Q\) on the given space.
On a join that rank is at most the sum of the corresponding ranks.

For the lower bound repeat the joins with \(F\wedge Q\) in place of \(F\).
Let \(r_m\) be their trace and \(e_m\) the trace of the meet of two disjoint joins of size \(m\).
Then \(r_1=\theta\), \(r_{2m}=2r_m-e_m\), and \(e_m\le e_M\) for \(m\le M\) by using nested lists on each side.
Consequently
\(\tau Q\ge r_M\ge M\theta-(M-1)e_M\).
The meet for \(m=M\) lies under \(S\) and \(Q\), proving (4).

### A frequency set with controlled rows and columns

Return to (1).
Choose a fixed power of two \(M\ge 4/c\) and take \(S,R,U\) from (4).
We have
\[
                 \tau(S\wedge Q)\ge(c/2)k/p,\qquad
                 \tau U\le K k/p,\qquad K:=4MC .
\]
Write \(\omega=\exp(2\pi\mathrm i/p)\).
For \(t\in\mathbb F_p^\times\), identify the characters with \(z=\omega^t\) by their index \(i\) in \(x=\omega^{ti}\).
Write \(S_t,U_t\subseteq\mathbb F_p\) for the two sets in these coordinates.
Thus \(\sum_t|S_t\cap I|\ge(c/2)kp\) and \(\sum_t|U_t|\le Kkp\), omitting \(t=0\) in both sums.
With
\[
                a=c/4,\qquad B=\lceil 2K/a\rceil,
\]
at least \(ap/2\) values of \(t\) satisfy
\[
                       |S_t\cap I|\ge ak,\qquad |U_t|\le Bk .       \tag{5}
\]
Indeed the first inequality holds for at least \(ap\) values by the bound \(k\) on a summand, and the second fails on at most \(ap/2\) values.

Set
\[
 b=a^2/4,\quad l=\lceil B/b\rceil,\quad
 d_0=a/(16l),\quad e_0=b d_0/(20B),\quad
 J=l\lceil B/e_0\rceil .
\]
Take \(k/p\) sufficiently small that \(lk\le p\) and \(2k<p\).
There is a single integer \(h\) with \(|h|<k\) and a set \(\mathcal G\) of at least \(abp/4\) indices satisfying (5), such that for each \(t\in\mathcal G\)
\[
 \begin{aligned}
   V_t&:=\bigcup_{j=0}^{l-1}\big((S_t\cap(S_t+h))+jk\big),
                              &|V_t|&\ge Bk,\\
   W_t&:=\bigcup_{j=0}^{l-1}\big((U_t\cap(U_t+h))+jk\big)
 \end{aligned}                                                       \tag{6}
\]
and \(W_t\) is covered by at most \(J\) cyclic intervals of length \(k\) and at most \(ak/16\) additional points.
All translations are modulo \(p\).

To see this take \(h\) uniformly from the \(2k-1\) allowed integers.
For fixed \(t\) satisfying (5) let \(E=S_t\cap I\).
The mean of \(|E\cap(E+h)|\) is \(|E|^2/(2k-1)\ge 2bk\), by counting ordered pairs.
Since its maximum is at most \(k\), the probability of at least \(bk\) is at least \(b\).
The translates of this intersection by \(jk\) in (6) lie in disjoint intervals.

Partition \(\mathbb F_p\), in the order \(0,\ldots,p-1\), into intervals of length \(k\) with the last possibly shorter.
At most \(B/e_0\) of them contain at least \(e_0k\) elements of \(U_t\).
The others will be called light.
Each progression \(v+h\) for fixed \(v\in U_t\) and varying \(h\) meets at most five partition intervals, by the length bound and the single possibly shorter interval.
Thus the expected number of elements of \(U_t\cap(U_t+h)\) in light intervals is at most
\[
                  |U_t|\,5 e_0 k/(2k-1)\le5e_0 B k .
\]
The probability of more than \(d_0 k\) there is at most \(b/4\).
The other intervals can be enlarged to length \(k\).
After all \(l\) translates this gives the claimed cover and bound on exceptions.
The two good events hold together with probability at least \(b/2\).
Averaging their count over \(t\) gives a common \(h\) and the set \(\mathcal G\).

### The kernel of the product

For \(r\in\mathbb F_p^\times\) take the Heisenberg group \(H\) of order \(p^3\) with \(x,y,z\) of order \(p\), \(z\) central and
\[
                            xy=yx z^r .
\]
For instance use the elementary unipotent matrices over \(\mathbb F_p\) with entries \(r,1,1\) at positions \(12,23,13\), respectively.
The relations give normal forms \(x^i y^j z^n\) and these are all distinct by the matrices.
Amalgamate two copies of the group used for (4) to \(H\), along \(\langle x,z\rangle\) and \(\langle y,z\rangle\), identifying the original generators in that order.
Write \(R_x,R_y\) for the corresponding copies and similarly for \(S,U\).
The subgroup trace and the spectral measures of bounded elements of each group are preserved by the right coset decomposition of the regular representation.

For an integer \(j\) use the conjugation
\[
                   \sigma_j=\operatorname{Ad}(x^{-j/r}),
\]
with exponent in \(\mathbb F_p\).
On projections of \(\mathbb C\langle y,z\rangle\) it shifts index sets by \(+j\), since it takes \(y\) to \(y z^{-j}\).
Define
\[
        X=R_x,\qquad
        Y=\bigvee_{j=0}^{l-1}\sigma_{jk}\big(R_y\wedge\sigma_h(R_y)\big),
                       \qquad T=YX .                                \tag{7}
\]
Apply the formula for \(Y\) to \(S_y,U_y\) instead of \(R_y\), obtaining \(Y_-,Y_+\) in the finite subgroup algebra.
Their index sets at \(t\ne0\) are \(V_t,W_t\) in (6).
Thus
\[
                 S_x\le X\le U_x,\qquad Y_-\le Y\le Y_+ .            \tag{8}
\]
Only the bounding projections are required to preserve the central character spaces of \(H\).

In \(\mathbb CH\) the spectral projection for \(z=\omega^t\) has trace \(1/p\).
For \(t\ne0\) its summand is \(M_p(\mathbb C)\), with \(x\) diagonal of entries \(\omega^{ti}\) and \(y\) shifting \(i\) to \(i+r\).
Indeed the diagonal spectral projections and \(y\) generate the full matrix ring and the summand has dimension at most \(p^2\) by the normal forms.
A rank-one projection in this summand has trace \(p^{-2}\).
The eigenvectors of \(y\) of eigenvalue \(\omega^{tj}\) have coordinates \(p^{-1/2}\omega^{-tji/r}\).
Thus from the \(x\)- to the \(y\)-basis the matrix is
\[
       D_\lambda=(p^{-1/2}\omega^{\lambda ji})_{j,i\in\mathbb F_p},
                         \qquad \lambda=t/r .                       \tag{9}
\]
These descriptions persist with multiplicities in the larger regular representation.

For \(t\in\mathcal G\), the matrix with columns \(U_t\) and rows \(V_t\) in (9) is injective.
It has at least as many rows as columns by (5)–(6) and every square minor is nonzero by [Chebotarëv's theorem, Tao, Lemma 1.3](../literature/pdf/Tao05--arxiv-v6.pdf#page=3), using distinct indices after multiplication by \(\lambda\).
Write \(P_t\in\mathbb C\langle x,z\rangle\) for the projection at \(t\) onto columns \(S_t\cap I\).
If \(Tv=0\), then \(Y_- Xv=0\) and \(U_x Xv=Xv\).
Consequently the component of \(Xv\) at every \(t\in\mathcal G\) vanishes by this injectivity, and
\[
         P_t v=P_t Xv=0 .
\]
Thus every \(P_t\) for \(t\in\mathcal G\) is orthogonal to the kernel of \(T\).
The argument uses no decomposition of \(X\) or \(Y\) individually into the \(t\)-summands.

For the special product of the original full intervals, put \(T=Q_y Q_x\) directly.
The nonzero singular values in each \(t\ne0\) summand are those of the square interval minor in (9).
By Vandermonde its absolute determinant is
\[
                   p^{-k/2}\prod_{0\le i<i'<k}
                             |1-\omega^{\lambda(i'-i)}|.
\]
For each pair the mean logarithm of the factor over \(t\ne0\) is \((\log p)/(p-1)\) since \(\prod_{j=1}^{p-1}(1-\omega^j)=p\).
All singular values are at most one, the \(t=0\) part vanishes and the trace weight is \(p^{-2}\) per singular value.
This gives (3).
The following argument for (7) must also handle missing columns, rows outside the interval and a projection not commuting with \(z\).

### Small singular values at many frequencies

Keep \(a,J\) as in (5)–(6).
Take
\[
 \alpha=a/(64J),\qquad M_1=\lfloor\alpha k/2\rfloor,\qquad
 N_1=\lfloor\varepsilon p/k\rfloor
\]
where \(\varepsilon>0\) depends only on \(a,J\), with
\[
          2\pi\varepsilon<1,\qquad
          (\alpha/2)\log(1/(2\pi\varepsilon))\ge 4+\log 2 .
\]
Take \(k\) large and \(k/p\) small enough that \(M_1\ge2,\ N_1\ge1\).
Consider each \(\lambda\) given by
\[
         m\lambda=n\pmod p,\qquad 1\le m\le M_1,\quad
          1\le n\le N_1,\quad \gcd(m,n)=1 .                           \tag{10}
\]
The different pairs give distinct \(\lambda\) since \(M_1N_1<p\) and equal reduced positive fractions have the same numerator and denominator.

Fix \(t\in\mathcal G\) with this \(\lambda=t/r\).
For columns \(S_t\cap I\) in (9) and rows from \(W_t\) there is a subspace of the domain on the indicated columns of dimension at least \(ak/2\) on which the norm of the matrix is at most \(\exp(-k/m)\).
We give the rank and error estimates.
For a comparison with a different approximation for contiguous submatrices see [Barnett, §4, pp. 17–18](../literature/pdf/Bar20--arxiv-v3.pdf#page=17).

Partition the covered rows of \(W_t\) among their at most \(J\) covering intervals.
On one such piece write \(j=j_0+v\) modulo \(p\), \(0\le v<k\).
Write \(i=i_0+mq\) for the column, \(0\le i_0<m\), \(0\le q\le k/m\).
The unnormalized entry becomes
\[
          \omega^{\lambda j_0 i}\ \omega^{\lambda v i_0}
                            \big(\omega^{n v}\big)^q .
\]
Put \(L_0=\lfloor\alpha k/m\rfloor\), so \(L_0\ge\alpha k/(2m)\).
Truncate the binomial expansion of the last power in \(\omega^{nv}-1\) to degrees \(0,\ldots,L_0-1\).
For fixed \(i_0\) each degree contributes one product of a column function and a row function.
The error before normalization is bounded by
\[
       2^q (2\pi\varepsilon)^{L_0}\le \exp(-4k/m)
\]
since \(nv/p\le\varepsilon\).
Over all pieces this approximation has rank at most \(Jm L_0\le ak/64\).
Include the exceptional rows exactly at extra rank at most \(ak/16\).
The total squared Hilbert–Schmidt error after normalization is at most \(k\exp(-8k/m)\), using at most \(p\) rows and \(k\) columns.
Thus at most \(k\exp(-6k/m)\le ak/16\) of its error singular values exceed \(\exp(-k/m)\), by \(k/m\ge2/\alpha\).
Intersect the kernel of the approximation with the spectral subspace of the error at and below that threshold.
Its dimension is at least \(ak/2\), as asserted.

This subspace is the range of a projection below \(P_t\) in \(\mathbb CH\).
For a fixed \(r\) take the sum of those projections over eligible \(t\).
On their direct sum \(X\) acts as the identity, the kernel of \(T\) is orthogonal, and
\[
                          \|Tv\|=\|Yv\|\le\|Y_+v\|.
\]
The operator \(Y_+\) preserves the \(t\)-summands.
For any threshold \(u\in(0,1]\), sum just over those with \(\exp(-k/m)\le u\).
The resulting range is orthogonal to the kernel and meets the spectral space of \(|T|\) above \(u\) trivially.
By the projection dimension formula its trace is at most the trace of \(\mathbf1_{(0,u]}(|T|)\).
Integration against \(du/u\) yields
\[
     L(T)\ \ge\ \frac{ak^2}{2p^2}
                   \sum_{\substack{t\in\mathcal G\\
                              t/r\text{ satisfies }(10)}}\frac1{m(t/r)} .
                                                                    \tag{11}
\]

Average (11) over the \(p-1\) choices of \(r\).
Each \(t/r\) is uniform on the nonzero residues.
For \(1\le j\le M_1\), the number of coprime pairs with \(m\le j,\ n\le N_1\) is at least
\[
        jN_1\Big(1-\sum_{d\ge2}d^{-2}\Big)\ge jN_1/4 .
\]
Indeed use the union bound over common divisors and bound the series by \(1/4+\int_2^\infty x^{-2}\,dx\).
By summation by parts the sum of \(1/m\) in (10) is at least \((N_1/4)\sum_{j=1}^{M_1}1/j\).
Since \(N_1\ge\varepsilon p/(2k)\), \(M_1\) is proportional to \(k\) for \(k\) large and \(|\mathcal G|\ge abp/4\), the average is at least the right side of (2) for some \(\gamma>0\) depending only on \(c,C\).
Take any \(r\) achieving at least this mean.
All the size restrictions hold for \(k\ge k_0,\ k/p\le\kappa\) with the stated dependence.

### The fixed word matrix and an individual divergence

The \(4M\) copies on each side, the two sides in (7) and the \(l\) translates use bounded lists, independent of \(p,k\).
Each power of \(x\) in a conjugation is one additional label.
Meets and joins are fixed expressions using complements and the range projection of a sum of two projections, which is the product of that sum and its relative inverse.
Thus a fixed rational regular expression for \(F\) gives one for \(T\).
No bound on word lengths of the labels in the original groups is needed.

Now \((k/p)\log k=(k/p)\log p+(k/p)\log(k/p)\) tends to infinity under the stated sequence assumptions.
By [C516, graph equations (1) and (3)](Yin_C_A0516_v1.md#a-single-graph-for-both-tails) there is one integral word matrix with negative logarithmic integral at least \(L(T)\) at each marking.
Use the equations for the given syntax with the fixed rational coefficients cleared before adjoining the selector, as in [C649](Yin_C_A0649_v1.md#the-two-amalgamations-and-one-integral-matrix).
Pad with zeros to a square matrix.
The integral of the positive part of the logarithm is bounded above by a constant determined by this template, so the omitted-zero logarithms are unbounded below.

It suffices in each case to keep the finitely generated subgroup of the marking by the right coset decomposition.
If the individual negative integrals are finite, choose a subsequence along which they are at least \(4^j\) for \(j\ge0\).
The [interval construction C448 (7)](Yin_C_A0448_v1.md#individual-finiteness-forces-uniform-bounds) with the [order-two projection in C461](Yin_C_A0461_v1.md#any-jump-and-an-injective-matrix-of-determinant-zero) then gives a single matrix of infinite negative logarithmic integral, since \(\sum_j 2^{-j-2}4^j=\infty\).
If one integral is infinite already, this step is unnecessary.
In both cases [C461](Yin_C_A0461_v1.md#statement) gives an injective positive integral Gram matrix of determinant zero, possibly after changing groups.
The argument produces no torsion-free construction.

## Current assessment

[Selected decision](#decision-reviewed-character-intervals)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-15T19:13 |
| status | open |
| reason | The two diagonal bounds and the choice of frequency would allow arbitrary fixed leakage relative to the small sector. Independent assessment of the quantitative implication is pending. Existence of a detecting expression is a separate open problem. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Inequality (2) for arbitrary projections under (1), the unrestricted fixed expression consequence, the exact full interval value (3) and the two bounds (4). |
| argument | [Argument](#argument) | Amalgamated joins and meets, one common translate, the Heisenberg summands, positive singular values via prime Fourier minors, simultaneous bounds over the central characters and transfer to integral matrices. |
| dependency | [C7 v13 (4)](Yin_C_A0007_v13.md#two-rows-on-the-support-of-their-common-kernel) | Common kernel on the support of its expectation for two arbitrary bounded vertex rows in an amalgam. |
| dependency | [Robinson, 6.4.1–2](../literature/pdf/Rob96.pdf#page=203) | Vertex group inclusions and amalgam normal forms. |
| dependency | [Tao, Lemma 1.3](../literature/pdf/Tao05--arxiv-v6.pdf#page=3) | Nonvanishing of every square minor of the prime Fourier matrix with distinct indices. |
| dependency | [C516](Yin_C_A0516_v1.md#a-single-graph-for-both-tails) | One graph of a rational regular expression, integral clearing and the singular value comparison with zero omitted. |
| dependency | [C448](Yin_C_A0448_v1.md#individual-finiteness-forces-uniform-bounds) | The interval construction and integrated bound, with the order-two substitution. |
| dependency | [C461](Yin_C_A0461_v1.md#any-jump-and-an-injective-matrix-of-determinant-zero) | Unrestricted case and the passage to an injective positive Gram matrix. |
| support | [C649](Yin_C_A0649_v1.md#the-two-amalgamations-and-one-integral-matrix) | Prior detector on independent coordinates and the singular template transfer. |
| support | [Barnett, Section 4](../literature/pdf/Bar20--arxiv-v3.pdf#page=17) | Comparison with approximation of the exponential kernel for a contiguous Fourier submatrix. |

### Decision reviewed-character-intervals

| Field | Value |
| --- | --- |
| date | 2026-12-15T19:24 |
| status | proved |
| reason | Independent assessment confirms the two projection bounds, the simultaneous positive singular comparison and the fixed-expression consequence. I accept these assertions for the stated constants, without an existence claim for a detector. The two source qualifications leave the proof intact. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Inequality (2) for arbitrary projections under (1), the unrestricted fixed expression consequence, the exact full interval value (3) and the two bounds (4). |
| argument | [Argument](#argument) | Amalgamated joins and meets, one common translate, the Heisenberg summands, positive singular values via prime Fourier minors, simultaneous bounds over the central characters and transfer to integral matrices. |
| dependency | [C7 v13 (4)](Yin_C_A0007_v13.md#two-rows-on-the-support-of-their-common-kernel) | Common kernel on the support of its expectation for two arbitrary bounded vertex rows in an amalgam. |
| dependency | [Robinson, 6.4.1–2](../literature/pdf/Rob96.pdf#page=203) | Vertex group inclusions and amalgam normal forms. |
| dependency | [Tao, Lemma 1.3](../literature/pdf/Tao05--arxiv-v6.pdf#page=3) | Nonvanishing of every square minor of the prime Fourier matrix with distinct indices. |
| dependency | [C516](Yin_C_A0516_v1.md#a-single-graph-for-both-tails) | One graph of a rational regular expression, integral clearing and the singular value comparison with zero omitted. |
| dependency | [C448](Yin_C_A0448_v1.md#individual-finiteness-forces-uniform-bounds) | The interval construction and integrated bound, with the order-two substitution. |
| dependency | [C461](Yin_C_A0461_v1.md#any-jump-and-an-injective-matrix-of-determinant-zero) | Unrestricted case and the passage to an injective positive Gram matrix. |
| support | [C649](Yin_C_A0649_v1.md#the-two-amalgamations-and-one-integral-matrix) | Prior detector on independent coordinates and the singular template transfer. |
| support | [Barnett, Section 4](../literature/pdf/Bar20--arxiv-v3.pdf#page=17) | Comparison with approximation of the exponential kernel for a contiguous Fourier submatrix. |
| support | [Tao05 inspection](../audits/literature/Tao05/Yin_U001.md#tao05-u001) | Sign with the printed orientation and its irrelevance for nonvanishing. |
| support | [Bar20 inspection](../audits/literature/Bar20/Yin_U001.md#bar20-u001) | The corrected grid and bounded range of uniform convergence in the method comparison. |
| support | [Ershov and Jaikin-Zapirain, Section 4.1](../literature/pdf/EJZ10--arxiv-v2.pdf#page=15) | Standard Heisenberg representation, with the change of generator and index in R623. |
| support | [R390](../audits/reviews/Yin_R_A0390_v1.md#sources-and-limits) | The variational spectral dimension comparison. |
| review | [R623](../audits/reviews/Yin_R_A0623_v1.md#finding) | Independent review of the full statement and argument, including the conditional implication for individual divergence. |
