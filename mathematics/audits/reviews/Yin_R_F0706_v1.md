---
author: Yin
---

# Recovery and prescribed responses for common noises and several drifts

## Finding

At 2026-12-27T06:29 UTC an isolated agent independent of proof development reviewed the complete statement and argument of [the candidate](../../claims/Yin_C_F0702_v1.md#statement) dated 2026-12-27T06:26.
The initial inputs were that version, its fixed dependencies and their needed definitions and source facts, the indicated Task scope and the applicable rules.
The reviewer received no development discussion, author defense or prior review conclusions.

**The proof establishes all three conclusions under the stated hypotheses.**
I found no gap requiring repair.
I checked the interfaces to the fixed results below, including the changes to the recovery and interpolation proofs.
The underlying random array estimates are inputs to this review.
The conclusion leaves the full nullity schedule as a hypothesis for prescriptions and gives no comparison of different actual members without the separate slot and coefficient checks.
It does not settle the singular evaluation problem in Axis B.

### The two identities and the limiting observation

Right multiplication of \(F_{s,ab}\) by \(\sum_j N_j K'_{r,j}\) puts its last inverse block in class \(r\).
Thus one can use the \(r\)-substitution identity for every \(T'N_{r,0}\), even when the original last block belongs to another class.
Also \(N_{r,0}T'=\sum_j N_j(K'_{r,j}N_{r,0})T'\), with the parenthesized factors in the input algebra.
These conversions preserve fixed expression bounds.
The finite word argument works over the polynomial ring in the entries of all normalized noise blocks across the classes.
I checked the finite type hypothesis and conclusion of The Stacks Project, Lemma 10.31.3 (tag 00FO), in the source linked by [the module argument](../../claims/Yin_C_F0688_v1.md#words).
Induction on the number of coordinates in the free module gives a finite sublist of words.
Every fixed further product has polynomial coefficients on this sublist, so specialization at dependent lists is harmless.

For the sufficient condition, on each noisy strict factor a common noise kernel line would have image of dimension at most one, and in dimension one nonzero noise suffices.
The same holds for the transpose by [annihilators](../../claims/Yin_C_F0424_v1.md#pairs).
The [simultaneous interpolation argument](../../claims/Yin_C_F0490_v1.md#density) supplies left multipliers giving identity on all diagonal factors, hence an invertible triangular sum.
Transposition with the auxiliary matrices transposed reverses each alternating word, still leaving inverse blocks at both ends of each multiplier.
This gives the other identity.
Near the fixed data the two trial sums have determinants bounded away from zero.
Their characteristic polynomials give bounded corrections on the input side on the left and on the output side on the right, with the latter preserving the terminal inverse block.

In the quotient norms right multiplication of a block row by \(\mathcal U_r\) and its inverse are bounded in opposite directions between the two amplified spaces.
This gives equal dimensions and identifies the normalized row actions with multiplication by \(F_{r,ab}N_j\).
Every nonempty word on the input list is \(T'N_j\) with \(j>0\) and a bounded output-to-input expression \(T'\).
For the empty word use \(\sum_j K_{p,j}N_j=I\).
Evaluation on the full input list is isometric on the dual, so these representations give a uniform lower bound on the stacked noises.

For each possible observed class \(p\), prepend this same identity to each input word.
Every resulting word starts in \(p\) and has a positive first action.
If \(Q\) synthesizes the input list and \(H\) synthesizes these rows from \(b\), then \(Q=HC\) for a bounded coefficient matrix \(C\).
Since \(QQ^*=I\), the map \(CQ^*\) gives a bounded right inverse for \(H\).
At fixed dimensions the inverse substitutions remain bounded and converge along convergent subsequences, so the lower bound for \(H^*\) persists.
This verifies the spanning hypothesis even at limits where the evaluated matrices themselves could lose rank.

### Initial recovery and the exceptional sites

Removing \(T\cup P_*\cup S\) loses \(o(n)\) sites.
The choice of \(\rho\) leaves positive room both in the observed class and in \(v_s-lv_o\) for each unobserved type.
For the maps \(B_{s,j}\pi_t\) the joint kernel is \(\ker\pi_t\), detected by the observation on the split copy.
The sum of their images on test planes is \(\sum_j B_{s,j}(\sum_t\pi_t E_t)\), giving exactly the required weighted inequality.
The finite systems can therefore be tested before choosing any channel data.
For each labelled partition the separate omitted spans use only the allowed auxiliary information and incident entries.
They absorb every deleted input column and every transferred translation.
This permits sample selection of the partition without conditioning on that selection.

The dual list isometry bounds the equation error, and the transfer maps send the remaining extra terms into fixed copies of \(U,Z'\) on the types.
The rectangular inverse costs at most \(n^2\).
Its exceptional fraction can be fixed below half the exterior threshold, leaving room to add the \(o(n)\) omitted sites back to the unknown set.
On the observed copy first restrict by \(\pi\), then use the uniform left inverse of \(Y\) on all recovered sites.
No lower bound on \(Z_o\) enters.
Taking the fixed channel coordinate maps keeps the extra dimension \(O(\dim U+\dim Z')\).

On returning to the original dual equations, the rows tested against an unknown set \(R\) miss both \(R\) and \(S\) in each exterior range.
Only the common noises act from \(R\), so the projected map is the original \(H_R\) in each output coordinate.
The class projections occur only in the known drift term.
In particular the projection removes the original translations without a class enlargement.
The exterior inverse of norm \(O(n\sqrt{\log n})\), the letter bound \(n^3\) and the bounded noise left inverse give the stated \(Cn^6(\Delta+\delta')\) bound.
Halving the exceptional set costs at most \(1+\log_2 n\) steps, giving \(\exp(C(\log n)^2)\) total loss.
Each step adds at most two to the degree in a fixed number of channel entries, including one common choice of left inverse.
For the fixed partition the site maps are constant, so the monomial count yields the asserted polylogarithmic dimension factor.

With zero extra spaces the full force is controlled by substitution on all ordinary sites.
Projection off the translations on the sparse support, restriction away from the missing sites and the primary least stretch give the identity drive estimate.
The drift expansion above allows the maximum over every drift in the directional count.
For the operator bound the squared maximal minors of the \(k+1\) orthonormal right vectors sum to one.
The submatrix attaining the largest absolute minor is a contraction, so its least stretch is at least the modulus of its determinant and the reciprocal stretch is at most \(\binom n{k+1}^{1/2}\).
In each input coordinate the supported subspace meets the good subspace nontrivially by codimension.
Sitewise constant force coefficients then give bounds on the full list for arbitrary inputs, and the final recovery uses empty sparse support.

### Prescriptions and probability

The directional threshold holds for the enlarged finite list, so the same sampling and dimension drops give [both fresh counts](../../claims/Yin_C_F0626_v1.md#fresh) and containment of every drift image.
Only common noise coefficients occur across the disjoint rectangle.
For \(h=(\log n)^3\), normalization on the failing target gives scalar changes below \(e^{-128h}\) even for an ill-conditioned list.
All complementary equations kill these changes, and polynomial summation costs leave projected coefficients below \(e^{-64h}\), within the \(e^{-32h}\) interpolation tolerance.
Avoiding the additional supports leaves their rows unchanged.

In the notation of the response proof, the repeated full matrix has nullity \(o(n)\).
Deleting the other inputs loses at most \(D(|T|+|J_1|)\) in rank and the output projection is onto its \((D-r)|I_0|\) coordinates.
This gives the claimed lower bound, including the vacuous case \(r=D\).
The designated target coordinates are absent from this elimination, leaving a saving of at least \(b-d^2+1-s_0-m_0-s_1\ge1\) per corrected site.
Once the labels are fixed, the extra drifts use only a fixed number of common parameters.
The elimination denominator still has degree \(O(n)\) in those parameters.
For a corrected set of size \(\lfloor\tau n\rfloor\), after the deletion costs the upper rank bound saves \(\tfrac34\tau n\log L\) in its logarithm at interpolation degree \(L\).
The lower bound loses at most \(3\delta D n\log L+O(n)\) from separation and discrete choices, with \(3\delta D<\tau/4\) in that argument.
The \(m^n\) label count is absorbed by increasing the conditional exponent before choosing the interpolation degree, then shrinking the cross fraction.
The rectangle is never conditioned on a successful partition or nullity test.

For the [reverse sampling law](../../claims/Yin_C_F0664_v1.md#exchange) the two records at each selected center are old, and the required marks use distinct edges.
The ordered choices, sampling weight and mark probability cost at most \(n^2 C/(n b_n)\cdot b_n/n=C\) per center.
The labels are counted once for the witness.
This leaves the same summable estimate, with the original independence, masks, support restrictions and choice of the lists before the secondary exchange.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0702_v1.md#statement) | All three conclusions, bounded expressions and additional hypotheses. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0702_v1.md#argument) | Whole proof for a fixed number of classes with common noises. |
| [Finding](#finding) | [Words](../../claims/Yin_C_F0702_v1.md#words) | Both identities, nearby tuples and cross-class conversions. |
| [Finding](#finding) | [Cyclicity](../../claims/Yin_C_F0702_v1.md#cyclic) | Uniform stack bound and first action from each possible observed class. |
| [Finding](#finding) | [Initial recovery](../../claims/Yin_C_F0702_v1.md#first) | Omitted spans, finite systems, simultaneous partition tests and extra spaces. |
| [Finding](#finding) | [Remaining sites](../../claims/Yin_C_F0702_v1.md#rest) | Iteration, dimension, force and operator bounds. |
| [Finding](#finding) | [Prescriptions](../../claims/Yin_C_F0702_v1.md#response) | Drift images, elimination, probability cost and reverse average. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Scope of the singular evaluation application only. |
| [Finding](#finding) | [Product estimates](../../claims/Yin_C_F0695_v1.md#statement) | Ordinary hypotheses, discrepancies and simultaneous conclusions with identity idempotent. |
| [Finding](#finding) | [Finite lists](../../claims/Yin_C_F0695_v1.md#lists) | Bounded expressions on the full lists. |
| [Finding](#finding) | [Identity drives](../../claims/Yin_C_F0695_v1.md#drives) | Sparse projection, primary stretch and directional count. |
| [Finding](#finding) | [Operator estimate](../../claims/Yin_C_F0695_v1.md#operator) | Codimension and constant channel force test. |
| [Finding](#finding) | [Response hypotheses](../../claims/Yin_C_F0696_v1.md#statement) | Nullity schedule, admissible data, extra rows and precision. |
| [Finding](#finding) | [Reverse average](../../claims/Yin_C_F0696_v1.md#reverse) | Exchange law, old records and sampling weights. |
| [Finding](#finding) | [Module argument](../../claims/Yin_C_F0688_v1.md#words) | Finite polynomial generation and fixed source for the Noetherian ring. |
| [Finding](#finding) | [Left multiples](../../claims/Yin_C_F0643_v1.md#actions) | Noisy strict factors and transpose construction. |
| [Finding](#finding) | [Dual actions](../../claims/Yin_C_F0695_v1.md#orbit) | Quotient norms and amplified substitution. |
| [Finding](#finding) | [Finite transfer](../../claims/Yin_C_F0699_v1.md#statement) | First factor, weighted margin and uniform left inverse for the common input. |
| [Finding](#finding) | [Rectangular inverse](../../claims/Yin_C_F0700_v1.md#statement) | Joint injectivity, weights, simultaneous tests and omitted space (6). |
| [Finding](#finding) | [List evaluation](../../claims/Yin_C_F0695_v1.md#first) | Isometry and copies of site spaces. |
| [Finding](#finding) | [Exterior iteration](../../claims/Yin_C_F0680_v1.md#exterior) | Both support ranges, translation projection and error recurrence. |
| [Finding](#finding) | [Monomial estimate](../../claims/Yin_C_F0693_v2.md#array) | Degree and image dimension for fixed site maps. |
| [Finding](#finding) | [Correction](../../claims/Yin_C_F0696_v1.md#correction) | Normalization on a designated listed target. |
| [Finding](#finding) | [Fresh columns](../../claims/Yin_C_F0696_v1.md#rectangle) | Both counts, containment and exact complementary equations. |
| [Finding](#finding) | [Elimination](../../claims/Yin_C_F0696_v1.md#count) | Full rank loss, variable saving and denominator degree. |
| [Finding](#finding) | [Interpolation](../../claims/Yin_C_F0696_v1.md#interpolation) | Order of constants, tolerance and conditional probability estimate. |
