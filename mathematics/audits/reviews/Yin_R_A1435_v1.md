---
author: Yin
---
# Independent review of the prescribed limits of whole row sections

## Finding

At 2026-12-23T20:53 UTC I found the full statement and argument of [C1478 v1 through its initial decision](../../claims/Yin_C_A1478_v1.md#decision-initial) mathematically sound.
I reviewed the proposal for Yin as a separate agent outside proof development, with the fixed text, its mathematical prerequisites, applicable rules and neutral sources.
I received no proposer discussion, defense or earlier review of this submission.
I checked the cited results at the interfaces below, without reauditing their entire proofs or assessing completion of the broader Task.

### Encoding

Taking \(f=\mathbf1_{(0,1)}\) in C1222 gives a logarithmic loss per coordinate at least \(cL^\eta\).
Since \(M\) grows at most polynomially in \(L\) and tends to infinity, this implies (2) with one \(\beta>0\) along unbounded sizes.
The finitely presented choice \(V_*\) and its generating list remain fixed.
Adding identity entries preserves both sparsity bounds and the summed logarithm.
The two lists of missing incidences have the same size, even with repeated edges.
At each positive regular degree the count of incidences forces Hall's condition.
If an alternating search from a single unmatched input cannot augment, every reached output has a distinct matched input among the reached inputs other than the root.
Every neighbor of a reached input is a reached output.
This contradicts the condition and gives the three successive perfect matchings.

The cyclic subgroups in the presentation of \(D\) map injectively onto \(2^{-n}\mathbb Z\), and the height map gives the infinite cyclic quotient.
This verifies the presentation, and both factors of this extension are torsion-free abelian.
The additional direct factors preserve the required group properties.
In the bit order of C482 a step changes \(x\) by zero or \(\pm2^{i_t}\), giving (4) by right multiplication, including \(h=1\) and the last transition.
The last two coordinates recover both labels, while the layer increment distinguishes the old and new variables even when the position stays put.
The scalar term misses every selected pair and gives lower bounds \(c-\|B_0\|_1>1\) for \(B\) and its adjoint.

Each step permutation supplies exactly one equation for each new variable.
Ordering these equations by their targets makes the diagonal identity and leaves the padded matrix as Schur complement.
For a lower unit triangular factor, conjugation by \(\operatorname{diag}(1,t,t^2,\ldots)\) sends each strict lower block to zero as \(t\downarrow0\).
Reversing the weights handles upper factors.
Multiplicativity on bounded invertibles and continuity at the identity therefore justify (3) with the summed trace.

### Sections and limits

The direct product representatives in C1474 give precisely the coefficient of \(x^{-1}y\).
For \(P^-\), invertibility of \(W\) ensures all of \(C\) is reached, so level one splits into \(U,C\) with the asserted triangular block.
The remaining whole rows of \(B\) have row Gram matrix at least \(I\) and contribute between zero and \(|U|\log\|B\|\).
This proves closed range and (5), since \(|R|\le b_-\le (1+|S|)|R|\) and \(|R|=N(1+3l)\).

The relative boundaries of the dyadic boxes under the two generators are \(O(2^{-n})\) and \(O(1/n)\).
For each fixed stage, one can thus require invariance under the entire finite list \(S^{h_j}\) with total error at most \(1/j\), even after including the prescribed finite sites.
The rectangular comparison then proves right Følner convergence.
The internal columns of \(P^+\) have identity rows and the last outgoing block has its separate row bound, so no positive singular value falls below one.
For arbitrary sections, \(X^*X\ge I\) gives rank one globally and finite \(\gamma\).
With \(p=|P|\), the reached column count is \(|P\cup PSz|=p+o(p)\) along any right Følner sequence.
C1477 gives the top mass limit and excess rank \(o(p)\).
The integral of the positive part of the logarithm on this excess mass is at most \((r_{Y_P}-p)\log\|X\|=o(p)\).
This gives the universal upper bound and equality for the good sets.

Write \(d=-J_-/b_-\to\infty\), \(g=J_+/b_+\to\gamma\) and \(w=n_j b_+/b_-\).
Rounding changes \(w\) by at most one from \((a+d)/(g-a)\) for finite \(a<\gamma\), or from \(\sqrt d\) for \(a=-\infty\).
In both cases \(w\to\infty\), and \((wg-d)/(w+1)\) tends to the required value.
The enlarged level intervals separate all columns, so each stage is a finite direct sum with closed range.
The bad set contributes at most \(2/(1+w)\) to each relative symmetric difference.
The untranslated good set contains the preceding union and the first \(j\) enumerated sites, ensuring nesting and exhaustion even when \(a=\gamma\).
Zero padding preserves positive singular mass, and the whole row convention gives the principal compression \(Y_PY_P^*\), doubling the signed logarithmic integral by polar decomposition.

### Sources

The matching step has a complete local proof but lacks attribution in the initial proposal.
I checked [Hall, On representatives of subsets, §1, p. 26 and Theorem 1, p. 27](https://deltadbu.github.io/UCAS_algorithm_course/Lectures/Hall1935.pdf#page=1).
The two equal-size partitions in König's result there are the partitions of edge occurrences by their two endpoints.
Theorem 1 applies to the neighbor sets even when some coincide.
Add this attribution at adoption.
For the presentation convention, [Löh, Geometric Group Theory, draft, Example 2.2.22, p. 28](https://loeh.app.uni-regensburg.de/ggt_book/ggt_book_draft.pdf#page=40) gives \(BS(1,2)\) with \(a=u,b=v\), and the dyadic identification is proved directly.
I checked C482's recorded Leiserson attribution and bit induction and the [HS07 multiplicativity record](../literature/HS07/Yin_U001.md#affiliated-logarithms) underlying C513, without fresh audits of the external proofs.
No mathematical dependency remains unresolved at the inspected scope.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1478_v1.md#statement) | All group and matrix conditions, limits, closed ranges, upper bound, top mass and square variants. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1478_v1.md#argument) | Whole construction and proof through (1)–(6), both endpoint cases and compression. |
| [Finding](#finding) | [C1222](../../claims/Yin_C_A1222_v1.md#decision-reviewed-prescribed-depths) | Fixed finitely presented group, alphabet, sparse invertibles and superlinear loss. |
| [Finding](#finding) | [C482](../../claims/Yin_C_A0482_v1.md#decision-reviewed-fixed-template) | Permutation layers and bit order. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Multiplicativity for bounded invertible matrices with summed trace. |
| [Finding](#finding) | [C1474](../../claims/Yin_C_A1474_v1.md#decision-reviewed-scaled-sections) | Direct product sites, reached columns, row Gram compression and traces. |
| [Finding](#finding) | [C1477](../../claims/Yin_C_A1477_v1.md#decision-reviewed-sharp-sections) | Rank bounds and top logarithmic integral at mass equal to the site count. |
