---
author: Yin
---

# A uniform gap above capacity one for integral matrix tuples

On 30 December 2026 UTC for Yin on [A0006](../tasks/Yin_T_A0006_v2.md#contract) I tested integral changes of scalar metric at the exchange in [S42](../strategies/Yin_S_A0042.md#next-discriminating-step-and-decision-conditions), including their effect on the original letter pencil in [S49](../strategies/Yin_S_A0049.md#route).
The lower bound one is the [integer capacity estimate of Mai and Speicher](../audits/literature/MS24/Yin_U004.md#statements).
Using its free group comparison, I obtain integral triangularization even under a small absolute excess in the squared norm after scaling.
One sign choice controls all products of two different coefficient matrices after normalization by the same integral inverse.

## Statement

Use a finite list \(A_1,\ldots,A_d\in M_n(\mathbb Z)\) for \(n,d\ge1\).
Assume
\[
               \dim\sum_i A_i E\ge\dim E\qquad(E\le\mathbb C^n).
                                                               \tag{1}
\]
This holds whenever \(\sum A_i\otimes g_i\) is injective over any discrete group by restriction to \(E\) and its image, with no restriction on the group labels.
All trace dimensions and squared Hilbert-Schmidt norms use ordinary matrix trace, summed over the group probability trace if group elements are present.
For positive definite \(n\)-square \(V\) use the ordinary determinant, and define
\[
     c=\inf_{V>0}\frac{\det\sum_i A_i V A_i^*}{\det V},\qquad
     e=\inf_{|\det S\det T|=1}\sum_i\|S A_i T\|_{\rm HS}^2
       =n c^{1/n}.                                             \tag{2}
\]
The two changes of coordinates are complex matrices of size \(n\).
The equality follows by setting \(V=TT^*\) and using the arithmetic and geometric mean inequality on the positive eigenvalues after the left change of coordinates.
The sum in the numerator is invertible by (1), so a multiple of its inverse square root as \(S\) gives equality.

Then \(c\ge1\), and if \(e<n+10^{-6}\), the tuple admits **two ordinary unimodular integral changes of basis** making all the matrices upper triangular, with precisely one nonzero entry among their diagonals at every position, equal to \(1\) or \(-1\).
Consequently \(e=n,\ c=1\).
In particular either \(c=1\) or \(c\ge 1+10^{-6}\), without dependence on \(n,d\).
For arbitrary substitutions by group elements, even coincident or torsion elements, the first case gives an inverse over the integral group ring and
\[
                          \mathcal P\left(\sum_i A_i g_i\right)=0.    \tag{3}
\]
The logarithm in (3) uses left convolution and omits zero.
Formula (8) bounds the number of diagonal blocks of capacity above one in any compatible pair of rational flags.
A failure for injective inputs must already occur in a block with strict dimension increase on nonzero proper rational subspaces.

## Argument

### Comparison with independent free letters

Set \(X_i=SA_i T\), \(X=\sum_i X_i u_i\) for distinct free generators of a free group.
It is injective by [C397 (1)](Yin_C_A0397_v1.md#statement) with trivial coefficient group and zero constant term, since (1) is unchanged by the invertible changes.
The integral matrix \(\sum_i A_i u_i\) has nonnegative logarithm.
Indeed the free group has the sign by [C2535](Yin_C_A2535_v1.md#conclusions), since it is sofic.
For the finite word tests, complete the partial left translations by generators on a large finite ball to permutations on that ball.
Every reduced word short enough sends the identity to the prescribed vertex, so the resulting finite permutation group separates all the required nontrivial words and acts freely on itself.
By [multiplicativity](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms), multiplication by \(S,T\) changes the logarithm by \(\log|\det S\det T|=0\).
Thus, by orthogonality of the labels and \(\log x\le x-1\),
\[
 \delta:=\sum_i\|X_i\|_{\rm HS}^2-n
    =\mathrm t(|X|^2-I)
    \ge\mathrm t\big((|X|-I)^2\big)\ge0.                                       \tag{4}
\]
Indeed the difference in the middle is \(2\mathrm t(|X|-I)\ge2\mathcal P(X)\).
This proves \(c\ge1\).

Write \(R=\sum X_i^*X_i,\ L=\sum X_i X_i^*\).
For the rest of the proof fix \(S,T\) with \(\delta<10^{-6}\).
Let \(U\) be the unitary polar part of \(X\).
The trace identity gives \(\|X-U\|_{2,\mathrm t}^2\le\delta\).
On unit vectors supported at the group identity this bounds the ordinary norm of \(X-U\) by \(\sqrt\delta\) since it bounds the sum of squares on an orthonormal basis there.
Applying the same argument to the adjoint gives
\[
                 \|R\|^{1/2},\ \|L\|^{1/2}\le1+\sqrt\delta .
\]
In particular \(\|X_i\|\le1+\sqrt\delta\).
For the norm of \(X\), split multiplication by \(u_i\) into the part canceling an initial inverse letter and the remaining part.
The first parts have disjoint initial spaces on the group coordinates, so the sum with coefficients \(X_i\) has norm at most \(\|L\|^{1/2}\) by the norm of the block row.
The other parts have disjoint final spaces, giving the bound \(\|R\|^{1/2}\) by the block column.
This gives \(\|X\|\le2(1+\sqrt\delta)<3\).
Hence
\[
 \begin{split}
 \|R-I\|_{\rm HS}^2+\sum_{i\ne j}\|X_i^* X_j\|_{\rm HS}^2
      &=\mathrm t\big((X^*X-I)^2\big)\le16\delta,\\
 \|L-I\|_{\rm HS}^2+\sum_{i\ne j}\|X_i X_j^*\|_{\rm HS}^2
      &=\mathrm t\big((XX^*-I)^2\big)\le16\delta.                             \tag{5}
 \end{split}
\]
For the first equality the \(u_i^{-1}u_j\) with \(i\ne j\) are distinct nonidentity words.
Use \(u_i u_j^{-1}\) in the second.
The inequalities follow by (4) and \(\||X|+I\|\le4\).

### One signed specialization controls every pair

Take independent uniform signs \(\epsilon_i\), and set
\[
      M=\sum_i\epsilon_i A_i,\qquad
      Z=S M T=\sum_i\epsilon_i X_i,\qquad
      Y=\|Z\|_{\rm HS}^2-(n+\delta).
\]
Then \(\mathbb P(Y\le0)\ge1/60\).
For attribution see [Veraar, Lemma 3.1, Proposition 3.2 and Corollary 3.4](../audits/literature/Ver08/Yin_U001.md#ver08-u001).
The lemma gives the fourth moment constant used below, and the corollary gives a stronger probability bound.
Here is the short calculation in our case.
We have \(Y=\sum_{i<j}c_{ij}\epsilon_i\epsilon_j\) with real coefficients \(c_{ij}=2\operatorname{Re}\operatorname{Tr}(X_i^* X_j)\).
Write \(b=\sum_{i<j} c_{ij}^2=\mathbb E Y^2\).
In \(\mathbb E Y^4\) each surviving multigraph has even degrees.
Terms with the four edges in pairs contribute at most \(3b^2\), by the three pairings.
All other terms are simple four-cycles.
Use the symmetric zero-diagonal matrix \(C\) with upper entries \(|c_{ij}|\).
There are 24 orders of the edges of a cycle and 8 ways around it in \(\operatorname{Tr} C^4\), so the remaining contribution is at most \(3\operatorname{Tr} C^4\le3(\operatorname{Tr}C^2)^2=12b^2\).
Hölder gives \(\mathbb E |Y|\ge \sqrt{b/15}\) when \(b>0\).
The expectation of the negative part equals half the expectation of the absolute value since \(\mathbb E Y=0\).
Cauchy–Schwarz against its indicator gives the stated probability bound, trivial for \(b=0\).

With \(H_j=Z^*X_j-\epsilon_j X_j^* X_j\), (5) gives
\[
       \mathbb E\left(\|Z^* Z-I\|_{\rm HS}^2+
                        \sum_j\|H_j\|_{\rm HS}^2\right)\le48\delta .
                                                               \tag{6}
\]
Indeed the sign products indexed by unordered pairs are orthogonal, so the first expectation is bounded by the squared norm of \(R-I\) plus twice the sum in the first line of (5).
The second sum of expectations equals that same sum of cross terms.
Since \(4800\delta<1/60\), we may choose signs with \(Y\le0\) and the parenthesis in (6) at most \(1/100\).
In particular \(Z\) is invertible, and
\[
          1\le|\det M|=|\det Z|
            \le (1+\delta/n)^{n/2}\le e^{\delta/2}<2
\]
by the integral entries of \(M\) and the arithmetic and geometric mean inequality.
Thus \(M^{-1}\) is integral.

Set \(B_i=M^{-1}\epsilon_i A_i\), so \(\sum_i B_i=I\).
The simultaneous similarity by \(T\) gives \(T^{-1}B_i T=\epsilon_i Z^{-1}X_i\).
For \(i\ne j\),
\[
 \begin{split}
 \|T^{-1}B_i B_j T\|
 &\le \|Z^{-1}\|\left(\|X_i\|\|Z^{-1}-Z^*\|\|X_j\|
                  +\|X_i\|\|H_j\|+\|X_i X_j^*\|\|X_j\|\right)<1/2.
 \end{split}                                                    \tag{7}
\]
Indeed \(\|Z^{-1}\|\le1/\sqrt{0.9}<1.06\) and \(\|Z^{-1}-Z^*\|\le0.1\|Z^{-1}\|\).
Use \(\|X_i\|\le1.001,\ \|H_j\|\le0.1,\ \|X_i X_j^*\|\le4\sqrt\delta\).
The crucial point in (7) is the same similarity for every pair.

### The integral flag

Every sufficiently long product of the integer matrices \(B_iB_j\), \(i\ne j\), is zero.
Indeed the norm of a product of length \(k\) is at most \(\|T\|\|T^{-1}\|2^{-k}\), and a nonzero integral matrix has norm at least one.
There is a common nonzero rational vector \(v\) killed by all these pairs.
Use a nonzero column of a longest nonzero product, allowing the empty product.
Some \(B_j v\) is nonzero and is killed by \(B_i\) for \(i\ne j\).
Because their sum is the identity, \(B_j\) fixes \(B_j v\).
Pass to the quotient by this invariant line and repeat.
The vanishing of long products passes to the quotient without any condition on its norm.
We obtain a rational invariant full flag, each factor acted upon by one identity and the remaining zeros.
There is an integral unimodular basis \(C_0\) adapted to the flag, since the intersections with the integral lattice are primitive, and the rank-one quotients are free.
Thus \(C_0^{-1}M^{-1}A_i C_0\) have exactly the stated form.
Conversely on triangular tuples of this form, conjugating by \(\operatorname{diag}(t^j)_{j=1}^n\) on the right and its inverse on the left makes all strictly upper entries tend to zero as \(t\downarrow0\).
This gives \(e=n\) under (1).

The diagonal in the substituted pencil consists of signed elements of the group.
Triangular elimination gives the inverse over the integral ring.
Each strict elementary shear is conjugate to its inverse by a sign and has logarithm zero by multiplicativity.
The unimodular changes have logarithm zero as well, so (3) follows.
If the alternate case of the gap holds then \(c=(e/n)^n\ge1+10^{-6}\).

### Counting the possible nontrivial diagonal blocks

There is a useful distinction between the number and sizes of diagonal blocks.
Suppose
\[
  0=E_0\subsetneq E_1\subsetneq\cdots\subsetneq E_q=\mathbb Q^n,\qquad
  0=F_0\subsetneq F_1\subsetneq\cdots\subsetneq F_q=\mathbb Q^n
\]
are rational flags with \(\dim E_j=\dim F_j\) and \(A_i E_j\subset F_j\) for each \(i,j\).
Take the induced tuples on corresponding quotients in primitive lattice bases.
Call the sizes and capacities \(n_j,c_j\).
Then
\[
          c=\prod_{j=1}^q c_j,\qquad
     \#\{j:c_j>1\}\le\frac{\log c}{\log(1+10^{-6})}.                   \tag{8}
\]
Indeed the quotient tuples satisfy (1) by testing the inverse image of the trial subspace in \(E_j\) after complexification, allowing the entire preceding space \(F_{j-1}\) in the image.
Start in adapted unimodular bases.
For arbitrary changes \(S,T\) as in (2), take orthonormal bases adapted to \(T^{-1}E_j\) at the input and to \(S F_j\) at the output.
Then \(T\) into the original input and \(S\) from the original output are block upper triangular, with diagonal blocks \(T_j,S_j\).
Write \(b_j=|\det S_j\det T_j|^2\), so \(\prod_j b_j=1\).
The diagonal contributions to the sum of squared norms are at least
\[
                 \sum_j n_j(b_j c_j)^{1/n_j}
                       \ge n\left(\prod_j c_j\right)^{1/n}.
\]
This follows from (2) by rescaling one of the two matrices in each block, and then by weighted arithmetic and geometric means.
Conversely choose \(b_j=(\prod_l c_l)^{n_j/n}/c_j\) and block diagonal changes approaching these diagonal bounds.
For each fixed such change the strictly upper blocks can be made arbitrarily small by the same scaling by \(t^j\) on the successive blocks.
The determinant product is unchanged.
This proves the equality in (8), and the gap gives the bound.

Take a flag of maximum length, which exists since there are at most \(n\) steps.
Every quotient then has strict inequality in (1) on nonzero proper **rational** subspaces.
Otherwise one could insert the subspace and its equal-dimensional image span.
Every \(c_j=1\) quotient has size one with exactly one nonzero coefficient, a sign, since the triangularization would otherwise yield an intermediate pair of subspaces.
Every \(c_j>1\) quotient remains to be tested.
For an injective specialization on a group the original logarithm is the sum of the logarithms of just those remaining diagonal blocks.
Indeed the first block is injective by restriction and has dense range by the trace equality of the initial and final projections.
The first block's range closure thus fills its coordinate summand.
The projection of the closure of the entire image to the remaining coordinates has full range in closure, since the square input has dense image.
This proves injectivity of the remaining square by the same trace equality, and iteration proves the assertion for all blocks.
Use [bounded triangular multiplicativity](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization), allowing logarithm \(-\infty\).

Thus failure of either lower bound on **injective** inputs in A0006 would already occur for one integral tuple with the rational strictness just stated and \(c\ge1+10^{-6}\).
Indeed for a bounded size and coefficient sum there are only finitely many ordered coefficient lists after discarding zeros and collecting by label.
Pass to one list and use the same flags throughout.
If all the remaining blocks had finite lower bounds, so would their sum.
The new integral coefficients are then fixed, though their size can differ from the original bound.
This leaves the question of lower bounds on those tuples open.
Even in a family of growing sizes with bounded \(c\), (8) bounds the number of these blocks and need not bound their sizes.
The argument for sums of logarithms here makes no claim for a specialization with kernel.

On 30 December 2026 UTC I checked the free rank and capacity estimates in C397 and [C1815](Yin_C_A1815_v1.md#statement), the local work on integer capacity, the public project search recorded with C2516 and literature on integer operator scaling, capacity gaps and quadratic forms in signs.
The fourth moment and sign estimates above are proved locally to specify the constants and avoid the erroneous intermediate identities in Ver08.
No positive distance above one from the external capacity estimates was assumed.

## Current assessment

[Selected decision](#decision-reviewed-capacity-gap)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T11:57 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The absolute gap, characterization by unimodular integral changes, substitutions and reduction by rational flags. |
| argument | [Argument](#argument) | The free comparison, common sign choice, products, primitive lattice flags, capacity factorization and logarithm on injective specializations. |
| dependency | [C397](Yin_C_A0397_v1.md#decision-reviewed-strict-free-rank) | Injectivity from the dimension condition with scalar coefficients. |
| dependency | [C2535](Yin_C_A2535_v1.md#decision-reviewed-bernoulli-tests) | Nonnegative logarithm on integral free group matrices from the sofic case. |
| dependency | [HS07 U001](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Multiplication by scalar changes and the elementary shear determinant. |
| dependency | [HS07 triangular case](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Product of ordinary determinants for bounded triangular operators, allowing zero. |
| support | [MS24 U004](../audits/literature/MS24/Yin_U004.md#ms24-u004) | Integer capacity lower bound and the free comparison method. |
| support | [Ver08 U001](../audits/literature/Ver08/Yin_U001.md#ver08-u001) | Attribution for the sign estimate and fourth moment, with local proofs here. |

### Decision reviewed-capacity-gap

| Field | Value |
| --- | --- |
| date | 2026-12-30T12:05 |
| status | proved |
| reason | I accept the absolute gap, the integral flag and the reduction of injective failures. The count in (8) alone does not settle the sizes on a flag of maximum length. R2519 also checks the two Ver08 displays and the corrections recorded in the source unit. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The absolute gap, characterization by unimodular integral changes, substitutions and reduction by rational flags. |
| argument | [Argument](#argument) | The free comparison, common sign choice, products, primitive lattice flags, capacity factorization and logarithm on injective specializations. |
| dependency | [C397](Yin_C_A0397_v1.md#decision-reviewed-strict-free-rank) | Injectivity from the dimension condition with scalar coefficients. |
| dependency | [C2535](Yin_C_A2535_v1.md#decision-reviewed-bernoulli-tests) | Nonnegative logarithm on integral free group matrices from the sofic case. |
| dependency | [HS07 U001](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Multiplication by scalar changes and the elementary shear determinant. |
| dependency | [HS07 triangular case](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Product of ordinary determinants for bounded triangular operators, allowing zero. |
| support | [MS24 U004](../audits/literature/MS24/Yin_U004.md#ms24-u004) | Integer capacity lower bound and the free comparison method. |
| support | [Ver08 U001](../audits/literature/Ver08/Yin_U001.md#ver08-u001) | Attribution for the sign estimate and fourth moment, with local proofs here. |
| review | [R2519](../audits/reviews/Yin_R_A2519_v1.md#finding) | Independent check of the full statement and argument, constants, flag reduction, external interfaces and Ver08 calculation. |
