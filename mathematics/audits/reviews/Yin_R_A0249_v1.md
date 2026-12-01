---
author: Yin
---

# Independent review of finite heat slack and the joint centralizer Gram estimate

Review performed at 2026-12-01T17:47 UTC for Yin.
The inspected artifact is [C_A0369 v2](../../claims/Yin_C_A0369_v2.md#statement), including its entire [Argument](../../claims/Yin_C_A0369_v2.md#argument), as present at this review time.
This is an initial independent proof inspection by an agent outside development of this candidate.
No draft, proof-generation discussion, proposing-agent mathematical explanation or earlier R finding was supplied or consulted.
The initial whole-file read also exposed the candidate's open assessment and the assessments attached to some dependency files; these supplied no review reasoning and were not used as evidence.
The reviewer reconstructed the obligations from the fixed statement and checked the argument and the necessary dependency interfaces directly.
The cited limiting equality result was inspected only to distinguish its scope from the present finite estimate.

## Finite heat slack and joint Gram bounds

The complete argument supports the stated conclusions under its inherited heat-scale, coordinate-anchor, common-window and positive-threshold hypotheses.
No mathematical correction is required for acceptance at that scope.
The conclusion is an estimate and a limitation of a particular coercivity input, not an exclusion of a complete traceless system or a resolution of A0001.
The following checks supply the decisive evidence.

### Heat normalization and strict slack

The scale in C_A0360 is strictly greater than the squared coefficient norm sums, hence strictly greater than both operator norms squared.
Consequently the heat factors are positive contractions, and the two distinct coordinate anchors give an isometric compression preserving the lower bound \(P_{2n}\ge\varepsilon_n I\).
Conjugation by \(\operatorname{diag}(1,h)\) preserves this lower bound.
For \(C\le C_G(h)\), Fourier restriction gives \(E_C(hd_2h^{-1})=E_C(d_2)\), with no assumption that the full diagonal is supported in \(C\).
Entrywise conditional expectation is unital and positive on this matrix algebra.
Subtracting \(\varepsilon_n I_2\) therefore leaves a positive block with the same upper off-diagonal entry.

The central-coefficient estimate from C_A0369 v1 applies to this shifted positive block, not only to a projection.
Its proof was rechecked: writing the off-diagonal as \(A^{1/2}VB^{1/2}\), centrality of \(f\) permits the trace rearrangement giving \(|\tau(f^*X)|\le\|f^*B^{1/2}A^{1/2}\|_1\le\|f\|_2\tau(AB)^{1/2}\).
Duality on the finite orthonormal span gives the sum of squared coefficients with constant one.
This uses the normalized scalar group trace; coordinate row norms elsewhere use the sum of squared scalar norms.
The resulting bound is exactly
\[
 p_n\le\tau((A_C-\varepsilon_n)(B_C-\varepsilon_n))
 =\beta_n-\varepsilon_n\tau(A_C+B_C)+\varepsilon_n^2.
\]
Since both conditional diagonals dominate \(\varepsilon_n\), their trace sum is at least \(2\varepsilon_n\), yielding the claimed slack \(\varepsilon_n^2\).
Noncommutativity of the two diagonals causes no sign problem: the trace of their positive product is the trace of a positive sandwich.

For the upper bound, the common window contains both full finite diagonal supports, so there is no tail contribution.
The two affine identities yield the separate row bounds with \(\delta_{ij}=\sqrt{L/(2n+1)}(\|U_{ij}\|_{\rm HS}+\|V_{ij}\|_{\rm HS})\).
Indeed functional calculus gives \(\|P_nA\|,\|BQ_n\|\le\sqrt{L/(2n+1)}\), and the additional left factor \(e_i^*P_n\) is a contraction.
The complementary spectral projection estimate and the three-term pairing decomposition in C_A0369 v1 give exactly \(\beta_n\le U(1_C)\).
Positivity and Fourier restriction identify \(\beta_n\) with the real nonnegative centralizer pairing.
No rank increment or diagonal affine identity is used for the lower bound on slack.
For fixed nonzero \(A\) the base \(1-\|AA^*\|/L\) lies strictly between zero and one, so this lower bound decays exponentially; for \(A=0\) it equals one.
There is no uniform limiting separation implied by it.

### Projection equality and the joint estimate

For the finite-dimensional product \(F_1RF_2\), norm attainment and equality in each orthogonal-projection contraction show that a norm-one vector must be fixed successively by \(F_2,R,F_1\).
The converse follows by applying the product to a common unit vector.
Thus the three-range intersection criterion is exact, including the distinction between a low singular vector and a vector in the kernel of an off-diagonal product.

The row identity \(y_jy_j^*=e_j^*Q_{2n}e_j\) and traciality give
\[
 \|M_i\xi\|_2^2=\tau(\xi^*\xi q_{3-i}).
\]
Polarization identifies the Gram with compression of right multiplication by \(q_{3-i}\), so each Gram is a positive contraction.
For \(\alpha>0\), a norm-attaining unit vector in \(\operatorname{Ran}F_2\) exists.
With \(z=Rv\), orthogonality gives both \(\|v-z\|^2=1-\|z\|^2\le1-\alpha^2\) and \(\|(I-F_1)z\|^2=\|z\|^2-\alpha^2\le1-\alpha^2\).
Splitting \(z\) along \(F_1\) for the first row and writing \(z=v-(v-z)\) for the second row proves the two stated norm bounds.
For a nonnegative \(\kappa\), the assumed compression lower bound then gives (4); for \(\kappa<0\), (4) is immediate because its right side is nonnegative.
The cases \(\alpha=0\) and \(W\cap C=\varnothing\) also give the asserted inequality directly.

With \(r=\sqrt{1-\alpha^2}\), (4) becomes \((\kappa+2)r^2+2Sr+D-\kappa\ge0\).
When \(\kappa>D\), its positive root is the displayed \(r_*\), and the polynomial is strictly increasing on the nonnegative axis.
Its value at zero is negative and its value at one is \(2+2S+D>0\), so \(0<r_*<1\) and the stated angle bound follows.
The finite heat estimate for \(q_1+q_2\) has the correct factor two and exponent \(2n\).
It supplies no comparison with the error ratios \(\delta_{ij}/\sigma_i\).

### Rank increment and the example

The second enlarged matrix in C_A0358 has additional regular rank equal to the rank of the row \([\beta_1Q\ \beta_2Q]\), obtained by restricting the new row to the kernel of the old block diagonal matrix.
The product of that row with its adjoint is exactly \(q_\infty\), because \(Q^2=Q\).
Rank one therefore means zero scalar kernel, with the unnormalized coordinate-trace convention already specified in C_A0358.
It does not assert a positive bottom of the spectrum.
For the kernel projection \(e\) of \(E_C(q_\infty)\), trace preservation and faithfulness give \(q_\infty^{1/2}e=0\); injectivity of \(q_\infty\) then forces \(e=0\).
This verifies the expectation assertion without assuming a spectral gap.

For the stated two-by-three matrix, \(B(u,v,t)=(u-at,v-at)\), so it is onto and its kernel is precisely the closed range of \(w:t\mapsto(at,at,t)\).
Here \(w^*w=1+2a^*a\ge1\), which proves the displayed formula for the orthogonal kernel projection.
Its first two diagonal entries sum to \(2|z-1|^2/(1+2|z-1|^2)\).
On the Haar circle this is positive except at a null point and becomes arbitrarily small on sets of positive measure, proving injectivity and failure of bounded invertibility.
Accordingly the enlarged rank increment is exactly one.

For every integer \(N\ge1\), scalar functional calculus gives \(q_\infty\le2(2-z-z^{-1})\).
Compression preserves this order, and the sine vector with Dirichlet boundary values zero has eigenvalue \(4\sin^2(\pi/(2(N+1)))\) for the compressed operator \(2-z-z^{-1}\).
Its Rayleigh quotient therefore bounds the least eigenvalue of the compressed \(q_\infty\) by the claimed \(8\sin^2(\pi/(2(N+1)))\), which tends to zero.
These are the consecutive-window compressions of the limiting scalar.
The example supplies right-hand data only and cannot furnish the other affine identities or a complete system.

### Dependencies, source completeness and limits

The finite argument requires only the two indicated sections of C_A0369 v1, the common heat scale and functional-calculus estimate of C_A0360, the positive-block factorization of C_A0365, and the affine/rank interfaces of C_A0358.
The necessary interfaces were checked directly; no prior R was relied on and no whole-chain reconstruction theorem was assumed to obtain the present conditional estimates.
The C_A0366 equality section is a comparison: it assumes equality of a limiting centralizer bound at a nonzero open coefficient, whereas the present finite slack excludes equality at every finite order.
This review does not give a new full proof audit of that limiting theorem or of the unused examples and conclusions in the dependency files.

The elementary heat, projection, trace and finite tridiagonal calculations used here are explicitly supplied and were rederived; no new unverified external theorem or unresolved source attribution is needed for these conclusions.
This is a mathematical proof inspection, not formal verification or a numerical experiment.
The review supports the whole selected statement and argument at their stated conditional scope.
It leaves open the quantitative input using the same left pencil and all three affine identities that would be needed to obtain an exclusion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finite heat slack and joint Gram bounds](#finite-heat-slack-and-joint-gram-bounds) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finite heat slack and joint Gram bounds](#finite-heat-slack-and-joint-gram-bounds) | [Statement](../../claims/Yin_C_A0369_v2.md#statement) | Entire conditional statement, constants, range boundaries, rank limitation and example. |
| [Finite heat slack and joint Gram bounds](#finite-heat-slack-and-joint-gram-bounds) | [Argument](../../claims/Yin_C_A0369_v2.md#argument) | Entire argument including all displayed estimates, degenerate cases and the explicit example. |
| [Finite heat slack and joint Gram bounds](#finite-heat-slack-and-joint-gram-bounds) | [Common-window estimate](../../claims/Yin_C_A0369_v1.md#a-finite-upper-bound-from-the-two-opposing-rows) | Heat-row errors, positive thresholds, complementary spectral bounds and the full-support window pairing. |
| [Finite heat slack and joint Gram bounds](#finite-heat-slack-and-joint-gram-bounds) | [Central coefficients](../../claims/Yin_C_A0369_v1.md#several-open-coefficients-against-the-same-negative-sum) | Equation (3) and its proof for any positive block; the finite test at lambda equal to one. |
| [Finite heat slack and joint Gram bounds](#finite-heat-slack-and-joint-gram-bounds) | [Affine and rank data](../../claims/Yin_C_A0358_v1.md#statement) | Exact affine identities, second enlarged rank increment and coordinate-trace normalization as hypotheses. |
| [Finite heat slack and joint Gram bounds](#finite-heat-slack-and-joint-gram-bounds) | [Constant multiplier identities](../../claims/Yin_C_A0358_v1.md#lifting-the-three-witnessed-tensors) | Form and dimensions of the two constant off-diagonal multiplier identities used by the heat errors. |
| [Finite heat slack and joint Gram bounds](#finite-heat-slack-and-joint-gram-bounds) | [Projected anchor rank](../../claims/Yin_C_A0358_v1.md#reconstructing-scalar-matrix-units-on-the-same-group) | Only the identification of the second rank increment with the projected horizontal anchor row. |
| [Finite heat slack and joint Gram bounds](#finite-heat-slack-and-joint-gram-bounds) | [Common scale and heat bounds](../../claims/Yin_C_A0360_v1.md#a-finite-signed-return-beyond-the-cover) | Strict coefficient-norm scale and the functional-calculus heat estimate, without the reference-cover result. |
| [Finite heat slack and joint Gram bounds](#finite-heat-slack-and-joint-gram-bounds) | [Positive centralizer block](../../claims/Yin_C_A0365_v1.md#a-trace-bound-on-the-centralizer) | Conditional positive-block factorization and scalar trace estimate; no complementary-support theorem needed. |
| [Finite heat slack and joint Gram bounds](#finite-heat-slack-and-joint-gram-bounds) | [Limiting equality comparison](../../claims/Yin_C_A0366_v1.md#what-equality-at-a-nonzero-open-coefficient-forces) | Scope comparison only: limiting equality at a nonzero coefficient differs from strict finite heat slack; no new full review of the inversion conclusion. |
