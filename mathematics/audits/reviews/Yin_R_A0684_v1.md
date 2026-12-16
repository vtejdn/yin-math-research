---
author: Yin
---

# Independent review of rationality on torsion-free abelian subgroups

## Finding

At 2026-12-16T02:16 UTC I completed the mathematical review for Yin of the [initial C733 v1](../../claims/Yin_C_A0733_v1.md#decision-initial) of 2026-12-16T02:10 UTC, unfiltered Git blob `ca254550cc97c5f6039767e4f12b7b1ec10c43f5`.
I was a separate reviewing agent with no role in the development or repair of either proof.
I received the fixed input, scope and relevant contracts in isolation from development dialogue, drafts, proposer defenses and earlier findings.
I formed and reported my initial conclusions from the candidate, the contracts, the necessary mathematical inputs, Tao's integration results and Hardt and Moitra's Theorem 18 before consulting the independent reviews of the inputs.

**Both proofs establish (1) under individual determinant class for all discrete groups.**
The complex filtration conclusion and the contrapositive giving an injective positive integral Gram matrix also follow.
The logarithms omit zero and use the sum of the group traces on the matrix diagonal.
The proof needs no sign bound and no additional interval hypothesis.
Both constructions use torsion outside the subgroup under investigation.
This leaves the determinant class assumption itself, the torsion-free variant of [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) and the division closure test of [A0003 v3](../../tasks/Yin_T_A0003_v3.md#contract) undecided.
I assessed neither Task for completion.

### Reduction and field of functions

I checked [C705 with R656](Yin_R_A0656_v1.md#finding) in the class of all groups.
Its support bound restricts any failure over the complex rank closure to a finitely generated free abelian subgroup, since rationality there would imply rationality on the original subgroup.
Transport of the graph in C705 (1) then gives a failure in the actual regular closure over \(k\) with finitely many additional free abelian coordinates.
Conversely C705 (2) recovers the precise field of coefficients for the \(k\)-intersection once complex rationality holds universally.
The trivial subgroup gives scalars in the intermediate test.
On a positive rank subgroup the real and imaginary parts are finite almost everywhere and their Cayley transforms are unitaries in the same regular closure.
Each transform misses one almost everywhere, so its rationality allows inversion of the transform in the rational function field.

For a fixed primitive direction the splitting gives independent Haar variables \(h,\theta\).
The [field conclusion of C699](Yin_R_A0650_v1.md#the-subgroup-gap) applies on \(A\) in each amalgam because the premise covers all these groups.
In the extraction over \(N_0\times\langle h^q\rangle\), the evaluation of the first \(q\) powers is invertible on the roots of \(h^q\).
Thus the common kernel with the additional column \(f\) is a line with nonzero last coordinate.
Normalizing its projection as in [C552 and R495](Yin_R_A0495_v1.md#from-the-graph-equations-to-finite-rank) gives all coefficients in the smaller intersection field.
This puts the rotations of \(f\) in one field after amalgamating over the original group.
Nesting makes the union of the rotation groups act on this field.
Finite Fourier inversion gives the asserted basis over \(F_q\).
A nonzero minor over the field has a measurable inverse and hence full support.
Consequently independence gives full rank on almost all fibers after the normalized Fourier change, as in [R657](Yin_R_A0657_v1.md#rotations-and-irreducible-relations).

### Periods and rectangles of successive sizes

Write \(s=\sum_jm_j\) in round \(l\).
Then \(s\ge80064\cdot2^l\).
For a prime with valuations ordered from largest to smallest among the eight factors, the excess over the largest is bounded by the sum of all pairwise minima.
The Euclidean algorithm and the bound \(28\cdot2^l\) on pairwise exponent gcds therefore give
\[
  \log_2q\ge s-8-784\cdot2^l\ge\max(0.9s,79000\cdot2^l).
\]
Replacing a factor by its product with \(2^{m_j}+1\) preserves divisibility and increases the logarithm by at most \(10015\cdot2^l+1<(\log_2 q)/5\).
This proves (2), including divergence.
Multiplication by primitive elements in all eight coordinates gives period \(q\) whenever none is zero.
The product of the eight nonzero fractions tends to one.
The [orbit construction reviewed in R683 v2](Yin_R_A0683_v2.md#construction-and-unchanged-coverage) applies with one initial position on each of these orbits.
The cyclic quotient kills the mixed traces for nonzero shifts, and taking all the indicated orbits gives \(q\tau(P_0)\ge1/2\) eventually as required by C706 (6).
Since \(d\ge q^{1/8}\ge N^{9/80}\), the selected positions number at most \(N/(16d)\le N^{9/10}\).
One expression with \(\eta=1/10\) thus suffices.

Uniformly in the allowed powers of two, \(nd\ge q/16-d\ge q/32\) eventually, \(d/n=O(q^{-1/4})\) and \(\log q=o(d)\).
If there are infinitely many periods admitting an independent rectangle, fix one such rectangle at each of those periods before any rate \(B\) is chosen.
The [concentration argument](Yin_R_A0657_v1.md#concentration-and-normalization) needs no adjacent degree condition once full rank holds.
For \(c=1/32\), subtracting at most \(cq/100\) bad roots from \(3nd/80\) directions leaves more than \(cq/50\) directions on at least half the wrap parameters.
There is no kernel on these input columns almost everywhere.
Thus for each fixed \(B>0\) the conditional normalized positive count at \(e^{-Bd}\) has lower limit at least \(c/100\).
Fatou gives at least \(c/200\) eventually after integration over \(\theta\).
The orbit and power factors below yield the claimed contradiction.

Otherwise every scale is dependent at every sufficiently late period.
The field property allows a vanishing irreducible factor, whose \(Y\)-degree is positive since \(n<q\).
For adjacent scales the Sylvester determinant in \(Y\) has \(X\)-degree at most \(5q/32\).
Evaluation at \(X=h\) makes the determinant vanish because evaluation at \(Y=f\) annihilates the image and takes one to one.
Independence of the first \(q\) powers forces the determinant to vanish identically.
Primitivity and irreducibility over the common coefficient field then identify the two normalized factors.
The largest scale exceeds \(q^{3/8}/2\) and the smallest is below \(2q^{1/8}\), proving both parts of (3) for the same factor.

Between periods the two degree products are \(O(q^{31/40})\) and \(O(q^{7/8})\).
The determinant vanishes identically over \(F_q\) by the same reasoning.
Only the earlier factor must be irreducible over \(F_q\) to deduce divisibility.
For fixed \(j\) this divisibility persists in \(F_{q_j}[X,Y]\) along the tail.
Commuting rotations preserve that field and fix \(P_{q_i}\) for rotations of order dividing \(q_i\).
Each distinct normalized coefficient translate of \(P_{q_j}\) contributes at least one to the later \(Y\)-degree.
The stabilizer thus has size at least \(q_i^{7/8}/2\).
For every coefficient \(v\), the bounded transform \(v/(1+|v|)\) can have only frequency zero in \(h\) since any surviving frequency is divisible by all these orders.
This gives the required relation over \(F\cap U_{N_0}\).

### Intersection estimate and translated rectangles

For \(r=0\) the bound (4) is immediate.
Otherwise \(B^*D_x^2B\) is positive definite.
The determinant expansion by distinct row sets gives squared absolute minors in the complex case.
Among the \(q\) cyclic translates counted with multiplicity each row occurs \(r\) times, so one term has exponent at least the average.
The minimum squared minor on this finite list is positive, giving a constant lower bound for \(\Phi\).
Comparison at zero for the coercive regularized problem gives \(\epsilon\|x_\epsilon\|^2=O(1)\), hence \(\|\nabla\Phi(x_\epsilon)\|=O(\sqrt\epsilon)\).
For row \(B_j\), the derivative of the logarithm of the determinant is \(\operatorname{Tr}((B^*D_x^2B)^{-1}e^{x_j}B_j^*B_j)\), exactly the \(j\)-th projection diagonal.
No attainment for the unregularized problem is needed.

Write \(P,R\) for the projections onto \(D_xU,D_xW\).
Invertibility and commutation of \(D_x\) with \(Z\) preserve all the intersection dimensions.
Each dimension is at most \(\operatorname{Tr}(P Z^tR Z^{-t})\) by summing the squared projection norms on a basis starting with the intersection.
The mean of the conjugates is the diagonal of \(R\).
The resulting error in the bound (4) is at most \(\dim U\) times the largest absolute diagonal error, which tends to zero even with \(P\) varying.

For \(q'=q(q+2)\), the two degree products are \(O(q^{1/2})\) and \(O(q^{5/8})\).
The independence argument uses these upper bounds and \(q/d\to\infty\), independently of any lower bound on \(nd/q\).
In the full-rank case, with \(r=nd\), a nonzero maximal row minor exists over \(F\).
All its translates are nonzero there by the rotation action, up to row order.
For each period all lists of at most \(M\) translates use finitely many minors in \(F\), giving one conull set for all their ranks.
A change of the starting root permutes the rows, so the ranks descend through \(x^q=\lambda\) with Haar measure.
On one common fiber the multiplier for a translate is \(x^t Z^t\).
At step \(j\), (4) bounds the mean loss by \(r\dim U/q\le(j-1)r^2/q\).
Summing the losses gives (6) for the chosen list almost everywhere, independently of the threshold.

Here \(r=o(q)\), so \(Mr/q\to\rho\).
The compact construction through C706 (5) uses \(d=o(n)\) and \(\log(nd)=o(d)\) before bad roots are removed.
The direct sum gives at least \(3Mr/80\) trial dimensions.
A mean bad fraction below \(\rho/1000\) gives at most \(\rho q/100\) bad roots on at least half the wrap parameters.
There is just one scalar constraint per such root on the sum.
On good roots the sum costs at most \(\sqrt M\) by Cauchy–Schwarz, and \(q^{-1/2}\) cancels the square root of the number of roots in the norm bound.
Since \(\log M=o(d)\), the resulting norm ratio is at most \(e^{-A_0 d}\) eventually for each fixed rate and almost every fixed slice.
After removing the entire kernel allowance, the lower bound on the positive count divided by \(\rho q\) tends to \(3/80-1/100-\rho/2>1/100\).
Only the counts must be measurable.
Averaging and Fatou therefore give the eventual bound \(\rho/400\).

For each fixed power of \(f\), equal residues give columns differing by a scalar power of \(\lambda\).
Removing repetitions preserves the range and decreases the product with the adjoint by a positive matrix.
On the unchanged range the ordered eigenvalues can only decrease by the variational characterization, so the count in the punctured interval cannot fall.
The union has size at most \(\rho q/d\le(q+1)^{7/8}\) eventually.
The single nonzero orbit on \(q+1\) binary characters has mass \(q/(q+1)\), so C732 v2 applies with \(\eta=1/8\).

### Cost, directional rationality and consequences

In both proofs the chosen splitting embeds \(A\) in \(N_0\times J\).
The amalgam preserves the operator \(f\) and all the traces.
On the chosen orbits the mixed traces agree with the cyclic model, since the nonzero multiples of the period have zero mean in the Haar wrap coordinate.
The independent \(N_0\) factor supplies the extra Haar parameter.
At the selected positions the Fourier columns of the row are exactly the retained evaluations, and the unused inputs contribute only zero.
Thus the two row counts are at least \(c/400\) and \(\rho/800\) respectively.

I checked the [power construction](Yin_R_A0657_v1.md#the-interval-cost) for both projections.
With \(m\) the least power of two at least \(d\), the deleted shift step leaves precisely the terms with \(0\le b<d\) at the output.
The cross terms in the product with its adjoint vanish by orthogonality in the separate cyclic factor.
The trace multiplier \(1/(2m)\) equals \(1/(2d)\) in the first case and exceeds \(1/(4d)\) in the second.
This proves the respective lower bounds \(Bc/800\) and \(\rho A_0/3200\) on the negative logarithmic integral.
The expressions use fixed algebraic coefficients and a fixed number of operations with varying group labels.
By [C698 (13) with R649](Yin_R_A0649_v1.md#group-realizations-and-cost) the integral comparison uses bounded size and coefficient sum and a fixed threshold dilation \(C_1\ge1\).
Integrating up to \(1/C_1\) loses at most \(\log C_1\) for the scalar input.
The bounded number of circuit gates gives a uniform upper bound by [C482 (3) with R424](Yin_R_A0424_v1.md#fixed-word-matrix-finding).
The expressions and chosen subsequences precede the arbitrary rates, giving both contradictions.

In the algebraic alternative \(h\) is transcendental over the base field by the finite root bound on almost every slice.
The minimal equation in \(f\) is separable in characteristic zero.
After denominators are cleared the leading coefficient and discriminant remain nonzero polynomials in \(h\) for almost every \(\theta\) by full support of their nonzero coefficients.
This gives measurable selections of holomorphic branches off finitely many points on those slices.
The [second case of C706](Yin_R_A0657_v1.md#extra-torus-and-common-degree) uses separate periods \(Q=2^{2^j}-1\).
The reduced degree \(d_Q\) is common almost everywhere by the field extraction and a polynomial Bézout identity.
If adjacent sums are eventually below the smaller period, cross multiplication and monic normalization stabilize the pair and Fourier support puts the coefficients over \(N_0\).
Otherwise \(d_Q\ge\sqrt Q/4\) infinitely often.
On separated intervals of length \(d_Q\), coprimality forces both inputs in each block to vanish since one reduced degree equals the interval length.
Their total proportion is at least \(1/4\).
The branch compacts of C698 can cover measure at least \(1/2\) on each eligible slice.
Hence the normalized count at \(Q^{-M}\) is eventually at least \(1/320\) after wrap averaging on almost every slice and \(1/640\) after also averaging in \(\theta\), for each fixed \(M>0\).
C698 realizes these intervals with orbit mass at least \(1/2\) and corner trace \(1/(2\log_2(Q+1))\).
The resulting lower bound \((M\log Q-\log C_1)/(2560\log_2(Q+1))\) again contradicts uniform boundedness.
This verifies that the argument for the common degree requires neither extra hypothesis (6) nor (7) of C706.

The coordinate directions suffice for C552 interpolation since \(2d+1\) common sample values force equality by cross multiplication for degree at most \(d\).
This gives joint rationality and the initial reduction gives both intersections for arbitrary torsion-free abelian subgroups.
The intrinsic complex fraction field is rank closed since distinct elements have distance one.
Applying the result to the countable amalgam over \(A\) therefore gives exactly the premise of [C417 (2) with R359](Yin_R_A0359_v1.md#rank-filtrations), including every matrix size in the filtration comparison.

A failure of either intersection or the filtration equality contradicts individual determinant class throughout all groups.
The [exact nullity supplement of C461](Yin_R_A0403_v1.md#exact-matching-for-determinant-class) gives an injective Gram matrix with at least the original count on \((0,v]\) for every \(0<v\le1\), possibly changing the group.
Integration against \(dv/v\) preserves the divergence of the negative logarithmic integral.
Restriction to the finitely generated support subgroup preserves the trace distribution by right cosets.
Even if the support subgroup \(L\) of the Gram matrix is smaller than that of its factor \(W\), write \(W=\sum_g gW_g\) over distinct left cosets of \(L\).
Subgroup expectation gives \(W^*W=\sum_g W_g^*W_g\), a Gram matrix over \(\mathbb Z L\) by stacking.
This proves the stated contrapositive.

### Source coverage

I found no unresolved source dependency in the stated argument.
I compared the independent relationships and bindings in the cited findings with the actual uses above.
Restoring the initial selector, omitting the later decision and using LF endings reproduced the reviewed candidate hashes for C732 v2, C706, C705, C699, C698, C552 and C482.
For C417 and C461 I compared the dated revisions and the arguments at the bound sections.
I reused the [source checks of R683 v2](Yin_R_A0683_v2.md#sources-and-dependencies) for the sparse expression and the [source checks of R657](Yin_R_A0657_v1.md#source-coverage) for the polynomial, Fourier and analytic steps, together with the cited findings on their unchanged inputs.

I checked [Tao, author's preliminary version, Corollary 1.4.47, p. 110](../../literature/pdf/Tao11--author-preliminary.pdf#page=126) and [Theorem 1.7.15 and Corollary 1.7.17, pp. 200–202](../../literature/pdf/Tao11--author-preliminary.pdf#page=216).
I accept these statements for nonnegative measurable counts and null sets on products of finite Haar spaces, using Borel representatives.
The countably many periods admit common conull sets, and the lower limits are taken for each fixed rate.

In [Hardt and Moitra, vol. 30 (2013), Theorem 18, p. 11](../../literature/pdf/HM13.pdf#page=11), take the real columns to be the transposed rows of \(B\) and \(c_j=r/q\).
Their maximization objective is then \(-\Phi\).
The [calculation in the proof of Lemma 24, p. 17](../../literature/pdf/HM13.pdf#page=17) and [Definition 25 and Claim 27, p. 18](../../literature/pdf/HM13.pdf#page=18) give the real gradient calculation and the weighted Cauchy–Binet expansion.
These references identify the real formulas for attribution only.
The local complex calculation avoids any inference of attainment or exact radial isotropic position from finiteness at a boundary point.
I did not re-audit the full external proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0733_v1.md#decision-initial) | Fixed input at the stated blob and its mathematical dependencies. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0733_v1.md#statement) | Both coefficient fields, all subgroup and ambient group quantifiers, the complex filtrations and the injective Gram implication. |
| [Finding](#finding) | [Periods](../../claims/Yin_C_A0733_v1.md#a-family-of-nested-periods) | All of (2), orbit mass, mixed traces, uniform growth and exact interval projections. |
| [Finding](#finding) | [Scales](../../claims/Yin_C_A0733_v1.md#independence-and-the-determinant-comparison) | Full first proof, both determinant tests, (3), stabilization, cost, directional conclusion and final implications. |
| [Finding](#finding) | [Intersection](../../claims/Yin_C_A0733_v1.md#an-average-intersection-estimate) | Complex scaling, approximate constant diagonal and (4) for all subspaces. |
| [Finding](#finding) | [Translates](../../claims/Yin_C_A0733_v1.md#many-translates-at-nested-periods) | Full second proof of (5), fiber ranks, (6), concentration, removal of repetitions and realization of the row. |
| [Finding](#finding) | [C732 v2](../../claims/Yin_C_A0732_v2.md#arbitrary-sparse-subsets) | Exact fixed rational expressions for the two positive savings. |
| [Finding](#finding) | [C732 orbits](../../claims/Yin_C_A0732_v2.md#application-to-the-period-of-a-multiplicative-generator) | Common orbit length, mixed traces and arbitrary positions. |
| [Finding](#finding) | [C705](../../claims/Yin_C_A0705_v1.md#statement) | Equations (1)–(2) for all discrete groups, including descent of coefficients. |
| [Finding](#finding) | [C705 support](../../claims/Yin_C_A0705_v1.md#a-uniform-support-bound) | Restriction to finitely generated free abelian subgroups. |
| [Finding](#finding) | [C699](../../claims/Yin_C_A0699_v1.md#the-gap-on-a-virtually-abelian-subgroup) | Full support and the field property in every required amalgam. |
| [Finding](#finding) | [C706 rotations](../../claims/Yin_C_A0706_v1.md#independence-along-a-subsequence) | Extraction, basis, resultant and stabilizer arguments under their individual assumptions. |
| [Finding](#finding) | [C706 concentration](../../claims/Yin_C_A0706_v1.md#singular-values-from-concentration-of-the-graph) | Subspaces before and after the exceptional equations. |
| [Finding](#finding) | [C706 powers](../../claims/Yin_C_A0706_v1.md#cost-of-the-interval-projection) | Exact row model and separate cyclic factor for arbitrary selected positions. |
| [Finding](#finding) | [C706 descent](../../claims/Yin_C_A0706_v1.md#conditional-descent-for-torsion-free-abelian-subgroups) | Extra parameter, algebraic alternative and uniform degree without the interval premise. |
| [Finding](#finding) | [C698 orbits](../../claims/Yin_C_A0698_v1.md#intervals-in-group-extensions) | Cyclic model, independent wrap and unrestricted selectors. |
| [Finding](#finding) | [C698 concentration](../../claims/Yin_C_A0698_v1.md#small-singular-values-on-many-directions) | Separated intervals, branch approximation and (5). |
| [Finding](#finding) | [C698 cost](../../claims/Yin_C_A0698_v1.md#cost-of-a-single-approximation-in-rank) | Fixed expressions, positive counts and number field comparison (13). |
| [Finding](#finding) | [C482](../../claims/Yin_C_A0482_v1.md#statement) | Uniform bound (3) at bounded circuit size. |
| [Finding](#finding) | [C552](../../claims/Yin_C_A0552_v1.md#directional-rationality) | Reduced equations and finite-dimensional interpolation. |
| [Finding](#finding) | [C552 intrinsic field](../../claims/Yin_C_A0552_v1.md#intersections-and-countable-groups) | Intrinsic rank closure for arbitrary torsion-free abelian groups. |
| [Finding](#finding) | [C417](../../claims/Yin_C_A0417_v1.md#conclusions) | Part 1, implication from (2) to equality of filtrations. |
| [Finding](#finding) | [C461](../../claims/Yin_C_A0461_v1.md#any-jump-and-an-injective-matrix-of-determinant-zero) | Unconditional Gram reduction in the class allowing torsion. |
| [Finding](#finding) | [Tao on lower limits](../../literature/pdf/Tao11--author-preliminary.pdf#page=126) | Corollary 1.4.47 for the conditional counts. |
| [Finding](#finding) | [Tao on products](../../literature/pdf/Tao11--author-preliminary.pdf#page=216) | Theorem 1.7.15 and Corollary 1.7.17 on slices. |
| [Finding](#finding) | [Hardt and Moitra](../../literature/pdf/HM13.pdf#page=11) | Real objective attributed to Barthe in Theorem 18 and real calculations on pp. 17–18 for attribution. |
| [Finding](#finding) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) | All-group determinant premise and scope comparison only. |
| [Finding](#finding) | [A0003 v3](../../tasks/Yin_T_A0003_v3.md#contract) | Comparison with the division closure question only. |
