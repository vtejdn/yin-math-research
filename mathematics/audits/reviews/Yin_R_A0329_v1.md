---
author: Yin
---

# Independent review of the three-transvection separation boundary

## Review arrangement and inputs

This review was performed for Yin at 2026-12-02T14:52 UTC by an agent outside the substantive development of C382 v7.
The fixed [Yin_C_A0382_v7](../../claims/Yin_C_A0382_v7.md), selected at [the three-transvection candidate](../../claims/Yin_C_A0382_v7.md#decision-three-transvection-boundary-candidate), its exact mathematical dependencies and applicable rules were supplied.
No development draft, author discussion, strategy summary or previous verdict on this version was consulted.
No substantive proof repair was supplied.

The complete Statement, Argument, explicit certificate, invariant-subspace calculation and limitations were checked.
The accepted v6 theorem was inspected at its exact arbitrary-pair statement and selected decision; its established classification is a premise here, not a newly repeated proof audit.
The common-subgroup hypothesis of v4 was read directly and is reused at the scope already independently checked in [R327](Yin_R_A0327_v1.md#whole-common-subgroup-finding).
Every new integer-matrix identity and deduction in v7 was reconstructed independently.
No computation program, word enumeration, numerical experiment or additional external source audit was used.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Whole three-transvection finding](#whole-three-transvection-finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Whole three-transvection finding](#whole-three-transvection-finding) | [Complete statement](../../claims/Yin_C_A0382_v7.md#statement) | All three assertions: the internal word, nontrivial target power, irreducibility of this fixed triple and the sharp generator number for failure of universal subgroup separation, with the stated nonconclusions. |
| [Whole three-transvection finding](#whole-three-transvection-finding) | [Complete argument](../../claims/Yin_C_A0382_v7.md#argument) | Every sign, multiplication order, integer power, conjugation cancellation, rank-one column/row, pairing and invariant-subspace propagation, and the mechanism boundary. |
| [Whole three-transvection finding](#whole-three-transvection-finding) | [Declared inputs](../../claims/Yin_C_A0382_v7.md#inputs) | The accepted pair theorem and precise common-subgroup hypothesis only; no source classification or characteristic-changing computation is imported. |
| [Whole three-transvection finding](#whole-three-transvection-finding) | [Exact method boundary](../../claims/Yin_C_A0382_v7.md#exact-boundary-of-the-common-subgroup-test) | Every containing subgroup fails the sufficient separation hypothesis for these three labels; this is not failure of affiliated descent or a canonical-rank counterexample. |
| [Whole three-transvection finding](#whole-three-transvection-finding) | [Accepted arbitrary-pair theorem](../../claims/Yin_C_A0382_v6.md#decision-reviewed-two-transvection-descent) | Its established separation conclusion for every two actual V-conjugates and every conjugator in V, supplying the lower bound of three only. |
| [Whole three-transvection finding](#whole-three-transvection-finding) | [Exact pair quantifiers](../../claims/Yin_C_A0382_v6.md#statement) | Arbitrary labels including repeated labels, hence also the one-generator case; no restriction to the displayed three pairings. |
| [Whole three-transvection finding](#whole-three-transvection-finding) | [Common-subgroup extraction interface](../../claims/Yin_C_A0382_v4.md#a-common-subgroup-injection-and-finite-coefficient-extraction) | The universal conjugate-intersection hypothesis and its role as a sufficient condition for extraction; no converse is asserted. |

<a id="whole-three-transvection-finding"></a>
## Finding: all three assertions hold at their stated scopes

No unresolved mathematical gap was found in the complete candidate proof, with the accepted pair theorem used at the exact scope above.
The explicit word uses only the three displayed generators, the fixed triple is irreducible on its natural complex three-dimensional space, and the exact two/three boundary is a boundary of the stated subgroup-separation condition.

### The internal word and all integer identities

The conjugating labels c, z and b are in V.
Direct multiplication gives \(s_1=u e_{23}(9)\), \(s_2=u e_{31}(-9)\) and the displayed matrices for g and its inverse.
Their upper-left blocks multiply to the identity.
Both auxiliary root elements commute with u.

For the commutator convention in the Claim, \(E_{23}E_{31}=E_{21}\), the reverse product is zero, and this resulting matrix unit annihilates both original matrix units on either side.
Hence
\[
 q=[s_1,s_2]=e_{21}(-81)=u^{-27}.
\]
It follows that the words \(s_1^{27}q\) and \(s_2^{27}q\) cancel their u powers and are exactly \(e_{23}(243)\) and \(e_{31}(-243)\).
Only these words, not membership of u itself in A, are used to construct the certificate.

The second column and first row of the displayed g and its inverse give
\[
 gE_{23}g^{-1}=-27E_{13}+10E_{23},\qquad
 gE_{31}g^{-1}=10E_{31}+27E_{32}.
\]
Thus the coefficients before the final cancellation are \(-6561,2430\) in the first case and \(-2430,-6561\) in the second.
The powers \((a')^{-10}\) and \((d')^{-10}\) contribute \(-2430E_{23}\) and \(+2430E_{31}\), respectively.
The relevant off-diagonal matrix units on each line have zero cross products in both orders, so the exact ordered products are
\[
 \alpha=e_{13}(-6561),\qquad \beta=e_{32}(-6561).
\]
There are no omitted higher terms.

The final commutator has coefficient \((-6561)^2=43046721=3^{16}\) on \(E_{12}\).
Since \(b^n=I+3nE_{12}\), this is precisely \(b^{3^{15}}=b^{14348907}\), a nonidentity integer matrix.
All operations defining it stay inside the subgroup generated by \(s_1,s_2,g\).
Its entire cyclic subgroup therefore lies in \(A\cap H\).
The proof establishes neither equality of this intersection nor minimality of the exponent.

### The fixed triple and invariant subspaces

The three columns and three rows in the Claim follow directly from the inverses of c, z and b.
The differences \(v_2-v_1=-3e_3\) and \(v_3-v_1=-3e_1\), together with \(v_1=e_2\), prove that the columns span over C.
The row differences similarly give \(3e_3^{\mathsf T}\) and \(3e_2^{\mathsf T}\), together with \(e_1^{\mathsf T}\).
The coefficient field in this step is C, so these nonzero factors of three are not reduced away.

All nine pairings are exactly
\[
 \begin{pmatrix}0&-9&-3\\0&0&-3\\3&3&0\end{pmatrix}.
\]
Each diagonal pairing vanishes.
The first pair has one vanishing cross pairing, and the other two pairs have two nonzero cross pairings, as stated.

For a nonzero invariant subspace, a nonzero vector is detected by at least one of the spanning rows.
Applying \(s_i-I\) then places the corresponding nonzero column in that subspace.
The directed propagation is in the correct direction: from \(v_1\) the third generator yields \(v_3\); from \(v_3\) the first and second yield \(v_1,v_2\); from \(v_2\) the first yields \(v_1\).
Thus all three columns belong to the invariant subspace and it is the whole space.
This is the irreducibility of the specified triple only, not a classification of arbitrary triples or a general intersection criterion.

### Exact quantifiers and the remaining mathematical boundary

The accepted v6 statement covers every pair of actual V-conjugates, with every ambient conjugator in V.
Repeated labels also cover the one-generator case; the trivial generated subgroup causes no exception if zero generators are considered.
The explicit triple supplies failure with ambient conjugator equal to the identity.
Consequently three is exactly the smallest generator number at which the stated universal separation property can fail.

Every subgroup containing the three cyclic conjugates in the Claim contains A and hence the nonzero H element in the certificate.
It therefore fails the common-subgroup theorem's hypothesis already at the identity conjugator.
This excludes every group-valued enlargement containing those three coefficient subgroups, not only their smallest generated subgroup.
Deleting any one label leaves a pair covered by v6.

This deduction tests a sufficient hypothesis, whose converse is not a premise.
It supplies no choice of coefficients producing a nonrational affiliated cyclic output, no failure of three-label Schur descent, and no nonzero HNN tensor kernel.
The invariant-subspace calculation does not change that distinction.
A different extraction method remains possible.
The original canonical-rank and all-group questions remain unresolved.

## Inspection limits

The complete new finite-word proof, fixed-triple analysis and method-boundary deduction have been independently checked.
The accepted v6 classification is reused as a theorem with its full stated quantifiers, not certified anew by inspecting this one example.
The v4 extraction theorem is used only to identify its sufficient hypothesis.
No structural check, numerical PASS or external classification substitutes for the new calculations above.
