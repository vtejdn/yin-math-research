---
author: Yin
---

# Full Bernoulli partition and actual inverses in C2312

## Finding

At 2026-12-29T11:05 UTC I independently reviewed for Yin the whole [initial proposal of C2312 v1](../../claims/Yin_C_A2312_v1.md#decision-initial) dated 2026-12-29T11:03 UTC.
I worked in a separate agent context without involvement in the proof, using the fixed proposal, its necessary mathematical inputs and the governing instructions.
I received no development discussion, author defense or prior findings.
The argument establishes the statement for both closures, including the simultaneous and recursive assertions.

### Sizes and permitted operations

The ceiling in C2307 gives \(\log_2 L_j\le\gamma_h j+O_h(1)\), including zero numerators.
The polynomial size bound gives \(\log_2 N_j=O_h(1+j)\), and \(\epsilon=1-(1-10^{-9})\gamma_h>0\) gives the required saving for \(N_j/n_j\).
The injective matrices have both sparsity bounds and the exact corner on the first \(n_j\) coordinates.
For \(4/d<\epsilon\) the excess \((d-4)m-\log_2(N_j/n_j)\) tends to infinity on each progression, absorbing the rounding of \(\log_2 n_j\).
The quadratic instruction bound then fits the cubic time bound eventually.

The stopped shifts in C2202 and C2309 have finite forward sums up to the next stop on events exhausting the relevant corner.
These give full range support, hence invertibility there by finiteness.
The independent cyclic letter has no fixed vectors, so the Boolean tests also use actual units.
The address flips are products and sums with the given projections.
The Gram argument of C132 uses only adjoints and scalar arithmetic over the initial ring with inversion of units.
Every initial column block has trivial kernel, hence invertible Gram matrix, which makes each successive scalar pivot invertible.
This applies over the rational coefficients here and introduces no new relative inverse.

### Orbit and compression

Conjugating a gap reading by the first return shifts the starting mark to the next one and cancels that shift after evaluation because the letter is independent.
The seven exponents are recoverable even when some vanish, by their individual exponent sums.
The resulting conjugates of a fresh letter freely generate by reduction between successive distinct conjugators.
The first two marked positive positions are \(g_i+1\) and \(g_i+h_i+2\), so the test accepts exactly one mark in each segment, including a mark at its last site.
The simultaneous congruences select exactly the orbit, with one time modulo the least common multiple even when the lengths share factors.

On each accepted \(D_m\) the evaluated instruction acts on data and addresses at fixed time, and the rotation preserves the union of times.
Individual times need not reduce the rotation.
The last position kills the advance, so the inverse padded off \(D\) restricts to the finite geometric sum on each \(D_m\).
The final rotation correction in C2309 leaves the padded matrix on the start and zero elsewhere.
Its faithful matrix representation on the start preserves injectivity.
Thus padding off \(J\) gives a second actual unit, also when there are no retained starts.
Both conclusions use the orthogonal reducing partition and require no uniform inverse bound.
Only after inversion is the address cut applied, within the first \(2^{\lfloor\log_2 n_j\rfloor}\le n_j\) coordinates.
Different retained indices in one progression have orthogonal reducing blocks, so no mixed term survives.

### Common group and effectivity

The diagonal outputs belong to the affiliated algebra of the site subgroup, so conjugation matching those subgroups transports even the unbounded sums.
The exchange at zero fixes every positive index and complements \(u_0\).
For each spare factor the Haar moment calculation in C491 gives zero kernel for \(B\), and \(Bp=(1-p)B\) interchanges the two values by similarity.
The two similarities commute with ordinary events, so the four resulting patterns sum to the identity.
Disjoint stream pairs give independent fair bits, and the probability of no mark among the first \(n\) positive sites is \(2^{-n}\), giving the full partition with the stated traces.

The semidirect product embeds \(K\) even for a nonfaithful action.
The HNN identifications preserve the bases and torsion-freeness for torsion-free inputs.
In the final embedding the second list projects to the first free list, and the stable letter together with \(a,x\) recovers each \(k_i\).
For recursive inputs the sparse certificates exist and can be found by enumeration.
Address capacity, routed instruction counts and the finite congruence test are decidable for each candidate.
Including every \(d>4\) therefore permits one recursive presentation before any choice of a successful \(d\) for each row.
The finitely many omissions per chosen row require only finite expressions.
The universal group used in C1093 has exactly the countably generated scope in [C413](../../claims/Yin_C_A0413_v1.md#two-elements-of-a-finitely-presented-group).
Subgroup inclusion preserves the operations and traces by right cosets.

### Scope

I checked the cited project inputs at their uses and found no missing interface.
I relied on their stated results and did not independently audit their full proofs, external sources or any Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2312_v1.md#statement) | Both closures, all rows on a full partition, prescribed motions, torsion and the recursive conclusion. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2312_v1.md#argument) | Whole proof including both inverse domains, conjugation of the outputs and the enumeration over all progression parameters. |
| [Finding](#finding) | [C2307](../../claims/Yin_C_A2307_v1.md#decision-reviewed-rational-corners) | Effective injective sparse matrices, exact inverse corner and both growth estimates. |
| [Finding](#finding) | [C2309 v2](../../claims/Yin_C_A2309_v2.md#decision-reviewed-return-corners) | Site subgroups, first returns, tables, allocation, instructions, rotations, compression and effective choices. |
| [Finding](#finding) | [C132](../../claims/Yin_C_A0132_v1.md#argument) | Gram elimination for affiliated units. |
| [Finding](#finding) | [C2202](../../claims/Yin_C_A2202_v1.md#reading-a-comparison-on-a-common-corner) | First disagreement and its actual inverse. |
| [Finding](#finding) | [C491](../../claims/Yin_C_A0491_v1.md#decision-reviewed-torsion-free-circuit) | Freeness and the invertible operator interchanging spare outcomes. |
| [Finding](#finding) | [C1093](../../claims/Yin_C_A1093_v1.md#decision-reviewed-universal-tails) | Universal group for countably generated recursively presented torsion-free groups. |
