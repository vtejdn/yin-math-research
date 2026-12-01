---
author: Yin
---

# Independent review of the full three-term orbit and index-two recovery

Review time: 2026-12-01T20:21 UTC.
Human record author: Yin.
The reviewer was outside the substantive development of C193 v8 and read no D7, development draft, proof-generation discussion or author explanation for the new argument.
Earlier independent inspections of the preceding fixed versions were available.
The complete statement and argument were checked and an initial judgment was formed before the candidate assessment was read.

## Inputs and scope

The target is the worktree revision of [C193 v8, Statement](../../claims/Yin_C_A0193_v8.md#statement) and [Argument](../../claims/Yin_C_A0193_v8.md#argument) inspected at the review time.
Coverage is the entire statement and argument, including equations (1)--(15), the common normalization of all three terms, both endpoint decompositions, all four coefficient-span invariants, both directions of the mechanism criterion, the coupled adjoint transformation, the explicit index-two move and the actual-character consequence for indices \(2,3\).
Exact dependency interfaces are bound below.
This is no review of recovery with two equal labels and a different third label, unrestricted A0003, or existence of a nonmember satisfying the residual conditions.

## Three-term mechanism and index-two recovery

The complete bounded result is mathematically supported under its stated hypotheses.
No unresolved mathematical gap was found.
Either field-index bound is sufficient for original-witness recovery.
The four coefficient-span dimension tests are necessary and sufficient for the stated zero-factor or endpoint-intersection mechanism after the actual common normalization; they are not necessary and sufficient conditions for rationality or nonmembership.

### Actual character, common normalization and retained constraints

The character is on the actual \(K=\langle h,g\rangle\), fixes \(B\), and has nonzero value at \(g\).
The circle argument in v1 therefore gives both original binomial-unit assumptions for this occupied label.
No scalar injectivity hypothesis on a larger group algebra is used.

Under hypothetical \(u\notin D_G\), the zero-, one- and two-term results leave exactly three nonzero external pairs.
Both endpoint triples have the v2 four-dimensional complementary configuration.
The projection construction supplies the same three actual right bases \((d_i,n_i)\), with unit denominators, and all three nonunit differences.

Applying the v6 matrix argument to each pair \(1,i\) makes the constant rows of \(Q_i\) proportional to the constant row of the unchanged \(Q_1\), and likewise for the \(g\)-rows.
Every row is nonzero because \(Q_i\) is invertible.
The resulting unique nonzero \(\alpha_i,\beta_i\) consequently satisfy
\[
 Q_i=\operatorname{diag}(\alpha_i,\beta_i)Q_1
\]
for the same \(Q_1\), without independent changes of the original projection bases.

For any pair \(i,j\), the ratio matrix is
\(\operatorname{diag}(\alpha_j\alpha_i^{-1},\beta_j\beta_i^{-1})\).
The ordered Schur residual from v6 is therefore
\[
 \bigl(\eta_j\eta_i^{-1}-\alpha_j\alpha_i^{-1}\bigr)g.
\]
This verifies (5), including the remaining pair \(2,3\).
Only ratios inside one commutative cyclic field are rearranged.
The proof does not declare any of these remaining scalars nonzero or invertible.

### Two actual two-dimensional spaces and their relation lines

Substitution into the two original projection identities, followed by right multiplication by \(Q_1^{-1}\), gives exactly
\[
 l_1+l_2\alpha_2-l_3\alpha_3=0,\qquad
 l_1g+l_2g\beta_2-l_3g\beta_3=0.
\]
The shifted equality must be used before multiplying by \(g^{-1}\) to obtain the relation over \(B\).
Its multiplication by \(g^{-1}\) separately gives the displayed coupling involving the \(\eta_i\), with the sign in (7).

The two relations show that \(E_0\) and \(E_1^\circ\) each have \(B\)-dimension at most two.
Their sum is the actual total first endpoint space, of dimension four.
The dimension formula thus forces both dimensions to be two and their intersection to be zero.
This is a consequence of the actual simultaneous identities and character reduction, not a property of arbitrary triples of planes.

Both coefficient maps from \(B^3\) have rank two and hence one-dimensional right kernels.
The vectors \(a,b\) in (9) are nonzero generators of those kernels.
The lines are attached to the actual factor rows; changing their generators by a nonzero common element of \(B\) changes no kernel.
The additional nonunit scalar constraints and the coupling have not been replaced by unconstrained formal coefficient vectors.

### The full matrix action and coefficient-span invariance

The legal transformation is \(\ell'=\ell M\), \(r'=\sigma(M)^{-1}r\), with one common \(M\in\operatorname{GL}_3(C)\).
Its finite original \(h\)-boundary correction and bounded reconstruction are the exact complex-tensor operation already proved in v6.
There are at most three external simple tensors throughout, and the same detected \(u\) is retained.

The equality \(cg=g\sigma(c)\) gives
\[
 \ell_g'=\ell_g\sigma(M).
\]
Since both coefficient matrices are invertible over their subfields of \(B\), the two spaces \(E_0,E_1^\circ\) are unchanged.
Their kernels consequently transform as \(M^{-1}a\) and \(\sigma(M)^{-1}b\).

For any subfield \(F\subset B\), multiplying a nonzero vector by a common scalar in \(B^\times\) preserves the dimension of its coordinate span over \(F\).
Commutativity of \(B\) makes that scalar multiplication an invertible \(F\)-linear map.
An invertible matrix over \(F\) preserves the coordinate span itself, by expressing the new coordinates from the old and then using its inverse.
This proves both line-generator independence and the two invariants in (12).

Common left outer denominator multiplication is injective and leaves both first coefficient kernels unchanged.
For the second side, a common right outer multiplication becomes an injective common left multiplication after adjoint, with the same conclusion for its kernels.
Thus bounded restoration introduces no extra coefficient freedom or loss of the invariant information.

### Both directions of the first-side mechanism criterion

If \(d_C(a)\le2\), the three coordinates have a nontrivial relation over \(C\).
Putting its coefficient row into the last row of \(M^{-1}\) makes \(a_3'=0\).
The resulting nonzero kernel vector is supported on the first two coordinates.
If a first factor vanishes, its external tensor is discarded.
Otherwise both coefficients in its two-factor relation are nonzero, and hence units of \(B\).
The two unshifted \(B\)-lines agree and give a nonzero first-plane intersection.

For \(d_{\sigma(C)}(b)\le2\), the same row construction is carried out over \(\sigma(C)\).
The matrix lifts to an allowed \(M\), because \(\sigma:C\to\sigma(C)\) is onto its image field.
It gives either a vanished first factor or an intersection of the shifted lines in \(E_1^\circ\).
The subgroup field need not be all of \(B\) for this lift.

Conversely, every nonzero transformed first plane is the direct sum of its unshifted line in \(E_0\) and its shifted line in \(E_1^\circ\).
A vector in the intersection of two such planes has, by uniqueness of the global direct decomposition, a common component in the corresponding unshifted lines or a common component in the shifted lines.
At least one component is nonzero.
It gives a nonzero coefficient relation supported on those two indices.
Since the relevant coefficient kernel is one-dimensional, its generator has a zero at the remaining index.
A row of \(M^{-1}\), or of \(\sigma(M)^{-1}\), therefore annihilates the original generator, proving the corresponding coordinate-span dimension at most two.

A vanished first factor puts its coordinate vector in the one-dimensional kernel and gives the same conclusion.
Thus (14) is an equivalence for first-factor removal or first-side intersection.
If a second factor vanishes during the constructed move, original recovery is already available by the two-term theorem; it does not obstruct sufficiency.
When both first-side dimensions are three, the stated first-side removal/intersection outcome is impossible for any matrix in the legal family.

### Adjoint transfer and the same coupled matrix

The conjugate-linear flip is well defined on the complex tensor product.
Direct expansion gives
\[
 J(\delta u)=-\delta(u^*),\qquad
 J(\Psi_g(l,r))=-\Psi_{g^{-1}}(r^*,l^*).
\]
The two minus signs cancel in the transformed tensor equation.
The subgroup label becomes \(h^{-1}\), whose boundaries can be reoriented to \(h\) using
\[
 \Psi_{h^{-1}}(p,q)=-\Psi_h(ph^{-1},h^{-1}q).
\]
There is no bound to preserve on the finite subgroup rank.
Adjoint and tensor conversion preserve the number of external complex rank-one summands, and original bounded witnesses can be restored.
The division closure is adjoint closed because the group ring is adjoint closed and adjoints commute with taking actual inverses.
Therefore hypothetical nonmembership passes to \(u^*\).

The same character has nonzero value at \(g^{-1}\).
The two inverse-label binomial identities in the target are correct and preserve unit assumptions.
The new coefficient field is
\[
 B\cap g^{-1}Bg=\sigma(C),
\]
and its conjugation map is \(\tau=\operatorname{Ad}(g)\), with image \(C\).
The already checked common-normalization argument thus gives both two-dimensional adjoint endpoint spaces and their unique kernel lines \(c,d\).
Their interpretation as the adjoints of the original left endpoint spaces is exact.

Under the original coupled change, the adjoint first row is multiplied by
\[
 N=(\sigma(M)^{-1})^*.
\]
Both fields are closed under adjoints, and conjugation by a group unitary commutes with adjoints.
Hence this assignment ranges over all \(\operatorname{GL}_3(\sigma(C))\).
It also gives the correct coupled second-factor change for the adjoint witness:
\[
 \tau(N)^{-1}=M^*.
\]
That is exactly the change obtained by taking the adjoint of the original first row \(\ell M\).
Thus the second-side construction uses the same original \(M\), not independently selected endpoint transformations.

Applying the first-side equivalence to the adjoint witness proves (15).
The two relevant fields are \(\sigma(C)\) for \(c\) and \(C\) for \(d\).
Since \(F_i^*=r_i^*(B+g^{-1}B)\), the detected intersection or zero factor is an actual one on the original second endpoint side.

Consequently, a legal coupled change removes a factor or creates a pairwise intersection on at least one side if and only if at least one of
\[
 d_C(a),\quad d_{\sigma(C)}(b),\quad
 d_{\sigma(C)}(c),\quad d_C(d)
\]
is at most two.
This is an existential criterion for an outcome on one side, not a claim that two independent desired changes can be imposed simultaneously.
Each finite composition is another allowed matrix with its prescribed dual, so all four dimensions equal to three exclude that outcome throughout the coefficient orbit.
They do not establish nonmembership or show that the remaining nonunit constraints are realizable.

### Index two, the explicit annihilator and actual group scope

If either field extension has degree at most two, the corresponding three coordinates are linearly dependent over that field.
The first-side criterion alone then gives a legal removal or intersection and contradicts nonmembership.
No second-side condition or \(P_0(L)\) hypothesis is needed for this implication.

For the minimal actual cyclic intersection, v5 gives
\[
 C=\mathbb C(h^m),\qquad
 \sigma(C)=\mathbb C(h^n).
\]
The faithful cyclic rational fields have degrees \(m\) and \(|n|\), respectively, including negative \(n\).
The index-one cases are the already-covered ascending or reverse-ascending cases of v6; they are not counted as new group coverage.

When \(m=2\), substitute
\(\alpha_i=A_i+hB_i\) in the proposed row.
Its product with \(a\) is
\[
 B_2A_3-B_3A_2+B_3(A_2+hB_2)-B_2(A_3+hB_3)=0.
\]
The row is nonzero whenever \((B_2,B_3)\ne(0,0)\), and its entries lie in \(C\).
If both vanish, \((-\alpha_2,1,0)\) is a nonzero row over \(C\) annihilating \(a\).
Extending either row to an invertible matrix over that field gives the actual legal move.
This verifies the explicit construction without a numerical search.

For indices \(m=2,|n|=3\), the actual commensuration ratio \(m/n\) has nonzero prime valuation.
The character on the actual \(K\) is therefore supplied by the already checked v6 construction, respecting every additional group relation.
No abstract amalgam is substituted for the actual subgroup, and no global scalar-injectivity assertion is made.

The common normalization of all three \(Q_i\) is essential to obtain both relations in (6) and the two-space decomposition.
The proof does not cover two repeated labels with a different third label.
For an unresolved all-three-same-label witness under the actual character, both nontrivial indices and all four coefficient-span dimensions must be at least three, with the latter dimensions exactly three.
The simultaneous nonunit differences and couplings remain further necessary conditions.
The artifact constructs no nonmember meeting them and proves no failure of rationality or strictly new named group class.

### Source and verification limits

All coefficient identities, dimension implications, zero-factor cases, adjoint signs and coupled matrix formulas were checked directly.
The needed cyclic, original-tensor and finite-tracial affiliated interfaces were reused at their inspected scopes.
The prior fixed-pair cross-ratio obstruction was used only as a comparison of the allowed transformation scope; it supplies no obstruction to the full group used here.
No new full source audit, numerical argument, formal verification or Task-completion conclusion is claimed.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Three-term mechanism and index-two recovery](#three-term-mechanism-and-index-two-recovery) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Three-term mechanism and index-two recovery](#three-term-mechanism-and-index-two-recovery) | [C193 v8 statement](../../claims/Yin_C_A0193_v8.md#statement) | Entire original-witness index-two conclusion and precise four-invariant mechanism criterion, with all-three-same-label and actual-character scope. |
| [Three-term mechanism and index-two recovery](#three-term-mechanism-and-index-two-recovery) | [C193 v8 argument](../../claims/Yin_C_A0193_v8.md#argument) | Whole argument and equations (1)--(15), all pairwise nonunit constraints, both endpoint sides, sufficiency and necessity, adjoint coupling and residual boundaries. |
| [Three-term mechanism and index-two recovery](#three-term-mechanism-and-index-two-recovery) | [C193 v1 character binomials](../../claims/Yin_C_A0193_v1.md#rotation-of-a-binomial) | Actual-character proof of both binomial-unit hypotheses, also for the inverse external label. |
| [Three-term mechanism and index-two recovery](#three-term-mechanism-and-index-two-recovery) | [C193 v1 one term](../../claims/Yin_C_A0193_v1.md#one-rank-outside-the-subgroup) | Zero- and one-external-term recovery under the original finite-rank interface. |
| [Three-term mechanism and index-two recovery](#three-term-mechanism-and-index-two-recovery) | [C193 v1 two terms](../../claims/Yin_C_A0193_v1.md#two-ranks-outside-the-subgroup) | Recovery when fewer than three original external terms remain, including a zero factor produced by a legal matrix change. |
| [Three-term mechanism and index-two recovery](#three-term-mechanism-and-index-two-recovery) | [C193 v2 original scope](../../claims/Yin_C_A0193_v2.md#statement) | Original complex-rank budget and both endpoint configurations under the binomial-unit assumptions. |
| [Three-term mechanism and index-two recovery](#three-term-mechanism-and-index-two-recovery) | [C193 v2 disjointness](../../claims/Yin_C_A0193_v2.md#a-necessary-four-dimensional-configuration) | Actual four-dimensional complementary endpoint triples for a nonmember and recovery from a pairwise intersection on either side. |
| [Three-term mechanism and index-two recovery](#three-term-mechanism-and-index-two-recovery) | [C193 v2 simultaneous bases](../../claims/Yin_C_A0193_v2.md#the-remaining-differences-of-two-subgroup-fractions) | Same projection coordinates, actual unit denominators and all three simultaneous nonunit differences, including zero cases. |
| [Three-term mechanism and index-two recovery](#three-term-mechanism-and-index-two-recovery) | [C193 v6 character matrices](../../claims/Yin_C_A0193_v6.md#the-actual-character-excludes-an-invertible-coefficient-matrix) | Matrix coefficient singularity from the actual character, without any scalar-injectivity hypothesis. |
| [Three-term mechanism and index-two recovery](#three-term-mechanism-and-index-two-recovery) | [C193 v6 common pair normalization](../../claims/Yin_C_A0193_v6.md#two-simultaneous-fractions-at-the-same-label) | Proportional constant and shifted rows, the shared Q_1 normalization and correctly ordered pairwise Schur residuals. |
| [Three-term mechanism and index-two recovery](#three-term-mechanism-and-index-two-recovery) | [C193 v6 full matrix changes](../../claims/Yin_C_A0193_v6.md#the-allowed-coefficient-orbit-and-the-nonmembership-constraints) | Full GL_3(C_g) action with the sigma-dual second factors, original complex-tensor correction, finite subgroup ranks and bounded reconstruction. |
| [Three-term mechanism and index-two recovery](#three-term-mechanism-and-index-two-recovery) | [C193 v6 actual character](../../claims/Yin_C_A0193_v6.md#nonunimodular-commensuration-supplies-the-character) | Actual prime-valuation character for the minimal index pair 2,3, with no presentation-only assumption. |
| [Three-term mechanism and index-two recovery](#three-term-mechanism-and-index-two-recovery) | [C193 v6 ascending coverage](../../claims/Yin_C_A0193_v6.md#the-already-covered-ascending-cases) | Identification of the index-one cases as already covered, retaining their accepted source and group-structure limits. |
| [Three-term mechanism and index-two recovery](#three-term-mechanism-and-index-two-recovery) | [C193 v5 coefficient fields](../../claims/Yin_C_A0193_v5.md#the-actual-coefficient-field) | Actual minimal cyclic intersection, conjugation image field and the extension degrees m and absolute n. |
| [Three-term mechanism and index-two recovery](#three-term-mechanism-and-index-two-recovery) | [C193 v7 fixed-pair orbit](../../claims/Yin_C_A0193_v7.md#exact-action-of-changes-involving-the-repeated-pair) | Comparison only: fixing the third plane restricts the earlier orbit; its obstruction is not applied to full three-term changes. |
| [Three-term mechanism and index-two recovery](#three-term-mechanism-and-index-two-recovery) | [C189 tensor and rank interface](../../claims/Yin_C_A0189_v1.md#endpoint-spaces) | Actual complex ranks, original tensor conversion and bounded denominator restoration for legal changes and the adjoint witness. |
| [Three-term mechanism and index-two recovery](#three-term-mechanism-and-index-two-recovery) | [C193 v4 subgroup correction](../../claims/Yin_C_A0193_v4.md#proof-of-the-coefficient-change) | Finite h-boundary corrections and preservation of the original external simple-tensor budget before and after common denominators. |
