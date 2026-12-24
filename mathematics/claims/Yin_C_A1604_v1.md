---
author: Yin
---
# Two gaps for kernel projections on a single group

The gap above zero for the trace of the whole kernel detects complex strong Atiyah on finitely presented torsion-free groups.
The gap for one coordinate of a kernel of dimension one, with a prescribed square complement, detects continuity of complex ranks on all torsion-free marked groups.
For the second test even a gap for the operator norm suffices.
Putting the two together gives the full uniform comparison for affine displacements of the kernel equations.

I developed this result for Yin on 24 December 2026 UTC under [A0006](../tasks/Yin_T_A0006_v2.md#contract), [A0004](../tasks/Yin_T_A0004_v2.md#contract) and [A0003](../tasks/Yin_T_A0003_v3.md#contract) along [S49](../strategies/Yin_S_A0049.md#route) and [S3](../strategies/Yin_S_A0003.md#route).
It uses [C1398](Yin_C_A1398_v1.md#statement) for the mass entering the kernel in a discontinuity.
Compare the scalar graph criterion under a division ring hypothesis in [C1127](Yin_C_A1127_v1.md#a-criterion-for-continuity-of-ranks).

## Statement

### Trace of a kernel and trace of a coordinate

Take the fixed finitely presented torsion-free group \(U\) of [C413](Yin_C_A0413_v1.md#two-elements-of-a-finitely-presented-group) containing all countably generated recursively presented torsion-free groups.
Use the group trace \(\tau\) summed on matrix diagonals.
For a rectangular integral group-ring matrix \(A\), let \(P\) denote the kernel projection in the regular representation, \(\nu(A)=\tau(P)\), and let \(P_{jj}\) denote a diagonal entry.
A gap for a nonnegative quantity means a uniform positive lower bound for all its nonzero values, at fixed matrix sizes and bounded total absolute coefficient sum, with no restriction on the group labels.

Write \(\mathsf A_{\rm fp}\) for complex strong Atiyah on finitely presented torsion-free groups, \(\mathsf A\) for the same assertion on all torsion-free groups and \(\mathsf C\) for continuity of ranks of every fixed complex group-ring word matrix on torsion-free marked groups of each finite marking length.
The topology uses eventual agreement on each word equality.

* \(\mathsf A_{\rm fp}\) is equivalent to a gap for \(\nu(A)\) on \(U\).
* \(\mathsf C\) is equivalent to a gap for \(\tau(P_{jj})\) on \(U\) **only testing** matrices with one more column than rows for which deleting column \(j\) leaves an injective square matrix.
  It is also equivalent to a gap for \(\|P_{jj}\|\) on this same test.
  On this family \(\nu(A)=1\) and \(P_{jj}\) has support one.

In fact for the second test it suffices to use the following matrices over \(U\).
Fix an embedding \(U*\langle w\rangle\hookrightarrow U\), using the first free factor for the data and the ambient group for the test.
Let \(B\) range over injective positive integral Gram matrices on the first factor with identity augmentation, of size \(N\ge1\).
For a standard column \(e_a\) form the \(2N\)-by-\((2N+1)\) matrix
\[
             A=\begin{pmatrix} B&0&-e_a\\0&B&-e_a w\end{pmatrix},
                            \qquad j=2N+1.                         \tag{1}
\]
If at least \(99/100\) of the normalized spectrum of \(B\) lies in \((0,u]\), then for some \(a\)
\[
                           0<\|P_{jj}\|\le 4u^2 .                   \tag{2}
\]
The embedding is fixed independently of \(B\).

### All coordinates and all actions

The following conditions are equivalent.

1. \(\mathsf A_{\rm fp}\) and \(\mathsf C\).
2. \(\mathsf A\) and \(\mathsf C\).
3. There is a gap for \(\tau(P_{jj})\) on \(U\) with all \(A,j\) allowed.
4. For all integral \(A\) on torsion-free groups at fixed sizes and bounded coefficient sum there is a uniform \(c>0\) such that
   \[
                    \|\delta(A)P\|_2\ \ge\ c D                     \tag{3}
   \]
   for all Hilbert space affine isometric actions and points, with the circuit displacement \(D\) of [C1600](Yin_C_A1600_v1.md#an-estimate-uniform-over-actions).
5. The same bound holds on \(U\) just for the trivial action on the real line with one input coordinate set to one and all other points zero.

For every gap test in the first two bullets and condition 3, one may further restrict to matrices whose nonzero entries are single signed elements from
\[
                         1,\ b,\ s^{-i} b s^i
                       \qquad(i>0\text{ odd})                    \tag{4}
\]
with a common \(i\) per matrix and the fixed \(b,s\in U\) of C413.
Each row and column may have at most three terms.
In the test with a prescribed square complement, that complement remains injective after this restriction.

The torsion-free uniform lower bound of [A0006](../tasks/Yin_T_A0006_v2.md#contract) implies all five conditions.
The two gaps suffice for the integer rank conclusions and hence for [A0003](../tasks/Yin_T_A0003_v3.md#contract).
We leave the gaps themselves open, as well as uniform control of the integral of the negative logarithm from such gaps.

## Argument

### Whole trace

Under \(\mathsf A_{\rm fp}\), every positive nullity on \(U\) is at least one.
If it fails, [C1603 (2)](Yin_C_A1603_v1.md#statement) gives a fixed square integral matrix on \(U\) with one moving entry and positive nullities tending to zero.

### A kernel of dimension one

Let \(A\) have a prescribed injective square complement.
The complement has dense range by finiteness, so \(\nu(A)=1\).
The \(j\)-th coordinate map on the kernel is injective, hence has dense image by equality of dimensions.
Consequently \(P_{jj}\), the product of that coordinate map with its adjoint, has support one.

Under \(\mathsf C\), consider any sequence of these systems at bounded size and coefficient sum.
Pass to a fixed pattern on a fixed list of labels, and take a converging subsequence of marked groups generated by those labels.
The word tests admit such a subsequence by diagonal selection and the limiting group remains torsion-free, since \(g^k=1\) with \(k\ge1\) implies \(g=1\) in every approximant.
By continuity the limiting complement is injective.
Moreover \(\tau(P_{jj})\) converges to the limiting value.
Indeed the diagonals of \((1-A^*A/M)^l\) with \(M>\|A\|_1^2\) fixed have continuous traces at each \(l\), and their excesses over the desired traces are nonnegative with sum tending to zero at the limit matrix as \(l\to\infty\).
For fixed \(l\) the sum converges along the subsequence by continuity of \(\nu\).
This gives the assertion, so no sequence tends to zero.
This also gives the norm gap.

### Two equations with a common input

An embedding as in (1) exists by universality, since the free product is finitely presented and torsion-free.
All subgroup calculations hold in overgroups by decomposition into right cosets.
Let \(Q=\mathbf1_{(0,u]}(B)\).
Choose \(a\) with \(\tau(Q_{aa})\ge99/100\) by averaging.
For \(q=Q_{aa}\) we have
\[
                            q+w^{-1}q w\ \ge\ \tfrac12 .             \tag{5}
\]
Here is a direct estimate in the subgroup generated by \(H_1=U\) in the first factor and \(H_2=w^{-1}H_1w\).
These form their free product by normal form.
Write \(q_1=q,\ q_2=w^{-1}q w,\ r_i=(1-q_i)^{1/2}\).
Let \(F_i\) be the orthogonal projection onto the span of reduced words beginning in \(H_i\).
The words outside that set represent distinct right cosets of \(H_i\), and left convolution by \(r_i\) takes each such word to a vector of norm at most \(1/10\) in its own coset.
Thus
\[
  \left(\sum_{i=1}^2\|r_i x\|^2\right)^{1/2}
      \le \left(\sum_i\|F_i x\|^2\right)^{1/2}
          +\tfrac1{10}\left(\sum_i\|(1-F_i)x\|^2\right)^{1/2}
      \le (1+\sqrt2/10)\|x\| .
\]
Squaring gives (5) since \((1+\sqrt2/10)^2<3/2\).

For a kernel vector \((y,z,x)\) of (1),
\[
   \tfrac12\|x\|^2\le\|Qe_a x\|^2+\|Qe_a w x\|^2
                       \le u^2(\|y\|^2+\|z\|^2).
\]
Since \(\|P_{jj}\|\) is the square of the norm of the coordinate restriction to the kernel, this proves (2).
If \(\mathsf C\) fails, [C1398](Yin_C_A1398_v1.md#statement) gives such \(B\) at bounded size and coefficient sum with \(u\downarrow0\).
Thus the norm gap already on (1) implies \(\mathsf C\).

### Passing from one coordinate to arbitrary displacements

Every torsion-free marked group is a marked limit of subgroups of \(U\) by the [finite pattern argument of C561](Yin_C_A0561_v1.md#the-two-universal-groups) and universality.
Thus \(\mathsf A_{\rm fp}\) and \(\mathsf C\) give \(\mathsf A\) by passage to the limit of integer ranks and reduction to the subgroup generated by the finite support.
This gives \(1\Rightarrow2\), and the reverse is immediate.

Under 2, all positive rank gains on direct powers in [C1602 (1)](Yin_C_A1602_v1.md#tests-on-direct-powers) are at least one.
Continuity gives uniform positive choices of both cutoffs there by the [uniform moment argument of C1398](Yin_C_A1398_v1.md#continuous-nullity-and-uniform-mass) for the finitely many test patterns.
This gives 4 and therefore 5.

Given arbitrary \(A\) and a coordinate \(j\), adjoin an extra input and the equation \(x_{n+1}-x_j=0\), obtaining \(A'\) and kernel projection \(P'\).
If \(\tau(P_{jj})>0\), the two terms in the new equation give a circuit of size two since the coordinate is nonzero on the new kernel.
For the trivial action use input one at the extra coordinate only.
Then \(D=1\) and the differentiated squared norm is \(\tau(P'_{n+1,n+1})\).
This is at most \(\tau(P_{jj})\).
Indeed the coordinate map on the new kernel factors through the contraction dropping the extra input into the original kernel and then the original coordinate map.
Comparing the products with their adjoints gives the order inequality.
This proves \(5\Rightarrow3\).
Condition 3 gives both gaps in the first two bullets, since a nonzero projection has some diagonal entry of positive trace, proving 1.

The uniform lower bound gives 4 by [C1602](Yin_C_A1602_v1.md#consequences), and the implication for A0003 is [C447 (1)](Yin_C_A0447_v1.md#statement).

### Three possible labels

To preserve a failure of a gap, first pass to a fixed integral pattern with a fixed number of labels in \(U\).
Their subgroup is recursively presentable in those generators by enumerating the word equalities in the finitely presented ambient group.
Embed it into a recursively presented torsion-free two-generator group by the [construction of C124 v2](Yin_C_A0124_v2.md#two-generators-for-the-supplementary-group).
The words for each label depend only on its index.
The HNN presentation in that construction adds finitely many relations and the original generators are eliminated by those fixed words, so recursive presentability is preserved.
By C413 the two generators can be represented by its two fixed words in the pair \(b,s^{-i} b s^i\) at some positive odd \(i\).
These substitutions preserve kernel projections and the traces and norms of their entries.

Replace each word term by a sequence of equations for successive letter multiplications, working from the right.
For an inverse letter \(g^{-1}\), define \(y=g^{-1}x\) by \(gy=x\).
Introduce one new variable per new equation, and use the splitting into occurrences, equality chains and partial sums of [C1603](Yin_C_A1603_v1.md#fixing-every-other-entry).
Retain the original distinguished variable as one member of its chain.
This gives bounded new sizes and the stated sparsity with the labels (4).
The extended kernel is the graph of a bounded map from the old kernel to the space of additional coordinates.
The trace of the whole kernel is unchanged.
At a retained coordinate the new diagonal entry is nonzero whenever the old one was, and is bounded above by it by the same contraction argument as before.
Thus convergence to zero in either test survives.
If deleting the distinguished column left an injective square matrix, the transformed matrix still has one more column than rows and the distinguished coordinate still has zero kernel on the solution space.
Its square complement is therefore injective.
This proves all assertions on (4).

## Current assessment

[Selected decision](#decision-reviewed-two-coordinate-tests)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T07:23 |
| status | open |
| reason | The two gap tests, the free product estimate and the equivalences await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Separate gap criteria for finite presentations and marked rank continuity, equivalence to uniform affine comparison and tests on three labels. |
| argument | [Argument](#argument) | Two free copies of one large spectral projection, a common input to two systems, a duplicate coordinate and sparse embedding into a fixed conjugacy orbit. |
| dependency | [C1603](Yin_C_A1603_v1.md#decision-initial) | Fixed powers realizing geometric nullities if integrality fails in a finite presentation, and splitting equations without changing the kernel dimension. |
| dependency | [C413](Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | Fixed universal group, the two words and conjugacy orbit. |
| dependency | [C1398](Yin_C_A1398_v1.md#decision-reviewed-quantile) | Concentration of positive singular mass on the universal group in case of discontinuity and uniform decay under continuity. |
| dependency | [C561](Yin_C_A0561_v1.md#decision-reviewed-linear-representations) | Recursive realizations of finite patterns. |
| dependency | [C1600](Yin_C_A1600_v1.md#decision-reviewed-affine-kernels) | Circuit displacement and differentiated norm. |
| dependency | [C1602](Yin_C_A1602_v1.md#decision-reviewed-circuit-quantiles) | Uniform circuit comparison from fixed spectral quantiles and consequence of uniform logarithmic bounds. |
| dependency | [C447](Yin_C_A0447_v1.md#decision-reviewed-rank-jumps) | Implication for the regular closure question. |
| dependency | [C124 v2](Yin_C_A0124_v2.md#decision-reviewed-one-free-product) | Embedding into two generators with prescribed words and preservation of torsion-freeness. |
| support | [C1127](Yin_C_A1127_v1.md#decision-reviewed-subgroup-tests) | Earlier scalar graph criterion under the division ring hypothesis. |

### Decision reviewed-two-coordinate-tests

| Field | Value |
| --- | --- |
| date | 2026-12-24T07:27 |
| status | proved |
| reason | I accept the two separate criteria. Two conjugates turn concentration at zero into a small coordinate even in operator norm. A duplicate coordinate then connects the unrestricted trace test to the affine estimate. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Separate gap criteria for finite presentations and marked rank continuity, equivalence to uniform affine comparison and tests on three labels. |
| argument | [Argument](#argument) | Two free copies of one large spectral projection, a common input to two systems, a duplicate coordinate and sparse embedding into a fixed conjugacy orbit. |
| dependency | [C1603](Yin_C_A1603_v1.md#decision-reviewed-single-moving-power) | Fixed powers realizing geometric nullities if integrality fails in a finite presentation, and splitting equations without changing the kernel dimension. |
| dependency | [C413](Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | Fixed universal group, the two words and conjugacy orbit. |
| dependency | [C1398](Yin_C_A1398_v1.md#decision-reviewed-quantile) | Concentration of positive singular mass on the universal group in case of discontinuity and uniform decay under continuity. |
| dependency | [C561](Yin_C_A0561_v1.md#decision-reviewed-linear-representations) | Recursive realizations of finite patterns. |
| dependency | [C1600](Yin_C_A1600_v1.md#decision-reviewed-affine-kernels) | Circuit displacement and differentiated norm. |
| dependency | [C1602](Yin_C_A1602_v1.md#decision-reviewed-circuit-quantiles) | Uniform circuit comparison from fixed spectral quantiles and consequence of uniform logarithmic bounds. |
| dependency | [C447](Yin_C_A0447_v1.md#decision-reviewed-rank-jumps) | Implication for the regular closure question. |
| dependency | [C124 v2](Yin_C_A0124_v2.md#decision-reviewed-one-free-product) | Embedding into two generators with prescribed words and preservation of torsion-freeness. |
| support | [C1127](Yin_C_A1127_v1.md#decision-reviewed-subgroup-tests) | Earlier scalar graph criterion under the division ring hypothesis. |
| review | [R1564](../audits/reviews/Yin_R_A1564_v1.md#finding) | Independent inspection of both gaps, the free product estimate, the equivalences, sparsity and the geometric powers used from C1603. |
