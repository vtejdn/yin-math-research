---
author: Yin
---

# Three nonperiodic orbits with partial permutation coefficients

## Finding

At 2026-12-24T17:14 UTC I found the three-orbit construction and both reductions in [C1722 v1](../../claims/Yin_C_A1722_v1.md#decision-initial) correct.
The comparison with at most two nonperiodic orbits is conditional on [C1721](../../claims/Yin_C_A1721_v1.md#statement).
I reviewed the entire proposal through its initial decision as an independent agent outside its development, with the fixed text, the mathematical inputs at their invoked scopes and the applicable rules.
I received no development discussion, defense or earlier review of this proposal.

### Group and matrix operations

The words in C1719 depend only on the marked positions, and the empty marking can be augmented by the identity as in C1720.
The replacements \(g^{-1}=g^2h^3\) and \(h^{-1}=h^2g^3\) make the triangular suffix construction applicable.
The two extra triangular blocks force both letters to occur even for the zero input.
Eliminating the bottom identity in \(J\) gives \(A^+-A^-=A\), and its bottom row of blocks supplies the identity label also for complex input.
The identities \(ab=g\) and \(ab^2=h\) give substitutions in both directions for a presentation, and the heights of \(a,b\) are \(-3,2\).

Reading the paths in reverse for multiplication gives \(h^3g^3=e\) on a cycle period and \(g^3h^3=e,\ g^4h^3=g,\ g^3h^4=h\) on the three crossings.
At a split the common first edge leaves distinct continuations \(a,b\).
At a merge the source of the last crossing step becomes the vertex just after the first \(b\) of the row cycle's \(bba\).
Its other incoming edge ends the preceding crossing step in \(a\), and only the shared \(ba\) continues from it.
These identifications are disjoint, leave room for a private weighted edge and preserve the separate row and column restrictions for each letter.

Even when a cut is the attachment position, the full initial \(b\) or terminal \(ba\) belongs to the corresponding cut-to-cut path exactly once.
The directed graph off the cuts is acyclic, and no path returns from a row cycle to a column cycle.
Thus each term has a unique crossing path between the relevant cuts with no intermediate cut, and a full turn contributes one on each diagonal.
For \(N\) expanded vertices and \(A\) of size \(d\), elimination supplies \(N-2k\) identities.
The remaining block gives \(J\) and \(0_k\) up to permutation and sign.
This yields \(i=N-k-s,\ j=k\) in (1), since \(k=2d\) and \(J\) reduces to \(B\) and \(k-s\) identities.
The finite geometric inverse and shears give ring inverses with uniform norm bounds by summing absolute coefficients before evaluating group words.

### Products and transfers

Determinism from each source prevents cancellation for a prescribed word.
Every path extends on both sides, and finite vertex sets justify the diagonal subsequence argument in the converse direction.
The three exceptional pairs of consecutive run lengths are exactly \((6,6),(6,7),(7,6)\).
All occur, and their locations determine the sequences up to shift because both remaining tails have runs of length three.
The \(a\) delimiters recover the old letters up to shift, even across a shared segment.
This also excludes \(aa\) and \(bbb\).
Reversal preserves orbit count and extension.
Periodic tails give linear upper growth, so C1715 (2) applies with \(a_l=b_l\) and \(m=3\).
For the positive map \(\Phi\), a unit cycle path and the single possible weighted crossing give
\[
  1\le \operatorname{Tr}\Phi^l(I)\le N b_l W^2 ,
\]
where \(W\) bounds all edge moduli and is at least one.
Positivity bounds the iterate norm between this trace divided by \(N\) and twice the trace, proving radius one.

Right cosets preserve the input distribution, and the identity and zero blocks contribute zero to the omitted-zero logarithm.
C1192 (3) bounds the difference of the rearrangements in \(L^1\) even in the divergent case.
This gives simultaneous finiteness and transfers a uniform lower bound since the output template and norm bounds are fixed.
The support subgroup suffices for individual inputs.
Rank changes by \(i\), zero padding preserves rank, and nullity equals width minus rank for the summed trace.
The converse tests are restrictions of the corresponding questions.
For the two-orbit comparison the constant matrix is identity and the column condition of C1721 is automatic even with weights.

The cited project results cover these uses, with no additional external source needed for the local calculations.
I used C1719's established presentation result without reauditing the external algorithm, and did not verify C1721's proof or assess Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1722_v1.md#statement) | All integral and weighted assertions, with the two-orbit comparison conditional on C1721. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1722_v1.md#argument) | Linearization, three crossing types, shared segments, elimination, counts, radius and both reductions. |
| [Finding](#finding) | [C1719](../../claims/Yin_C_A1719_v1.md#decision-reviewed-inverse-cubes) | Use of the marked embedding, inverse cubes, heights, torsion-freeness and presentation. |
| [Finding](#finding) | [C1720](../../claims/Yin_C_A1720_v1.md#decision-reviewed-two-orbits) | Positive words, triangular blocks, positive map estimate and transfer of quantifiers. |
| [Finding](#finding) | [C1715](../../claims/Yin_C_A1715_v1.md#decision-reviewed-orbit-count) | Applicability of (2) to all surviving words. |
| [Finding](#finding) | [C1192](../../claims/Yin_C_A1192_v1.md#decision-reviewed-unit-intervals) | Applicability of (3) with bounded invertible changes and kernels. |
| [Finding](#finding) | [C1721](../../claims/Yin_C_A1721_v1.md#decision-initial) | Hypothesis match only for the conditional two-orbit assertion. |
