---
author: Yin
---
# Word lengths at every gate and the number of input positions

## Finding

At 2026-12-31T20:25 UTC an isolated agent for Yin independently checked the full [statement](../../claims/Yin_C_A2808_v1.md#statement) and [argument](../../claims/Yin_C_A2808_v1.md#argument) of C2808 v1.
The reviewer took no part in developing the proof and received the fixed mathematics and the scoped inputs below without prior findings or development discussion.
The argument establishes the stated bounds and conditional alternative.

**Circuit and cost.**
In [C2801](../../claims/Yin_C_A2801_v1.md#costs-and-the-final-columns) the bottom inputs on \(W\) are the rows of the identity.
Each top input is a scalar multiple of a row of \(V_g\).
In the [block construction](../../claims/Yin_C_A1108_v1.md#the-integral-matrix-to-be-computed) this row is a scalar combination or selection of rows of \(bV_g^0\), including at deleted lines.
Thus each top label has length at most one.
The pivot preserves this bound, and \(U_g\) prepends at most one inverse point edge after the scalar stack or extra-column selection.

On the bottom inputs the upper block uses only \(b\).
The terms of the lower block use, in order, at most \(b,a^{-1}\) for the scalar middle matrix, a diagonal edge and \(\zeta\) for the diagonal correction, and one diagonal edge for the [divided diagonal products](../../claims/Yin_C_A1108_v1.md#computing-the-diagonal-lines).
In the [off-diagonal products](../../claims/Yin_C_A1108_v1.md#organizing-all-off-diagonal-terms), [C1110 (2)](../../claims/Yin_C_A1110_v1.md#statement) uses a right auxiliary edge, a scalar matrix and an inverse left auxiliary edge.
Even an intermediate sum mixing different copies before cancellation has labels of length at most two after this last translation.

Each gate in the [scalar circuits and transposes](../../claims/Yin_C_A1107_v1.md#statement) has support contained in the union of the input supports within its batch.
The [cost calculation](../../claims/Yin_C_A1108_v1.md#cost-logarithmic-integral-and-consequences) already supplies each routing term from its original inputs by a separate scalar kernel.
This keeps the simultaneous lists within each role and the single batched auxiliary map of C1110 (4).
It requires no separate circuit for each prime, label or column of \(W\).
Scalar rescaling and final additions introduce no letters.
There are only a fixed number of products of clearing factors, so after summing like-scaled terms these operations cost \(O(k\log P)\), absorbed since \(k=O(nP^{0.1})\).
The construction therefore retains \(k+s_X=O(nP^{1-10^{-9}})\).

**Sections and rank.**
The [prescribed weights](../../claims/Yin_C_A2801_v1.md#line-identities-and-integral-division) change scalar rows.
The only nonzero face weights still have absolute value one by [C1108 (6)–(7)](../../claims/Yin_C_A1108_v1.md#triangles-and-interpolation) and the untwisted auxiliary faces.
From an original apex every tip is adjacent and every other apex is reached through a tip, giving tree radius at most two.
Thus [C2806 (2)](../../claims/Yin_C_A2806_v1.md#statement) with \(y=g\), \(z=z_r\) and \(S\) the internal ball bounds each section in [C2807 (1)](../../claims/Yin_C_A2807_v1.md#statement) by \(C(1+L_d)^2\) uniformly in the translate and column.
Rounding up costs at most a constant factor in the logarithmic bound.
The dimension \(q\) concerns the projection of the kernel of the divided matrix onto the private coordinates.
After discarding \(q\) determining coordinates, each remaining logarithm is at least \(cP\), giving (1) even when all coordinates are discarded.

In [C2804 (4)](../../claims/Yin_C_A2804_v1.md#columns-with-private-positions) the private terms imply the required projected coordinates.
Row normalization permutes labels within each entry, preserving both coefficient bounds and the residual norm \(2D_0/Q\).
Since \(\log Q\ge P\log 2-\log P\) and \(D_0\) is polynomial, one may take \(c=(\log 2)/2\) eventually.
On [branch (3)](../../claims/Yin_C_A2804_v1.md#a-matrix-factor-and-the-commensurator), \(AV=I\) acts also on the coset module, giving \(q=0\) and (2).
For \(|J|\ge c_0n\) and \(M\le CnP^{1-10^{-9}}\) the mean logarithm is at least \(c_0P^{10^{-9}}/(CC_B)\).
With scalar combinations of gate rows one can use \(\log 4\) at every site, giving \(M\ge P|J|/(C_B\log 4)\).
For finite index, \(|J|>(k-1)[C:H]\) excludes the small-rank alternative of C2804.
For \(k=1\) its separate scalar conclusion applies even at infinite index.
Both uses retain normality in the commensurator and torsion-freeness of its quotient by \(Z\).

The cited circuit estimates and the statements of C2804, C2806 and C2807 were used as inputs.
This review checks their application, without a new audit of their proofs or external sources.
The conditional conclusion concerns individual finiteness in the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) and does not resolve the full contract.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2808_v1.md#statement) | All hypotheses and conclusions, including the common-output consequences and conditional rank alternative. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2808_v1.md#argument) | Entire proof, including all gate types, preservation of cost, uniform section bounds, projected kernel and asymptotic scales. |
