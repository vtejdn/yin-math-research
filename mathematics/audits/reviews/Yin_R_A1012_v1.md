---
author: Yin
---

# Extreme ranks and regular probabilities when one field has transcendence degree at most one

## Finding

At 2026-12-20T22:50 UTC I completed the initial independent review for Yin of the full [statement](../../claims/Yin_C_A1053_v1.md#statement) and [argument](../../claims/Yin_C_A1053_v1.md#argument) of [C1053 v1 registered at 2026-12-20T22:46 UTC](../../claims/Yin_C_A1053_v1.md#decision-initial).
I worked in a separate agent context and took no part in developing the proof.
I received the fixed claim, its mathematical inputs, the applicable rules and human requirements, with the [A0009 contract](../../tasks/Yin_T_A0009_v1.md#contract) available for scope.
I checked the argument and its inputs before comparing findings on the dependencies.
I received no proposer discussion, defense or earlier review of this claim.

The argument establishes both parts as stated.
I found no missing inference.
The ICC consequence assumes the specified transcendence degree and gives no example of its occurrence.
This review concerns the stated rank spaces and makes no Task completion assessment.

### Dimension and finite products

The field \(L_i\) is finitely generated over \(k\), so \(B_i\) is a localization of an algebra of finite type over \(F\), even when \(F/k\) has infinite transcendence degree.
Since \(\operatorname{trdeg}_k L_i\le\operatorname{trdeg}_k L\), at least one of the two fields at this stage is algebraic over \(k\) or over \(k(z)\).
Tensoring that subfield inclusion with the other field \(J\) is injective.
The resulting subring is \(J\) or \((k[z]\setminus\{0\})^{-1}J[z]\), of dimension at most one.
Each finite list of algebraic generators still generates a finite module over this subring.
For comparable primes contracting to the same prime, localization away from it and quotient by its extension preserve strict inclusion.
This contradicts maximality of every prime in the integral algebra over the residue field.
Thus the dimension bound applies at every stage, including the case of two transcendence degrees equal to one.

Geometric normality applies to the field tensor in characteristic zero.
The maximal counterexample argument for radical ideals works since both larger radicals strictly contain \(I\) and \((I+(a))(I+(b))\subseteq I\).
Reducedness then gives a finite irredundant intersection of primes equal to zero.
Every prime contains one of these primes since their product vanishes, so the irredundant ones are minimal.
Distinct ones inside a maximal ideal would remain distinct minimal primes of its local domain.
Pairwise comaximality therefore gives the asserted product, with unchanged local rings on each component.
The zero-dimensional domains are fields and each positive-dimensional domain satisfies all the hypotheses of C1050, including separability over \(F\) of each residue field.

### Ranks and restriction

For a component idempotent \(e\), the C1034 splitting is \(X\mapsto\rho(eX)\) of mass \(\rho(e)\).
Orthogonality makes all mixed projections zero, and the term killing all component idempotents vanishes since their sum is the unit.
The resulting masses sum to one, so two comparable ranks have identical masses.
Testing matrices supported on each positive component recovers comparison there after dividing by its common mass.
Zero mass contributes zero by the matrix size bound.
C1023 and C1050 give the required uniqueness and comparison on the two kinds of components.
The finite-stage lifts agree on overlaps by uniqueness after restriction to the earlier scalar algebra.
All rank axioms and all coordinates are finite tests, giving the affine homeomorphism and order equivalence on the union.

For \(\mathfrak q\) over \(\mathfrak p\), a residue or length representation at \(\mathfrak q\) inverts every element outside \(\mathfrak p\).
At height zero this gives a unital representation of the field \((B_i)_{\mathfrak p}\), hence its unique rank.
At height one, \(B_j=B_i\otimes_{L_i}L_j\) is free over \(B_i\).
Localizing gives the flat local map \(U\to V\) in the claim.
The uniformizer \(a\) remains a nonzero nonunit by flatness and locality, so \(V\) has dimension one and is a discrete valuation ring.
The fiber \(V/aV\) is reduced by geometric normality over \(L_i\).
An order greater than one would leave the uniformizer of \(V\) nonzero and nilpotent modulo \(a\).
Thus the order stays one.
A nonzero diagonal entry of order \(h\) after scalar elimination over \(U\) contributes \(\max(n-h,0)/n\) in either length quotient.
This checks all rectangular matrices, including \(n=1\), without identifying coefficient fields across stages.
Finite-stage injectivity transfers the calculation to the ranks with coefficients in \(E\).

### The boundary and its measures

C1050 (1) isolates each closed point and length by a continuous coordinate on the extreme set.
For each matrix, C1050 bounds the loss by the residue loss, which exceeds any positive threshold at only finitely many primes.
At these primes the loss tends to zero with length.
This verifies continuity at the added generic point, and the component idempotents separate the finitely many components.
Inner regularity on the open discrete part reduces its mass to a supremum over finite sets.
A countable union of such sets attains the full mass of that part, so the stage mixture theorem gives existence and uniqueness for regular probabilities.

A compatible family of labels gives a prime by union since directedness reduces the ideal, properness and primality tests to a single stage.
Height one persists upwards, so a common larger stage enforces one length at all height-one contractions.
Conversely the restriction calculation produces each family in the statement.
Distinct primes differ at some stage, and distinct lengths at one prime differ as soon as height one occurs.
For residue ranks the field inclusions preserve the C1023 rank.
Any convex decomposition of a compatible extreme family is trivial on every stage and hence on the union.

On the compact Hausdorff product, positive unital functionals form a closed subset of the product of bounded intervals on real continuous tests.
Riesz representation identifies it with the regular probabilities.
Each graph condition gives a closed subset of the product, and probabilities concentrated there are the compact image of its regular probabilities.
The prescribed marginals are compatible by uniqueness at each stage.
A single common enlargement realizes every finite group of constraints by continuous pushforward.
For a probability satisfying all constraints, each open complement of a graph condition misses the support.
The whole complement of the support has measure zero since each compact subset of it is covered by finitely many null neighborhoods.
This justifies passage to the inverse limit even for uncountably many conditions.

The one-point compactifications have clopen bases.
Finite intersections of clopen cylinders pull back from one common stage, so the uniform approximation argument of C1032 applies without assuming finite stage boundaries or surjectivity of the maps.
Thus the marginals determine the regular probability uniquely.
Integration recovers every matrix coordinate at its own stage and preserves the rank axioms.
Distinct support points can be separated by a clopen cylinder, giving a nontrivial convex splitting with distinct barycenters by uniqueness.
This excludes any additional extreme ranks.
Compactness and continuity of matrix coordinates give the asserted topologies.

### Transport of the Taylor ranks

C1042 gives a simple complete regular \(E\) with the required center and identifies all ranks on \(S\) with the lift face by restriction, including the pointwise order.
A path of generic or field ranks is maximal because any dominating rank must select the same components and agree there by C1050 or C1023.
A height-one contraction forces maximality of the prime by equality of contractions on the cofinal set of larger stages.
The field \(F\) is countable since it is algebraic over \(\mathbb Q(x)\).
C1041 therefore applies over the second copy of \(\mathbb C\), and C1042 extends the resulting embedding \(\alpha\) to \(\gamma\).
In the stage \(\mathbb Q(\alpha(x))\) the evaluation kernel is generated by \(t-x\) over \(F\), because evaluation on \(F\) is injective and the inverted rational polynomials are nonzero at \(x\).
Thus \(b\) is a uniformizer there and at all larger stages.

Write \(H=\mathrm{id}\otimes\gamma^{-1}\) and \(\delta=\gamma^{-1}\partial\gamma\).
Then \(\delta x=1\) and its constants are \(\overline{\mathbb Q}\).
The blocks of [C1047](../../claims/Yin_C_A1047_v1.md#two-limits) satisfy
\[
  H(B_n^\partial(X))=B_n^\delta(HX),\qquad
  J_n^\partial r^\gamma(X)=J_n^\delta r_{\mathbb C}(HX).
\]
Here \(H\) acts entrywise and fixes the rational factorials.
It preserves the lift condition and commutes with restriction from \(S\) to \(T\), so uniqueness in C1042 also identifies the transported rank on \(S\).
No preservation of adjoints is used.
C1049 gives scalar power limits zero precisely on the evaluation kernel, and value \(1-1/n\) at \(b\) since \(H(b)=1\otimes x-x\otimes1\).
For a length label those power limits detect the prime by the unit and nilpotent alternatives, and the value on \(b\) detects the length.
This proves exhaustiveness and choice independence.
Pullback is an affine order homeomorphism permuting the matrices at every size, so it preserves extremality, strict increase, the unique maximal limit above the first term and the least denominator, including infinity.

### Source coverage

I checked the cited Stacks Project statements in the retained *Commutative Algebra* chapter, version `ed88ff78`, including Lemmas 165.1 and 165.4, Lemma 31.1, Theorem 35.11(1) and the criteria at Tags 00PD and 034X.
In that same edition Lemma 31.8 (045I) covers \(L_i\otimes_k F\) directly.
Definition 37.11 (00GV) and Lemmas 31.6 (00FR), 37.16 (030C) and 15.4(1) (00DT) match the local normality, finiteness of minimal primes, product decomposition and Chinese remainder steps.
I checked [The11, Theorem 3.28](../literature/The11/readme.md#yin), pp. 25–26, for attribution only.
The local upper bound uses the correct direction of the algebraic extension and requires no equality argument from that source.
I checked [BHV08, Appendix A.3](../literature/BHV08/readme.md#regular-probability-measures), printed p. 316 of the 2007 draft, for regularity and Riesz representation without a countability restriction.
I accept the established inputs at these uses and found no outstanding source issue.
I did not re-audit the complete external proofs.
For the unchanged project inputs I checked the relevant arguments and compared the coverage of [R982](Yin_R_A0982_v1.md#finding), [R991](Yin_R_A0991_v1.md#finding), [R993](Yin_R_A0993_v1.md#finding), [R1000](Yin_R_A1000_v1.md#finding), [R1001](Yin_R_A1001_v1.md#finding), [R1006](Yin_R_A1006_v1.md#finding), [R1008](Yin_R_A1008_v1.md#finding) and [R1009](Yin_R_A1009_v1.md#finding) at the interfaces below.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1053_v1.md#statement) | Both parts, all allowed extensions, all ranks and their order, compact extreme boundary, labels, regular probabilities, Taylor chains, denominators and conditional ICC application. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1053_v1.md#argument) | Whole proof including stage dimensions, product splittings, both contraction heights, valuation preservation, inverse limits, arbitrary cardinalities and transport by coefficient automorphisms. |
| [Finding](#finding) | [The26b](../literature/The26b/readme.md#yin-on-tensor-products-of-fields) | Geometric normality of stages and reducedness of the local fibers in characteristic zero. |
| [Finding](#finding) | [The26b on finite stages](../literature/The26b/readme.md#yin-on-countably-generated-algebras) | Noetherianity and the cardinality bound for maximal residue fields. |
| [Finding](#finding) | [The26b on valuations](../literature/The26b/Yin_U001.md#local-valuation-interface) | The discrete valuation criteria in positive dimension and factorization by a uniformizer. |
| [Finding](#finding) | [C1050](../../claims/Yin_C_A1050_v1.md#statement) | Curve classification, component order, normalized local lengths, recovery of weights, finite exceptional sets and convergence. |
| [Finding](#finding) | [C1023](../../claims/Yin_C_A1023_v1.md#statement) | Field components and agreement along inclusions of residue fields. |
| [Finding](#finding) | [C1034](../../claims/Yin_C_A1034_v1.md#splitting-at-one-central-function) | Splitting into ranks of prescribed idempotent masses. |
| [Finding](#finding) | [BHV08](../literature/BHV08/readme.md#regular-probability-measures) | Positive unital functionals and unique regular probabilities on compact Hausdorff spaces. |
| [Finding](#finding) | [C1032](../../claims/Yin_C_A1032_v1.md#passing-to-the-limit-over-finite-fields-of-coefficients) | Uniform approximation using clopen cylinders and clopen separation. |
| [Finding](#finding) | [C1042](../../claims/Yin_C_A1042_v1.md#statement) | Lift face, order homeomorphism, extension of embeddings, coefficient action and ICC hypotheses. |
| [Finding](#finding) | [C1041](../../claims/Yin_C_A1041_v1.md#specializing-the-measure) | Maximal ideals in the countably generated complex algebra. |
| [Finding](#finding) | [C1049](../../claims/Yin_C_A1049_v1.md#statement) | Extreme Taylor chains, scalar tests, strict order, unique maximal limit and least denominators. |
| [Finding](#finding) | [C1047](../../claims/Yin_C_A1047_v1.md#two-limits) | Existence of the derivation and the normalized triangular block formula used in C1049. |
| [Finding](#finding) | [The11](../literature/The11/readme.md#yin) | Secondary attribution of the dimension formula only. |
