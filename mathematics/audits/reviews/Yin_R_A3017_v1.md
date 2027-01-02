---
author: Yin
---

# Independent review of the boundedly invertible template in C3023 v1

## Finding

At 2027-01-02T04:48 UTC an isolated agent for Yin reviewed the entire statement and argument of C3023 v1.
The reviewer had no part in developing the proof and received the fixed mathematical inputs below without development discussions, assessments or earlier findings on this claim.
The argument establishes (1) for every \(u>0\) in each stated case, with the claimed group and effectiveness properties.
I found no gap in the new proof or in its use of the specified inputs.

### Fixed choices and the two levels of lists

In A0001 the kernel dimension equals the integer domain size minus the regular rank, so nonintegrality of either quantity implies nonintegrality of the other.
Restriction to the finitely generated support subgroup preserves both, so C3021 supplies the required bounded expression, with its finite presentation alternative under the stronger hypothesis.
In the other case the order-two average has the two masses \(1/2\).
At \(\theta=1/2\), the numerator in (2) is \(r+1-b\le 2+\log_2(r+1)\).
Thus one can fix \(r\) first, and then choose the auxiliary group and expression before seeing the circuit.

The incoming and outgoing pattern projections of \(g_a q_0g_c^{-1}\) are \(q_c,q_a\).
Different incoming patterns are orthogonal, and the common reference projection gives the matrix unit multiplication rule.
All these operations preserve the event of endpoints at every address site.
Its intersection with \(E\) gives each diagonal mass \(\theta^{rL}=\lambda^L/D\).
Only the first block's finitely many tests are needed in formulas, since changing blocks uses conjugation by a power of \(\rho\).

The acyclic auxiliary pivot in C482 has bounded inverse for each finite circuit.
Eliminating it leaves \(A\), and the graph of its solution over a small spectral space retains the input coordinate.
This proves invertibility and the claimed comparison after identity padding, including \(s=0\).
The degree-three bound allows five matchings, and the alternating cycle construction routes each completed permutation in \(2d-1\) layers.
In the first list construction both free list subgroups commute with the address group, since the prescribed labels lie in \(G\) or the separate free pair.
On the selected addresses \(I-D_i=(I-z_i)F\), so the two differences weighted by \((I-z_i)^*\) sum to the fixed invertible coefficient times the desired indicator \(F\).
The three registers can retain the input, compute one word at a time and accumulate the signed sum before this one division.
The swap formula keeps the unselected pairs and flips both members of each selected pair.
Hence (3) has no residual scalar, and \(O(d)\) lists of \(O(d+1)\) steps suffice per color.

The second list construction fixes only the trivial subgroup.
On \(\Pi_m\) the power formula reads each time bit once, giving distinct conjugating words, with the rotation power cancelling around \(x'\).
The list relation therefore gives the prescribed data element, also giving its inverse on taking the adjoint.
Only finitely many formula alternatives and label positions per step are needed, so their selectors and the start test use a fixed number of second lists.
The controlled binary letter followed by the rotation is unitary, while \(\rho q\) is a contraction.
Each commutes with its own marker group.
Hence C3022 applies on the full space to both powers, and subgroup inclusion retains the free-pair lower bound for all indicator inverses.
No inverse of an operator read from a variable list is required.
Large powers are single labels, and the varying numbers of positions, first lists and relations do not enlarge the final word matrix.

### Lower bound and lifted spaces

For \(M=\Pi_L\Pi_m\), the two marker estimates control \(I-M\) since the projections commute.
The projection \(M\) reduces the operator in (4), whose restriction there is \(I-E\), so its output controls \(M(I-E)\) without cancellation from \(I-M\).
This applies separately on every coordinate, also when \(L=1\).
On \(ME\) the evaluated entries preserve the selected patterns and the shorter orbits give the identity.
On each full orbit the lower advance has zero \(T\)-th power.
Only the term of degree \(T-1\) in the inverse contributes from the start to the last position, and \(S^{-T}\) cancels the total shift.
The Schur complement acts by \(-\Phi(A')\) at the starts and by the identity elsewhere.
Its bounded inverse and the marker estimates exclude any unit sequence with output tending to zero, since the bounded square block sends the vanishing component off \(ME\) to zero.
This argument requires only bounds for the given evaluation.

The lower solve over the initial spectral space is a bounded graph with contractive coordinate inverse.
All maps are right translation equivariant, and the only remaining output has norm at most \(u\) times the initial norm.
For C3021 (2), the joint endpoint projection for each marker factor and for time commutes with every constituent operation, hence with the auxiliary inverse solutions as well.
For addresses the same argument applies to the return test, explicit address operations and fixed free-pair inverse.
A second list may leave the address endpoint space internally, but it contains only time and marker reads.
Its input lies in \(\Pi_m\), and the completed list or its adjoint returns to the address endpoint space there, even at unused positions with identity labels.
Between such calls the instruction operations preserve \(\Pi_m\).
Thus each actual address read receives an endpoint operand, including in summands later killed by a selector.
No individual second stable letter has to commute with the address tests.

The time count from C491 applies to the uniform law conditional on all time endpoints.
One start per full orbit and the two independent marker events give the dimension lower bound
\[
  \frac{(\theta\lambda)^L}{D}\,\theta^m(2\theta)^m
  \frac{c_0}{T}\,b_A(u).
\]
Subgroup inclusion preserves the original product traces by right coset decomposition.
The first factor is \(D^{-1+\log_2(\theta\lambda)/b}\), with \(N\le D<2^bN\).
By (2) this factor is at least a fixed positive multiple of \(N^{-1-\varepsilon/2}\).
The reciprocal of the time and second marker factors is \(\exp(O((1+\log(d+1))^2))=O(N^{\varepsilon/2})\).
C3021 (3) gives an invertible integral Gram evaluation, so no mass at zero is counted.
Monotonicity permits one fixed \(C\) for the trace bound and the squared threshold.

### Groups, sources and scope

At each list stage projection to the fresh free group detects the conjugate word and recovers its indices.
Removing its lift leaves membership in the address direct factor at the first stage and equality to the identity at the second.
Thus C1114 supplies the subgroup rewriting needed for all stable letters at each stage.
The finite permutation actions and finite list choices preserve the stated uniform algorithms, with the given markings and fixed auxiliary data.
Finite generation and the conditional finite presentation follow from finite products, finitely specified actions and finitely generated associated subgroups in the finitely presented case.
Torsion projects trivially to the acting free or cyclic groups, and a cyclically reduced word of positive stable-letter length has reduced positive powers, excluding new torsion in either list extension.

The fixed project references cover the substantive inputs to the new argument.
I found no additional unresolved source use there.
This review checks applicability of the cited constructions, without a fresh audit of their full upstream proofs or original literature.
It supplies neither a failure of integrality for A0001 nor a decision of the determinant questions in A0006 v2.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C3023 v1 statement](../../claims/Yin_C_A3023_v1.md#statement) | Both hypotheses, fixed template, all thresholds and group assertions. |
| [Finding](#finding) | [C3023 v1 argument](../../claims/Yin_C_A3023_v1.md#argument) | Whole proof, including both list constructions, all projection operands, lower bounds, trace and effectiveness. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Trace convention and comparison with the scope of the lower-bound questions. |
| [Finding](#finding) | [A0001 v1 contract](../../tasks/Yin_T_A0001_v1.md#contract) | Conditional rank hypothesis and support restriction. |
| [Finding](#finding) | [C3021 v1 endpoint masses](../../claims/Yin_C_A3021_v1.md#two-endpoint-masses) | Existence and finite presentation alternative for the auxiliary contraction. |
| [Finding](#finding) | [C3021 v1 system](../../claims/Yin_C_A3021_v1.md#at-each-occurrence-in-a-system) | Bounded inverse gates, individual operand condition and Gram comparison. |
| [Finding](#finding) | [C3022 v1 returns](../../claims/Yin_C_A3022_v1.md#a-test-and-a-power) | Both marker columns, powers, normalization and intermediate reductions. |
| [Finding](#finding) | [C3022 v1 indicators](../../claims/Yin_C_A3022_v1.md#reading-indicators) | Free-pair inverse at both list levels. |
| [Finding](#finding) | [C1396 v1 addresses](../../claims/Yin_C_A1396_v1.md#address-blocks) | Block parameters and permutation matrix units with projection tests. |
| [Finding](#finding) | [C482 v1 statement](../../claims/Yin_C_A0482_v1.md#statement) | Signed circuit convention and size. |
| [Finding](#finding) | [C482 v1 reduction](../../claims/Yin_C_A0482_v1.md#reduction-to-three-terms-in-each-row-and-column) | Copy equations, elimination, padding and coloring. |
| [Finding](#finding) | [C482 v1 lists](../../claims/Yin_C_A0482_v1.md#reading-a-list-of-group-elements-by-binary-addresses) | Associated subgroups and list relations at both stages. |
| [Finding](#finding) | [C482 v1 permutations](../../claims/Yin_C_A0482_v1.md#permutations-and-the-number-of-steps) | Binary routing and layer count. |
| [Finding](#finding) | [C491 v1 instructions](../../claims/Yin_C_A0491_v1.md#a-sequence-of-instructions) | Three registers and the modified unscaled operations. |
| [Finding](#finding) | [C491 v1 time strings](../../claims/Yin_C_A0491_v1.md#recording-the-times-by-permutations-of-independent-bits) | Period, site count and uniform full-orbit fraction. |
| [Finding](#finding) | [C491 v1 fixed formulas](../../claims/Yin_C_A0491_v1.md#an-operator-with-fixed-formulas) | Second lists, time selection and shift correction. |
| [Finding](#finding) | [C1114 v1 square block](../../claims/Yin_C_A1114_v1.md#an-injective-template) | Start complement, shorter orbits and lower solve. |
| [Finding](#finding) | [C1114 v1 groups](../../claims/Yin_C_A1114_v1.md#groups-and-word-problems) | Torsion and associated subgroup rewriting for both choices of fixed subgroup. |
