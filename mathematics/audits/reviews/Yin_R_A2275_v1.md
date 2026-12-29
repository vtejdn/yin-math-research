---
author: Yin
---

# Independent review of exact rational corners of sparse inverses

## Finding

At 2026-12-29T10:46 UTC I independently reviewed the whole statement and argument of [C2307 v1, initial decision](../../claims/Yin_C_A2307_v1.md#decision-initial) for Yin.
I worked in a separate context and took no part in developing the proof.
I received the fixed proposal and the scope of the review, then inspected the mathematical inputs below without development discussions, author defenses or prior findings on this proposal.
I found both (1) and (2) proved at their stated scopes.

The permitted powers \(P_0\) have a fixed successive ratio \(2^{2000}\), so even after imposing a fixed minimum one has \(8L\le P_0=O(L)\).
The prime product satisfies \(\log_2 Q\ge m\lfloor P_0/m\rfloor\ge P_0-m\).
In a prime cell the coefficient of the unknown row residue is a product of primes distinct from the cell prime, so each prescribed residue exists, including zero and the residues of negative targets.
The same row modulus bounds the representative for every target.
Counting the row and column factors in C1108 (4) still gives \((Q_e/p)w_p\), even if the representative vanishes.

The stack product modulo \(p\) still selects precisely the \(p\)-summand subtracted in C1108 (10).
Removed lines cancel with the same modified weight, and the divisibility of (11) precedes any weighting.
In \(Q\) times the new diagonal correction the residue is \(c(D_g-D)\) at each \(p\) in table \(g\), hence zero.
Its unreduced contribution before clearing satisfies
\[
               |c|\,2^{N_{\rm line}}/Q
                  \le 2^{P_0/8+o(P_0)-P_0/2}\le 1
\]
uniformly for sufficiently large \(P_0\).
The remaining sum needs \(O(H+H_0+\log P_0)=O(H)\) bits per coefficient.
Subtracting C1108 (12) leaves exactly \(c(1-\zeta)D/Q\).

I checked where the weights affect the circuit cost.
The lifted stack entries remain below \(Q_g\), and the additional term in the digit error is bounded by \(\sum_p |w_p|/p\) with the old \(H_0\) bound.
The transition quotients in (19) and the split rows in (20) of C1108 are integral independently of the weights.
The two factors on the resulting rows still have \(O(H)\) bits, with at most \(P_0^{0.4545}\) array and row or column indices per side and table for each fixed role.
The sum in (21) also fits \(O(H)\) bits, so the same digit tiles suffice.
Keeping zero rows in their prescribed positions leaves the triples, signs and line matchings unchanged.
The signed identity of C1110 therefore holds before either choice of scalar maps is composed with it.
Both circuits can use exactly the same faces and labels in each of the \(T\) copies, preserving C1108's torsion-free group and infinite-order central generator.

The padded arithmetic dimensions in C1107 fix the batch sizes and clearing factors, and the routing terms are summed in parallel.
Taking common multiples across the two fixed lists of requirements preserves polynomial bounds for \(J,D_0\).
The \(O(nP_0^{0.1})\) output coordinates per matrix each need at most \(O(\log P_0)\) more gates for the final scaling.
The simultaneous choices are effective with a single fixed lower threshold.
The construction uses no test of invertibility in a presented group.

Scaling a whole block matrix scales its Schur complement once.
Consequently \(D'=D_0(1-\zeta)(\bigoplus D)/Q\) is common to the two systems, with the corresponding labels in each summand.
The factor \(1-\zeta\) has zero kernel by the circle calculation, and the diagonal entries of \(D\) are nonzero multiples of unitaries.
Thus \(D'\) is a unit in the affiliated algebra.
The first equation, first pivot and first outer equation determine \(x,v_a,y\) successively for arbitrary data.
The second pivot and \(bD'\) determine the remaining variables, including when \(a=0\).
With only the first input nonzero, left cancellation in \(bD'z=aD'x\) gives \(z=(a/b)f\).

For width \(k\) and \(s\) gates, C482 adds \(s\) gate variables and at most \(2s+k\) copies with acyclic unit pivots.
Each copy has a defining row, one designated use and at most one successor, and each gate definition has at most three terms.
Eliminating the added variables preserves the original response with their right hand sides zero and preserves invertibility for arbitrary right hand sides.
The separate row and column orderings therefore select precisely the desired inverse corner.
The size \(N\le 2k+3s=O(nP_0^{1-\delta})\) gives both bounds since \(n=JTn_0\) is polynomially bounded.

For (2), \(M^{-1}P^*\) has left inverse \(PM\) and is killed by \(M-r^{-1}P^*P\).
The generic nullity is zero at full rank, attained at parameter zero, so C2294 gives multiplicity at least \(n\) at \(1/r\).
The two absolute sum bounds give \(\|M\|\le3\), and the projection has norm one.
The integral pencil bound therefore has right side \(N(\log 2+3\log 5)\).
The height of \(b/a\) is \(\log\max(|a|,b)\) under the stated nonzero and coprimality hypotheses.
I read the large-height consequence with these same reduced inputs, for which \(L\) grows linearly with height.

The cited project inputs cover the substantive steps used here.
I found no additional substantive external input in the adaptation.
I checked the interfaces and the changes to C1108, without repeating the underlying source audits, proving the unchanged project inputs anew or reviewing completion of a Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2307 statement](../../claims/Yin_C_A2307_v1.md#statement) | All quantifiers, effective choice, exact corner, size and sparsity bounds, and comparison under the sign hypothesis. |
| [Finding](#finding) | [C2307 argument](../../claims/Yin_C_A2307_v1.md#argument) | Whole proof including both target choices, common group and multipliers, affiliated elimination, sparsification and the integral pencil. |
| [Finding](#finding) | [C1108](../../claims/Yin_C_A1108_v1.md#decision-reviewed-divergence) | Parameters, interpolation, (3)–(22), shared geometric copies, cost and effectiveness as used with the changed weights. |
| [Finding](#finding) | [C1107](../../claims/Yin_C_A1107_v1.md#statement) | Padded dimensions, integral rows, simultaneous scalar computations, batches and clearing factors used through C1108. |
| [Finding](#finding) | [C1110](../../claims/Yin_C_A1110_v1.md#statement) | Fixed matching data, signed recovery identity and uniform batch and multiplier in C1108 (22). |
| [Finding](#finding) | [C482](../../claims/Yin_C_A0482_v1.md#decision-reviewed-fixed-template) | Signed circuit convention and conversion by acyclic gate and copy equations only. |
| [Finding](#finding) | [C2294](../../claims/Yin_C_A2294_v1.md#decision-reviewed-eigenvalue-heights) | Rank drop, multiplicity and (2)–(3) for the integral pencil with the stated determinant sign. |
