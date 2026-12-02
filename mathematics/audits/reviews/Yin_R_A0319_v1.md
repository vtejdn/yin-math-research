---
author: Yin
---

# Independent review of the fixed finite-pencil measure-limit theorem

## Whole finding

At 2026-12-02T11:45 UTC an agent outside the development of C385 independently reviewed its [fixed candidate](../../claims/Yin_C_A0385_v1.md#decision-fixed-pencil-limit-candidate) for Yin.
The inspected revision is dated 2026-12-02T11:37 and comprises the complete Statement, Inputs, five argument sections and scope limitations.
The reviewer received the fixed mathematical input and the review assignment without development dialogue, developer explanations or an earlier verdict on C385.
Neither D53 nor D54 was read, and no substantive repair was proposed or supplied.
The [C384 scalar-fraction argument](../../claims/Yin_C_A0384_v1.md#a-finite-window-measure-closure-test-that-does-work) and the corresponding portion of [R318](Yin_R_A0318_v1.md#mixed-closure-finding) were read as a necessary established dependency, with its precise application rechecked below.
The mixed-closure proof in C384 is not a premise of the new limit theorem.

No unresolved mathematical gap was found in the complete candidate at its stated scope.
For every fixed finite matrix size and fixed finite-dimensional complex group-ring coefficient space, convergence in measure of the selected inverse entry, or of the specified fixed complex compression, implies that its limit lies in the actual division closure of the free group.
The proof establishes membership only; it supplies neither preservation of the original realization size nor the unresolved conditional-expectation or mixed-ring intersection bridge.

### Actual division ring and analytic interface

The reviewer checked [Lin93-U001](../literature/Lin93/Yin_U001.md#group-class-and-exact-theorems) against Theorem 1.3 in the retained journal original, printed p.562 / PDF p.3, which was inspected visually.
Taking its normal free subgroup to be the whole group \(H=F(a,b)\) and its quotient to be trivial meets the source hypotheses.
The resulting division ring is inside the specified actual affiliated ring.
Consequently the actual division closure of \(\mathbb CH\) is itself a division ring: it lies in that division ring, its nonzero elements are actual units, and its defining inverse closure includes their inverses.
This verifies the required realization, not merely an abstract skew-field embedding of the group algebra.

A square matrix over this division ring which is not invertible has a nonzero right kernel column over the same division ring, by finite-dimensional linear algebra.
The actual inclusion into the affiliated ring preserves that nonzero column.
Thus the assumed actual invertibility of each \(L_n\) indeed puts its inverse in \(M_N(D)\).
No matrix inverse-closure theorem for an arbitrary nondivision subring is required here.

The reviewer also checked [FK86-U001](../literature/FK86/Yin_U001.md#measure-topology-interface) directly against Sections 1.2 and 1.4--1.5 of the retained publisher PDF, printed pp.271--272 / PDF pp.4--5, both inspected visually.
The finite trace makes all the affiliated operators measurable.
The source's Hausdorff topological star-algebra assertion gives the joint continuity of closed products, sums and complex scalar multiplication needed below.
These two established source interfaces and their cited analytic foundations are accepted at this scope; no new whole-paper proof audit or recursive audit of their references is asserted.

### Choosing the parameter set from the sequence

The entries in a fixed complex basis of F give finitely many central coordinates, so every \(L_n\) is an evaluation of the same matrix \(L(z)\).
The family of Zariski closed sets containing infinitely many sequence indices is nonempty.
The descending-chain condition on closed sets therefore gives a minimal member V.
If V were the union of two proper closed subsets, one of them would contain infinitely many of its selected sequence indices, contradicting minimality.
The same minimality shows that every proper closed subset of V contains only finitely many selected indices.
This remains true when infinitely many indices give the same point; in that case minimality can select the singleton.
No countable-intersection assertion, coefficient boundedness or Euclidean coefficient convergence is being presumed.

For a nonzero element of \(D\otimes_{\mathbb C}\mathbb C[V]\), choose complex-linearly independent coefficients in D.
Its evaluation is zero exactly when all the corresponding scalar coordinate functions vanish.
At least one function is nonzero in the coordinate ring, and the coordinate ring is defined using the ideal of functions vanishing on the actual complex-point set V.
Thus the zero-evaluation set is a proper closed subset of V.
For two nonzero elements, the two nonempty open complements intersect because V is irreducible.
Their evaluations there are nonzero elements of a division ring, so their product is nonzero.
This proves the parameter ring is a domain without assuming a general tensor-product preservation theorem for division rings.
It also proves that each particular nonzero parameter-ring element is nonzero at all sufficiently late selected indices.
Only finitely many such eventual-avoidance requirements are used in each subsequent construction.

### Noetherianity and Ore denominators

Exactness of tensoring over the field of complex numbers identifies the parameter ring with the quotient of the central polynomial ring over D by the extension of \(I(V)\).
The extended ideal is two-sided because its generators are central.
The candidate's Hilbert-basis proof is valid on both sides: leading degrees may be aligned by the central indeterminate, a finite list of leading coefficients removes the top term, and the remaining ideal elements of degree less than d form a submodule of the Noetherian module \(B^d\).
When d is zero, every nonzero remaining polynomial is removed and the lower-degree module is zero.
Iteration starts from the left and right Noetherian division ring D, and the quotient inherits both chain conditions.
The same argument over the complex numbers supplies the commutative polynomial-ring fact used in selecting V, so there is no circular dependence on the later Ore construction.

The proof of the right Ore condition was checked directly.
If \(aA\cap bA=0\), each finite relation among \(aA,baA,b^2aA,\ldots\) first has its \(aA\)-term in that zero intersection.
Cancelling b in the remaining relation repeats the conclusion, using the domain property.
These nonzero right ideals therefore have strictly increasing finite direct sums, contrary to right Noetherianity.
Thus any two nonzero denominators have a nonzero common right multiple; the left argument is its mirror.

The required classical fraction-ring construction was checked in the retained [Coh06 edition](../literature/Coh06/readme.md#yin-edition): Theorem 0.7.1 and Corollary 0.7.2, printed pp.38--39 / PDF pp.62--63, give an embedded division ring of right fractions for a right Ore domain.
Proposition 0.7.3, printed p.40 / PDF p.64, gives a common right denominator for any finite list.
Proposition 0.7.6 and Corollary 0.7.7, printed p.41 / PDF p.65, record the same non-Ore direct-sum obstruction and Noetherian consequence proved in the candidate.
Proposition 1.1.3, printed p.63 / PDF p.87, supplies the Hilbert-basis statement used here by taking its automorphism to be the identity and its derivation zero; iteration and the opposite ring give the needed central, two-sided application.
These exact statements and their displayed arguments were read, with pp.38, 41 and 63 also inspected visually.
The general equivalence-class construction and ring-law foundations of Ore localization are accepted as the standard theorem; this is not a new full proof audit of that textbook construction.
The candidate's own Noetherian and Ore deductions were independently verified rather than inferred from the source names.

### Generic inverse and its actual evaluations

If the generic matrix were singular over the fraction division ring, it would have a nonzero right kernel column.
A common right denominator turns it into a nonzero column \(c\in A^N\); multiplying by this invertible denominator cannot kill the column.
The relation \(Lc=0\) is then an equality in A, since A embeds in the fraction ring.
One nonzero component of c evaluates nontrivially at all sufficiently late selected indices.
Evaluating the relation at any such index contradicts the actual invertibility of \(L_n\) over D.
This proves generic invertibility on the variety selected from the sequence, including sequences lying in a proper exceptional locus of the original full parameter space.

There are finitely many generic inverse entries, so one common right denominator gives
\[
 L^{-1}=B(q^{-1}I_N),\qquad LB=qI_N,
 \qquad B\in M_N(A),\quad 0\ne q\in A.
\]
The second identity follows by first multiplying the inverse identity by L on the left and then by \(qI_N\) on the right.
It does not commute q through L or B.
At all sufficiently late selected indices q has a nonzero, hence invertible, value in D.
Evaluation is applied only to the polynomial identity \(LB=qI_N\); multiplying by the actual inverse of \(L_n\) then gives precisely the displayed fraction expression for that inverse.
No global evaluation homomorphism on the entire fraction division ring is assumed.

### Recovering one entry without controlling the others

The fixed elements \(B_{11},q\in D\otimes\mathbb C[V]\) each involve only finitely many coefficients from D.
Their values consequently lie in fixed finite-dimensional complex numerator and denominator spaces, independently of the index and despite possibly high coordinate degrees.
This is the substantive interface required by the scalar-fraction result of C384 and independently inspected in R318.
The proof does not claim that these spaces lie in the original group-ring coefficient space.

The scalar-fraction compactness step was also rechecked at this new application.
The joint coefficient vector belongs to the direct sum of the two spaces, even if they overlap in D, and the nonzero denominator permits simultaneous central normalization to norm one.
A convergent coefficient subsequence has a nonzero limiting pair \((a,b)\), and finite sums of fixed affiliated elements converge in measure with their coefficients.
The selected inverse entry still converges to the given y along every subsequence chosen in the argument.
Joint multiplication continuity therefore passes the exact equations \(y_n b_n=a_n\) to \(yb=a\).
If b were zero, a would be zero, contradicting the nonzero pair.
Thus b is an actual unit in D and \(y=ab^{-1}\in D\).
No continuity of inversion or measure convergence of any other inverse entry is used.

For fixed complex u and v, the scalar entries of v commute with the evaluated denominator inverse.
Accordingly the numerator is exactly \(uB(z_n)v\) with the same right denominator, and its finitely many D-coefficients again span a fixed finite-dimensional space.
The same argument applies, including zero u or v, zero limiting numerator and N equal to one.
The case of a zero coefficient space admits no assumed unit sequence for positive N and hence causes no exception to the conditional statement.

### Scope and source completeness

The displayed two-by-two example has the claimed inverse, constant upper-left inverse entry and singular coefficient limit.
Its scalar entries n and minus n have no affiliated measure limit, so it demonstrates the asserted difference between single-entry and whole-inverse convergence.
The construction allows complicated D-coefficients and large degrees after taking Ore denominators, and it yields no bound or algorithm preserving the original realization.

The nonclosure example for the entire division ring is valid.
For the infinite-order generator a, its cyclic von Neumann algebra is the usual circle multiplication algebra with Haar trace, and a proper arc gives a nontrivial spectral projection.
Trigonometric polynomial approximation in the circle's square-integrable space gives convergence in measure to that projection, using the elementary estimate that the measure of \(\{|f|>\varepsilon\}\) is at most \(\varepsilon^{-2}\|f\|_2^2\).
The spectral theorem for this cyclic multiplication model and density of trigonometric polynomials are accepted elementary Fourier foundations; no claim to a new proof of those foundations is made.
The projection cannot lie in D because a division ring has no idempotents other than zero and the identity.
The growing polynomial supports in this example violate the fixed finite-dimensional hypothesis and do not contradict the theorem.

The source completeness check identifies the actual free-group and measure-topology inputs and the classical Hilbert and Ore results at the locators above.
No unresolved source-applicability issue was found for this chain.
The argument has not placed any singular conditional expectation or mixed-closure kernel projection in the family now covered.
Consequently the grouped conditional-expectation interface, its continuation to the desired affiliated value, the mixed-ring intersection and the original [A0003 contract](../../tasks/Yin_T_A0003_v3.md#contract) remain outside this result.
There is no proof-assistant verification or new numerical computation in this review, and structural validation supplies no mathematical part of the finding.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Whole finding](#whole-finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Whole finding](#whole-finding) | [Statement](../../claims/Yin_C_A0385_v1.md#statement) | Entire fixed-size and fixed finite-dimensional coefficient-space theorem, one inverse entry or fixed complex compression, all stated hypotheses, rational membership conclusion and realization-size limitation. |
| [Whole finding](#whole-finding) | [Inputs](../../claims/Yin_C_A0385_v1.md#inputs) | Actual free-group division ring, finite-tracial multiplication continuity and the independent scalar-fraction input, with external theorem acceptance distinguished from proof audit. |
| [Whole finding](#whole-finding) | [Parameter subsequence](../../claims/Yin_C_A0385_v1.md#the-selected-parameter-subsequence) | Minimal closed set with infinitely many sequence indices, irreducibility, repeated points and eventual avoidance of each proper closed subset. |
| [Whole finding](#whole-finding) | [Parameter domain and Ore fractions](../../claims/Yin_C_A0385_v1.md#why-the-central-parameter-ring-is-a-domain-and-is-ore) | Complex-point evaluation, tensor-quotient identification, domain property, both Noetherian proofs, Ore obstruction and classical embedded fraction ring with finite common right denominators. |
| [Whole finding](#whole-finding) | [Generic invertibility](../../claims/Yin_C_A0385_v1.md#the-generic-matrix-is-invertible) | Nonzero evaluated kernel column, generic unit, common noncentral right denominator and actual specialization through the polynomial matrix identity. |
| [Whole finding](#whole-finding) | [Selected limit recovery](../../claims/Yin_C_A0385_v1.md#recovering-the-single-limiting-entry) | Fixed finite-dimensional D-coefficient spaces, normalized scalar-fraction compactness and measure continuity, nonzero limiting denominator and the fixed complex compression. |
| [Whole finding](#whole-finding) | [Scope checks](../../claims/Yin_C_A0385_v1.md#scope-checks) | The singular-limit example, no bound on resulting realization, nonclosure with growing supports, and the remaining conditional-expectation, intersection and original-Task obligations. |
| [Whole finding](#whole-finding) | [Scalar-fraction argument](../../claims/Yin_C_A0384_v1.md#a-finite-window-measure-closure-test-that-does-work) | The right-fraction finite-dimensional measure-limit assertion and its exact application to the new numerator and denominator spaces; R318 is reused at its corresponding independent scope, with no mixed-ring premise. |
| [Whole finding](#whole-finding) | [Actual free-group input](../literature/Lin93/Yin_U001.md#lin93-u001) | Only the group-class-and-exact-theorems interface of Theorem 1.3 in the actual affiliated realization of H, verified against the original statement; no new full source-proof audit. |
| [Whole finding](#whole-finding) | [Measure-topology input](../literature/FK86/Yin_U001.md#fk86-u001) | Only the finite-tracial measure-topology-interface, including joint continuity of multiplication and linear operations, with the original Sections 1.2 and 1.4--1.5 checked. |
