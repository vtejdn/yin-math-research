---
author: Yin
---

# Independent review of the rectangular rank test and uniform loss in C2990 v1

## Finding

At 2027-01-02T00:28 UTC an isolated reviewing agent for Yin checked the entire statement and argument of C2990 v1, including the scope of its introductory claims.
The reviewer had no part in developing the proof and received the fixed mathematics, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) and the necessary mathematical inputs without earlier findings, development discussion or author defenses.
The proof establishes (1)–(4) under the stated hypotheses.
The finiteness equivalence uses either of the two finite bounds in (2).
The rank hypothesis alone in (1) allows an infinite right hand side.

### Row selection

The [directed returns](../../claims/Yin_C_A2988_v1.md#generating-the-stabilizer-by-short-returns) generate the stabilizer as a group even when it is not normal.
The two paths to and from each coset have lengths at most \(b_0-1\), so a return using one extra edge costs at most \(2b_0-1\).
In [the kernel argument](../../claims/Yin_C_A2988_v1.md#when-the-kernel-stops-decreasing), failure of every extension to increase rank gives inclusion of the kernel projection in each translate and then equality by faithfulness and equal trace.
Its entries have Fourier support in \(K\) since \(H\) has finite index.
The first row annihilates each column as an orthogonal sum on the disjoint \(x_iK\), forcing the kernel to vanish.
This reasoning applies to every intermediate stack, including those of nonintegral rank.

For the stack \(M\) of the original rows, \(M\Delta\) with \(\Delta=\operatorname{diag}(x_i^{-1})\) has entries in \(D_*\).
The column unitary preserves rank and restriction to the subgroup preserves the trace law by right coset decomposition.
Thus each strict increase is at least \(1/q\).
Starting at one, the rank must reach \(m\) within \(q(m-1)\) additions, bounding both the row count and the maximum word length as claimed.
The range has trace at most \(r\), so injectivity requires \(r\ge m\).

### Rectangular spectral comparison

The [quadratic inequality](../../claims/Yin_C_A2987_v1.md#original-forms-and-the-comparison) is on \(AA^*\).
The [normalization of C2989](../../claims/Yin_C_A2989_v1.md#normalizing-using-only-the-actual-orbit) uses the orbit of the coefficient tuple, independently of the selected rows.
Appending the columns for the invariant common kernel projection \(Q\) replaces \(X,Y\) by the injective \(X+Q,Y+Q\) while preserving the tuple orbit size.
Since \(RQ=QR=\sqrt{mb_0}\,Q\), cancellation in the two normalized forms gives \(PQ=Y_0Q=Q/(mb_0)\).
Thus \(Q\) reduces both operators and their logarithmic contributions there cancel.
The [relative formula](../../claims/Yin_C_A2986_v1.md#changing-the-normalizing-form) applies since \(X\le mY\), the kernels agree and \(Y_0\ge\epsilon I\).
Passing from normalized to summed trace multiplies the cost by \(k\), and polar decomposition on the positive spectra gives \(2\mathcal P_G(A)\) for \(X\) even when \(k\ne w\).
This yields the extended identity in (1) without subtracting two negative infinities.

On the [common subspace](../../claims/Yin_C_A2989_v1.md#testing-all-rows-on-the-same-subspace) \(F_t\) the extra columns have zero adjoint action.
For \(V\xi=(B_i^*\xi)_i\), each unit vector there has \(\|V\xi\|^2\ge\epsilon\).
The [inverse word estimate](../../claims/Yin_C_A2983_v1.md#passing-the-spectral-cuts) bounds the sum of the \(r\) squared row norms by \(n e^{2d}\exp(-2^{-l}t)\) for \(t\ge0\).
Since \(U=M\Delta\), test \(U\otimes I_w\) on \((\Delta^*\otimes I_w)V\xi\).
The spectral projection of \(U^*U\otimes I_w\) onto \([0,C\exp(-2^{-l}t)]\) is injective on these images by the strict Rayleigh inequality on the complementary subspace.
Support traces therefore give precisely the factor \(w\) and a spectral measure of mass \(m\) for \(U^*U\).
Injectivity excludes an atom at zero, and the unitary entries and \(\epsilon\le1/m\) give \(\|U\|^2\le rm\le nm\le C\).
Each spectral value \(\lambda>0\) contributes \(2^l\log(C/\lambda)\) on integration.
Nonnegative integration gives the second line of (1), including possible divergence.

### Finite bounds and permutation actions

At index \(i\le q\), [coset restriction](../../claims/Yin_C_A1271_v1.md#heights-and-the-location-of-a-possible-failure) multiplies the summed rank by \(i\) because right translation identifies the diagonal traces at the representatives.
Over the locally indicable subgroup [C513](../../claims/Yin_C_A0513_v1.md#singular-matrices-and-the-group-consequences) with trivial normal subgroup gives a division ring, hence integral rank by elimination.
The step is therefore at least \(1/i\ge1/q\) without any divisibility assumption.
The identity row and column leave at most \(q(m-1)^2\) generators.
Intersection preserves the index upper bound in the first case, and the second case assumes it for precisely the needed subgroup sizes.
With \(j=q\) in the first case, [C1271 (3)](../../claims/Yin_C_A1271_v1.md#statement) bounds the loss by \(C'(r,m,rm,j)\log(2+rm)\) since every entry has one label of coefficient one.
Maximizing these computable bounds and zero over \(m\le r\le n\) requires no algorithm for selecting the rows or testing ranks.
Writing \(\log C=\alpha+\beta d\) gives \(\alpha=\log n+2^{b_0-1}\log(mb_0)\ge0\) and \(\beta=2+2^{b_0}\).
Thus \(m\log C+2F\le(m(\alpha+\beta)+2F)(1+d)\), giving exactly the proposed \(C_1\) after multiplication by \(2^l\).
For square integral \(A\), restriction of \(AA^*\) gives integral \(Y\), and [C451's sofic bound](../../claims/Yin_C_A0451_v1.md#sofic-groups-and-arbitrary-conjugacy-classes) omits zero and uses the summed trace.
Thus (3) follows with \(w=k\) and the factor \(1/2\).
For \(m=1\) the same conclusion follows from \(X=Y\), and the zero input has logarithm zero.

In the [permutation example](../../claims/Yin_C_A2989_v1.md#consequences), commutation with the shifts makes the action fixing \(J\) compatible with multiplication.
A nonempty finite support cannot have a finite orbit because the union of such an orbit would be finite and invariant.
Hence \(K=J\), the coefficients are fixed and representatives can be taken in \(D_0\).
Each occupied coset consumes at least one unit of integral coefficient sum.
A nontrivial finitely generated subgroup of a product projects nontrivially onto a finitely generated image in some factor, proving the local indicability assertion by composition.
For the index variant the padded coset representation has locally indicable kernel, and a \(t\)-generated subgroup gives at most \((v!)^t\) distinct coordinate maps to the symmetric group.
Their joint image has order at most \((v!)^{(v!)^t}\), and the joint kernel lies in the product of the locally indicable kernels.
This proves (4) with the separate rank bound on \(D_*\) retained.

### Sources and limits

The cited fixed mathematical passages supply the inputs used here, with no missing direct source identified.
The review checked applicability of these inputs and the new deductions, taking the upstream results as given without a fresh audit of their full proofs or original literature.
The bounds retain the quadratic inequality and their specified parameters.
They give a restricted result for A0006 v2 and leave its general and torsion-free questions open at the scope of this finding.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2990 v1 statement](../../claims/Yin_C_A2990_v1.md#statement) | All hypotheses, rectangular test, uniform estimates, permutation actions and parameter ranges in (1)–(4). |
| [Finding](#finding) | [C2990 v1 argument](../../claims/Yin_C_A2990_v1.md#argument) | Entire derivation, including cited inputs at their uses, kernel cancellation, trace factors, computability and both finite-index arguments. |
