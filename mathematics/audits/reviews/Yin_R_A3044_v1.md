---
author: Yin
---
# Successor coefficients and the height action in C3049 v2

## Finding

At 2027-01-02T08:10 UTC an isolated agent independent of proof development checked the entire statement and argument of C3049 v2.
The reviewer received the fixed mathematics and the contract listed below, without earlier versions, development discussion, assessments or prior reviews.
The argument establishes both assertions at the stated scope.
The upstream results were checked for applicability as supplied inputs.
This finding does not re-audit their proofs or establish either general lower bound in A0006 v2.

### Relative logarithms

In the adjoint of a translated summand the label is on the left of the fixed coefficient.
Thus multiplying the column by \(M\otimes I_w\) requires no commutation with the coefficients.
The Gram of block \(j\) is \(P^{-1/2}(c^{2n_j}P)P^{-1/2}\), so C3048 (3) bounds the positive logarithmic integral of the block by \(2|n_j|\eta\) for either sign of \(n_j\).
Full column rank gives a left inverse on the whole input, and the positive logarithmic cost of the inverse is \(wL_-(M)\) with the same divisor \(k\).
C1311 (4) applies to stacking by coordinate inclusions and to this product, followed by monotone convergence in the cutoff.

Subgroup bimodularity kills every off-diagonal pair since \(z_i z_{i'}^{-1}\notin K_c\) for \(i\ne i'\).
The inequality \(P\le rY_c\) gives injectivity of \(Y_c\) and \(\|P^{1/2}Y_c^{-1/2}\|\le\sqrt r\).
Consequently \(l(R_0)\le L_+(V_0)+(\log r)/2\).
The relative operator in C2986 is \((R_0R_0^*)^{-1}\), giving the sign and factor two in the loss even for divergent individual logarithms.
Since \(c\) fixes \(Y_c\), \(D(b,a)\le2l(R_0)\) and C3048 (1) gives \(\eta=d>0\), excluding equal initial projections and hence square factors.
Taking \(l\) in \(|A_e A_a^{-1}|^2=e^d T A_b A_a^{-1}\) gives the claimed bounds for both generators.
Left invariance and symmetry cover inverses and arbitrary words.
The right side of (3) need not control \(d\) when the only index is zero.
Indeed \(X=B=1\), \(U=(1,0)\), \(V=(e^{-d},\sqrt{1-e^{-2d}})\) satisfy the identity for every \(d>0\) with the single label \(e\).

### Commuting labels and heights

Two injections differing at the new row forbid at most one index because a repeated value would give a period for their ratio under \(c^2\).
The other pairs were separated at an earlier row.
Excluding the previous indices as well costs at most \((r!)^2+r-1\) choices.
The \(r!\) distinct signed monomials therefore have largest coefficient modulus one.
If a singular value is at most \(s\), the determinant has modulus at most \(r^{r-1}s\).
C1790 (4) on the finitely generated torsion-free abelian subgroup gives the uniform power bound, with the trivial probability bound for thresholds above one.
Integration at \(s=e^{-t}\) gives finite uniform cost and the kernel has trace zero.
For \(r=1\) the matrix is unitary.

Conjugating \(H_+\) depends only on the height.
At height one every nonzero power of \(c\) moves every site, and \(c_{-j_0}\) has the same property at every occupied coset height when \(-j_0\) lies strictly below them.
A nonempty finite support on these cycles cannot be periodic.
This verifies the two uses of the commuting label argument, the second with word lengths bounded by \(2|n_j|(2j_0+2)\).
The second application uses the distance estimate for \(X\) and requires no new scaled identity.
On the original pairs the two expectations for the fixed subgroup of \(c_{-j_0}\) and for \(K_N\) retain precisely equal coset parts.
The line and coset parts commute by disjoint support, and \(J\) lies in both subgroups, so no preservation of the two parts by \(J\) is required.
Separate column blocks for coset parts give width at most \(mw\), also when there are no coset sites.

### Uniform loss on the line

In a contributing word, process the classes of equal displacements in decreasing order.
At a singleton's last coordinate, if the higher letters had product equal to the identity, the inserted letter would give a nonidentity conjugate.
All lower letters are trivial there and above, so the last coordinate of the higher product determines the singleton uniquely.
This works for either sign in a nonabelian lamp group.
There are at most \(q\) repeated classes and at most \((2q)^{2q}\) weak orders.
The resulting tail bound is \((2q/(\delta\sqrt v))^{2q}\), at most \(4^{-q}\) for the stated positive choice of \(q\).
This verifies uniformity over phases, lamp values and finite support sizes.

Normality of \(N\) makes the restriction equivariant, so compression and Cauchy–Schwarz preserve the quadratic inequality.
Faithfulness gives injectivity after restriction.
Every site orbit is infinite, hence \(K_\Gamma=J\).
For \(m'\le m\) distinct remaining line positions, C2987 (5) with the empty word gives \(E_J P_{\rm norm}=I/m'\) for the normalized contraction.
Every nonidentity line ratio has stabilizer \(N\).
Thus in C2994 all finite indices and finite orbit sizes are one and each transfer is equality, including \(T=\varnothing\).
The finitely many possible sizes and the uniform orbit estimate give a uniform integral of the logarithmic tail.
C2986 gives finite loss for this step, and cancellation at common positive regularization adds the two losses without subtracting infinite logarithms.
For integral rectangular \(A\), zero padding preserves the sum of absolute coefficients and the positive singular law with summed traces.
Squaring those singular values and restoring the divisor \(k\) gives exactly the formula in the statement.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C3049 v2 statement](../../claims/Yin_C_A3049_v2.md#statement) | All hypotheses, conclusions, uniformity and integral specialization. |
| [Finding](#finding) | [C3049 v2 argument](../../claims/Yin_C_A3049_v2.md#argument) | Whole proof and all uses of the supplied inputs. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Logarithm convention and scope of the partial result. |
| [Finding](#finding) | [C3048](../../claims/Yin_C_A3048_v1.md#statement) | Scaled identity, polar loss, relative distances and even iterates. |
| [Finding](#finding) | [C3048 comparison](../../claims/Yin_C_A3048_v1.md#the-comparison-of-successors) | Product identity used for the generator estimate. |
| [Finding](#finding) | [C1311](../../claims/Yin_C_A1311_v1.md#elementary-comparisons-and-minimality) | Rectangular affiliated expressions in (4). |
| [Finding](#finding) | [C2986](../../claims/Yin_C_A2986_v1.md#statement) | Relative operator, regularized limits and normalized loss. |
| [Finding](#finding) | [C1790](../../claims/Yin_C_A1790_v1.md#sublevel-sets-independent-of-the-frequencies) | Frequency-independent sublevel estimate (4). |
| [Finding](#finding) | [C2995](../../claims/Yin_C_A2995_v1.md#rows-over-the-center-of-the-base) | Determinant estimate (5). |
| [Finding](#finding) | [C2995 row test](../../claims/Yin_C_A2995_v1.md#testing-all-rows-on-a-single-cut) | Order of factors in the adjoint. |
| [Finding](#finding) | [C3026](../../claims/Yin_C_A3026_v1.md#an-example-with-no-common-translate-even-at-one-point) | Final site configuration and equal-height inverse words. |
| [Finding](#finding) | [C2982](../../claims/Yin_C_A2982_v1.md#singular-mass-on-one-orbit) | Comparison of uniformity only. |
| [Finding](#finding) | [C2980 v2](../../claims/Yin_C_A2980_v2.md#statement) | Orbit threshold, normalized hypotheses and scaled identity. |
| [Finding](#finding) | [C2980 v2 compression](../../claims/Yin_C_A2980_v2.md#the-induction-and-its-first-step) | Quadratic inequality under invariant subgroup restriction. |
| [Finding](#finding) | [C2987](../../claims/Yin_C_A2987_v1.md#statement) | Quadratic hypothesis and comparison conventions. |
| [Finding](#finding) | [C2987 normalization](../../claims/Yin_C_A2987_v1.md#argument) | Fixed tuple normalization through (5) and final loss calculation. |
| [Finding](#finding) | [C2994](../../claims/Yin_C_A2994_v1.md#statement) | Uniform spectral estimate with the two normal subgroups. |
