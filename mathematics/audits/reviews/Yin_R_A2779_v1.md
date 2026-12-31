---
author: Yin
---

# Full singular value bounds for two nested group lists

## Finding

On 2026-12-31T18:47 UTC an isolated agent outside proof development independently reviewed the entire statement and argument of C2792 v1.
The agent received the fixed mathematics, the five input statements below and the A0006 v2 contract, without prior assessments, development discussion or author defenses.
The argument establishes (3) and its stated specializations under (2), taking those input statements as given.
This finding checks their applicability and does not re-audit their proofs.
This restricted estimate does not decide the universal questions of A0006 for all groups or for torsion-free groups.

### Kernel tests and parameters

The marked subgroup in each successive quotient embeds in a free group, so C1584 with \((s,h)=(0,1)\) supplies local indicability and uniform computable test data.
The second application is inside \(N_1\) and uses only \(N_2\lhd N_1\).
Each word in the presentation of a first test can serve as one new letter because all those words land in \(N_1\) whenever the test is used.
The maximum of one and all substituted lengths in the finite second lists bounds every used terminal word before any choices of marks or parameters.
For C1271 one can mark the common subgroup by the terminal words themselves, even if their constituent letters lie outside it.

Right cosets preserve the regular spectral measure under subgroup inclusion.
For restriction to an index \(m\) stabilizer \(V\) in the common subgroup, write the regular space as the sum over \(g_iV\).
Left multiplication has entries in the group ring of \(V\), and the diagonal values of the range projection at the \(g_i\) coincide by right translation.
Hence restriction multiplies the summed rank by \(m\).
C1436 with trivial kernel gives integrality over each stabilizer with complex coefficients.
Adding the results over orbits gives \(j'r(T)\) integral for each terminal test \(T\), including for a nontransitive action.
Row addition cannot decrease rank, so every positive tested difference is at least \(1/j'\ge 1/j\).
The integer linear rank rules preserve the same denominator through both stages.

Adjoints preserve the polynomial coefficient ring in \(a=(z,\bar z)\).
C1271 (2) applies with independent variables specialized to this tuple and any one stabilizer of index at most \(j\).
For a terminal matrix \(T\), its norm is bounded by a fixed polynomial in \(\max(1,\|a\|_\infty)\), so its column count times \(\log\max(1,\|T\|)\) bounds \(L_+(T)\).
Then \(L_-(T)\le L_+(T)+\max(0,-\mathcal P(T))\), also for the zero matrix.
Two applications of C1583 (2) and the finite union of polynomial lists give the claimed computable bound.
Nonzero integral specializations have modulus at least one and at most polynomial growth.
Fixed rational scalars require only inverses of nonzero integers.

### Group maps and length

The two edge maps are injective by projection to \(F\) and restriction to \(H\).
Successive corrections \(c_1,c_2\) give the multiplier \(\rho(c_1)^{-1}\rho(c_2)^{-1}=\rho(c_2c_1)^{-1}\), which commutes with \(H\).
This checks the action and its inverse, with \(ct_ec^{-1}=\rho_e(c)^{-1}t_e\) recovering the defining relation.
The extra free letters indexed by \(f\) and the original letters correspond by conjugation by \(f\), giving inverse maps in (5).
Thus the first kernel has the required free factor beside \(J\), and the second projection kills that entire factor.

Inversion preserves each piece bound.
The outer prefix has at most \(rq\) occurrences of \(b^{\pm1}\), as does a minimizing representative.
In their correction, distinct successive conjugators leave a nonidentity intervening \(A\)-syllable and equal neighbors combine with the same sign.
Consequently at most \(2rq\) conjugate generators are needed.
Their images cost at most \(2r^2q\) inner letters per stable piece, also in reverse order for an inverse.
Elements of \(\mathbb F(P')\) contribute no inner length because their projection to \(F_1\) is trivial.
Thus \(v=q(1+2r^2q)\) suffices and subadditivity gives \(\ell(c)\le 2v\) at the second projection, even for a length vanishing on nonidentity elements.
In the binary example the end words survive on opposite sides of at least one \(x\)-letter, giving the asserted \(2d+1\) threshold.

The displayed semidirect product description works for both \(D_B\) and \(D\).
The inclusion \(D_B/H\hookrightarrow D/H\) identifies the smaller free basis with a subset of the larger one and intertwines the \(D_B\)-actions, verifying the subgroup embedding.
The successive retractions have free kernels apart from projection off \(K\), whose kernel is locally indicable.
Their composite is onto \(D_B\), so the pulled-back subgroup has index exactly \(j'\).
Local indicability passes through the extensions by testing the image of each nontrivial finitely generated subgroup.
After pullback through \(\pi\), each stabilizer still has this property, and the action retains all \(j'\) points even when \(\pi\) misses some cosets.

### Source scope

The five fixed statements cover the substantive rank and logarithm inputs.
C2792 names the amalgam normal form without a source locator in the inspected text.
The free basis inclusion above verifies its application directly from the semidirect description already in C2792.
Bibliographic attribution for the named normal form remains to be checked outside this isolated review.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2792 statement](../../claims/Yin_C_A2792_v1.md#statement) | All hypotheses, uniform bounds, specializations and binary example. |
| [Finding](#finding) | [C2792 argument](../../claims/Yin_C_A2792_v1.md#argument) | Entire two-stage proof, kernel descriptions, length control and stabilizers. |
| [Finding](#finding) | [C1582](../../claims/Yin_C_A1582_v1.md#finite-data) | Finite presentations and integer linear rank rules. |
| [Finding](#finding) | [C1583](../../claims/Yin_C_A1583_v1.md#two-logarithmic-tails) | Used pairs, both logarithmic tails and effective lists. |
| [Finding](#finding) | [C1584](../../claims/Yin_C_A1584_v1.md#statement) | Quotient family and computability for subgroups of free groups. |
| [Finding](#finding) | [C1436](../../claims/Yin_C_A1436_v1.md#statement) | Equation (1) with trivial kernel on stabilizers. |
| [Finding](#finding) | [C1271](../../claims/Yin_C_A1271_v1.md#statement) | Equation (2) with index at most \(j\) and complex polynomial parameters. |
| [Finding](#finding) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) | Comparison of scope and trace conventions only. |
