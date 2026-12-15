---
author: Yin
---

# Independent review of algebraic functions on a cyclic subgroup under determinant class

## Finding

At 2026-12-15T22:42 UTC I completed the mathematical check for Yin of the [initial C698 v1](../../claims/Yin_C_A0698_v1.md#decision-initial) of 2026-12-15T22:27 UTC, unfiltered Git blob `783ffb9700c7a8f6ea02b78d182cce752935da44`.
I was a separate reviewing agent with no role in developing or repairing the proof.
I received the fixed input, scope and applicable hypotheses in isolation from development dialogue, drafts, proposer defenses and prior verdicts.
I formed and reported my initial findings from the candidate, the contracts and the necessary mathematical arguments before consulting the prior reviews of the dependencies.
I then checked the earlier findings, their bindings and the source passages specified below.

**Both conclusions hold with the stated class hypotheses.**
The determinant assumption requires individual finiteness for every integral square matrix on every group in the selected class.
In the torsion-free case the proof also needs failure of [complex strong Atiyah](../../tasks/Yin_T_A0001_v1.md#contract) somewhere in that class.
The smooth case without an additional approximation rate is restricted to the class allowing torsion.
The argument leaves open both [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) and [complete deletion in A0003 v3](../../tasks/Yin_T_A0003_v3.md#contract).
In particular the proof does not show that the full complex cyclic intersection equals the rational function field.
This finding assesses no Task for completion.

### Injectivity on the selected positions

The powers \(1,X,\ldots,X^{q-1}\) are orthonormal on any rotated grid of \(q\) roots with probability weights.
Averaging the grid law over \(\lambda\) gives Haar probability, so a Haar null set misses every root for almost every fiber, simultaneously for countably many periods.
In the first test \(B\) represents the input and \(A\) its output on the interval if the complementary output is zero.
An input zero at a grid point forces the output there to vanish too.
The homogenized relation has degree at most \(\max_j\deg p_j+r(l-1)<q\) eventually and vanishes on the whole grid.
A nonzero \(B\) then yields a rational root in the function field, regardless of its zeros elsewhere.
The initial interval meets both size bounds with the claimed \(\beta\).

For the second test [R645](Yin_R_A0645_v1.md#finding) covers the cyclic vanishing in both classes.
Applied to a projection of the cyclic intersection and all nonzero powers of \(h\), it leaves only the constant Fourier coefficient.
Relative inversion gives a support projection in the intersection, hence an actual inverse there for every nonzero element.
The rank continuity of relative inversion and the finite matrix operations are covered by [R359](Yin_R_A0359_v1.md#rank-filtrations).
This gives the fields for both \(h\) and \(h^q\) in the countable amalgam as well.

I checked the join argument of [R488](Yin_R_A0488_v1.md#finding) and the precise use of C548 in [R491](Yin_R_A0491_v1.md#finding).
Finite joins increase to the countable join in rank by normality.
Moving each nontrivial reduced list of indices to disjoint lists forces the square-summable coefficients off the edge to vanish.
Faithfulness identifies the join with the support of the expected projection by testing upper bounds over the edge.
These steps apply in either class and at arbitrary group cardinality.
On each grid the first \(q\) columns of the evaluated row list are invertible as a matrix.
The common kernel line therefore has nonzero last coordinate, so normalizing the last column of its projection recovers the coefficients over the smaller field.
Linear dependence of the \(2(\lfloor q/2\rfloor+1)\) terms gives a denominator with nonzero evaluation by independence of the first \(q\) powers.
In the larger field this evaluation has full support, so the denominator is nonzero at every point of almost every grid.
The reduced pair has constant maximum degree and remains coprime almost everywhere by full support of the leading coefficients and a polynomial Bézout identity.
No condition on representations or countable exhaustion from the rest of C548 enters here.

For adjacent divisible periods the difference of the cross products vanishes identically by that same independence whenever its degree is less than the smaller period.
On the common Haar coordinate, reduced pairs with monic denominator must then coincide.
Eventual coincidence makes every coefficient constant by the bounded injective transform and the intersection of the Fourier supports.
This proves (3) by contradiction.
The bound \(q_{i+1}\le4q_i^2\) now forces \(d_q\ge\sqrt q/4\) infinitely often.
At these periods \(l=d_q\le q/2\), so \(\lfloor q/(2l)\rfloor l\ge q/4\).
The products on a block starting at \(t\) end by \(t+2l-1\), even at equality \(2l=q\).
Each separate identity has solutions \((B_q C,A_q C)\), and a degree \(l\) factor forces \(C=0\) under the two strict degree bounds.

### A positive proportion of small nonzero singular values

The expected exceptional fraction is below \(b\beta/1000\), so the bad fibers exceeding \(b\beta/100\) have measure at most \(1/10\).
The localization kernel has integral one by orthogonality and is \(O(1/N)\) away from any fixed neighborhood of one.
The intermediate neighborhoods thus give the two strict separation estimates for large \(N\).
For a positive contraction of trace \(b_i L\) in dimension \(L\), the part below \(b_i/2\) contributes at most \(b_iL/2\), proving the required dimension bound.

For large \(l\) the expansion by \(aD+m\le l/16\) stays within each selected interval on both sides.
If there are \(J\) intervals, then \(JL\le q\).
The off-neighborhood estimate follows by multiplying \((1/4)^a\sqrt{JL}\) by the bound \((4/3)^a\sqrt{2/b_i}\) for the inverse of the map on each chosen subspace.
The squared coefficient norms add over the intervals before this estimate.
For the fixed finite family, (6) makes truncation to the disjoint neighborhoods cost \(o(1)\) relative to the direct sum norm, since \(a\) grows at least proportionally to \(\sqrt q\).
The resulting lower bound on \(\|u\|_2\) makes the parameter map injective and makes \(w\) a linear function of \(u\).

The initial dimension is at least \(b|I|/10\).
The exceptional equations cost at most one dimension per exceptional root, leaving more than \(b\beta q/20\).
On all remaining roots each summand is either on its compact or outside its neighborhood with \(|f|\le M\).
The full grid norm controls the compact contribution, and (6) controls the rest even after the global growth of \(p_{i,m}\).
The second error in (7) is \(O(\sqrt q\,3^{-a/2})\).
Since \(m\) is proportional to \(l\) up to rounding and \(\log l\) is comparable to \(\log q\), both errors decay with negative logarithm growing faster than the specified \(H(q)\).
The test space lies inside \(Q\), where (2) makes it orthogonal to the entire kernel of (1), namely the complementary coordinate space.
The singular comparison includes equality at the upper endpoint and omits zero.
Integrating the measurable counts on at least half the fibers gives (5) without a measurable choice of test bases.

An intermediate Taylor radius gives a geometric tail on a smaller closed disk and at most exponential growth on the full circle.
After multiplication by a smooth cutoff supported inside the arc, the smooth function has Fourier coefficients of order \(O_N((1+|j|)^{-N-2})\) for each \(N\) by integration by parts.
The absolutely convergent Fourier series represents this function by uniform convergence of the kernel averages, and its tails give (4) for \(H(m)=\log m\).
For algebraic data the leading coefficient and discriminant exclude only finitely many base points.
On disjoint circles about the simple roots the logarithmic derivative counts one root by continuity, and the weighted integral recovers that root holomorphically.
A countable cover by smaller disks and the measurable first matching choice give a partition up to a null set.
A finite subfamily with total measure strictly above \(1/2\) allows compact approximation from inside while retaining measure at least \(1/2\).
The rate may depend on the compacts, whereas this lower bound does not.

### Group realizations and cost

I checked [R433](Yin_R_A0433_v1.md#finding) for the actual rational half projection obtained from failure of strong Atiyah, the independent bits and both conditional consequences of C491.
The same projection expression works in every direct power.
The factorial valuation difference at each prime power is zero or one, yielding the bound by the largest binomial coefficient and hence \(n=O(\log q)\).
Taking the last \(n\) for each period controls the next distinct period by \((n+1)q\).
The maximal prime powers are pairwise coprime, and the independent failure probabilities sum to at most \(\sum_{a\ge2}2^{-a/2}<\infty\), with each strictly below one.
This gives a positive uniform lower bound for full orbits using \(m\le n^2\) sites.
In the unrestricted construction of [R424](Yin_R_A0424_v1.md#fixed-word-matrix-finding), multiplication on the character space yields a single nonzero orbit and the next period is \(q(q+2)\).
Both sequences meet the divisibility and growth requirements.

The amalgam embeds both sides.
On a full orbit words reduce to linear combinations of \(e_yh^j\), whose normalized traces are \(1/q\) for \(j=0\) and zero otherwise by support on disjoint cosets of \(K\).
The wrap parameter kills the same nonzero multiples of \(q\) in the shift model.
Equality on products and adjoints yields the trace Hilbert space identification, and spectral truncation transports the affiliated functional calculus.
Thus the orbit weights sum to at least \(c_0\) in (8).

For (9) the projection to the free factor detects every reduced word of the list in either associated subgroup.
Both lists centralize \(K\), so the isomorphism fixing \(K\) exists and fixes all its affiliated bits.
Multiplying the two diagonal expressions gives \(c\) precisely on the selected strings, and \(c-1\) has zero kernel and full range support.
The next stable letter in the unrestricted case need only act on \(K\) and the free labels.
Expanding \(V^m\sigma^{-m}\) gives the ordered factors of \(U\).
For (10) I checked the first coordinate in [R547](Yin_R_A0547_v1.md#finding).
The odd exponents on \(e\) give primitive eigenvalues and the shifts partition that corner into \(m\) equal pieces of trace \(1/(2m)\).
Starting at \(E\), the cut shift reaches each subsequent piece once and is killed on returning.
Only term \(m-1\) of the geometric inverse reaches the final selector after the backward shift.
Since \(V\) commutes with the separate cyclic factor, the surviving product is \(EV^m\) before the final \(\sigma^{-m}\).
The fixed formula for \(EU\) and its adjoint therefore give \(EQ\) within this corner.
No powers of a varying operator have to be expanded in this case.

The comparison for affiliated perturbations uses the closed sum \(T+(T'-T)\) on the common domain.
The low spectral space of \(T\) is in its domain, and the kernel of \(T'-T\) is in the domain of that difference.
Intersection loses at most \(\delta\) dimensions and subtraction of the possibly changed kernel loses at most another \(\delta\).
With (11), \(1/40-2/1000>1/50\) leaves a lower bound of \(c_0 b\beta/50\) before the corner is taken.
Tensoring with the independent projection multiplies this count by its trace, proving (12).
The same \(g\) works at every selected period.

By [R459](Yin_R_A0459_v1.md#finding) the equation for a relative inverse prescribes its initial support and the image of the input on the final support.
The graph comparison retains the entire stacked kernel before taking the positive count at \(u/\sqrt{1+u^2}\le u\).
Disjoint auxiliary variables and boundedly many scalar equations for each new sum or product keep the system linear in the number of fixed gates.
In the torsion-free construction only the products for \(U,U^*\) grow, with bounded multiplicity and no growing inverse gate.
All scalar coefficients therefore come from a fixed finite set in a conjugation-stable number field.
Zero padding preserves the positive counts.

For the restriction of scalars in [R416](Yin_R_A0416_v1.md#finding) only the fixed invertible matrix of embeddings is needed.
Repeating it by direct sum preserves both operator norms in the similarity, even with growing size.
Pulling the low spectral space back by the right factor preserves dimension and gives the asserted norm bound, with equal kernel dimensions before and after the change.
The identity embedding contributes its full count in the sum trace.
One common integer clears the finite denominator list and contributes just a fixed scale to (13).
No determinant sign or ideal estimate enters this step.

The size and total coefficient sum give a circuit with \(O(N)\) gates, including the zero rows.
The bounds of C482 (3) and C491 part 2 apply to singular integral matrices with these cost parameters.
Integrating above \(C_1\exp(-s'_q)\) gives the stated lower bound for large \(q\).
With torsion allowed it grows at least proportionally to \(s'_q/\log q\) against a bounded upper bound.
In the torsion-free case with the half projection the upper bound is \(O((\log q)^2(\log\log q)^2(1+\log\log\log q)^4)\), which is \(o((\log q)^{2+\varepsilon})\) for every fixed \(\varepsilon>0\).
Here the corner trace is one.
This rules out even a single approximation (11) and proves part 2 since \(E_k(G)\subseteq E_{\mathbb C}(G)\).

### Specialization and recovery of a graph

The field property permits a minimal polynomial of degree \(r\ge2\) for a nonrational algebraic element.
Characteristic zero gives separability, and irreducibility over \(\mathbb C(X)\) excludes a rational root and a zero constant coefficient.
The common subgroup copy of \(f(h)\) gives the first bound of (15).
At a Horner step with right multiplier \(a\), the previous error multiplied by \(a\) has no larger rank and the additional term factors through \(a-f(h)\).
This gives the second bound without commutation of \(a\) and \(h\).

Using real coordinates for each scalar makes every graph coefficient polynomial over \(k\), including those for adjoints.
On affiliated columns the graph equations with zero output project onto the input kernel, and their submodule with input also zero is precisely the kernel of that projection.
The nullity difference thus cancels all auxiliary choices for every specialization, including singular inverse gates.
By [R431](Yin_R_A0431_v1.md#finding) in the unrestricted case and R433 in the torsion-free case, the finitely many polynomial matrix ranks on \(G\) and \(G*_H G\) are maximal at the same tuple on its algebraic locus.
Norm continuity preserves injectivity on each spectral space bounded away from zero in a sufficiently small neighborhood.
Exhausting the positive spectrum gives lower semicontinuity, hence convergence of each rank along that locus and of their differences.

The finite separable extension step in [R418](Yin_R_A0418_v1.md#finding) applies over the real algebraic constants here.
The primitive element is real, and the simple root persists by a sign change on arbitrarily small intervals when the independent parameters are approximated.
Division by its monic equation creates only powers of the fixed denominators.
Consequently every relation specializes on the same admissible tuples, including complex algebraic relations by separating real and imaginary parts.
For algebraic initial data no movement is necessary.
For any reduced rational root of a nearby polynomial, the numerator divides the constant term and the denominator divides the leading coefficient.
The fixed degree bounds give compactness after joint normalization.
A zero limit numerator or denominator would force the other to vanish by the nonzero outer coefficients.
Thus a sequence of such roots would give a rational root at the original tuple.
This proves the required openness, and simultaneous rank convergence gives (16).

On affiliated columns the common graph projects bijectively to the difference kernel, so its trace is \(1-d\) even for unbounded operators.
For (17) I checked [C7 v13 (4)](../../claims/Yin_C_A0007_v13.md#two-rows-on-the-support-of-their-common-kernel) and [R20 v13](Yin_R_A0020_v13.md#whole-finding) with R359.
The two bounded rows \(1-D_i\) lie on free sides over the amplified subgroup algebra.
Each restricted rank at \(V\) equals \(\operatorname{tr}V-\operatorname{tr}(D\wedge V)\) by the isomorphism of the two copies fixing the base.
Substitution gives (17) without a descent assumption on \(V\).
For projections the kernel of their difference splits as common range plus common kernel, giving the rank formula used there.

The first coordinate is injective on the common part \(D\wedge V\).
Thus the first image of \(V\) has dimension \(s_0\ge\operatorname{tr}(D\wedge V)\).
Removing the vertical kernel and adjoining the missing horizontal coordinate preserves the remaining subspace of dimension \(s_0\) and produces a measurable graph fiber by fiber.
Its distance from \(V\) is at most \(\operatorname{tr}V+1-2s_0\le d\).
The distance from \(D\) is at most \(2d\), which for two trace-one graphs bounds the rank of the operator difference by \(d\).
The second Horner estimate therefore gives failure on measure at most \((4r+1)\delta\).
Replacing values there by measurable roots costs just that measure in rank.
The total error is at most \((4r+4)\delta\le c_0/(4000(r+1))\le c_0b\beta/1000\) for the resulting function.
It satisfies both tests with \(b\ge1/2\) and \(\beta=1/(2(r+1))\), contradicting (11) for the single specialized expression.
No specialization of a rank-convergent sequence or algebraicity of the recovered graph coefficients is required.

Finally [R403](Yin_R_A0403_v1.md#uniform-nullities) covers the exact supplement of C461 in both classes.
Matching the original nullity with its complement to the input size allows the fresh rows to remove exactly that total kernel and leaves the original positive count through the Gram comparison for \(0<v\le1\).
Thus failure of either rationality conclusion under its other hypotheses gives the claimed injective example by contraposition.
Right cosets preserve the spectral law on restriction to the finitely generated support subgroup.
The group may change.

### Source coverage

I found the substantive inputs resolved at their stated scopes.
I matched the inspected statement and argument texts to the prior candidate hashes in R645, R488, R491, R433, R424, R547, R459, R416, R431 and R418, allowing for line endings and the later assessment selections.
For R645 removing the later decision and restoring the initial selector reproduces its recorded hash.
For R359, R403 and R20 v13 I used their exact version and section bindings and compared the actual reasoning.
I reused those independent findings only for the unchanged inputs described above.
I checked the following primary passages for statements, attribution and applicability without a full audit of their proofs.

* [DW13, arXiv v3, pp. 23–25](../../literature/pdf/DW13--arxiv-v3.pdf#page=23), Proposition 3.7, Corollary 3.9, Examples 3.11–3.12 and Remark 3.13(ii), give vertex injections and preservation of reduced paths.
  Cyclically reduced words of positive edge length have reduced powers, and every word in the countable amalgam uses finitely many copies.
* [AP18, author draft, pp. 105–106](../../literature/pdf/AP18.pdf#page=111), Theorem 7.2.8 and Example 7.2.9, and [p. 140](../../literature/pdf/AP18.pdf#page=146), Theorem 9.1.2 and Remark 9.1.3, cover the affiliated operations, measurable model and faithful tracial expectation.
  [JZ19, journal pp. 476–479](../../literature/pdf/JZ19.pdf#page=13), §§3.1–3.4, especially Propositions 3.2 and 3.4, apply to the positive definite affiliated ring and its matrix amplifications.
  The finite expressions use finitely many group labels even for uncountable groups.
* [BBL21, arXiv v2, pp. 6–8](../../literature/pdf/BBL21--arxiv-v2.pdf#page=6), Theorems 3.2 and 3.5(vii), apply at zero in C7 after normalizing the trace and obtaining boundedly invertible expected kernel by the low spectral cut.
  I checked the [preprint corrections](../literature/BBL21/Yin_U001.md#trace-calculation-in-the-preprint).
  Bimodularity kills both shifts, and tracing 3.2(iv)–(v) gives the needed identity since multiplying the kernel range by the invertible positive square root preserves its dimension.
* [Luc02, book manuscript, pp. 73–74](../../literature/pdf/Luc02--book-manuscript.pdf#page=86), Definition 2.1 and Lemmas 2.2(2) and 2.3, give the variational comparison at nonnegative thresholds for closed densely defined equivariant operators.
  [Luc22, arXiv v2, pp. 22–23](../../literature/pdf/Luc22.pdf#page=22), Definitions 14.7, 14.11 and 14.14, give the diagonal sum and omitted-zero convention there.
  Group inversion exchanges left translation with right translation by the inverse and fixes the trace vector.
* The Stacks Project [§9.18, Tag 09HY](https://stacks.math.columbia.edu/tag/09HY) gives cyclicity of the multiplicative group of the field with \(2^m\) elements, and [Lemma 9.19.1, Tag 030N](https://stacks.math.columbia.edu/tag/030N) applies to both finite separable extensions used above.
* For attribution, [Tao09, Notes 2, Exercise 26](https://terrytao.wordpress.com/2009/04/06/the-fourier-transform/) identifies the Fejér kernel, its unit mass and convergence on continuous functions in the same probability normalization.
  The geometric sum in C698 gives that sine quotient squared divided by \(N\) and directly controls the convolution of the indicator away from its boundary.
  [DLM26, version 1.2.8, (1.10.1)](https://dlmf.nist.gov/1.10.E1) gives the Taylor expansion on the disk.
  The [counting integral (1.10.9)](https://dlmf.nist.gov/1.10.E9) and [weighted integral (1.10.10)](https://dlmf.nist.gov/1.10.E10) are the established formulas for the two local computations on the positively oriented circles, with no poles of the polynomial or boundary roots.
  C698 derives the polynomial cases by simple fractions and proves the local dependence on the parameter directly.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0698_v1.md#decision-initial) | Fixed proposal at the stated hash and all declared mathematical inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0698_v1.md#statement) | Both classes, additional torsion-free hypothesis, relative algebraic closure, local agreement, approximation rates and injective Gram consequence. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0698_v1.md#argument) | Whole proof through (1)–(17), both injectivity tests, localization, group realizations, uniform cost and specialization. |
| [Finding](#finding) | [Cost](../../claims/Yin_C_A0698_v1.md#cost-of-a-single-approximation-in-rank) | One fixed approximant, positive singular counts, corner order, finite systems, scaling and both circuit bounds. |
| [Finding](#finding) | [Specialization](../../claims/Yin_C_A0698_v1.md#specializing-the-complex-coefficients) | Simultaneous rank estimates, algebraic locus, persistence of no rational root, graph recovery and measurable replacement. |
| [Finding](#finding) | [C694](../../claims/Yin_C_A0694_v1.md#statement) | Vanishing at all nonzero powers for commuting projections in both classes. |
| [Finding](#finding) | [C545](../../claims/Yin_C_A0545_v1.md#the-expected-support-over-an-abelian-subgroup) | Join of copies over the subgroup of powers and its expected support. |
| [Finding](#finding) | [C548](../../claims/Yin_C_A0548_v1.md#a-rational-equation-at-every-period) | Quotient (11), block argument of (12) and passage between periods with the field hypotheses supplied here. |
| [Finding](#finding) | [C491](../../claims/Yin_C_A0491_v1.md#statement) | Fixed rational half projection, independent orbits, torsion-free groups, parts 2 and 3 under their joint hypotheses. |
| [Finding](#finding) | [C482](../../claims/Yin_C_A0482_v1.md#statement) | Unrestricted circuit estimate (3), free lists (6) and finite field cycle. |
| [Finding](#finding) | [C599](../../claims/Yin_C_A0599_v1.md#two-cyclic-coordinates-and-the-product-formula) | First coordinate, trace and ordered product in (5) at full length. |
| [Finding](#finding) | [C516](../../claims/Yin_C_A0516_v1.md#a-single-graph-for-both-tails) | Graph construction for arbitrary relative inverse gates, auxiliary kernels and positive count in (1). |
| [Finding](#finding) | [C471](../../claims/Yin_C_A0471_v1.md#paying-only-for-the-denominator-ideal) | Multiplication matrices in a fixed basis and change to the list of embeddings. |
| [Finding](#finding) | [C489](../../claims/Yin_C_A0489_v1.md#statement) | Polynomial rank maxima on the common algebraic locus in (1) under part 3. |
| [Finding](#finding) | [C476](../../claims/Yin_C_A0476_v1.md#algebraic-extensions-of-the-parameter-field) | Primitive element argument, with the real local specialization checked here. |
| [Finding](#finding) | [C417](../../claims/Yin_C_A0417_v1.md#two-copies-give-the-closest-subgroup-subspace) | Numerical identity (13) and projection distance alone at the two copies. |
| [Finding](#finding) | [C417 operations](../../claims/Yin_C_A0417_v1.md#operations-and-limits) | Matrix supports, joins, subgroup inclusions and rank continuity of relative inversion. |
| [Finding](#finding) | [C7 v13](../../claims/Yin_C_A0007_v13.md#two-rows-on-the-support-of-their-common-kernel) | Identity (4) for the two complementary graph projections over the amplified edge algebra. |
| [Finding](#finding) | [C461](../../claims/Yin_C_A0461_v1.md#statement) | Unconditional exact supplement for the injective integral Gram reduction in either class. |
