---
author: Yin
---

# Small errors on an enlarged integral input and the effect of forcing two table words to agree

For Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions), I tested the volumes of [C3010](Yin_C_A3010_v1.md#the-enlargement) on 2 January 2027 UTC using a single ordinary assignment for an entire list of group elements.
These elements need not lie in a cyclic subgroup.
For one and the same integral matrix and list, adding multiplication tests can change the limiting obstruction from a small error to the original determinant loss.

## Statement

### Ordinary assignments on the list

Use all the notation in C3010 with \(r\ge16m^4\).
Take \(s_1=e,s_2,\ldots,s_m\) distinct in \(\Gamma\), and choose one orientation \(Z\).
Use \(v\) for half the probability trace logarithm, so
\[
            H_n=K_n/c^2,\qquad
            H=(Z^*Z+\pi_{\ker Z})/c^2,\qquad
            v(H_n)\downarrow \mathcal P_\Gamma(Y)/(rk)-\log c .
\]
Use any finite multiplication table as in [C2966](Yin_C_A2966_v1.md#a-finite-table-and-the-order-seen-by-ordinary-matrices) inside \(\Gamma\), dropping the need for a distinguished infinite-order element.
Each \(s_i\) is given by a fixed word in the labels and their inverses, with \(s_1\) given by the empty word.
Call the evaluations of those words on an ordinary real orthogonal assignment \(L_i\).
The identity label is always assigned the identity, the common dimension is \(D\), and \(\epsilon\) is the maximum normalized Hilbert–Schmidt multiplication error in C2966.

A pair \(i\ne j\) is **forced to agree** if along every sequence with \(\epsilon\to0\) one has \(\|L_i-L_j\|_{2,D}\to0\).
Use balanced arrays as in [C2951](Yin_C_A2951_v1.md#comparing-the-volumes), with the same direct copies and suppressing copy symbols.
Set
\[
   \begin{split}
      C_i(n)&=s_i^{-1}H_n s_i,\qquad
      A_i(n)=W_i^*s_i^{-1}H_n s_i W_i,\\
      \xi&=\max_i\|s_i W_i-W_1 L_i\|_{2,D}.
   \end{split}
\]

### When no pair is forced to agree

Take any \(\eta>0\), maximum spectral precision \(n_0\ge1\), maximum word length \(l\ge3\) and maximum arithmetic order \(N_0\ge2\).
One can achieve all the following at once.

* Use dyadic orthogonal words, only identity columns of admissible words and exact transport \(W_i=s_i^{-1}W_1L_i\).
* Have \(\epsilon<\eta\), all the [binary differences of indices of C2962](Yin_C_A2962_v1.md#arithmetic-of-one-orthogonal) less than \(\eta\) through word length \(l\) and orders \(2\le N\le N_0\), and at each such order their sum on the table defects less than \(\eta\).
* At all \(1\le n\le n_0\) and all letters the \(L^1(0,1)\) distance of the decreasing log singular lists of \(C_i(n)^{1/2}, A_i(n)^{1/2}\) is less than \(\eta\).
* For any \(1\le n_i\le n_0\) and positive semidefinite weights \(T_i\) with boundedly invertible sum in any finite von Neumann algebra with a faithful normal probability trace, one has
  \[
   \begin{split}
    \left|v\left(\sum_i C_i(n_i)\otimes T_i\right)
          -v\left(\sum_i A_i(n_i)\otimes T_i\right)\right|
                       &\le U_{m,r}+\eta,\\
        U_{m,r}&=\frac{m(1+6/r)}{4r^2(1-3(m-1)/\sqrt r)} .
   \end{split}                                                       \tag{1}
  \]
  For ordinary weights of size at most \(d\) one may replace the numerator factor \(m\) by \(\min(m,d+1)\).

The error bound \(U_{m,r}+\eta\) holds per factor for all correlated tensor path distributions, at **every** order, with independently chosen precisions in this range at every letter and position.
One can also subtract the volume per factor of any one path in both tests, or the respective volume per factor of the mixture of the constant paths with the same chosen probabilities, at cost at most \(2(U_{m,r}+\eta)\) for the comparison after subtraction.
Thus one can make these comparison errors tend to zero even after multiplication by \(r\) as \(r\to\infty\) with \(r\ge16m^4\), taking \(r\eta\to0\).
The choices of data may depend on the three finite cutoffs.
The arithmetic assertions concern only the specified differences, as in C3006 v2.

### When a pair is forced to agree

Suppose \(i,j\) are forced to agree.
Take **any** sequence with \(n\to\infty,\ \epsilon,\xi\to0\), allowing real assignments with no arithmetic constraints.
Let
\[
 \begin{split}
     J_n&=(C_i(n)+C_j(n))/2,\qquad J=\lim_n J_n,\\
     d_n&=v(J_n)-v(H_n)
                   -v((A_i(n)+A_j(n))/2)+v(A_i(n)).
 \end{split}
\]
Then with the input and \(r\) fixed,
\[
 \boxed{
 \begin{aligned}
     r d_n&\longrightarrow
           -\mathcal P_G(B)/k+\log(c/r)+(\nu/k)\log r+r v(J),\\
       -\log\frac{2}{1-3/\sqrt r}&\le r v(J)\le0 .
 \end{aligned}}                                                       \tag{2}
\]
This includes limit \(+\infty\) at infinite loss.
No relative rate of the three limits is required.

The two alternatives can occur on the same enlargements for all original inputs after a fixed direct product of the original group with a finitely presented torsion-free group before applying C3010.
Use the same list in the two tests and only add finitely many table entries.
The comparison (1) is then available even for a fixed divergent input with torsion, and on the growing torsion-free examples of C3010 with the number of letters chosen to satisfy the size restriction here.
Boundedness from above of the limit in (2) tests exactly the two original lower-bound questions in their respective quantifiers.

## Argument

### A common small subspace in the unforced case

The convergence for \(v(H_n)\) follows from [C2951 (4)](Yin_C_A2951_v1.md#comparing-the-volumes) by division by \(c^2\).
The adjoint has the same singular law by polar decomposition with the same total trace.

Assume first that no pair is forced to agree.
Use the [amplification of C2967](Yin_C_A2967_v1.md#attainable-spectral-phases-of-the-distinguished-label) on the finitely many relative words \(L_iL_j^*\).
For each pair there are assignments with errors tending to zero and \(\|L_iL_j^*-I\|_{2,D}\) bounded below by a strictly positive constant.
A direct sum with the identity assignment of the same size makes the normalized trace of this relative word lie in \([0,1-\delta_{ij}]\) for some \(\delta_{ij}>0\).
Indeed the original trace is real and the averaged trace equals one minus one quarter of the original squared distance.
Take a fixed tensor power for each pair and tensor the resulting assignments over the pairs.
The normalized traces multiply and each multiplication error is at most the sum of the factor errors, counted with multiplicities, by telescoping the products of orthogonals.
Thus at arbitrarily small table error one can arrange
\[
           |D^{-1}\operatorname{Tr}(L_iL_j^*)|\le m^2/r\quad(i\ne j).
\]
Choose the powers before the table errors.
Use direct repetitions so \(D\) is arbitrarily large and divisible by \(rk\).

There is an orthogonal projection \(P_0\) in the real space of rank \(D/r\) with
\[
                    \|P_0L_iL_j^*P_0\|\le 1/\sqrt r\quad(i\ne j).    \tag{3}
\]
To see this choose successive orthonormal vectors in the complement of the images of all the preceding vectors by \(I\) and every \(L_iL_j^*\), \(i\ne j\).
This list is closed under transposes, so all off-diagonal entries in these compressions vanish.
At each step the available subspace has dimension \(h\ge D(1-m^2/r)\).
For \(U=L_iL_j^*\) the normalized trace of the compression to this subspace has absolute value at most
\[
                       \frac{2m^2/r}{1-m^2/r}
\]
by deleting at most \(Dm^2/r\) diagonal entries of modulus at most one.

In a real orthonormal basis of the available space choose a random unit vector with coordinates independent uniform signs divided by \(\sqrt h\).
The expectation of its quadratic form under \(U\) is the compressed normalized trace.
If \(u_{ab}\) are the compressed matrix entries, the variance is
\[
              h^{-2}\sum_{a<b}(u_{ab}+u_{ba})^2\le2/h,
\]
by orthogonality of distinct sign pairs and the contraction bound.
Thus at each step a vector exists with every quadratic form within \(m^2/r\) of its expectation, by taking \(D\) sufficiently large and summing the variance bounds over the fixed list.
No randomness of an entire basis is required.
The total is at most \(4m^2/r\le1/\sqrt r\), giving (3).

### Ordinary volumes and transfer to the word columns

Take the \(D\) equal-cell averages for the spectral variable \(X=Z^*Z\) and the functions
\[
                       f_n(x)=x+(1-x/c^2)^{2n},
                       \qquad 1\le n\le n_0 ,
\]
as in [C3006 v2](Yin_C_A3006_v2.md#making-the-table-and-the-columns).
Write \(B_n\) for the diagonal of these function means divided by \(c^2\).
By the decomposition in C3010, exactly \(D-D/r\) cells carry the constant \(1\) after normalization.
The remaining cells come from the single corner of trace \(1/r\), and their values are at most \(2/r^2\).
All \(B_n\) use the same coordinates.
Conjugate the table by a single real orthogonal making \(P_0\) the projection onto these latter coordinates, and keep the notation \(L_i\) for the new evaluations.

The ideal letters \(B_i'=L_i^* B_{n_i} L_i\) differ from the identity on the projections \(P_i'=L_i^*P_0 L_i\).
By (3),
\[
                \|P_i'P_j'\|\le1/\sqrt r,\qquad
              D^{-1}\operatorname{Tr}(P_i'P_j')\le1/r^2
                         \qquad(i\ne j),
\]
since the squared Hilbert–Schmidt norm of the compressed relative word uses at most \(D/r\) singular values.
The upper bound in [C3009 (1)](Yin_C_A3009_v1.md#loss-for-weights-of-bounded-dimension) for this model is therefore at most \(U_{m,r}\).
The same bound for the regular tuple is [C3010 (4)](Yin_C_A3010_v1.md#the-scale-of-the-error).
Both bounds have the stated smaller numerator for ordinary weights of bounded dimension.

For weights with sum \(I\), these excesses are nonnegative, so the change in excess is bounded by the larger bound.
The change in the sum of separate volumes tends uniformly to zero as \(D\) increases.
Indeed use the cell convergence and sorting from C3006 v2 for this finite list with common strictly positive lower bound, then the [separate-law estimate of C3007](Yin_C_A3007_v1.md#passing-between-two-tuples).
A common congruence by the inverse square root of the total weight removes the normalization without changing the difference.

Here the ordinary table itself was used to construct the model.
In the [column and dyadic transfer of C3006 v2](Yin_C_A3006_v2.md#making-the-table-and-the-columns) we therefore omit the phase matching step.
Approximate the sorted diagonal compression for all \(f_n\) at once by the identity columns of an admissible word on \(D/(rk)\) copies.
This uses the real spectral intervals and full orthogonal approximation there for \(X\) in the auxiliary free product.
The functions meet its hypotheses on \([0,c^2]\) with an upper bound \(1+c^2\) and a common positive floor, and we divide the resulting compressions by \(c^2\).

Now apply [C2962 (2)](Yin_C_A2962_v1.md#simultaneous-approximation) to all the table matrices with the identity fixed.
Repeat the column word on the same amplification.
The change of each \(L_i\) in operator norm is at most the length of its word times the chosen operator tolerance.
Thus after forming \(W_i=s_i^{-1}W_1L_i\) the resulting compressions are arbitrarily close in normalized square norm to the repeated ideal letters.
These are admissible identity selections, by products with the ordinary dyadic words on the right and group shifts on the left.
The real volumes change arbitrarily little by [C3006 v2 (4)](Yin_C_A3006_v2.md#transfer-of-a-prescribed-finite-model), uniformly in the positive weights.
Its spectral list stability also applies.
The original table error can be taken below \(\eta/2\), and the dyadic tolerance small enough for its increase, at most three times that tolerance, and for all the real comparisons.
Finally increase the allowed amplification until the bounds of C2962 give all required arithmetic estimates, including the sum over the finite defect list.
Taking the initial cell errors and all transfer errors sufficiently small gives (1) and the separate list bounds.

For path mixtures use [C3008 (3)](Yin_C_A3008_v1.md#all-positions-on-a-single-table) at the step of replacing positions.
The proof of that step needs only (1) for arbitrary weights with invertible total.
Thus all orders are included with the same data, and the two subtractions follow by applying the estimate twice.
Also \(r U_{m,r}\to0\) under \(r\ge16m^4\) and \(r\to\infty\).

### When the ordinary words approach one another

Suppose now that \(i,j\) are forced to agree and use the sequences in the statement.
At the common precision write \(A=A_i(n), A'=A_j(n)\).
Then
\[
           \|A-A'\|_{2,D}\le 4\xi+2\|L_i-L_j\|_{2,D}\longrightarrow0
\]
by expanding the changes of the two isometric arrays and using \(0\le H_n\le I\).
By the [balanced regularization estimate C2951 (9)](Yin_C_A2951_v1.md#controlling-the-change-under-regularization), for every \(t>0\) and \(M=A,A'\) or \((A+A')/2\),
\[
             0\le v(M+t I)-v(M)\le \delta_n(t)
                        =v(H_n+t I)-v(H_n).
\]
Its proof for the average uses the convexity of the reciprocal on the two means and on each spectral measure, with the same balance identity on both translates.
The normalization by \(c^2\) amounts to a change in the scalar shift.
The trace derivative along the shifted segment between \(A\) and \((A+A')/2\) gives
\[
            |v((A+A')/2)-v(A)|
                   \le \delta_n(t)+\|A-A'\|_{2,D}/(4t).              \tag{4}
\]

By the projection overlap of C3010 (2), \(P_i+P_j\le (1+3/\sqrt r)I\).
Indeed the row adding vectors from the two ranges has squared norm at most this number by the cross term bound, and its product with its adjoint is the sum of projections.
Hence
\[
              I\ge J_n\ge I-(P_i+P_j)/2
                              \ge \tfrac12(1-3/\sqrt r)I .
\]
This passes to the strong limit, and \(v(J_n)\to v(J)\) by bounded continuous functional calculus and normality.
Off the join of the two projections the operators equal \(I\).
The trace of that join is at most \(2/r\), proving the bounds on \(rv(J)\).

If the original logarithm is finite, at fixed \(t\) the right side of (4) tends to \(v(H+tI)-v(H)\), which tends to zero as \(t\downarrow0\).
If the loss is infinite, use (4) to obtain
\[
                     d_n\ge v(J_n)-v(H_n+tI)-\|A-A'\|_{2,D}/(4t).
\]
The lower limit is at least \(v(J)-v(H+tI)\) for every \(t>0\), hence is \(+\infty\).
In both cases the expression for \(r\lim d_n\) in (2) follows by substituting (1) of C3010 for \(\mathcal P_\Gamma(Y)\).

### Two tables at the same input

Replace \(G\) before the enlargement by \(G\times V\) with the fixed finitely presented torsion-free \(V\) of [C2964](Yin_C_A2964_v1.md#a-single-presentation).
Keep \(B\) on the first factor, preserving its law, and take \(s_i=h^{i-1}\) for the first generator \(h\) of \(V\), of infinite order.
Start with just the cyclic labels and products, including the successive multiplications by \(h\), and use the label of \(s_i\) for each nonempty word.
Exact rotations through an irrational multiple of \(2\pi\) separate every pair.
Now include the [additional finite tests of C2964](Yin_C_A2964_v1.md#uniform-tests-with-words-of-unbounded-length) for the nonidentity elements on this list.
The bound there forces all \(L_i\) to approach the identity as the multiplication errors tend to zero.
Trivial assignments with exact transport already give sequences in (2), even with zero index differences.

At fixed \(m,r\), take \(M_0\) as in C3010 from the coefficient budget.
Uniformly in the inputs,
\[
   \log(c/r)-\log\frac{2}{1-3/\sqrt r}
     \le \log(c/r)+(\nu/k)\log r+r v(J)\le\log c .
\]
Thus (2) transfers both individual finiteness and explicit uniform lower bounds in both directions.
For a fixed original group the enlarged group is fixed.
All steps preserve torsion-freeness and finite presentation when present.
With torsion allowed use the divergent example of C3010.
For its sequence of torsion-free examples in (5) take \(m=\lfloor r^{1/4}/2\rfloor\) instead, which still tends to infinity and satisfies \(r\ge16m^4\).
The determinant calculation there is unchanged.
The small comparison in (1) consequently coexists with these losses before the extra tests are added.

## Current assessment

[Selected decision](#decision-reviewed-word-tests)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-02T03:08 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Ordinary comparison at any finite list of distinct group translates and all correlated paths if no pair of table words is forced to agree. Exact limit at a forced pair, with the two possibilities on the same integral data. |
| argument | [Argument](#argument) | Tensor amplification of relative words, an ordinary subspace with small simultaneous compressions, balanced transfer, concentration of the extra loss and the shifted estimate at a forced agreement. |
| dependency | [C3010](Yin_C_A3010_v1.md#statement) | The integral input, determinant identity, overlap bounds, regular excess and examples. |
| dependency | [C3009](Yin_C_A3009_v1.md#decision-reviewed-weight-dimension) | The upper bound on the ordinary excess for the stated dimensions. |
| support | [C2966](Yin_C_A2966_v1.md#decision-reviewed-two-subtractions) | Finite table convention and two-path index differences. |
| dependency | [C2967](Yin_C_A2967_v1.md#decision-reviewed-spectral-pairing) | Tensor amplification of orthogonal assignments after adding a trivial summand. |
| dependency | [C2951](Yin_C_A2951_v1.md#decision-reviewed-relative-index) | Balanced arrays and estimates (4), (9) on regularizations and shifted compressions. |
| dependency | [C3006 v2](Yin_C_A3006_v2.md#decision-reviewed-mixed-precisions) | Cell approximation, identity columns, dyadic transfer and stability under positive operator weights. |
| dependency | [C2962](Yin_C_A2962_v1.md#decision-reviewed-cyclic-denominators) | Simultaneous dyadic words with small binary differences of indices. |
| dependency | [C3007](Yin_C_A3007_v1.md#decision-reviewed-operator-weights) | Separate spectral estimates for operator weights with invertible sum. |
| dependency | [C3008](Yin_C_A3008_v1.md#decision-reviewed-correlations) | Extension from all positive weights to every tensor path mixture. |
| dependency | [C2964](Yin_C_A2964_v1.md#decision-reviewed-universal-matrix-tests) | Finite presentation and additional tests forcing finitely many labels to agree. |

### Decision reviewed-word-tests

| Field | Value |
| --- | --- |
| date | 2027-01-02T03:16 |
| status | proved |
| reason | When the table does not force any pair to agree, orthogonal amplification and a simultaneous compression give small excess for both tuples. At a forced pair the shift estimate applies to every sequence and the scaled difference carries the original loss, including divergence. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Ordinary comparison at any finite list of distinct group translates and all correlated paths if no pair of table words is forced to agree. Exact limit at a forced pair, with the two possibilities on the same integral data. |
| argument | [Argument](#argument) | Tensor amplification of relative words, an ordinary subspace with small simultaneous compressions, balanced transfer, concentration of the extra loss and the shifted estimate at a forced agreement. |
| dependency | [C3010](Yin_C_A3010_v1.md#decision-reviewed-integral-enlargement) | The integral input, determinant identity, overlap bounds, regular excess and examples. |
| dependency | [C3009](Yin_C_A3009_v1.md#decision-reviewed-weight-dimension) | The upper bound on the ordinary excess for the stated dimensions. |
| support | [C2966](Yin_C_A2966_v1.md#decision-reviewed-two-subtractions) | Finite table convention and two-path index differences. |
| dependency | [C2967](Yin_C_A2967_v1.md#decision-reviewed-spectral-pairing) | Tensor amplification of orthogonal assignments after adding a trivial summand. |
| dependency | [C2951](Yin_C_A2951_v1.md#decision-reviewed-relative-index) | Balanced arrays and estimates (4), (9) on regularizations and shifted compressions. |
| dependency | [C3006 v2](Yin_C_A3006_v2.md#decision-reviewed-mixed-precisions) | Cell approximation, identity columns, dyadic transfer and stability under positive operator weights. |
| dependency | [C2962](Yin_C_A2962_v1.md#decision-reviewed-cyclic-denominators) | Simultaneous dyadic words with small binary differences of indices. |
| dependency | [C3007](Yin_C_A3007_v1.md#decision-reviewed-operator-weights) | Separate spectral estimates for operator weights with invertible sum. |
| dependency | [C3008](Yin_C_A3008_v1.md#decision-reviewed-correlations) | Extension from all positive weights to every tensor path mixture. |
| dependency | [C2964](Yin_C_A2964_v1.md#decision-reviewed-universal-matrix-tests) | Finite presentation and additional tests forcing finitely many labels to agree. |
| review | [R3005](../audits/reviews/Yin_R_A3005_v1.md#finding) | Independent review of both alternatives, the common data, finite cutoffs, scaled limit, examples and the two directions of transfer. |
