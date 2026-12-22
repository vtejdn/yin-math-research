---
author: Yin
---
# Sharp weights of nilpotent representations in logarithmic limits

## Finding

At 2026-12-22T04:41 UTC I found that the [argument of C1225 v1](../../claims/Yin_C_A1225_v1.md#argument) establishes its full [statement](../../claims/Yin_C_A1225_v1.md#statement) at Git blob `23e22dbc80ff8158617c5b599dbd9f8d4cfca963`.
I reviewed the claim for Yin as a separate agent in an isolated context and took no part in developing or repairing the proof.
I received the fixed claim, applicable rules and human scope with access to the mathematical inputs, without proposer discussion or defense.
I formed my initial findings before consulting assessments or prior project reviews.
This review gives no Task completion verdict.

### The two rank bounds

For a map \(H/G\to H'/G'\) induced by \(P\), the inverse image of \(G'\) inside \(H\) maps onto \(PH\cap G'\) with kernel \(H\cap\ker P\).
The image formula of C982 and the dimension identity for sums therefore give the asserted addition of dimensions on quotients.
All these equations use finite witness columns on every left module.
For \(Z_E\) the last two outputs range independently over \(U_p\), and setting both to zero leaves \(YK_p+U_p+T^cK_p=E\).
The single lower outputs of \(Z_B,Z_F\) similarly leave \(B,F\).
Substituting their dimensions gives the coefficient \(p+2\ell=k+\ell\) on \(r(T^p)\) and the two nonnegative differences in (6).

The coordinate evaluations of the bounded product algebra satisfy C1212 (3) for every fixed element.
Product compactness supplies a single subnet for all its matrices, retaining the limit on \(A\).
The scalar \(z_1\) has zero observation, so product bounds and subadditivity give zero rank on matrices in its ideal.
All spectral multipliers are formed before passage to this quotient.
For selfadjoint \(T\), the sign extended on the kernel and the factor \(\max(1,|T|)\) commute with the multiplier and are uniformly invertible.
Truncating \(jx\) at one thus gives \(U_j\) even on the kernel, where the changed value lies in the ideal.
Splitting by the two order regions gives the minimum and maximum rules on every module by bounded factorization.
The exponents in the product sum to one, so \(T^j\) kills \(W_{\phi_j}\), and (7) gives \(d_r(W_{\phi_j})=n-d_r(U_j)\).
The dimension loss under a matrix image, sum or intersection is bounded by the loss in the replaced subgroup, so all four dimensions in (5) survive the replacements.

The largest value of \(\phi_p-\phi_k\) is \(\ell/k\) at \(1/k\).
Consequently \(zY W_{\phi_k}\) lies in \(F\), and the central scalar preserves \(F\).
Subtracting the image dimension of the induced map in (8) from \(d_r(V/F)\) gives precisely its right side.
The first term cannot increase when \(F\) replaces \(U_p\), and \(\min(\ell/k,px)\le(\ell/k)\min(1,mx)\) also covers nonintegral \(kp/\ell\).

### Passage through the quotient

The intersection defining \(Q_0\) contributes \(\min(\phi_c,1-\phi_\ell)\) before accounting for \(U_p\).
The two functions cross at \(1/p\), where both equal \(\ell/p\).
Subtracting \(\phi_p\) and taking the positive part yields zero up to \(1/k\), then \(kx-1\) up to \(1/p\), then \(\phi_c\).
On the middle interval \(h=(\ell/k)q\).
On the last interval \(p\phi_c\le\ell\) gives the required inequality, including \(x=\infty\).

The spectral projections need only preserve the groups above \(U_p\) in (10) and their denominator.
On interval \(j\), the exponent difference \(q-pj/(ka)\) is at least \((\ell/k)q\), which gives the inclusion in \(v^{pj}Q\) before taking images.
The surviving difference for \(v^{\ell j}H_j\) is at most \(\ell/(ka)\) on that interval and zero elsewhere.
Its dimension is therefore bounded by this constant times \(d_r(\pi_jV)\) using (7) on the spectral cut.
These dimensions of the cuts sum to \(n\), with no continuity assumption on their endpoints.

In \(P\) the central scalar \(v\) transports both tuples and witnesses.
It maps \(v^bP/v^{b+1}P\) onto \(v^{b+1}P/v^{b+2}P\), giving the decreasing differences in (11).
The images decrease and the kernels increase, so the two kernel dimensions on \(v^{pj}P\) differ by \(d_{kj-\ell}-d_{kj}\).
This bounds the gain even after all preceding subgroups have been added.
The last \(\ell\) differences in each block contribute at most the fraction \(\ell/k\), and the block sums telescope from \(d_0\).
For \(j=0\) the subgroup is zero and the entire image is covered by the error estimate.
Thus \(d_r(\bar H)\le(\ell/k)d_r(P)+\ell n/(ka)\) for every positive integer \(a\).
Taking the limit gives (9), cancelling the second term of (8) in (6).
The inequalities pass to the closed convex hull by affineness and continuity.
For countable mixtures the matrix size bounds give absolute convergence, and discarding nonnegative terms gives the subcollection assertion.

### The exact maximum and separation

In (1) every product of length \(k\) vanishes, since an arrow from \(b_i\) enters the last \(\ell\) positions of the chain and an arrow into \(b'_i\) ends a path.
The logarithms recover the two operators, and the augmentation image is spanned by the \(a_j\) with \(j>0\) and the \(b'_i\).
In \(f(b_i)\) the \(a\)-component lies in the last position and is killed by \(y\).
The coefficient of \(b_j\) is therefore zero for \(j<i\) and equals the coefficient of degree \(j-i\) in \(P(t)\) otherwise.
This gives the common diagonal on the top quotient.
An idempotent zero there raises the augmentation filtration and has zero \(k\)-th power.
Applying the same test to its complement proves indecomposability.

The powers of \(\sin t\) have exactly the image and kernel of the corresponding powers of \(t\), and \(y^2=0\).
Thus \(F=E\) has dimension \(\ell\) before normalization and \(B\) has dimension \(3\ell\).
This verifies (12) since \(m>k\).
The generators and inverses give both finite presentations in C990, whose composition series estimate guarantees positivity of the residual on every projected inclusion.
The resulting residual has mass \(1-w_M(r)\), including the zero case, so (3) applies to bound every admissible coefficient as in (2).

In the truncated pair \(y(s)\) maps \(s^i e_2\) to \(s^{p+i}e_1\) and \(s^i e_1\) to \(s^{p+i}e_2\) for \(0\le i<\ell\).
The \(p-\ell=c\) vectors \(s^ie_2\) with \(\ell\le i<p\) are killed by both operators.
The calculation after C1221 (15) allows arbitrary length \(k\).
Analytic elimination and its inverse are uniformly bounded near zero, so (9) and (10) there give vanishing observation error for each fixed test.
Each diagonal power \(s^b\) contributes \((k-b)_+/(2k)\) in both normalizations, including zero contribution at \(b=k\).
The resulting weight is \((k+2\ell)/(2k)\), and with fewer trivial summands the dimension fraction would exceed this bound.
The character has \(h_1=1\), so direct sums with the stated trace weights attain every slice, retaining faithfulness at the endpoints by omitting the zero component.

The excess of \(D_r+\ell r(T^m)\) at the module is \(\ell c/(k+2\ell)\), and the sum of absolute coefficients is \(4k+2\ell\).
For \(k=3,\ell=1\) the actions of \(h_1,h_2\) agree with C1221 (7), giving maximum weight \(5/6\) at \(\lambda=0\) and separation at least \(1/70\).
A fixed deficit below (4) along a sequence survives a pointwise convergent subnet because the test family is finite.
This checks the limit inferior even when no infimum is attained.

### Sources and scope

I checked the four input arguments at their uses and compared the applicable coverage in [R940](Yin_R_A0940_v1.md#finding), [R948](Yin_R_A0948_v1.md#finding), [R1163](Yin_R_A1163_v1.md#finding) and [R1171](Yin_R_A1171_v1.md#finding).
Restoring the initial selector and omitting the later decision in memory reproduced the reviewed blobs of C1212 and C1221.
The [triangular estimate of C1146](../../claims/Yin_C_A1146_v1.md#a-rank-in-a-limiting-field) applies to bounded families via the positive Schur complement.
I reused the source evidence for the [rectangular rank axioms](../literature/JZLA20/Yin_U001.md#rank-and-closures) and the [bounded determinant calculation](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) without reauditing the original papers.
The latter applies to the positive invertible factors in C1221 (10) with the trace scaled by matrix size.
I found no unresolved source issue at these uses.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1225_v1.md#statement) | All parameters, indecomposability, both maxima, minimal trivial complement, both inequalities, subcollections and six tests including the limit inferior. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1225_v1.md#argument) | Whole proof including (5)–(12), the central scalar estimate after projection, the module realization and separation. |
| [Finding](#finding) | [C982](../../claims/Yin_C_A0982_v1.md#decision-reviewed-arbitrary-base) | Inclusions on all left modules, dimensions of projections and images, transport and use on quotients of projected equations. |
| [Finding](#finding) | [C990](../../claims/Yin_C_A0990_v1.md#decision-reviewed-finite-weights) | Finite presentations, maximal subtractable coefficient, residual positivity and dimension weights on direct sums. |
| [Finding](#finding) | [C1212](../../claims/Yin_C_A1212_v1.md#decision-reviewed-zero-cost-comparison) | Net limits on all rectangular matrices of the bounded product algebra, including the Sylvester axioms and normalization. |
| [Finding](#finding) | [C1221](../../claims/Yin_C_A1221_v1.md#decision-reviewed-three-layers) | Identification with (7) and the analytic rank calculation after (15) at length \(k\) and matrix size two. |
