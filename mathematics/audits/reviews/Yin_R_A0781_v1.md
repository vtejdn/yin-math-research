---
author: Yin
---

# Repeated directions from quotients of triples

## Finding

At 2026-12-16T19:37 UTC I found the entire [statement and proof of C827](../../claims/Yin_C_A0827_v1.md#decision-initial) valid at Git blob `838b17a211c8219bd1fa74950dbb9210c5a20255`.
I reviewed the argument for Yin in an isolated agent context and took no part in developing it.
I reported my initial findings from the statement, proof and necessary mathematics before consulting assessments and earlier reviews.
I then checked the selected dependencies and source evidence.
The conclusion is a necessary condition for the stated unequal pair case of [A0002](../../tasks/Yin_T_A0002_v2.md#contract).

### Counting the same mate pairs

Assume that each part has distinct \(D\) values.
The hypotheses give exactly the setting of [C826](../../claims/Yin_C_A0826_v1.md#statement).
Its triangles partition the \(Y\) colors, and each \(D\) class uses every color of its assigned triangle once, with one column in each of three parts.
The lifted labels in [C826 (6)](../../claims/Yin_C_A0826_v1.md#the-induced-graph-on-colors) therefore give a full three-by-three array for each triangle.
Distinctness of \(q_d\) within that array follows by fixing a color.
No comparison between the choices of lifts in different triangles is required.

For a fixed row \(i\), the equation \(U_iY_j=X_h\) selects exactly three cells for each target color \(X_h\ne X_i\).
Both target rows must occur, so their multiplicities are one and two.
The double edge contributes two oriented pairs starting in row \(i\), giving \(2m(t-1)\) in total.
The swaps identify different row colors exactly with different column directions.

For fixed distinct \(d,e\), each of the three choices of the first color leaves exactly two choices of the second color outside the first column's part.
Each such ordered column pair occurs once by C818.
Given its ordered rows \(i,h\), both colors are forced, even for a second match on those rows.
Writing \(L=a_i u_s^{-1}\) and \(L'=a_h u_{s'}^{-1}\), the equation \(Lq_d=L'q_e\) is equivalent to \(q_dq_e^{-1}=L^{-1}L'\).
Every representation with these colors yields distinct cells because \(i\ne h\), hence mates by the pair hypothesis.
It automatically obeys the part restriction.
This proves (2) in both directions and bounds the multiplicity by two.
The six choices count distinct oriented pairs, and each pair recovers its directions and colors.
Thus division by six gives (3).

### Equality in the overlap bounds

Two distinct representations of a common quotient differ in both indices by cancellation within each triple.
Their common right step is \(q_d^{-1}q_{d'}=q_e^{-1}q_{e'}\ne1\).
Conversely these two arrows recover the ordered representations, so for distinct triangles (4) counts each representation of multiplicity two once.
For the identity quotient, one shared group element contributes nothing and two shared elements contribute twice.
For a single triangle only the off-diagonal representations enter \(N_{CC}\).

Two arrows of one nontrivial step on three points form a path by injectivity and infinite order.
For the resulting progression the step and its inverse each occur twice, and their squares once each.
Conjugation gives the same counts for the left quotients, hence \(N_{CC}=4\).
Otherwise \(N_{CC}=0\), and a nonprogression in either position bounds (4) by six.
For two progressions, equal steps up to inversion would give a left translation matching all three points, contradicting (2).
Sharing both inverse pairs would therefore interchange the step and square pairs, forcing \(g=g^{4}\) or \(g=g^{-4}\).
Neither is possible, so at most one inverse pair contributes, with total at most four even if distinct steps have the same square.

The required \(6b^2-2b\) exhausts the bounds of four on every diagonal and six off the diagonal.
All triples would be progressions, contradicting the stricter off-diagonal bound since \(b\ge2\).
Within a part the unit directions sum to zero, so a repetition also forces \(t\ge4\).
The proof works for every admissible choice of directions and uses no global support minimum.

### Dependencies and sources

I checked the relevant arguments of C795, C801, C818, C819 and C826 and compared their uses with [R747](Yin_R_A0747_v1.md#finding), [R753](Yin_R_A0753_v1.md#finding), [R771](Yin_R_A0771_v1.md#finding), [R772](Yin_R_A0772_v1.md#finding) and [R780](Yin_R_A0780_v1.md#finding).
Complex inclusion-minimality gives the generation and real grading consequences of [C103](../../claims/Yin_C_A0103_v1.md#decision-minimal-support-degree), also checked in [R139](Yin_R_A0139_v1.md#whole-finding).
At spectral equality C795 gives both centered maxima zero, so the Gram bound \(mR_B(j,l)\le2m/n<2\) makes all positive column counts one.
For any lists satisfying the unit, zero-sum and swap conditions, averaging \(D_l=V_j^*P_i\) over \(i\) gives \(R_BD=0\), hence the part sums used above.

I checked the statements and applications of [BHV08, Corollary G.3.4, p. 457](../../literature/pdf/BHV08--draft-2007.pdf#page=463), [Theorem G.5.1, p. 466](../../literature/pdf/BHV08--draft-2007.pdf#page=472) and [AP18, §2.2, pp. 31–32](../../literature/pdf/AP18.pdf#page=37).
The supporting subgroup is closed in the discrete topology, the union of the two supports is finite for the left Følner estimate, and \(\mathcal L^*\mathcal L\) is bounded and positive for the spectral projections.
I accepted these inputs without re-auditing their proofs.
The quotient count invokes no further external result.
I found no unresolved source issue.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0827_v1.md#statement) | All hypotheses, repetition for each admissible choice of directions, and the lower bound on the part size. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0827_v1.md#argument) | Entire argument through (1)–(4), including the quotient correspondence, progression cases and incompatible equality conditions. |
| [Finding](#finding) | [C826](../../claims/Yin_C_A0826_v1.md#decision-reviewed-transported-direction) | Triangle partitions, at least two triangles, multiplicities, mate identities and lifted labels in (6). |
| [Finding](#finding) | [C818](../../claims/Yin_C_A0818_v1.md#decision-reviewed-unequal-sides) | Equal column parts and multiplicity one across distinct parts. |
| [Finding](#finding) | [C801](../../claims/Yin_C_A0801_v1.md#decision-reviewed-affine-descent) | Unit lists, zero sums and both direction swaps at equality. |
| [Finding](#finding) | [C795](../../claims/Yin_C_A0795_v1.md#decision-reviewed-spectral-tests) | Both centered maxima zero, normalization and the Gram limit giving the lists. |
| [Finding](#finding) | [C819](../../claims/Yin_C_A0819_v1.md#decision-reviewed-direction-deletions) | Common transitive action, repeated row colors, part sums and deletion counts. |
| [Finding](#finding) | [C103](../../claims/Yin_C_A0103_v1.md#decision-minimal-support-degree) | Generation on each side and constancy of real additive labelings under inclusion-minimality. |
