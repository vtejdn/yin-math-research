---
author: Yin
---

# Extreme and exposed greatest ranks after adjoining free units

## Finding

At 2026-12-20T16:50 UTC I independently reviewed for Yin the entire [statement](../../claims/Yin_C_A0988_v1.md#statement) and [argument](../../claims/Yin_C_A0988_v1.md#argument) of [C988 v1 registered at 2026-12-20T16:47 UTC](../../claims/Yin_C_A0988_v1.md#decision-initial).
**All four parts hold at the stated scope.**
I worked in a separate agent context and took no part in proof development.
I received the fixed claim, its mathematical inputs, the applicable rules and human requirements, with the [A0009 contract](../../tasks/Yin_T_A0009_v1.md#contract) for scope.
I received no earlier finding on C988, proposer dialogue or defense.
I formed my findings before comparing the reviews of the inputs cited below.

### Testing the coefficient rank

The one-vertex presentation in [C983](../../claims/Yin_C_A0983_v1.md#compatible-ranks-and-the-graph-ring) makes each loop unit commute with \(k\) and imposes no other relation on it.
This gives the same universal property as the coproduct of \(B\) and the separate Laurent rings over \(k\).
The [rank axioms](../literature/JZLA20/Yin_U001.md#rank-and-closures) give ordinary scalar rank by elimination, so the rational function ranks and \(\rho\) have a common pullback.
The resulting [C982 extension](../../claims/Yin_C_A0982_v1.md#the-extension) competes for the unrestricted maximum of C983.
The comparison goes from this more constrained rank up to \(\rho^*\).

Scalar elimination of the witnesses in C982 leaves a linear subspace with the same basis parametrization on every \(k\)-module.
Its basis matrix \(C\) has a scalar left inverse, so its dimension is \(r\) and the two image dimensions are the ranks of \(X_l C\) and \(Y C\).
For \(s=\min(h,r)>0\), there are \(s\) independent rows of \(C\).
A coordinate selection in the first \(s\) rows of \(Y\) realizes these rows and gives a nonzero minor of order \(s\).
In the polynomial for that minor each factor in a determinant term uses a different row of \(Y\).
After collecting coefficients the nonzero monomials are squarefree, so binary uniqueness keeps their exponents distinct in \(k[u]\), even in characteristic two.
The argument works for each \(C\) with the same prescribed powers and does not require infinitely many elements of \(k\).

The trial \(r-\rho(X_l C)-s\) is nonpositive for \(r\le h\), including \(r=0\).
Otherwise completing the basis costs at most \(d-r\) in rank by [concatenation](../../claims/Yin_C_A0820_v1.md#right-submodules-and-the-value-of-a-system), giving the bound \(d-l\rho(X)-h\).
Subtracting the larger of zero and this bound from \(d\) yields the lower bound in (1), which matches the two universal upper bounds.

Each tight inequality in (2) stays tight in both components of any proper decomposition because its affine slack is nonnegative.
Writing \(q=h/l\), saturation of the column bound gives \(n-\sigma(X)\le q\), while saturation of the stacking bound gives \(n-\sigma(X)\ge q\).
At a rational tie both apply.
Approaching from both sides recovers every positive nullity, and the upper bounds alone recover zero by nonnegativity.
Zero-column matrices have fixed rank zero.
Only now do both components lie in the same restriction class, where the pointwise greatest rank bounds each above.
Their average equals this bound on every matrix, forcing equality throughout.

### Attainment and exposure

In the [finite linearization](../../claims/Yin_C_A0983_v1.md#general-matrices-and-the-value-on-subgraphs) the auxiliary pivots have rank equal to their total size \(p\) for every competitor, including inverse crossings.
Enlarging the input leaf to full width \(n\) increases its image dimension by at most the gain in trial dimension.
With total incidence width \(b\), each trial therefore gives the affine upper bound
\[
 b-p-n-\sum_e\dim V_e+(\sigma|_B)(M_V),
\]
where the sum is over loops and \(M_V\) concatenates the full leaf image matrix with both endpoint matrices applied to separate copies of the loop bases.
Unused loops have zero width.
The infimum gives the greatest rank at that restriction, so the upper bound applies also to every other extension.

For two vertex images \(R,S\), the addition kernel consists of \((z,-z)\) with \(z\in R\cap S\).
The [projection and image rules](../../claims/Yin_C_A0982_v1.md#dimensions-of-projected-equations) give \(d(R+S)+d(R\cap S)=d(R)+d(S)\).
The join of trials gives exactly \(R+S\), including the common full leaf, and the meet image lies in \(R\cap S\).
Thus the nullity objective is supermodular and the nonnegative loss \(\delta\) from its supremum satisfies \(\delta(V\vee W)\le\delta(V)+\delta(W)\).
Each tail join uses a finite subfamily because there are finitely many coordinates of finite dimension.
Its loss is at most \(\sum_{j\ge m}2^{-j}\) for the tail starting at \(m\).
The descending joins eventually coincide since a strict decrease lowers the sum of dimensions.
Their eventual value has zero loss, with no discreteness assumption on ranks.

The threshold equalities fix the restriction, after which an attaining equality for each \(Z\) fixes its rank.
For countable \(A\) these tests form a countable list.
Scaling each slack by a positive constant to bound it by one and using positive summable weights gives uniform convergence and preserves the common zero set.
The negative sum has the required unique maximum.

### Density and the simplex inputs

The finite-letter subalgebra embeds by the retraction sending unused letters to the identity.
Adjoining the remaining letters recovers \(A\) by the universal property.
For infinite \(I\) at least one remains, so part 1 gives agreement on the entire smaller algebra in every basic neighborhood.
The all-identity retraction and the rational function extension give distinct values zero and one on \(u-1\).
The rank axioms are closed coordinate conditions on bounded intervals, and countability of \(A\) gives a countable product.

I checked [Liu and Zhang, arXiv v1, Theorem C](../../literature/pdf/LZ26--arxiv-v1.pdf#page=2), [Definition 4.1](../../literature/pdf/LZ26--arxiv-v1.pdf#page=6) on pp. 6–7 and the [conclusion on p. 13](../../literature/pdf/LZ26--arxiv-v1.pdf#page=13).
Their normalized rectangular axioms and pointwise topology agree, including empty sizes.
The cone of ranks gives the order for their simplex theorem alone.
I also checked [Lindenstrauss, Olsen and Sternfeld, p. 91](../../literature/pdf/LOS78--journal.pdf#page=2) and [Theorem 2.3 on p. 95](../../literature/pdf/LOS78--journal.pdf#page=6).
An extreme singleton in each nontrivial metrizable simplex with dense extreme points is a proper closed face, so the map between these faces extends as asserted.
I accept both theorems for these uses without re-auditing their full original proofs.

### Discontinuity and the tracial case

A nonzero maximal minor at the generic point survives eventually along distinct evaluations, and all larger minors vanish identically.
For zero generic rank every entry vanishes.
In every extension of the \(j\)-th evaluation rank both \((x-a_j)u\) and \(u(x-a_j)\) have rank zero.
At the generic rank, the two loop contributions act by \((-x,1)\) and \((x,-1)\) on independent copies of the same scalar trial in distinct output coordinates.
Each is nonzero on any nonzero scalar vector because \(x\) is transcendental.
Thus the nonzero trials give nullity at most \(2-2=0\), and the zero trial gives zero.
Adding \(u\) times the first row to the second gives \((xu-ux,0)\), leaving rank one for the commutator after the unit pivot.

In [C977](../../claims/Yin_C_A0977_v1.md#reduction-over-the-coproduct), the inverse letters give unit pivots and the scalar projection bound holds for every Sylvester rank extending the tracial coefficient rank.
[C976](../../claims/Yin_C_A0976_v1.md#a-pencil-with-coefficients-on-the-left) attains it for free Haar letters with affiliated coefficients and summed matrix traces.
Its free variation uses scalar covariance and compression by coefficient projections, requiring neither factoriality nor a countable coefficient list.
Every finite matrix involves only finitely many letters, and C983 preserves the greatest rank on those subgraphs.
The free tracial inclusions preserve the support traces as well.
For any discrete \(H\), reduced words identify the coproduct with \(\mathbb C[H*F_I]\) and give zero identity coefficient on alternating products of centered group algebra elements.
This identifies the free product trace and hence the matrix ranks, with no countability restriction on \(H\).

I checked the cited input arguments at these uses and the corresponding coverage of [R940](Yin_R_A0940_v1.md#finding), [R941](Yin_R_A0941_v1.md#finding), [R935](Yin_R_A0935_v1.md#finding) and [R934](Yin_R_A0934_v1.md#finding).
I found no unresolved source or mathematical dependency within this claim.
This finding concerns the rank space and gives no integrality or Task completion conclusion.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0988_v1.md#statement) | All four parts for arbitrary fields, nonempty unit families and the specified countability, infinite-field and tracial hypotheses. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0988_v1.md#argument) | Whole proof including the uniform power substitution, rational thresholds, pointwise comparison, attainment, affine exposure, density, simplex identification, discontinuity and tracial consequences. |
| [Finding](#finding) | [C982](../../claims/Yin_C_A0982_v1.md#decision-reviewed-arbitrary-base) | Projected equation dimensions, sums, images and the prescribed Laurent factor ranks in the stack formula. |
| [Finding](#finding) | [C983](../../claims/Yin_C_A0983_v1.md#decision-reviewed-graph-maximum) | Greatest rank on scalar loops, separate endpoint images, full leaf, pivot shift and finite subgraph restriction. |
| [Finding](#finding) | [C977](../../claims/Yin_C_A0977_v1.md#greatest-rank-with-the-coefficient-algebra-fixed) | Unrestricted competitors for the free Haar evaluation with fixed affiliated coefficient rank. |
| [Finding](#finding) | [C976](../../claims/Yin_C_A0976_v1.md#decision-reviewed-free-factor-rank) | Sharp free Haar pencil formula for C977. |
| [Finding](#finding) | [LZ26](../../literature/pdf/LZ26--arxiv-v1.pdf#page=2) | Theorem C for the full nonempty normalized rank space with pointwise topology. |
| [Finding](#finding) | [LOS78](../../literature/pdf/LOS78--journal.pdf#page=6) | Theorem 2.3 applied to singleton faces and the uniqueness statement on p. 91. |
