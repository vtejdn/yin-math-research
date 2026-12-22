---
author: Yin
---

# Independent review of the finite decomposition test for two normal weights

## Finding

At 2026-12-22T09:14 UTC I found that the [argument of C1263 v1](../../claims/Yin_C_A1263_v1.md#argument) establishes the entire [statement](../../claims/Yin_C_A1263_v1.md#statement), including the case in which both separate costs of \(y\) are infinite.
The inspected file had Git blob hash 891d02f1c248f5d6ea6f0d01ad86df9864d22c86.
This finding makes no Task completion judgment.

I reviewed the mathematics for Yin as an isolated agent with no role in proof development.
I formed initial findings from the statement, argument and necessary inputs before consulting assessment rows and the supporting reviews [R1208](Yin_R_A1208_v1.md#finding), [R1210](Yin_R_A1210_v1.md#finding) and [R1211](Yin_R_A1211_v1.md#finding).
I checked the cited steps directly and relied on R1208 for the unchanged correspondence between normal weights and decreasing projections in C1257.

### The two forms and bounded fits

The cost at \(x\) is finite exactly when \(y=(y-x)+x\) is a decomposition into the two indicated domains.
Two decompositions differ by \((z,-z)\) with \(z\) in the intersection, so the closure of their images is the full fiber of \(p\) over \(w_y\), even after quotienting out null spaces.
On \(L\) the compression of \(D_c^{-1}\) is \(T+c^{-1}(I-T)\), bounded below by \(\min(1,c^{-1})I\).
The proposed vector projects to \(w_y\) and its \(D_c\)-image is orthogonal to the direction of the fiber.
This verifies the least squared norm on the closure and the infimum on the original set, without a common domain or any closedness assumption on the forms.
The spectral measure of \(T\) at \(w_y\) therefore has the stated cost kernel and total mass.
The expansion near \(c=1\) recovers every moment, including the zeroth.
The variance bound \(1/(4n)\) in C1259 gives uniform polynomial approximation by uniform continuity, so the moments determine the measure.

In the modification of \(x\), the residual becomes \(F(y-x)\) with \(0\le F\le1\).
Substituting \(1-F=\alpha aF/m^2\) into the weighted square estimate gives \((1+\alpha)aF\), which has both asserted upper bounds.
For either orientation of the square, each vector contribution is a squared norm of a weakly converging vector under weak operator convergence.
Taking suprema of finite sums gives lower semicontinuity for arbitrary normal weights.
Compactness thus supplies (4) even for zero infimum, with \(y=0\) handled directly.
At fixed \(\epsilon\) all approximating pairs use the same compact ball.
A common upper index supplies every finite intersection of the sublevels, and directed increase takes the two terms to their sum at a common point.
This proves the assertion for one net and for the product of two nets.

### Joint cuts and the two ends

Trace scaling gives (6) with factor \(1/u\).
Varying \(v\) at fixed \(u\), then varying \(u\) at fixed \(v\), gives the two monotonicities.
Consequently either all \(K_y(t)\) are finite or all are infinite.
For a finite decomposition, contraction on the left of \(y_0Q\) and on the right of \(Py_1\) bounds the two pieces of the overlap.
Thus infinite overlap forces infinite infima and both sides of the integral identity are infinite.

The square \((d,\infty]^2\) has finite mass \(K_y(1)/d\) when the overlap is finite.
This bound replaces the one-sided integrability hypothesis in the grid argument of C1260.
Orthogonality on each side under the trace gives the positive grid functional, and separate normality extends its representing measure from continuous products to Borel rectangles.
Uniqueness gives consistency and the simultaneous scaling law.
Every dilation fixes \((\infty,\infty)\), so its finite mass must vanish by that law.

On the remaining positive square, dilation multiplies \(r\) by the same factor and preserves \(s\).
The tails \(\gamma(D)/u\) on \(s\in D,\ r>u\) determine the product (7) on countably many finite strips.
The two thresholds give \(r>\max(1-s,s/t)\).
At \(s=0\) the tail \(r>1\) selects \(a>1,\ b=\infty\), and at \(s=1\) it selects \(a=\infty,\ b>1\).
The squared norms of \(Pyq_\psi\) and \(q_\varphi yQ\) give the asserted compressions since both endpoint projections are fixed.

### Truncation and averaging

For each fixed \(R\), positive step coefficients on both sides restrict the mark to the finite square above \(e^{-R}\).
The completed square on that block has coefficient \(c\alpha+\beta\) and the displayed minimum in (8).
If a coefficient vanishes, choosing the whole block of the mark or zero as specified annihilates the remaining cost, even when the block has infinite squared \(L^2\) norm.
The finite block sum belongs to \(\mathcal N\).
Traciality puts the increasing coefficients inside normal positive evaluations of the two weights, so the preceding net result justifies taking the infima to the limit.
This step uses no bounds on the norms of the block sums as the partitions vary.

The lower and upper radial tails in (8) contribute at most \(\max(1,c)\log 2\) and \(1\), respectively, per unit mass of \(\gamma\).
On the central interval homogeneity cancels the factor \(r^{-1}\) from the change to \(v\) after normalization by \(2R\).
At \(s=0,1\) the limiting integrands are \(c,1\), respectively.
The uniform majorant \(\max(1,c)\) is integrable, proving (9) with finite limit.

For (10), moving the flow from \(x\) to the projections gives \(e^u\) in both terms.
After cyclically moving the fixed factors under the trace, the positive integrands are bounded and ultraweakly continuous on the compact interval.
The interchange in C1257 (7) therefore applies even to uncountable vector sums.
The fixed fits give the upper bound on \(I_R/(2R)\).
In the reverse direction, (4) gives one uniform norm bound for fixed \(\epsilon\), and the vector square inequality passes to the averaged cost by finite subsums.
The symmetric difference between the original interval and its translate by \(t\) has length \(2|t|\) for large \(R\).
Hence the norm of the change in the average tends to zero for each \(t\).
Any weak operator convergent subnet also converges ultraweakly, so its limit is fixed by every \(\theta_t\).
Lower semicontinuity yields a finite fit there with the asserted relative error against (9).
Letting \(\epsilon\) decrease proves sufficiency and identifies \(\gamma\) with the intrinsic measure.

The sum of \(1-s\) and \(cs\) lies between their maximum and twice that maximum.
The two scalar examples attain the two constants, with \(x=1\) forced in the infinite reference example.
The minimum integral in C1260 gives the cost kernel in the interior after division by \(s\), and the constant and linear overlap kernels integrate to \(c\) and \(1\).
This proves (3) and recovery of the finite measure from either function on the domain in (1).
Independence of the presentation follows there by uniqueness and outside the domain by the infinite overlap criterion.

### Sources

I checked the statements and applicability of the cited external inputs in the indicated editions and found no outstanding attribution issue.
I accepted established results without re-auditing their full proofs.
Anantharaman and Popa's draft applies to concrete unital von Neumann algebras, and Blackadar III.2.1.4(ii),(iv) gives continuity of every normal functional on bounded weak operator balls by rescaling.
Hiai's Definition 7.1 and Theorem 7.2(vi) on pp. 63–64 of arXiv v1 require no semifiniteness for the finite ideal and vector sum used here.
The [Riesz theorem used in C1260](../literature/BHV08/readme.md#regular-probability-measures) in the February 2007 draft, p. 316, applies on the compact square.
Proposition 1.7.11 and Theorem 1.7.15 in Tao's preliminary edition apply to the scalar \(\sigma\)-finite factors and nonnegative Borel integrands.
Equation (3.1) and Theorem 3.1 on p. 7 of Tarcsay's arXiv v1 give the common-domain comparison at \(c=1\) after reversing the sign of the second summand.
Only the quadratic identity and projection construction enter that comparison.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1263_v1.md#statement) | All normal weights, full domain test, both transforms and endpoints, sharp constants, approximation, nets and intrinsic contraction for two forms. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1263_v1.md#argument) | Whole proof including both implications, truncation on zero and infinite sectors, averaging, inversion and sharpness. |
| [Finding](#finding) | [C1257](../../claims/Yin_C_A1257_v1.md#decision-reviewed-decreasing-projection) | Presentation, translated cuts, endpoints, compression, scaling and trace interchange in (7). |
| [Finding](#finding) | [C1260](../../claims/Yin_C_A1260_v1.md#decision-reviewed-overlap-formula) | Spectral coordinates, grid construction of (5) with both restrictions and the integral of the minimum. |
| [Finding](#finding) | [C1259](../../claims/Yin_C_A1259_v1.md#decision-reviewed-partial-isometries) | Binomial approximation for continuous functions on the compact interval. |
| [Finding](#finding) | [AP18, Corollary 2.3.2](../../literature/pdf/AP18.pdf#page=41) | Weak operator compactness on closed balls of the two algebras, draft p. 35. |
| [Finding](#finding) | [Hia20 U001](../literature/Hia20/Yin_U001.md#dominated-normal-functionals) | Finite ideals, arbitrary sums of vector functionals, both orientations of the square and lower semicontinuity. |
| [Finding](#finding) | [Tao, Section 1.7](../../literature/pdf/Tao11--author-preliminary.pdf#page=213) | Product uniqueness and Tonelli on printed pp. 197 and 200–201. |
| [Finding](#finding) | [Blackadar III.2.1.4](../../literature/pdf/Bla06--author-2017-02-08.pdf#page=270) | Agreement of topologies on bounded sets in the 8 February 2017 revision, p. 262. |
| [Finding](#finding) | [Tarcsay comparison](../literature/Tar15/readme.md#unaudited-discovery-overview) | Infimum and projection for two nonnegative forms on the same vector space, comparison only. |
