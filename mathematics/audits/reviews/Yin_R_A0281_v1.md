---
author: Yin
---

# Independent review of the unrestricted free-calibration intersection

Review performed at 2026-12-01T22:15 UTC for Yin.
The inspected target is the complete [Statement](../../claims/Yin_C_A0370_v4.md#statement) and [Argument](../../claims/Yin_C_A0370_v4.md#argument) of C_A0370 v4 in the final revision present at this time.
The reviewer did not participate in this development and read no draft or proof-generation discussion.
Initial findings were formed from the fixed mathematics and its necessary source interfaces before reading the candidate assessment.
After those findings, the author clarified the conditional scope sentence to state explicitly the actual vertex and global division-ring hypotheses.
That final sentence and its uses in (13) and (16) were independently rechecked.
Earlier v1--v3 reviews supply only unchanged, identified interfaces and limitations, not a verdict on this new proof.

## Full finite-rank intersection in the actual free calibration

The complete argument proves (3) and the existence and uniqueness in (4) for the stated free group and its two specified free vertices.
Both the target and the vertex primitives may have unrestricted cyclic-coset supports.
All new ring maps, tensor comparisons, analytic identifications and operator relations were checked at this full scope.
No mathematical correction is required for acceptance of the final inspected statement and argument.
The conclusion uses the established external inputs below with their precise applicability and proof-inspection limits.
It does not establish those inputs for an unknown amalgam.

### The actual localization interfaces

The preferred Reich source is the complete published 2006 chapter.
Its ambient matrix set is the set of matrices invertible in the specified affiliated algebra.
The free groups A, B and G satisfy the class and bounded-torsion hypotheses, and the free-group discussion supplies the actual skew-field assertion.
Thus (5) is a canonical identification over each specified group ring, with closures in their actual affiliated algebras.
The full-matrix description is compatible with the retained universal-field interface, but the proof only needs the ambient-invertibility version of (5).
No scalar Ore property of a nonabelian free-group ring is inferred.

The trace-preserving subgroup inclusions extend to affiliated algebras and preserve inverses.
They identify the copies of the rational b-field, carry the vertex matrix sets into the global one, and place the actual vertex division rings inside D.
The group-amalgam pushout (8) holds for the indicated unital ring maps: the common complex scalars commute with both vertex images and therefore with their generated subring.

For (9), a map inverting the vertex matrices extends uniquely to each actual vertex field by (5).
The extensions agree on K because every nonzero Laurent polynomial has a unique two-sided inverse in the target.
The converse follows from inverses already in each vertex field.
This verifies the complete universal property.

The compatible map rho is an actual map to D, but no step requires its injectivity.
The maps from the vertex fields and P to the coproduct are injective because their composites are the original inclusions into U.
For (11), a Delta-inverting map from the coproduct restricts to a Sigma_G-inverting map from P and hence extends to actual D.
The resulting maps from the coproduct agree by uniqueness in (9); uniqueness on D follows from (5).
This proves the localization through actual maps, without an unsupported localization-transitivity assumption or an identification of the coproduct with its image.

### One Tor group and the correctly sided resolution

The Neeman--Ranicki input applies to Delta as maps between finite free modules.
Both module conventions require two-sided matrix inverses.
It yields (12), without general flatness or higher Tor vanishing.

The copies of U are separately a right and a left vector space over the actual division subring D.
Their possibly different bases give the right and left coproduct-module direct sums in (13), by restriction along rho even if rho has a kernel.
Direct sums of free resolutions and exactness of direct sums justify (14).
The actual division-ring property, and not only a universal-localization property, is indispensable here.

The Dicks input applies to the genuine ring coproduct over the possibly noncentral K.
The boundary components have the signs in (15).
The map r to (1 tensor r, 0) is right-linear and splits the final multiplication.
The splitting preserves the initial injection as well as right exactness when tensoring on the right with left U.
Although the splitting need not be left-linear, the resulting exact sequence has left-linear maps, as needed in (16).

A left basis of U over each of K, D_A and D_B makes the corresponding induced left coproduct module free.
Thus (16) is a length-one free resolution of the second U.
Tensoring it with the first, right U computes the kernel in (17), with the same signs as (15).
Together with (14) this proves injectivity of the affiliated diagonal.
No flatness of D or U over the coproduct is assumed.

### Balancing and reflection on the whole Hilbert space

The definition of E_S requires every pair of outer coefficients u and v.
That quantifier proves closure under products and allows the inverse substitution in (19).
Additive inverses are included as well.
Hence E_S contains the actual division closure, and the inverse maps in (20) are well-defined on all algebraic tensors.
No inverse is applied to an L2 vector at this stage.

The finite-tracial identification of L2 with square-integrable affiliated operators gives the actual bimodule inclusion H into U for bounded group-ring actions.
Products of two L2 elements are only used in L1 for the later trace pairing; the proof never asserts closure of H under affiliated multiplication.
These are accepted finite-tracial foundations, with the retained source limits below.

Left multiplication by b preserves each Cg component, and right multiplication preserves each gC component.
A nonzero Laurent polynomial has zero kernel on each bilateral-shift component, since its circle zero set has measure zero.
Its kernel on the entire Hilbert direct sum is consequently zero.
This verifies torsion-freeness of full H, not merely of the finite-coset submodules used earlier.
U is torsion-free because the polynomial is an actual unit in K.
The PID argument gives flatness on both sides: finitely generated torsion-free submodules are free, they form a directed system, and filtered colimits preserve exactness.

The first injection in (21) uses flatness of the second, left H; the second uses flatness of the first, right U.
The sides are correct.
A kernel element of the Hilbert diagonal maps to zero at both affiliated vertices by functoriality, regardless of whether those vertex comparison maps are injective.
The affiliated diagonal and (21) then reflect its vanishing back to the original edge tensor.
This proves (22) for all algebraic tensors of arbitrary Hilbert vectors.
No finite-support approximation, completed balanced tensor product, vertex flatness, or vertex comparison injection is hidden here.
Known nonflatness of full H over a nonabelian group ring does not contradict edge PID flatness.

### The operator conclusion and its boundaries

The involution and the Hilbert representation theorem identify the second H with the continuous complex-linear dual through y acting as xi to tau(y xi).
Thus (23) is complex-bilinear and gives all bounded finite-rank operators.
Its injectivity follows by choosing a linearly independent finite list of range vectors and extracting their coefficient functionals.

The trace in (24) involves an L1 product and a bounded unitary, so its cyclic permutation is justified.
Right multiplication sends the range vector to xg and the functional vector to g inverse y.
Since right multiplication is an antirepresentation, the conjugations give exactly a right group action.
Substituting y equal to gz proves that every balancing generator is an augmentation difference, and the converse follows from the same identity.
Finite sums give the whole augmentation submodule, with no topological closure.
The quotient diagonal kernel is therefore the intersection modulo the edge augmentation submodule, proving (3).

The cyclic augmentation ideal is generated by 1-b, so every member of the intersection has a single finite-rank primitive.
A difference of two primitives commutes with the bilateral shift.
Its finite-dimensional range is invariant in both directions and, if nonzero, would contain an eigenvector.
The constant-magnitude condition on each infinite right orbit excludes any nonzero square-summable eigenvector.
This proves uniqueness without a support restriction on the primitive.

The final conditional extension explicitly requires actual vertex and global division rings as well as the stated canonical universal-localization identifications.
These hypotheses suffice for the same argument over an infinite cyclic edge.
A universal localization alone supplies no D-bases in (13); vertex information alone supplies no identification (11) with a division target.
The final wording retains these restrictions.
For the free calibration the global input is already established independently, so the proof is not circular.
The retained failure of the congruence centralizer certificate is a comparison limitation, not an intersection counterexample or a substitute for missing actual division and localization inputs.
No new all-matrix integrality coverage or completion of A0001 follows.

### Source inspection and accepted-input limits

The three new U units and their edition READMEs were read at their stated scopes.
The following original passages were checked for their exact statements, conventions and applicability.
The source objects are identified here at their actual logical originals and editions; their mathematical interfaces are bound below to the responsible source units.
No full proof audit of these papers is claimed.

| Original and edition record | Actual scope and limit |
| --- | --- |
| [NR01 original](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/noncomm.pdf), [arXiv v1 record](../literature/NR01/readme.md#arxiv-v1) | Title/version p. 1; definition p. 2; higher-Tor warning p. 3; Proposition 3.26 and Corollary 3.27 pp. 24--25, including their displayed proofs. The corollary has no flatness or injectivity hypothesis. The derived-category construction and prerequisite proof chain were not audited; the corollary is an accepted external theorem. The Schofield book proof was not inspected. |
| [Dic77 original](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/dickscol.pdf), [journal edition record](../literature/Dic77/readme.md#journal-scan) | Ring conventions; Theorem 2 and application (8), printed pp. 561--562/PDF pp. 5--6; lifting and Tor hypotheses, printed pp. 565--566/PDF pp. 9--10. The tree has no cycle term. Lemma 1 and the universal-derivation proof were not independently audited. The established exact-sequence theorem is the accepted input. |
| [Rei06 published collection](../../literature/pdf/Rei06--collection.pdf), [edition record](../literature/Rei06/readme.md#localization-input) | Collection identity and printed pp. 120--127/PDF pp. 130--137: matrix conventions, ambient closures, canonical-map warning, Section 5, Note 5.2, Theorem 6.3/Addendum 6.4(U), and free-group discussion. The referenced proofs remain accepted foundations. The recorded 2003 edition comparison was read but not newly repeated against that preprint. No inspection of unselected chapter pages is asserted. |
| [SP25 arXiv v2 original](../../literature/pdf/SP25--arxiv-v2.pdf) | Theorem 2.17 p. 12, Proposition 3.3 pp. 16--17, and the localization-to-Tor passage pp. 21--22 were text-read for comparison. Theorem 2.17 assumes Tor vanishing. Proposition 3.3 has a finite edge and is not applied here. Its full preceding proof and the Schofield book are not newly audited. |

The Lin93 Hughes--Lewin interface and Lin06 ambient-closure distinctions were checked in their retained units at the indicated scopes.
Reich's explicit canonical localization theorem supplies the current proof input; no new audit of all proofs cited by Hughes, Lewin, Linnell or Reich is claimed.
The Lin00 finite-tracial affiliated foundation is accepted at its original limits; the L2 inclusion also appears explicitly in the inspected SP25 p. 16 passage.
The earlier C370 v1 cyclic PID reasoning and v3 congruence-certificate limitation were reused only at their unchanged scopes and checked for applicability.
The new unrestricted Hilbert reflection and its entire preceding localization chain were independently checked above.
No numerical computation, formal proof verification, or source-proof completeness is represented.
No unresolved mathematical or source-applicability issue remains within the final selected target.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Full finite-rank intersection in the actual free calibration](#full-finite-rank-intersection-in-the-actual-free-calibration) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Full finite-rank intersection in the actual free calibration](#full-finite-rank-intersection-in-the-actual-free-calibration) | [Statement](../../claims/Yin_C_A0370_v4.md#statement) | Entire unrestricted finite-rank intersection and unique cyclic primitive for the specified actual free-group amalgam. |
| [Full finite-rank intersection in the actual free calibration](#full-finite-rank-intersection-in-the-actual-free-calibration) | [Argument](../../claims/Yin_C_A0370_v4.md#argument) | Whole source application, actual ring maps, first-Tor transfer, split resolution, inverse balancing, full Hilbert reflection, operator translation, uniqueness, final explicit division-ring conditional hypotheses and coverage limits. |
| [Full finite-rank intersection in the actual free calibration](#full-finite-rank-intersection-in-the-actual-free-calibration) | [NR01 conventions](../literature/NR01/Yin_U001.md#nr01-u001) | Exact 2001 v1, finite-projective localization and square-matrix specialization with correct module sides; original pages and edition record inspected as above. |
| [Full finite-rank intersection in the actual free calibration](#full-finite-rank-intersection-in-the-actual-free-calibration) | [NR01 first Tor](../literature/NR01/Yin_U001.md#first-tor-vanishing) | Accepted Corollary 3.27 and inspected Proposition 3.26 interface, applied to the actual localization (11); retained external-proof limits. |
| [Full finite-rank intersection in the actual free calibration](#full-finite-rank-intersection-in-the-actual-free-calibration) | [NR01 higher-Tor limit](../literature/NR01/Yin_U001.md#higher-tor-boundary) | No inference of higher Tor vanishing or general flatness from first self-Tor vanishing. |
| [Full finite-rank intersection in the actual free calibration](#full-finite-rank-intersection-in-the-actual-free-calibration) | [Dicks exact sequence](../literature/Dic77/Yin_U001.md#dic77-u001) | Exact published two-vertex coproduct sequence, noncentral edge allowed, actual bimodule maps, signs and no cycle term; original pages and edition record inspected as above. |
| [Full finite-rank intersection in the actual free calibration](#full-finite-rank-intersection-in-the-actual-free-calibration) | [Dicks Tor hypothesis](../literature/Dic77/Yin_U001.md#tor-sequence-hypotheses) | Flatness/lifting boundary; needed degree-one interface also derived directly from the split sequence. |
| [Full finite-rank intersection in the actual free calibration](#full-finite-rank-intersection-in-the-actual-free-calibration) | [Reich ambient conventions](../literature/Rei06/Yin_U001.md#rei06-u001) | Preferred 2006 chapter, specified ambient invertibility, actual rational/division closures, canonical-map warning; original pages and edition record inspected as above. |
| [Full finite-rank intersection in the actual free calibration](#full-finite-rank-intersection-in-the-actual-free-calibration) | [Reich actual localization](../literature/Rei06/Yin_U001.md#actual-localization-theorem) | Accepted Theorem 6.3/Addendum 6.4(U) and free-group skew-field discussion; hypotheses separately checked for A, B and G. |
| [Full finite-rank intersection in the actual free calibration](#full-finite-rank-intersection-in-the-actual-free-calibration) | [Reich proof limits](../literature/Rei06/Yin_U001.md#proof-and-comparison-limits) | Reference proofs and unselected edition passages remain outside this inspection; recorded 2003 comparison not newly repeated; no scalar Ore assertion for free groups. |
| [Full finite-rank intersection in the actual free calibration](#full-finite-rank-intersection-in-the-actual-free-calibration) | [Actual free-field interface](../literature/Lin93/Yin_U001.md#hughes-lewin-and-universality) | Retained actual Hughes-free and universal-field identification, distinct from the division-ring theorem; foundational proofs not newly audited. |
| [Full finite-rank intersection in the actual free calibration](#full-finite-rank-intersection-in-the-actual-free-calibration) | [Ambient closure distinctions](../literature/Lin06/Yin_U001.md#matrix-localization-and-fixed-ambient-closures) | Actual versus abstract localization conventions and canonical-map limitation. |
| [Full finite-rank intersection in the actual free calibration](#full-finite-rank-intersection-in-the-actual-free-calibration) | [Affiliated interface](../literature/Lin00/Yin_U001.md#bounded-fractions-and-common-denominators) | Actual finite-tracial affiliated products and retained analytic foundation; no unsupported operation inside H. |
| [Full finite-rank intersection in the actual free calibration](#full-finite-rank-intersection-in-the-actual-free-calibration) | [Affiliated foundations and limits](../literature/Lin00/Yin_U004.md#affiliated-operator-foundations-and-the-trace-step) | Accepted finite-tracial operator-algebra foundation and its original source-proof limits, without a new foundational proof audit. |
| [Full finite-rank intersection in the actual free calibration](#full-finite-rank-intersection-in-the-actual-free-calibration) | [Cyclic PID flatness](../../claims/Yin_C_A0370_v1.md#flatness-uses-the-cyclic-edge) | Unchanged torsion-free PID argument; new full-H torsion-freeness and its use in (21) independently checked. |
| [Full finite-rank intersection in the actual free calibration](#full-finite-rank-intersection-in-the-actual-free-calibration) | [Congruence calibration limit](../../claims/Yin_C_A0370_v3.md#the-strong-hypothesis-fails-in-the-congruence-calibration) | Previously inspected centralizer-certificate failure, distinct from an intersection counterexample; no automatic coverage of the v4 proof. |
