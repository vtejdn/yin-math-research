---
author: Yin
---

# Logarithmic approximation error on powers of one shift at a positive integral scalar

On 2 January 2027 UTC along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions) for Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract), I tested the signed inequality in [C3003](Yin_C_A3003_v1.md#a-scalar-word-independent-of-the-period) on independent factors with different cycle lengths.
An ordinary competitor can use an arbitrary positive definite matrix at each label of the product.
Conditioning on the weights at the other positions still lets one add the optimal errors.

## Statement

### Additivity on product tests

For a finite tuple \(K=(K_i)\) of positive boundedly invertible elements with a faithful normal tracial state \(\tau\) on a finite von Neumann algebra, put
\[
           \mathcal V(K,p)=\tfrac12\tau\log\left(\sum_i p_i K_i\right).
\]
Use the normalized trace for ordinary matrices.
For a nonempty finite set \(W\) of strictly positive probability vectors on the tuple, set
\[
               E(K,W)=\inf_A\max_{p\in W}|\mathcal V(K,p)-\mathcal V(A,p)| ,           \tag{1}
\]
over tuples \(A\) of ordinary positive definite complex matrices of arbitrary common size.
Allowing an arbitrary constant independent of \(p\) in the difference does not change (1).

For a finite list \((K^j,W_j)\), \(1\le j\le d\), take the product trace and all tensor products of one letter from each tuple.
Write \(K^\otimes\) for this tuple.
Let \(W^\otimes\) be the set of all corresponding product laws, with marginals independently chosen in \(W_j\).
Then
\[
                     E(K^\otimes,W^\otimes)
                                  =\sum_{j=1}^d E(K^j,W_j).          \tag{2}
\]
The infimum on the left allows completely unrelated matrices at the different multi-indices.

### One fixed group and one fixed shift

There exist a finitely presented torsion-free group \(G\), a single infinite-order \(s\in G\), constants \(m\ge3,\ C\ge R\ge2,\ \alpha>0\), and a finite set \(W\) of strictly positive rational probability vectors on \(m\) letters with the following properties.
For each \(d\ge1\) there is a scalar \(Y_d\in\mathbb ZG\) and a list of \(m^d\) distinct nonnegative exponents \(b_{\mathbf i}\) indexed by \(\mathbf i\in\{0,\ldots,m-1\}^d\), with \(b_{\mathbf 0}=0\), such that
\[
    Y_d\ge 2^d I,\qquad
    \|Y_d\|=R^d,\qquad \|Y_d\|_{\ell^1}=C^d,\qquad
         K_{d,\mathbf i}=s^{-b_{\mathbf i}}Y_d^2s^{b_{\mathbf i}} .
\]
For \(W^{\otimes d}\) the product tests with each marginal in \(W\),
\[
                 E(K_d,W^{\otimes d})=\alpha d .                      \tag{3}
\]
All pairwise table orders in [C2966](Yin_C_A2966_v1.md#a-finite-table-and-the-order-seen-by-ordinary-matrices) are infinite, even with arbitrary finite tests in \(G\).
Every pair has nonnegative trace logarithm of its sum.
In particular the [separate binary approximations of C2972](Yin_C_A2972_v1.md#all-binary-tensor-mixtures) are available at each spectral precision.

For the comparison on any list of powers including these, using **all** strictly positive weights, take a supremum in place of the maximum in (1).
The error is at least \(\alpha d\) and at most \(d\log R\) for any such finite list.
This applies also to the consecutive powers up to the largest exponent.
Thus the order of growth is logarithmic both in the operator norm and in the coefficient sum along this sequence.
The lower bound also holds with the volume measured from a specified letter or the uniform law, with an upper bound \(d\log R\) from the identity tuple.

### Regularization and constant paths

For each \(d\) one may replace \(Y_d^2\) by
\[
              Y_d^2+(I-Y_d^2/c^2)^{2n},\qquad
              c\ge\|Y_d\|,\quad n\ge1
\]
with a change in (3) at most \(\tfrac12\log(1+4^{-d})\).
In particular no choice of large regularization precision removes the growing obstruction.

For comparison with the [two constant paths in C2974](Yin_C_A2974_v1.md#error-for-all-weights-at-once), use the \(m^d\) letters and for \(p\in W^{\otimes d}\) put
\[
    V_N^{\rm c}(A,p)=\mathcal V(A,p)-
          \frac1{2N}\tau_A^{\otimes N}\log\left(\sum_i p_i A_i^{\otimes N}\right)
                                                                    \tag{4}
\]
with a probability trace on the given tuple, regular or ordinary.
The first term also equals the volume per factor at the product law of \(N\) copies of \(p\).
For all sufficiently large \(N,d\), with independent lower thresholds, the infimum of the maximum error in comparing (4) for \(K_d\) and for one ordinary tuple is at least \(\alpha d/2\) and at most \(2d\log R\).
This holds for both the original and the regularized \(K_d\).

All lower bounds use one ordinary tuple for all tested weights at each choice of parameters.
The number of powers grows, and the proof gives no growing error for a bounded number of powers.
Moreover \(\mathcal P_G(Y_d)\ge d\log 2\).
The result concerns a simultaneous approximation error and supplies no negative logarithm for these inputs.

## Argument

### Separating centered and uncentered comparisons

Multiplying every ordinary matrix by \(e^{2b}\) adds \(b\) to each observation.
In \(\mathbb R^W\) the closure \(\mathcal C\) of the ordinary volume vectors is convex by direct sums, as in [C3002](Yin_C_A3002_v1.md#one-signed-comparison), and invariant under adding any constant vector.
Indeed direct sums with arbitrary multiplicities use the same normalized dimension weights in every coordinate, and rational ratios of multiplicities give a dense set of weights.
Thus \(E=E(K,W)\) is the distance from the regular vector \(x\) to this closed convex set in the maximum norm.

If \(0<e<E\), the closed cube of radius \(e\) about \(x\) and \(\mathcal C\) are disjoint.
Choose points of least Euclidean distance between the two sets.
They exist by compactness after restricting the search in \(\mathcal C\) to a sufficiently large closed ball.
Their nonzero difference, pointing toward the cube, separates the two sets strictly by differentiation along segments in each.
Normalize this difference \(l\) to \(\|l\|_1=1\).
It has coefficient sum zero by invariance of \(\mathcal C\) under constants.
The minimum of the linear functional on the cube is \(l\cdot x-e\).
Thus for every ordinary competitor,
\[
                 l\cdot\big(\mathcal V(K,\cdot)-\mathcal V(A,\cdot)\big)\ge e .
\]
The positive and negative parts of \(l\) have mass \(1/2\) each.
Doubling them gives probability measures \(\nu^+,\nu^-\) whose difference reads at least \(2e\) on the error vector for every competitor.
For \(E=0\) use the same measure twice and \(e=0\).

### Conditioning on the remaining probabilities

Use the preceding measures \(\nu_j^\pm\) at each position.
Fix any ordinary competitor \(A=(A_{\mathbf i})\) for the product tuple.
In the difference between the expectations of the error under \(\prod_j\nu_j^+\) and \(\prod_j\nu_j^-\), change one law at a time from minus to plus.
Fix all the other weights \(p_r\).
As a function of \(p_j\), the regular volume is \(\mathcal V(K^j,p_j)\) plus a constant because the tensor mixture factors and the trace logarithm adds.
The ordinary volume is \(\mathcal V(A',p_j)\) for
\[
           A'_i=\sum_{\mathbf i:\, i_j=i}
                         \left(\prod_{r\ne j}(p_r)_{i_r}\right) A_{\mathbf i}.
\]
This is a positive definite tuple independent of \(p_j\).
Hence the change in expected error at this position is at least \(2e_j\).
After summation the maximum absolute error is at least \(\sum_j e_j\).
Let \(e_j\) increase to its corresponding \(E\) at the positive distances.
Conversely take ordinary competitors arbitrarily close to optimal separately and use their tensor product, for which the errors add before taking absolute values.
This proves (2).

### Independent cycles acted on by one element

Use \(Y,m,B,V,H\) from [C3003](Yin_C_A3003_v1.md#a-scalar-word-independent-of-the-period), and take \(W\) to be the union of the supports of its two measures.
Write \(K\) for the tuple of \(m\) conjugates of \(Y^2\).
Then \(\alpha=E(K,W)>0\) by (1) there, since the difference in expectations cancels the centering and is at most twice the maximum error in absolute value.
Set \(C=\|Y\|_{\ell^1}\) and \(R=\|Y\|\), independent of the cycle length.

Choose a computable sequence of pairwise coprime integers \(L_j\ge B+m\), starting with \(B+m\) and taking one plus the product of all previous ones.
Take the restricted direct sum
\[
              D=\bigoplus_{j\ge1} (V\times H\times\mathbb Z^{L_j})
\]
with a single infinite cyclic group acting by a generator \(s_0\) that shifts every finite basis by one and fixes the \(V,H\) factors.
The semidirect product \(D\rtimes\langle s_0\rangle\) is torsion-free by projection to the infinite cyclic group and torsion-freeness of all factors.
It is countably generated and recursively presentable.
Use the finite presentations in each summand, the commutations between different summands and the action relations, all of which can be enumerated.
By [C2964](Yin_C_A2964_v1.md#a-single-presentation) it embeds by some \(\iota\) into \(V\).
With \(\chi\) the exponent of \(s_0\), embed it by \(g\mapsto(\iota(g),\chi(g))\) into the fixed finitely presented torsion-free group
\[
                              G=V\times\mathbb Z .
\]
Let \(s\) be the image of \(s_0\).
The second coordinate makes every nonzero power of \(s\) detectable by irrational rotations even though representations of \(V\) in tracial matrix ultraproducts are trivial.

In the first \(d\) summands use one copy of \(Y\) each and let \(Y_d\) be their product.
This is the tensor product of the scalars on their regular spaces, by direct product and right cosets, and has the claimed lower bound and operator norm.
Distinct choices of group labels in the summands give distinct product labels.
Thus the coefficient sum is the product \(C^d\), also after the embedding.

For each multi-index solve
\[
                        b_{\mathbf i}\equiv i_j\pmod{L_j}
                                       \quad(1\le j\le d)
\]
with \(0\le b_{\mathbf i}<\prod_{j=1}^d L_j\).
Indeed the product of all the moduli except \(L_j\) is invertible modulo \(L_j\), so use its multiple equal to one there and zero at the other moduli.
The residues distinguish the multi-indices since \(L_j>m\).
The action of the chosen power on the \(j\)-th summand is exactly that of the \(i_j\)-th power in C3003.
The resulting tuple with its trace therefore realizes the product in (2), proving (3).

Every relative shift has nonzero second coordinate, giving \(q=\infty\) for every finite table by [C3000's rotation test](Yin_C_A3000_v1.md#passing-to-two-relative-matrices).
The join bound follows already from \(Y_d^2\ge4^d I\), and the same application of C2972 as there works for every pair separately.

### Bounds for the other tests

For a fixed finite enlarged list, the strictly positive weights approximate the tests supported just on the chosen exponents by continuity.
Both the regular and the ordinary tuple under consideration are bounded away from zero at each fixed \(d\) and choice of matrices.
Thus the supremum controls the original finite tests even if the competitor can depend on the enlarged list.
Any fixed centering is absorbed into the constant allowed in (1), including for a lower bound when the centering is prescribed by the tuple.
For the upper bound use the identity tuple.
The original volumes lie in \([d\log 2,d\log R]\), and so do the regular reference volumes from a letter or from the uniform distribution.

Regularization lies between \(Y_d^2\) and \((1+4^{-d})Y_d^2\) because the added term lies between zero and the identity.
This comparison holds after any conjugation and mixture.
Thus all raw volumes change by at most \(\tfrac12\log(1+4^{-d})\), proving the estimate for (3).

For (4) put \(\beta=\min_{p\in W,i}p_i>0\).
For any two product tests in \(W^{\otimes d}\), their respective coefficients lie within a factor \(\beta^{-d}\) of one another.
The same is true in positive order of the two constant-path sums on any given tuple.
The oscillation in the subtracted term is therefore at most \(d\log(1/\beta)/(2N)\) by monotonicity of the trace logarithm.
Fixing the reference at one test gives a distribution-independent subtraction.
The maximum error after the actual two subtractions is consequently bounded below by
\[
               \alpha d-\tfrac12\log(1+4^{-d})
                              -\frac{d\log(1/\beta)}{N}
\]
by (1) and (3), for both choices of the regular input.
This gives the assertion for \(N,d\) above separate fixed thresholds.
For the upper bound both regular terms in (4) are in \([0,2d\log R]\), even with regularization, by the spectral bounds and \(R\ge2\).
Again use the identity tuple.

Finally \(Y_d\ge2^d I\) gives the stated original determinant lower bound directly with scalar trace.
This sequence therefore cannot refute either lower-bound question by its own logarithms.

## Current assessment

[Selected decision](#decision-reviewed-amplified-error)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-02T02:13 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact additivity of the best ordinary volume error on product tests. A logarithmic error on one fixed finitely presented torsion-free group with a positive integral scalar and a single shift, including regularized and constant-path comparisons. |
| argument | [Argument](#argument) | Separate a cube of possible errors, condition on the other marginals, and realize all multi-indices by a common shift acting on cycles of pairwise coprime lengths. Control both reference terms uniformly. |
| dependency | [C3003](Yin_C_A3003_v1.md#statement) | One positive scalar giving a positive signed gap on all sufficiently long cycles. |
| dependency | [C2964](Yin_C_A2964_v1.md#decision-reviewed-universal-matrix-tests) | Embedding of a countably generated recursively presented torsion-free group into the same finitely presented group. |
| support | [C3002](Yin_C_A3002_v1.md#decision-reviewed-cyclic-shear) | Convexity by direct sums and the signed separation mechanism. |
| dependency | [C3000](Yin_C_A3000_v1.md#decision-reviewed-three-translates) | Table orders from the cyclic exponent, and trace logarithm monotonicity. |
| dependency | [C2972](Yin_C_A2972_v1.md#decision-reviewed-horn-mixtures) | Separate binary comparisons. |
| support | [C2966](Yin_C_A2966_v1.md#decision-reviewed-two-subtractions) | Finite multiplication table convention. |
| support | [C2974](Yin_C_A2974_v1.md#decision-reviewed-moving-weights) | Comparison with the error when two constant paths are subtracted. |

### Decision reviewed-amplified-error

| Field | Value |
| --- | --- |
| date | 2027-01-02T02:18 |
| status | proved |
| reason | Separation in the maximum norm gives two distributions at each position. The conditional ordinary tuple is available even for unrelated matrices, giving exact additivity. One shift implements all required powers, with logarithmic error in both costs and positive original logarithms. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact additivity of the best ordinary volume error on product tests. A logarithmic error on one fixed finitely presented torsion-free group with a positive integral scalar and a single shift, including regularized and constant-path comparisons. |
| argument | [Argument](#argument) | Separate a cube of possible errors, condition on the other marginals, and realize all multi-indices by a common shift acting on cycles of pairwise coprime lengths. Control both reference terms uniformly. |
| dependency | [C3003](Yin_C_A3003_v1.md#decision-reviewed-positive-scalar) | One positive scalar giving a positive signed gap on all sufficiently long cycles. |
| dependency | [C2964](Yin_C_A2964_v1.md#decision-reviewed-universal-matrix-tests) | Embedding of a countably generated recursively presented torsion-free group into the same finitely presented group. |
| support | [C3002](Yin_C_A3002_v1.md#decision-reviewed-cyclic-shear) | Convexity by direct sums and the signed separation mechanism. |
| dependency | [C3000](Yin_C_A3000_v1.md#decision-reviewed-three-translates) | Table orders from the cyclic exponent, and trace logarithm monotonicity. |
| dependency | [C2972](Yin_C_A2972_v1.md#decision-reviewed-horn-mixtures) | Separate binary comparisons. |
| support | [C2966](Yin_C_A2966_v1.md#decision-reviewed-two-subtractions) | Finite multiplication table convention. |
| support | [C2974](Yin_C_A2974_v1.md#decision-reviewed-moving-weights) | Comparison with the error when two constant paths are subtracted. |
| review | [R2997](../audits/reviews/Yin_R_A2997_v1.md#finding) | Independent check of the optimum on products, the fixed group and shift, coefficient count, both comparisons and the independent thresholds. |
