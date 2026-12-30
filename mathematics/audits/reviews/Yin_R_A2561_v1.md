---
author: Yin
---

# Growing matrices over the matching groups and a common section for additional labels

## Finding

At 2026-12-30T17:43 UTC an isolated agent acting for Yin independently checked the entire statement and argument of C2582 v1, including the examples and the uses of the fixed inputs below.
The reviewer had no part in developing the proof and received the mathematics without proposer discussion, defenses or prior review findings.
The argument establishes the stated comparisons with the quantifiers of C2579 for its exceptional sets.
The estimates leave the infinite logarithmic tail in A0006 v2 unresolved.

### Original generators

The finite intersection of the prescribed events still has probability tending to one.
From one vertex there are at least \(4^j\) nonbacktracking paths of length \(j\).
For \(j=\lfloor\lambda L\rfloor+1\) two have the same endpoint.
Concatenating one with the reverse of the other and reducing leaves a nonempty closed path since the paths are distinct.
Immersion prevents any further cancellation of letters.
Together with C2106 this gives \(\gamma L\le l\le 2j\) for the shortest relation.

With \(m=\lfloor(l-1)/2\rfloor\) we have \(2m<l\) and \(m\asymp L\).
Thus the scalar trace hypothesis of C2581 holds through length \(2m\).
In its tensor comparison the free factor kills every nonidentity free word, and the sample factor is the identity for every freely trivial word.
This gives the regular free law.
The two costs of C2581 coincide for square matrices and equal \(K\) after factoring each nonconstant coefficient through its rank.
In (1) each nonzero integral coefficient costs at least one, so \(K\le (1+2H)N\).
Dividing the resolvent and rank estimates and the corrected logarithm of C2581 by \(N\) gives (2), including its bounded row and column variant.
Indeed \(B_s=(J_{e^{-2s}}+s(N-r))/N\), so zero singular values cancel and each positive singular value contributes a decreasing logarithm with the asserted limit.
The unnormalized rank gap is an integer by [C2137 for both groups](../../claims/Yin_C_A2137_v1.md#integrality-on-each-sample) and is at most \(K/(m+1)\), hence vanishes for sufficiently small \(K/L\).
At equal ranks the kernel terms cancel in the unnormalized logarithm comparison, giving (3).

In the cyclic system of order \(l\) the last pivot \(1-w\) vanishes downstairs and is injective upstairs since the free word has infinite order.
In the enlarged system of order \(2l\) the two added entries preserve the row and column bound of four.
The inverse entry of \(2I-S_l\) subtracts \(2^{-l}\) from that pivot.
The resulting pivot has modulus \(2^{-l}\) downstairs and is invertible upstairs since \(1-2^{-l}\) lies inside the unit circle.
The logarithms after adding \(l\log 2\) are zero and \(l\log 2\) respectively.
At \(s=2l\log 2\) the sample correction tends to zero per coordinate since \(e^{-s}\|P^{-1}\|\le C l^2 2^{-l}\).
This requires only bounded invertibility at each size.
C2143 uses fixed input and a hard cutoff.
For \(s\ge L\) the soft and hard cutoffs on \(x>0\) differ by at most \(e^{-s}/2\) above \(e^{-s/2}\) and by at most \((\log 2)/2\) below it, where C2143 gives exponentially small positive mass for fixed input.

### Choice of the lift

For a fixed number of names, C2125 applies to every sequence of sample markings, including repeated labels and proper subgroups.
The fully residually free limits are residually free, hence residually \(\mathcal B\) by [C1584](../../claims/Yin_C_A1584_v1.md#examples-with-products) and therefore in its tree and directed union class.
C2578 contains this class and permits the finite products by extensions and the [subgroups by restriction](../../claims/Yin_C_A2578_v1.md#induction-and-the-reverse-passage).
The scalar cost in C2579 is exactly the stated sum divided by \(N\), with no division by the additional block sizes.
Its radius therefore suffices uniformly for the listed measurements, including projected systems and relative inverses with all scalar slots and positive scales free.

The separate polynomial conclusions retain C2579's fixed coefficient slots, polynomial dependence on \(z\) without conjugates, and the support and cost hypotheses of its pencil assertion.
They apply on the sample family before lifting.
In particular a single exceptional set uniform over extra moving coefficients would fail already for the scalar polynomial \(z-a\) with arbitrary \(a\).

For each fixed \(R\), C2133 with product bound at least \(\max(3,2R)\) compares products with the empty product on all calculated labels simultaneously, including arbitrary powers.
Choose \(R\) to cover the required measurement radius and the error in (4) before choosing the linear radius constant.
For each sequence \(b_n=o(L)\) the threshold for each \(R\) can also ensure \(b_n\le\theta_R L\).
Strictly increasing thresholds then give radii tending to infinity and one lift per tuple for all subsequent choices of names and matrices.
The thresholds may depend on the sequence.

### Arbitrarily many labels

In C2126 the invertible letter pivots and polynomial factorization give the upper rank bound after any quotient substitution.
Only finitely many free letters occur in a given matrix.
The free determinant sign gives \(B_s(\widetilde P)\ge0\), including rank zero.
The bound \(W_A(u)\le He^u\) follows from the trace norm triangle inequality for the original coefficient sum in both evaluations.

Deleting the heavy rows and columns loses at most \(2HN/M\) dimensions.
On the intersection with the kernel of this perturbation a vector in the old spectral subspace through \(v\) cannot project to zero in the new one unless it vanishes, since the complementary spectrum gives strictly larger norm than \(v\) times the vector norm.
The polar decomposition of this restricted projection gives the dimension comparison even without closed range.
Reversing the roles and integrating gives the same normalized error for the slopes.
The row and column bounds give norm at most \(M\), and every Gram moment through order \(R\) uses only the tested products.

The Chebyshev residual has \(D_R(0)=1\), so division gives degree at most \(R-1\).
Its numerator has modulus at most one on the scaled interval.
Monotonicity of \(\operatorname{arsinh}\) allows the denominator estimate at \((\log R)^2/R\le1\) even when \(e^{-u}/M>1\).
Thus the derivative error through \(T\) is at most \(4H/M+4e^{-(\log R)^2}\).
Starting at \(-\log R\) costs at most \(H/R\), proving (7).
For \(u\ge T\), convexity bounds both derivatives below by
\[
  \rho(\widetilde P)-\frac{H+C_H(\log R)^{-2}}{T}
\]
and above by \(\rho(\widetilde P)\).
Their limits give the rank estimate and the interval width controls every remaining slope.
Integration costs at most \(C_H(s-T)_+/\log R\) beyond (7).
The additional term \(s(\rho(\widetilde P)-\rho(P))\) is nonnegative and at most \(C_Hs/\log R\), proving (4) and (5).
Through \(\log R+o(\log R)\) the excess over \(T\) is \(o(\log R)\).

### Sources and limits

The cited fixed results supply the substantive inputs at the uses checked below.
I found no missing source for a further substantive step in C2582.
This review takes those inputs at their stated scopes and does not re-audit their full antecedent proofs or external sources.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2582_v1.md#statement) | All comparisons, quantifiers, examples and limitations. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2582_v1.md#argument) | Whole proof, including the marked limits, common section and radius estimate. |
| [Finding](#finding) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) | Omitted-zero normalization and scope of the remaining lower-bound questions. |
| [Finding](#finding) | [C2106](../../claims/Yin_C_A2106_v1.md#the-original-matching-law) | Matching law, immersion, degree and vertex count. |
| [Finding](#finding) | [C2106](../../claims/Yin_C_A2106_v1.md#two-conclusions) | Lower bound on the shortest relation. |
| [Finding](#finding) | [C2581](../../claims/Yin_C_A2581_v1.md#statement) | Scalar specialization of the two costs, rank, resolvent and logarithm estimates. |
| [Finding](#finding) | [C2581](../../claims/Yin_C_A2581_v1.md#a-relation-at-the-depth-of-the-estimate) | Both circuits evaluated on the sample relation. |
| [Finding](#finding) | [C2137](../../claims/Yin_C_A2137_v1.md#no-bound-on-size-for-integrality) | Integrality for every finite order on the events and the free counterpart. |
| [Finding](#finding) | [C2143](../../claims/Yin_C_A2143_v1.md#positive-masses-and-logarithms) | Fixed-input comparison and cutoff distinction only. |
| [Finding](#finding) | [C2125](../../claims/Yin_C_A2125_v1.md#statement) | Part 4 for all fixed marking sizes. |
| [Finding](#finding) | [C1584](../../claims/Yin_C_A1584_v1.md#a-finite-product-for-each-finitely-generated-group) | Residually free inclusion via the tree and directed union class. |
| [Finding](#finding) | [C2578](../../claims/Yin_C_A2578_v1.md#groups-and-crossed-products) | Class operations and subgroup closure. |
| [Finding](#finding) | [C2579](../../claims/Yin_C_A2579_v1.md#statement) | Measurement discrepancy, coefficient normalization, radius and hypotheses of (3)–(5). |
| [Finding](#finding) | [C2133](../../claims/Yin_C_A2133_v1.md#simultaneous-products) | One section for each prescribed product bound. |
| [Finding](#finding) | [C2126](../../claims/Yin_C_A2126_v1.md#the-algebraic-upper-bound-and-equality) | Quotient substitution in (7) for arbitrary finite word matrices. |
| [Finding](#finding) | [C2126](../../claims/Yin_C_A2126_v1.md#consequences-at-individual-sites) | Free determinant sign and corrected logarithm. |
