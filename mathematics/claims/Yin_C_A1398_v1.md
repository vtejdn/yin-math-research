---
author: Yin
---
# A single spectral quantile for continuity of all complex ranks

A jump of a regular rank on torsion-free marked groups can be detected on one finitely presented torsion-free group, using only injective positive integral matrices of identity augmentation.
If there is any jump, a proportion arbitrarily close to one of the spectrum can approach zero at bounded size and coefficient sum, with the bounds allowed to depend on the proportion.
A separate individual moment test then suffices for complex strong Atiyah.

I developed this argument for Yin on 23 December 2026 UTC for [A0001](../tasks/Yin_T_A0001_v1.md#contract), [A0004](../tasks/Yin_T_A0004_v2.md#contract) and [A0006](../tasks/Yin_T_A0006_v2.md#contract).

## Statement

Let \(U\) be a finitely presented torsion-free group containing every finitely presented torsion-free group, as in [C413](Yin_C_A0413_v1.md#two-elements-of-a-finitely-presented-group).
For left convolution write \(\nu\) for the kernel dimension and \(b_T(u)\) for the spectral mass of \(|T|\) in \((0,u]\), with the regular trace summed on matrix diagonals.
Let \(\mathcal I\) be the class of injective positive integral square matrices on \(U\) whose augmentation is the identity.
Use positive sizes, let \(n_T\) denote the size and let \(\|T\|_1\) be the total absolute coefficient sum.
Positive may be restricted throughout to Gram matrices of integral rectangular matrices.

Consider the number
\[
      \kappa=
        \sup_{n,r\ge1}\ \lim_{u\downarrow0}\
        \sup_{\substack{T\in\mathcal I,\ n_T\le n\\\|T\|_1\le r}}
                          b_T(u)/n_T .                             \tag{1}
\]
Then \(\kappa\) is either zero or one.
The following are equivalent.

1. For every fixed finite rectangular matrix over a complex free group algebra, the regular rank of its evaluation is continuous on the torsion-free marked groups on those letters.
2. \(\kappa=0\).
3. There exists **one** \(\alpha\in(0,1)\) such that at every \(n,r\) there is a number \(u>0\) with \(b_T(u)\le\alpha n_T\) for all matrices in the indicated test.
4. For every fixed integral matrix in the marked letters, the nullity is continuous on the torsion-free marked groups on those letters.

In the case \(\kappa=1\), for each \(\alpha<1\) one fixed positive integral word matrix of identity augmentation has injective evaluations on \(U\) with more than a fraction \(\alpha\) of the spectrum arbitrarily close to zero.
The group \(U\) may in particular be taken to be the [two-generator group of C561](Yin_C_A0561_v1.md#the-two-universal-groups), so every finite-dimensional complex representation of \(U\) sends each tested matrix to the identity.

### Consequences for integrality

Fix \(1-10^{-9}<p\le1\).
If for every \(T\in\mathcal I\)
\[
                     \int_{(0,1]}|\log t|^p\,d\sigma_T(t)<\infty,  \tag{2}
\]
where \(\sigma_T\) is the same spectral measure, then complex strong Atiyah holds for all finitely presented torsion-free groups.
If in addition condition 3 holds, it holds for **all** torsion-free groups.
The first test is individual and requires no uniform control of the moments.

For example, the following single estimate on \(U\) suffices for both conclusions.
Suppose that for some \(p>1-10^{-9}\) and for every \(n,r\) there is a finite \(M(n,r)\) such that
\[
                 b_T(e^{-t})/n_T\le M(n,r)t^{-p}
                      \quad(t\ge1,\ T\in\mathcal I,\
                          n_T\le n,\ \|T\|_1\le r).                 \tag{3}
\]
This test includes exponents strictly below one.
It also implies continuity in condition 1.
No converse from integrality alone to continuity or to (2) is asserted.

## Argument

### Continuous nullity and uniform mass

The equivalence of conditions 1 and 4 is [C449](Yin_C_A0449_v1.md#statement), since the torsion-free groups are closed under finite direct products and adjoining an infinite cyclic factor.
For any fixed integral matrix \(Y\) on a marked space, take \(D>\|Y\|_1^2\) and use the continuous moments
\[
                h_l=\operatorname{Tr}(I-Y^*Y/D)^l
                        \downarrow \nu(Y) .                         \tag{4}
\]
Their values depend only on finitely many word tests.
On the compact torsion-free marked space, if \(\nu\) is continuous, the decreasing convergence is uniform by the finite open cover argument of [C447](Yin_C_A0447_v1.md#continuity-when-projections-can-be-recovered).
For large fixed \(l\), the difference \(h_l-\nu\) bounds \(b_Y(u)/2\) from above for all sufficiently small \(u>0\).
At any fixed \(n,r\) there are just finitely many formal patterns needed, since one can name each group element in the support by a separate letter and there are at most \(r\) such elements.
The generated subgroup with that marking has the same spectral measure by right cosets.
This proves 4 implies 2.
Monotonicity gives the limits in (1), and 2 implies 3.

### An injective sequence on the universal group

Suppose condition 4 fails.
By (4) nullity is upper semicontinuous.
Replacing a rectangular input by its Gram matrix, we have a fixed integral square word matrix \(Y\) of size \(N\ge1\), a torsion-free marking \(Q\) and a sequence of torsion-free markings \(Q_i\to Q\) such that, for some real \(a\),
\[
                         \nu(Y(Q_i))<a<\nu(Y(Q)).
\]
Indeed a discontinuity gives a sequence with a fixed positive gap after passage to a subsequence.
The strict upper test at each \(Q_i\) is witnessed by finitely many words by (4).
Also impose the tests agreeing with \(Q_i\) up to length \(i\).
By the [finite pattern argument of C561](Yin_C_A0561_v1.md#the-two-universal-groups) and [C413](Yin_C_A0413_v1.md#recursive-torsion-free-quotients-and-two-fixed-words), these patterns can be realized by tuples of \(U\).
Thus take \(Y_i\) evaluated on those tuples, still with \(\nu(Y_i)<a\).
For every \(u>0\) the lower limit of their masses on \([0,u]\) is at least \(\nu(Y(Q))\).
Indeed if \(u^2<D\), the part of (4) above \(u\) is at most \(N(1-u^2/D)^l\).
For each \(l\) the moments agree eventually with those on \(Q\).
Let \(l\) tend to infinity, and the bound for larger \(u\) follows as well.

We need a fixed integral supplementary matrix \(Z\) on a finitely presented torsion-free group, of nullity \(N-d\), such that
\[
                    \nu(Y_i)\le d<\nu(Y(Q))\quad\text{for all }i.  \tag{5}
\]
If all integral nullities on \(U\) are integers, use \(d=\lfloor a\rfloor\) and a zero and identity diagonal.
Otherwise choose an integral square matrix on \(U\) of nonintegral nullity, taking a Gram matrix if necessary.
[The scalar calculation of C1394](Yin_C_A1394_v1.md#an-actual-half-projection) with the trivial central subgroup supplies a scalar of nullity \(\beta\in(0,1)\) by actual rational expressions on a finitely presented torsion-free group.
Only (2) there and its first scalar formula are used.
Finite direct powers and sums of commuting positive copies give nullity \(\beta^h\) for any \(h\ge1\).
By [the actual system of C347 v3](Yin_C_A0347_v3.md#an-actual-linear-system-and-its-spectral-comparison) and clearing denominators these are integral square matrix nullities.
Finite direct sums therefore realize a value \(N-d\) strictly between \(N-\nu(Y(Q))\) and \(N-a\), proving (5).
This step only requires a supplement in an open interval.

Take the product of \(U\) and the group of \(Z\), then append \(N\) rows to \(Y_i\oplus Z\) with the fresh free cyclic generators of [C248 v2, (8)](Yin_C_A0248_v2.md#removing-one-dimension-and-passing-to-a-scalar).
The resulting rectangular matrix \(A_i\) is injective since each row reduces nullity by one down to a minimum of zero.
The group is fixed, torsion-free and finitely presented.
The [intersection argument of C461](Yin_C_A0461_v1.md#any-jump-and-an-injective-matrix-of-determinant-zero) gives
\[
    b_{A_i}(u)\ \ge\
                \operatorname{Tr}\mathbf1_{[0,u]}(|Y_i|)-d .
\]
Indeed intersect the sum of the indicated spectral space and \(\ker Z\) with the kernels of the new rows, losing at most \(N\) dimensions.
On that intersection the output norm is at most \(u\) times the input norm.
It follows that for each fixed \(u>0\)
\[
                 \liminf_i b_{A_i^*A_i}(u^2)
                                 \ge \nu(Y(Q))-d>0 .               \tag{6}
\]

### Amplifying a fixed fraction

Apply [C560, (1)](Yin_C_A0560_v1.md#the-reducing-summands) with \(t=2\) to \(A_i^*A_i\).
This gives injective integral matrices \(B_i\) of identity augmentation in a fixed product with the finitely presented torsion-free triangle lift there.
They are Gram matrices by the two summands in (4) there.
One reducing part has the spectral measure of \((A_i^*A_i)^2\).
Consequently for some \(\epsilon>0\) independent of \(v>0\),
\[
                   \liminf_i b_{B_i}(v)/n_{B_i}>\epsilon .
\]
The sizes and coefficient sums are bounded independently of \(i\), giving one common operator norm bound \(R\ge1\).

For any fixed \(m\ge1\), take the tensor power of \(B_i\) on the direct power of that group.
It is an injective integral Gram matrix of identity augmentation.
Its normalized spectral measure is the law of the product of \(m\) independent samples from the normalized spectral measure of \(B_i\), by the tensor trace on powers and the compact spectral support.
The group embeds in \(U\) by finite presentation and torsion-freeness.
The product is at most \(u\) if any sample is at most \(u/R^{m-1}\).
Thus for every \(u>0\),
\[
           \liminf_i \frac{b_{B_i^{\otimes m}}(u)}{n_{B_i}^m}
                           \ \ge\ 1-(1-\epsilon)^m .
\]
All these matrices for the fixed \(m\) are evaluations of one formal integral Gram matrix with identity augmentation.
Indeed the rows and group formulas are fixed, and in C560 one may lift the two rectangular blocks \(F\) and \(I_k\otimes S_2(I_2-S_2)\) entrywise to words before taking their Gram matrix.
The two augmentations are the identity and zero.
For tensor products use the Gram matrix of the matrix of ordered products of the entries of the rectangular factors in the copies.
The factors commute on evaluation in the direct power.
Taking \(m\) sufficiently large for each \(\alpha<1\) disproves condition 3 and proves \(\kappa=1\).
This also proves the version with Gram matrices.
The assertion about finite-dimensional representations follows from [C561, part 1](Yin_C_A0561_v1.md#statement).

### From the two tests to all torsion-free ranks

If A0004 fails, choose \(1-p<\gamma<10^{-9}\) and use [C1396, (1)](Yin_C_A1396_v1.md#statement) with \(k=1\).
We obtain a finitely presented torsion-free group with a single injective integral Gram matrix having \(b(e^{-t})\ge a t^{-1+\gamma}\) for all sufficiently large \(t\).
The identity augmentation construction of C560 again gives a test on \(U\) with at least the mass of its square at the corresponding threshold.
Its \(p\)-th logarithmic moment diverges, by
\[
          \int_{(0,1]}|\log s|^p\,d\sigma_T(s)
              =p\int_0^\infty t^{p-1}b_T(e^{-t})\,dt ,
\]
from nonnegative integration.
Thus (2) implies A0004.

Every torsion-free marking is a marked limit of tuples in \(U\) by the same finite pattern argument.
Assuming condition 3, condition 1 gives convergence of every fixed complex rank to its value on that marking.
The ranks on \(U\) are integers by A0004, and restriction to finitely generated support subgroups now gives A0001.
Finally (3) implies condition 2 in the numbered list, and gives (2) for any exponent strictly between \(1-10^{-9}\) and \(\min(p,1)\) by the same integral formula.

## Current assessment

[Selected decision](#decision-reviewed-quantile)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-23T10:39 |
| status | open |
| reason | The implications in both directions and the precise one-group tests await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Quantile dichotomy, identity augmentation, one template per fraction and the two sufficient tests for complex strong Atiyah. |
| argument | [Argument](#argument) | Uniform moments, finite patterns, an integral supplement across the gap, tensor powers and the logarithmic exponent. |
| dependency | [C449](Yin_C_A0449_v1.md#decision-reviewed-products-with-the-limit) | Equivalence of integral and complex marked continuity. |
| dependency | [C447](Yin_C_A0447_v1.md#word-tests-and-traces) | Compact marked spaces, moment tests and uniformity for continuous nullities. |
| dependency | [C561](Yin_C_A0561_v1.md#decision-reviewed-linear-representations) | Finite patterns and a universal group with no nontrivial finite-dimensional linear representations. |
| dependency | [C413](Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | A universal finitely presented torsion-free group and embeddings of recursively presented realizations. |
| dependency | [C1394](Yin_C_A1394_v1.md#an-actual-half-projection) | The first positive contraction and powers of the common fractional nullity before using intervals. |
| dependency | [C347 v3](Yin_C_A0347_v3.md#an-actual-linear-system-and-its-spectral-comparison) | Realizing actual rational expressions by integral systems after clearing denominators. |
| dependency | [C248 v2](Yin_C_A0248_v2.md#removing-one-dimension-and-passing-to-a-scalar) | Each fresh row removes up to one unit of nullity. |
| dependency | [C461](Yin_C_A0461_v1.md#any-jump-and-an-injective-matrix-of-determinant-zero) | Intersecting small and zero spectral spaces with the added row kernels. |
| dependency | [C560](Yin_C_A0560_v1.md#decision-reviewed-identity-augmentation) | The positive matrix at size multiplier two, identity augmentation, injectivity, and the reducing part. |
| dependency | [C1396](Yin_C_A1396_v1.md#decision-reviewed-endpoint-circuits) | An injective heavy logarithmic tail in a finite presentation under failure of A0004. |

### Decision reviewed-quantile

| Field | Value |
| --- | --- |
| date | 2026-12-23T10:43 |
| status | proved |
| reason | A discontinuity supplies a strict open gap, so a finite sum of small fractional nullities suffices when integer subtraction alone is unavailable. The row test and the tensor product then detect any fixed quantile on the same universal group. The separate moment test handles the finite presentation case. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Quantile dichotomy, identity augmentation, one template per fraction and the two sufficient tests for complex strong Atiyah. |
| argument | [Argument](#argument) | Uniform moments, finite patterns, an integral supplement across the gap, tensor powers and the logarithmic exponent. |
| dependency | [C449](Yin_C_A0449_v1.md#decision-reviewed-products-with-the-limit) | Equivalence of integral and complex marked continuity. |
| dependency | [C447](Yin_C_A0447_v1.md#word-tests-and-traces) | Compact marked spaces, moment tests and uniformity for continuous nullities. |
| dependency | [C561](Yin_C_A0561_v1.md#decision-reviewed-linear-representations) | Finite patterns and a universal group with no nontrivial finite-dimensional linear representations. |
| dependency | [C413](Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | A universal finitely presented torsion-free group and embeddings of recursively presented realizations. |
| dependency | [C1394](Yin_C_A1394_v1.md#an-actual-half-projection) | The first positive contraction and powers of the common fractional nullity before using intervals. |
| dependency | [C347 v3](Yin_C_A0347_v3.md#an-actual-linear-system-and-its-spectral-comparison) | Realizing actual rational expressions by integral systems after clearing denominators. |
| dependency | [C248 v2](Yin_C_A0248_v2.md#removing-one-dimension-and-passing-to-a-scalar) | Each fresh row removes up to one unit of nullity. |
| dependency | [C461](Yin_C_A0461_v1.md#any-jump-and-an-injective-matrix-of-determinant-zero) | Intersecting small and zero spectral spaces with the added row kernels. |
| dependency | [C560](Yin_C_A0560_v1.md#decision-reviewed-identity-augmentation) | The positive matrix at size multiplier two, identity augmentation, injectivity, and the reducing part. |
| dependency | [C1396](Yin_C_A1396_v1.md#decision-reviewed-endpoint-circuits) | An injective heavy logarithmic tail in a finite presentation under failure of A0004. |
| review | [R1354](../audits/reviews/Yin_R_A1354_v1.md#finding) | Independent inspection of both alternatives for the quantile, the single-template conclusion and the integrality implications including all invoked interfaces. |
