---
author: Yin
---

# Independent review of the Ore vertex comparison and its relation-descent boundary

Review performed at 2026-12-01T20:58 UTC for Yin.
The inspected target is the complete [Statement](../../claims/Yin_C_A0370_v2.md#statement) and [Argument](../../claims/Yin_C_A0370_v2.md#argument) of C_A0370 v2 as present at this time.
The reviewer did not participate in this development and read no draft or development discussion.
Initial mathematical findings were formed from the fixed statement and proof before a later scoped read exposed the candidate's open assessment; no prior mathematical verdict on v2 was consulted.
The earlier independent [C370 v1 inspection](Yin_R_A0270_v1.md#exact-intersection-with-finite-cyclic-coset-legs) is reused only for the unchanged finite-coset modules, their flatness and their operator-quotient interface.
Every new localization, comparison and control argument in v2 was checked directly.

## Ore comparison with unrestricted vertex primitives and a restricted target

The complete argument establishes both canonical tensor injections under the stated two-sided Ore and regular-injectivity hypotheses.
It correctly strengthens the vertex comparison to allow unrestricted finite-rank vertex primitives while retaining the condition that the operator itself belongs to \(\mathcal E\).
The non-Ore discussion, free-ideal control and conditional single-leg centralizer assertion are valid at their separately stated scopes.
No mathematical correction is required for acceptance.
The result does not establish a comparison for all finite-rank targets, for arbitrary division closures, or for the congruence vertices without the additional hypotheses.

### The classical fractions are the actual vertex division closure

Regular injectivity of each nonzero vertex group-ring element makes its initial support the identity.
Equality of initial and final support traces in the finite von Neumann algebra makes the range dense as well, so the element has a two-sided inverse in the affiliated algebra.
The normal trace-preserving subgroup inclusion retains those inverses in the ambient affiliated algebra.
This analytic premise is genuinely supplied; it is not inferred merely from the algebraic domain or Ore assumptions.

The two-sided Ore construction gives a division ring with both the right-fraction and left-fraction forms in (5).
Its universal property maps it into the actual \(U(A)\), since the denominators are actual units there.
A unital homomorphism from a division ring has zero kernel, so this is an embedding over the specified group ring.
Every such fraction lies in \(D_A\), while the embedded division ring is itself closed under every ambient scalar inversion of its elements.
Minimality of division closure gives the reverse containment.
Thus (6) identifies the actual affiliated division closure, not an unrelated abstract skew field.
The Lin06 Ore conventions and the Bar19 applicability boundary match precisely these uses.

### Restriction of flatness and embedding each localized leg

The retained v1 spaces are right-flat and left-flat over \(\mathbb CG\), respectively.
The ordinary group ring is free on both sides over the vertex ring, with the appropriate opposite orientations of coset representatives.
Induction by that free module followed by the retained flat tensor functor gives (7) and its left-module counterpart.
Consequently X is right-flat and Y is left-flat over the vertex ring R.
This does not assert flatness of the entire Hilbert module.

For the right localized leg, a finite family \(d_i=a_i s_i^{-1}\) has a common nonzero right denominator \(q=s_i t_i\).
The identity \(s_i^{-1}=t_iq^{-1}\) has the correct order, and balancing gives \(\sum_i x_i\otimes d_i=x\otimes q^{-1}\), where \(x=\sum_i x_i a_i t_i\) remains in X.
If its product in U vanishes, multiplication on the right by the actual unit q gives x equal to zero and hence zero for the tensor.
This proves the right-leg multiplication injection.

For the left localized leg, a common left multiple \(q=t_i s_i\) yields \(s_i^{-1}=q^{-1}t_i\).
Balancing gives \(q^{-1}\otimes y\), with \(y=\sum_i t_i a_i y_i\) in Y, and multiplication by q on the left proves injectivity.
These are distinct denominator directions; neither calculation assumes commutativity of a vertex ring.
The affiliated products may leave L2, as the reciprocal of \(b-1\) already does on the cyclic edge.
The proof locates the localized legs in U and does not equip H with an unstated division-ring action.

### Tensor injection and the Hilbert comparison

The map \(X\to X_D\), \(x\mapsto x\otimes1\), is injective because its product in U is the original x.
It is right-R linear, so tensoring with the left-flat Y proves (12).
The two formulas stated for (13) are inverse to each other and respect both the R and D balancing relations.
Thus this is an actual associativity isomorphism, with the sides in the required order.

Over the division ring D every module is flat on its indicated side.
First tensor the right-D injection \(\mu_X\) with the left-D module \({}_DY\), and then tensor the left-D injection \(\mu_Y\) with the right-D module U.
Both maps remain injective and give (14).
Their composite with (12)--(13) sends an original elementary tensor to \(x\otimes y\) in \(U\otimes_DU\), proving (15).
No flatness of D over R is substituted for the needed multiplication maps.

In \(U\otimes_RU\), balancing r on \(ur^{-1}\otimes r^{-1}v\) yields exactly (16).
It therefore balances every inverse denominator, and hence every fraction in D.
This proves the isomorphism (17).
The canonical map through the Hilbert balanced tensor product in (18) is the same injective composite just checked.
Consequently its first map, as well as the map into \(U\otimes_RU\), is injective.
The proof does not claim injectivity of the middle Hilbert-to-affiliated map on its entire domain, nor does it use \(H\otimes_DH\).

### Pullback of vertex membership and the precise strengthened scope

The tensor-to-operator quotients in (19) are the same exact identifications established in v1, with the same right conjugation action and augmentation ideals.
The kernel of the quotient map induced by \(\mathcal E\subset\mathcal F(H)\) is
\[
 \bigl(\mathcal E\cap\mathcal F(H)I_{\mathbb C[A]}\bigr)
       /\mathcal EI_{\mathbb C[A]}.
\]
The proved injectivity therefore gives (3).
If both vertices satisfy the hypotheses, an operator in \(\mathcal E\) with two unrestricted vertex-boundary representations acquires a restricted representation at each vertex separately.
The v1 intersection theorem then gives (4), and its finite-rank uniqueness statement applies to the resulting edge primitive.
The reverse inclusion in (4) follows from the edge subgroup inclusions and stability of \(\mathcal E\).
The target tensor still begins in \(X\otimes_{\mathbb C}Y\); this comparison supplies no pullback for arbitrary full-Hilbert tensors.

### The remaining assertions without Ore

The set of coefficients balanced for every pair of ambient U factors is closed under addition and multiplication.
If such a coefficient is an actual unit, the calculation (16) with that coefficient balances its inverse.
This set therefore contains the actual division closure generated by R, so (17) remains valid at the stated division-closure scope without Ore.
This is a balancing argument and is not a claim that the division closure is a flat localization over R.

The canonical map \(X\to X\otimes_R D_A\) is still injective because multiplication into U sends \(x\otimes1\) to x, whether or not that multiplication is injective on the whole scalar extension.
The retained left flatness of Y still gives (12), and the associativity identification still gives (13).
The missing steps are exactly the two multiplication injections in (20).
Without a scalar common denominator, a relation in U need not be a balancing relation over R.
If both multiplication maps are independently injective for these actual modules, the later tensor and quotient arguments do apply without Ore, as the candidate states.
No converse or automatic descent is claimed.

### The free ideal is a valid control, not a substitute module

For the actual free group F, the retained source establishes that its division closure is a division ring inside the regular affiliated algebra.
The free-pair tree calculation, with adjoints and inverse generators where needed, makes \(pr+qs=0\) imply \(r=s=0\).
The map \(S^2\to I\) with basis images p and q is consequently a right-module isomorphism, so I is free and flat.

After scalar extension, the tensor in (25) has the nonzero coordinates \((-p^{-1}q,1)\) in that free basis.
Its product is \(p(-p^{-1}q)+q=0\), with all inverses taken in the actual division closure.
It is therefore a genuine failure of multiplication injectivity for a flat right submodule already embedded in the original group ring and in U.
The original inclusion of I and division of the target ring do not prevent this failure.
The Lin06 free-subgroup obstruction is consistent with the absence of scalar Ore clearing here.
This does not identify I with X, does not disprove either special-module map (20), and does not contradict free-group Atiyah integrality.

### The centralizer condition proves the stated single-leg result

The assumptions are that the actual D is a division ring and that its centralizer of b is exactly \(K=\mathbb C(b)\).
The latter condition is separate and is not inferred from division alone.
The right K-module \(U(C)\) is a vector space, even though its nonzero elements need not all be units.

A nonzero tensor can be expressed using a K-independent finite list of first factors.
If their products have a right-D dependence, choose a minimal dependent sublist and omit zero coefficients.
A one-term dependence is impossible because its nonzero D coefficient is an actual affiliated unit.
Normalizing the last coefficient on the right gives (28) in the correct order.
Since the first factors commute with b, left multiplication by b minus right multiplication by b removes the last term and gives (29).
Minimality makes the shorter list right-D independent, so each commutator coefficient vanishes.
The centralizer hypothesis places all remaining coefficients in K, contradicting the original K-independence.
This proves (27) without cancellation by a possibly noninvertible first factor.
Every operation is in the affiliated ring rather than on individual Hilbert domains.

The cyclic common-denominator argument embeds \(Z=\ell^2(C)\otimes_\Lambda K\) into \(U(C)\).
Tensoring this injection over the field K with the left K-vector space D remains injective, and the associativity identification (32) gives (30) after (27).
The group division closure is star-stable because it is generated from a star-closed ring by ring operations and actual inversions.
Taking adjoints and reversing factors therefore gives the corresponding left-leg assertion.
This proves only the component at the identity translate; it does not settle relations mixing the other translated cyclic legs in the full X and Y.
The candidate expressly retains that additional obligation.

### Source interfaces, calibrations and remaining limits

The Lin06 section supplies the ordinary left/right Ore conventions and the classical division-ring construction used here.
Its separately cited flatness theorem for Ore localization is not required as an extra unproved step in this argument: the two multiplication injections were checked directly using their denominators.
Bar19's applicability boundary correctly distinguishes those algebraic fractions from the regular-injectivity premise.
The Lin00 source interface supplies the actual free-group division ring used in the control, without requiring the separate universal-free-field identification.
These are retained inspected source inputs, not new full audits of their external proofs.

For \(A=C\times\langle a\rangle\) and \(B=C\times\langle c\rangle\), the vertex rings are commutative Laurent domains, hence two-sided Ore.
A nonzero Laurent polynomial on the two-dimensional Haar torus has a null zero set, giving the required regular injectivity.
The theorem therefore applies to this actual calibration.
Its group is \(C\times F(a,c)\), with normal free kernel and infinite cyclic quotient, satisfying the retained Linnell theorem's hypotheses.
Its known integrality is not new coverage.
The same abelian vertex also illustrates why the centralizer condition is not necessary for the Ore proof: its division field contains another independent variable in the centralizer of b.
The cited C_A0161 comparison is used only to distinguish single Ore fractions and group-ring kernel witnesses from the broader rational-closure question; none of its additional examples is adopted as a new premise.

The new result allows unrestricted vertex primitives for a restricted finite-coset target when its explicit comparison hypotheses hold.
It leaves the full finite-rank target space, descent for the actual non-Ore finite-coset modules, regular-closure tensor transfer and arbitrary torsion-free matrix ranks unresolved.
No condition on the congruence vertex's centralizer or scalar Ore denominators has been established here.
No numerical computation, formal verification, new group class or unrestricted Tor conclusion is asserted.
No unresolved mathematical or source-applicability issue was found within the selected argument.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Ore comparison with unrestricted vertex primitives and a restricted target](#ore-comparison-with-unrestricted-vertex-primitives-and-a-restricted-target) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Ore comparison with unrestricted vertex primitives and a restricted target](#ore-comparison-with-unrestricted-vertex-primitives-and-a-restricted-target) | [Statement](../../claims/Yin_C_A0370_v2.md#statement) | Entire two-map comparison, strengthened operator intersection, generic flat-module control and conditional single-leg claim with their exact hypotheses. |
| [Ore comparison with unrestricted vertex primitives and a restricted target](#ore-comparison-with-unrestricted-vertex-primitives-and-a-restricted-target) | [Argument](../../claims/Yin_C_A0370_v2.md#argument) | Whole proof, actual Ore localization, both denominator directions, flat restrictions, tensor injections, non-Ore boundary, free ideal and centralizer controls, calibrations and limits. |
| [Ore comparison with unrestricted vertex primitives and a restricted target](#ore-comparison-with-unrestricted-vertex-primitives-and-a-restricted-target) | [Retained finite-coset theorem](../../claims/Yin_C_A0370_v1.md#statement) | Exact restricted intersection and uniqueness used after the two vertex pullbacks. |
| [Ore comparison with unrestricted vertex primitives and a restricted target](#ore-comparison-with-unrestricted-vertex-primitives-and-a-restricted-target) | [Actual induced modules](../../claims/Yin_C_A0370_v1.md#the-induced-modules-are-the-stated-subspaces) | Same embeddings, right/left coset orientations and group-ring actions for X and Y. |
| [Ore comparison with unrestricted vertex primitives and a restricted target](#ore-comparison-with-unrestricted-vertex-primitives-and-a-restricted-target) | [Retained flatness](../../claims/Yin_C_A0370_v1.md#flatness-uses-the-cyclic-edge) | Right flatness of X and left flatness of Y over the ambient group ring, reused without completing the modules. |
| [Ore comparison with unrestricted vertex primitives and a restricted target](#ore-comparison-with-unrestricted-vertex-primitives-and-a-restricted-target) | [Operator and quotient interface](../../claims/Yin_C_A0370_v1.md#the-operator-action-and-balanced-quotients) | Canonical inclusion-induced quotient maps, right conjugation action, augmentation correspondence and finite-rank uniqueness. |
| [Ore comparison with unrestricted vertex primitives and a restricted target](#ore-comparison-with-unrestricted-vertex-primitives-and-a-restricted-target) | [Earlier independent inspection](Yin_R_A0270_v1.md#exact-intersection-with-finite-cyclic-coset-legs) | Reuse only of the unchanged v1 module, flatness, intersection and quotient interfaces; no automatic coverage of the v2 strengthening. |
| [Ore comparison with unrestricted vertex primitives and a restricted target](#ore-comparison-with-unrestricted-vertex-primitives-and-a-restricted-target) | [Ore conventions and fractions](../literature/Lin06/Yin_U001.md#crossed-product-and-ore-conventions) | Actual left/right fraction orders, common denominators and classical localization construction. |
| [Ore comparison with unrestricted vertex primitives and a restricted target](#ore-comparison-with-unrestricted-vertex-primitives-and-a-restricted-target) | [Affiliated applicability](../literature/Bar19/Yin_U001.md#affiliated-applicability-boundary) | Separation of algebraic domain/Ore facts from the necessary regular-injectivity premise. |
| [Ore comparison with unrestricted vertex primitives and a restricted target](#ore-comparison-with-unrestricted-vertex-primitives-and-a-restricted-target) | [Free-pair kernel calculation](../../ledger/Yin_L_A0081_v2.md#the-free-face-condition-forbids-a-finite-scalar-row-elimination) | Adjoints of the finite-tree injection establishing the free right basis p,q of the ideal in the control. |
| [Ore comparison with unrestricted vertex primitives and a restricted target](#ore-comparison-with-unrestricted-vertex-primitives-and-a-restricted-target) | [Actual free-group division ring](../literature/Lin00/Yin_U004.md#the-division-ring-and-free-field-assertions-are-separate) | Retained division-closure theorem inside the regular affiliated algebra; universal-free-field identification not needed. |
| [Ore comparison with unrestricted vertex primitives and a restricted target](#ore-comparison-with-unrestricted-vertex-primitives-and-a-restricted-target) | [Free-subgroup Ore obstruction](../literature/Lin06/Yin_U001.md#free-subgroup-obstruction) | Matching principal-right-ideal obstruction and its distinction from division-ring embedding. |
| [Ore comparison with unrestricted vertex primitives and a restricted target](#ore-comparison-with-unrestricted-vertex-primitives-and-a-restricted-target) | [Known calibration coverage](../literature/Lin93/Yin_U001.md#group-class-and-exact-theorems) | Applicable torsion-free free-by-cyclic case for the central-edge example; no new source proof audit. |
| [Ore comparison with unrestricted vertex primitives and a restricted target](#ore-comparison-with-unrestricted-vertex-primitives-and-a-restricted-target) | [Earlier Ore/kernel comparison](../../claims/Yin_C_A0161_v1.md#statement) | Scope comparison only: classical single fractions and finite group-ring kernel witnesses versus rational closure. |
