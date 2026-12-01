---
author: Yin
---

# Algebraic eigenvalues and quadratic sign anti-concentration at a shared Wigner factor

<a id="power-law-sign-whole-proof"></a>
## Independent whole-proof finding

At 2026-12-01T17:48 UTC a separately assigned reviewer for Yin checked the [fixed claim](../../claims/Yin_C_F0373_v1.md#statement) and its full argument.
I did not develop this proof, receive its development discussion or author explanations, inspect its working draft, or consult an earlier finding on this version.
I find the exact algebraic exclusion, the simultaneous coefficient count and the conditional small-ball estimate valid with their separate quantifiers.

For the specified integer law, \(\mathbb E M_{ab}^2=\zeta(2)/\zeta(4)\), so the variance-one multiplier is \(\sqrt{\zeta(4)/\zeta(2)}=\pi/\sqrt{15}\), using the two even zeta values in [DLMF, equation 25.6.1](https://dlmf.nist.gov/25.6.E1).
It is transcendental by Lindemann's theorem on \(\pi\), whose statement is given in the opening of [Lindemann's paper](https://www.cecm.sfu.ca/~pborwein/COURSE/MATH08/PI.pdf#page=5).
For fixed signs, integer entries, dimension and algebraic \(z\notin\mathbb R\), all coefficients of \(f(t)\) are algebraic, including the normalization factors \(1/\sqrt N\).
At \(t=0\) the real symmetric matrix \(2ZYZ\) has real spectrum, hence \(f(0)\ne0\).
A nonzero polynomial over the algebraic numbers cannot vanish at this multiplier.
The statement holds simultaneously for all the indicated points in every configuration and gives no quantitative lower distance at \(i\).

For each fixed vector, picking half the coordinates with the largest mass leaves at least \(N/3\) tested rows outside these coordinates and the erased row set when \(N\) is large.
After fixing the complement of this sign rectangle the tested sums use disjoint entries.
For a row with remaining variance \(v\ge1/(8N)\) and fixed shift \(b\), the sign fourth-moment estimate is \(O((v+|b|^2)^2)\), whereas its second moment is \(v+|b|^2\).
A uniform positive lower probability for squared size at least \(c/N\) and a binomial tail give the claimed exponentially small probability for a small restricted norm.
The sign norm guard for \(Z\) uses only a constant-radius real net.

The first deleted-row exclusion uses fixed nets on the coordinate balls.
For the second, condition first on \(X\) and apply its [one-color weak semicircle limit](../../claims/Yin_C_F0186_v4.md#statement) to obtain the uniform small rank in each fixed-width spectral disk by a finite real mesh and tail control.
Normality of \(X-\lambda\) for complex \(\lambda\) makes the restricted inverse norm at most \(1/d\).
Projection of the approximate equation onto the complement of its low space then puts \(w\) within \(2N^{-14}/d\) of the stated space of dimension at most \((\kappa+\gamma)N\).
Weighting the remaining coordinates by \(\max(1,|\mu|)\) keeps the candidate in a fixed-radius ball using its \(Z\)-residual and the norm guard.
The rounding costs are \(O(N^{-15})\), the weighted residual error is \(O_d(N^{-8})\), and the entropy per complex dimension is constant.
The fixed net used for each rounded pair and row set depends only on \(X\), so the rectangle estimate applies before testing the \(Z\)-norm guard.
The row-set entropy, polynomial parameter grids and two small dimension fractions leave an exponential margin.
Only a one-size probability tending to one is needed for the \(X\) guards, so these steps furnish a background event of probability \(1-o(1)\).

In the restriction to the unerased rows, a small norm for the resulting matrix would first violate exclusion 1 if the norm of the restricted vector \(a\) were at most \(N^{-4}\).
For larger \(\|a\|\), multiplication on the left by its Hermitian orthogonal complement projection \(\Pi\) and on the right by \(\Pi^{\mathsf T}\) yields \((\Pi c')(\Pi c')^{\mathsf T}\), of norm \(\|\Pi c'\|^2\) also for complex \(c'\).
Multiplying the left-projected identity by \(\overline a/\|a\|^2\) controls the complementary part of \(b\) as stated.
The coefficients of the two projections onto \(a\) have moduli at most \(N^6\) and \(KN^4\), respectively.
At residual matrix norm \(N^{-44}\), both resulting restricted eigenvector errors are at most \(N^{-14}\), contradicting exclusion 2.

A surviving matrix norm greater than \(N^{-44}\) forces an entry of modulus greater than \(N^{-45}\).
In the absence of an off-diagonal entry of size \(N^{-46}\), repeating the deletion three times gives four different diagonal entries large enough for strict diagonal dominance of the principal four-by-four matrix.
Its invertibility would contradict the rank bound three.
Greedy deletion therefore gives a matching of order \(N\).
For four matched pairs with all cross edges smaller than \(N^{-47}\), the matrix of the four designated rows against the four designated columns would likewise be strictly diagonally dominant.
Double counting four-subsets gives at least \(m(m-1)/12\) joined pairs from \(m\) matching edges.
Because the original endpoints are disjoint, distinct joins certify distinct physical strict upper entries.

The trace identity uses the ordinary transpose even for complex \(w\); the coefficient per independent strict upper sign is \(2G_{ab}/\sqrt N\).
Selecting one coordinate projection of the complex coefficients leaves order \(N^2\) independent real signs with magnitude greater than the interval radius \(N^{-48}\).
Once \(X,Z,w,u\) and the other middle signs are held fixed, the positive-reflected coefficients force the configurations in that interval to be an antichain.
The [interval estimate of Erdős, Theorem 1, p. 898](../literature/Erd45/readme.md#interval-theorem) applies to the closed interval here because the step size strictly exceeds its length.
Its middle binomial bound is \(O(1/N)\), uniformly on the background event.
The coefficient count may be evaluated on any vector on this event, including one selected using \(Y\).
Resampling the signs for the probability conclusion requires \(w\) and the center to be fixed after conditioning on \(X,Z\).
No estimate on the \(Y\)-dependent near-kernel vector, no summable background estimate and no determinant limsup at \(i\) follow.

The source statements above and the finite-second-moment weak-law interface were used at their indicated scope.
I checked the elementary estimates, algebraic specialization and the original-ensemble substitutions; the external proofs of transcendence and of the one-color semicircle input were not re-audited.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Whole-proof finding](#power-law-sign-whole-proof) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Whole-proof finding](#power-law-sign-whole-proof) | [Exact statement](../../claims/Yin_C_F0373_v1.md#statement) | All-size exact exclusion, one-size background probability and the conditional estimate with the specified vector and center. |
| [Whole-proof finding](#power-law-sign-whole-proof) | [Whole proof](../../claims/Yin_C_F0373_v1.md#argument) | Every conclusion and transition including actual input independence and the remaining fixed-parameter logarithmic question. |
| [Whole-proof finding](#power-law-sign-whole-proof) | [Algebraic specialization](../../claims/Yin_C_F0373_v1.md#exact) | The normalization, transcendental multiplier and nonzero determinant polynomial over algebraic coefficients. |
| [Whole-proof finding](#power-law-sign-whole-proof) | [Coefficient count](../../claims/Yin_C_F0373_v1.md#many-edges) | Uniformity over all complex unit vectors on the same event. |
| [Whole-proof finding](#power-law-sign-whole-proof) | [Deleted rows](../../claims/Yin_C_F0373_v1.md#erasures) | Sign rectangle, weak-law rank, weighted nets and entropy. |
| [Whole-proof finding](#power-law-sign-whole-proof) | [Four-by-four submatrices](../../claims/Yin_C_F0373_v1.md#matching) | Transpose projection, matched strict upper entries and rank-three double counting. |
| [Whole-proof finding](#power-law-sign-whole-proof) | [Conditional signs](../../claims/Yin_C_F0373_v1.md#fixed-vector) | Normalization of each shared sign coefficient, interval radius, and conditioning before resampling. |
| [Whole-proof finding](#power-law-sign-whole-proof) | [Weak spectral limit](../../claims/Yin_C_F0186_v4.md#statement) | The one-color fixed-law finite-variance semicircle limit applied to short spectral windows. |
