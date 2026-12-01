---
author: Yin
---

# Review of original two-dimensional coordinates in projected Schur tests

<a id="two-component-whole-proof"></a>
## Independent whole-proof finding

At 2026-12-01T20:18 UTC a separately assigned agent acting for Yin checked the [fixed fifth version](../../claims/Yin_C_F0363_v5.md#statement) and its necessary fixed mathematical inputs.
The reviewer had used the earlier fixed real-symmetric panel argument in auditing other claims but had no substantive development context for this revision's correlated-plane Fourier estimate, adjoint realification or whole-site matching argument.
No working draft, development dialogue, author explanation or previous conclusion on this revision was consulted.
The three assertions hold with their stated physical independence, conditional kernel and detector hypotheses.

For a centered complex coordinate with \(\mathbb E|\xi|^2=1\), the two real covariance eigenvalues are \((1\pm|\mathbb E\xi^2|)/2\).
Consequently strict covariance positivity is exactly the displayed pseudovariance condition.
Reflection is a fixed real orthogonal map, and an independent difference has twice the original covariance.
All constants may be made common over the finite law list.

For the first assertion take the \(s\) selected SVD axes and apply the inverse singular multipliers to the corresponding left-side projection of the target.
This reduces the probability estimate to a real translated input projection of rank \(s\).
The site Hilbert--Schmidt weights are at most two and sum to \(s\).
A single fixed large-coordinate cutoff yields retention probabilities and conditional covariance floors bounded below uniformly.
The weighted sum surviving independent site indicators is at least \(cs\) with failure \(Ce^{-c's}\) by exponential Markov and the bounded single-site weights.
Given the indicators and rejected values, conditional variance adds at least \(cs\) to the second moment of the squared translated norm, regardless of its conditional mean.
The norm is convex and 1-Lipschitz in the product of the retained real Euclidean blocks.
The bounded-product concentration inequality gives a bounded second moment of its deviation from its conditional median by tail integration.
Minkowski then forces the median to be at least \(c'\sqrt s\) for large \(s\), and the lower tail estimate proves the claim; bounded ranks are covered by constants.

Realification of the Hermitian parts \((K+K^*)/2\) and \((K-K^*)/(2i)\) gives real symmetric matrices whose quadratic forms are respectively the real and imaginary parts of \(g^*Kg\).
Ordinary transposition would not implement this operation for nonreal inputs.
Upon grouping the two real components at each physical site, a complex-linear panel corner has its singular values each duplicated under realification, and complex rank \(r\) contributes at most \(2r\) real ranks.
Adjointing rational expressions reverses the word and conjugates fixed coefficients with the old Hermitian letters kept as they are.
The coefficient functional supported at a node and vanishing at all adjoint nodes supplies the real coefficient lower inequality by summing it with its conjugate, at exactly the assumed quotient and rank margins.

In the first-panel difference experiment, removing a fixed small fraction of whole sites, the high differences, the finite earlier span and all rank-error ranges costs fewer ranks than the assumed positive macroscopic margin.
Conditional on the high vector and its support the remaining difference blocks are independent, centered by symmetry, bounded, and have a uniform covariance floor.
The images of the exposed high vector under the finitely many basis approximants can be included in the discarded output span.
The bounded approximants and fixed singular-value counts on the remaining panel give expected squared output at least \(cn\) for each real unit basis combination.
Convex bounded-product concentration and the bounded norm of the approximants give exponential failure at a fixed multiple of \(\sqrt n\).
A sufficiently small deletion fraction makes the subset entropy smaller than this exponential rate, and the fixed-dimensional coefficient-net cost is bounded because the retained block vector has norm \(O(\sqrt n)\).
Scaling back any tested coefficient vector preserves its lower bound even if its norm is large.
After projecting out the other pairings, the norm of the actual unprojected tested output restricted to the surviving physical coordinates remains at least the projected norm.

For the last-panel test, the concatenation of the real \(d\)-by-two maps retains row singular floor \(c\sqrt n\) after deleting any allowed \(\rho n\) sites.
A maximum-determinant subbasis of \(d\) scalar columns writes all remaining scalar columns using coefficients of absolute value at most one by Cramer's rule, bounding the representation operator norm by \(\sqrt{2nd}\).
Thus each selected subbasis has a fixed positive least singular value.
Keeping both components of its sites only increases its row Gram form, and deleting at most \(d\) sites per group gives \(L\ge c_dn\) disjoint adequate groups.
This permits both scalar columns of one site to be in the same basis without separating their law.

For each last-panel law \(Y\), \(1-|\phi(u)|^2=2\mathbb E\sin^2(\langle u,Y-Y'\rangle/2)\).
The support of this difference spans the plane; choose two distinct bounded neighborhoods with positive masses and a uniform singular floor for any selected pair of directions.
Using \(|\phi|^L\le\exp(-L(1-|\phi|^2)/2)\), restricting the sine-square expectation to these neighborhoods and applying Jensen gives the stated upper bound by an expectation over two auxiliary conditioned independent differences.
They are integration variables for the estimate, not the two original raw components.
In a fixed group, the sampled block directions preserve its row singular floor, and one \(d\)-column subbasis still has a uniform floor since there are at most \(2d\) columns.
The selected inner products against a standard \(d\)-Gaussian therefore have covariance bounded below, with no upper covariance bound required.
Their torus periodization has bounded density since the absolute Fourier coefficients are bounded by \(e^{-c\|k\|^2}\).
The product of \(d\) one-dimensional integrals of \(e^{-cL\sin^2(v/2)}\) costs \(O_d(L^{-d/2})\).
Discarding the remaining nonnegative sine penalties is a valid upper bound.
Gaussian smoothing for a fixed-radius translated small ball and Hölder's inequality with exponent \(L\) on each group consequently cost \(O_d(L^{-d/2})\) for the actual last sum.
The conditional original characteristic function factors over whole sites even when the real and imaginary coordinates there are dependent.

The fixed-degree polarized determinant induction now applies with these real symmetric representatives.
In the terms where the last two panel labels pair, the coefficient functional evaluated on the node-supported detector equals the preceding polarized quantity.
The other pairings have coefficient in the fixed-dimensional earlier span removed before the penultimate draw.
Classifying the bad preceding nodes and applying the \(d\)-real-test bound on the others preserves \(O(n^{-d/2})+O(e^{-cn})\) for each fixed selected subset.
The \(2m\) panels have their genuine conditional product law.
The \(2^{2m}\)-fold Cartesian Cauchy--Schwarz resampling annihilates all lower total degrees and gives the prescribed fully polarized determinant as its surviving difference.
Taking that root yields \(C n^{-d/2^{2m+1}}+C e^{-c'n}\).
This argument assumes the claimed joint kernel, physical panel and detector data; it does not construct those margins for a new nonselfadjoint polynomial.

Finally, one fair sign selects between two independent full original plane-valued endpoints at each site.
On a tuple of \(d\) distinct sites its degree-\(d\) sign coefficient is the contraction of the entire component coefficient tensor against the \(d\) half-differences.
Repeated-site monomials or lower-degree terms cannot create that particular top sign monomial.
For a real tensor, conditioning the independent differences to a sufficiently large ball preserves boundedness and their positive covariance.
Its squared contraction has conditional mean at least \(c^d\|A\|_{\rm HS}^2\) by the tensor product of the positive second moment matrices, with a matching fixed deterministic upper bound in units of \(\|A\|_{\rm HS}^2\).
This gives a fixed lower probability at the required coefficient scale after restoring the bounded-ball probability.
A single real or imaginary output part retains a fixed fraction of complex tuples and at least a constant factor of their indicated coefficients.
The disjoint site sets make the coefficient-survival indicators independent; Chernoff leaves linearly many at cost \(e^{-cL}\).
Conditional on the pairs, the fixed-degree real multilinear sign theorem applies at a fixed sufficiently small fraction of \(\lambda\), since a sign square reduces to one and the top disjoint monomials have been retained.
Its interval bound \(L^{-1/2+o(1)}\) also bounds a complex disk by the chosen real projection.
All conditioning and thresholds use the original coordinate laws before the indicated draw.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Two-component Schur and matching tools](#two-component-whole-proof) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Two-component Schur and matching tools](#two-component-whole-proof) | [Statement](../../claims/Yin_C_F0363_v5.md#statement) | Independent physical plane-valued inputs, positive definite covariance, projection, conditional determinant and physical-site matching conclusions. |
| [Two-component Schur and matching tools](#two-component-whole-proof) | [Translated projection](../../claims/Yin_C_F0363_v5.md#argument) | Weighted rank, retained two-dimensional covariance and dimension-free convex concentration. |
| [Two-component Schur and matching tools](#two-component-whole-proof) | [Hermitian realification](../../claims/Yin_C_F0363_v5.md#realification) | Real and imaginary Hermitian representatives, doubled ranks, actual panel margins and coefficient separation. |
| [Two-component Schur and matching tools](#two-component-whole-proof) | [Two-direction Fourier integration](../../claims/Yin_C_F0363_v5.md#fourier) | Positive mass at two transverse difference directions, disjoint groups, periodized Gaussian density and the joint panel return. |
| [Two-component Schur and matching tools](#two-component-whole-proof) | [Whole-site matching](../../claims/Yin_C_F0363_v5.md#matching) | A single fair selector per site, positive tensor contraction probability and disjoint-degree sign intervals. |
| [Two-component Schur and matching tools](#two-component-whole-proof) | [Bounded-product concentration](../../claims/Yin_C_F0187_v2.md#argument) | Independent bounded Euclidean coordinate blocks after weighted truncation. |
| [Two-component Schur and matching tools](#two-component-whole-proof) | [Panel recursion](../../claims/Yin_C_F0363_v2.md#argument) | Determinant differences, finite-dimensional preceding span, subset induction and probability powers. |
| [Two-component Schur and matching tools](#two-component-whole-proof) | [Joint detector](../../claims/Yin_C_F0363_v4.md#polarization) | Real coefficient test from node and adjoint-node separation, original product law of panels. |
| [Two-component Schur and matching tools](#two-component-whole-proof) | [Disjoint-basis extraction](../../claims/Yin_C_F0351_v6.md#border-tests) | Output erasures, maximum-volume columns and fixed-radius smoothing structure. |
| [Two-component Schur and matching tools](#two-component-whole-proof) | [Multilinear sign theorem](../literature/MNV16/Yin_U001.md#matching-rank) | Real fixed degree, uniform signs, disjoint coefficient threshold and arbitrary interval center. |
