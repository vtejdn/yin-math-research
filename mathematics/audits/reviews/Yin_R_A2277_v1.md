---
author: Yin
---

# Independent review of inverse corners on successive return events

## Finding

At 2026-12-29T10:52 UTC I independently checked the entire statement and argument of [C2309 v1 as proposed](../../claims/Yin_C_A2309_v1.md#decision-initial) for Yin.
I was an isolated reviewing agent outside proof development.
I received the fixed proposal, governing rules and scope, and inspected the seven cited inputs at their uses without seeing development discussions, author defenses or prior findings on the proposal.

**Verdict.** The proof establishes the stated finite expression, bit actions and group conclusions.
One incidental assertion about boundedness of individual instructions goes beyond what the construction gives.
It is unnecessary for the argument in the affiliated algebra.

### Bits, tables and addresses

The site trace factors, and the probability of agreement through \(k\) successive positions is \(2^{-k}\).
The two first-disagreement outcomes therefore have equal conditional probabilities on the independent spare-site event \(C\).
In C2202 (3) the transposition on an initial agreement creates a disagreement while leaving every later observation unchanged.
Only the resulting comparison is restricted to \(C\), so the transposition itself need not preserve \(C\).
The separate stream pairs give independent bits there, and \(\tau(E_j)=2^{-2}2^{-j-2}\) sums to \(\tau(e)\), including the empty zero run.
Stream exchange interchanges the outcomes.
The partial isometry \(f_i b_i\) has complementary initial and final projections in \(C\), so adding its adjoint gives an involution there.
The commuting involutions take the zero address to disjoint projections summing to \(C\), giving the asserted matrix units.

For C2196 the finite geometric right inverses on the cylinders give full range support and hence invertibility in the finite affiliated algebra.
The forward and backward return cylinders partition the initial marker.
The displacement on gap \(m\) is \(m+1\), so the final \(a^{-1}\) gives exponent \(m\), including zero.
Distinct ordered gap words separate successive powers of \(x\) in a reduced product of conjugates.
Projection onto the free factor also proves freeness for the decorated words, even for an infinite list since each relation is finite.
This verifies the subgroup isomorphisms for the table letters.
The direct products keep the track actions independent of the corresponding labels.

For \(j=Dm+r\), the first \(m\) positions in each residue list are at most \(Dm\).
The next entry of the index list is exactly \(j+1\).
Thus the six flips create the prescribed starts without using any address bit.
The lower bound for \(d_m-\log_2 N_j\) is \((D\epsilon-4)m-O(1)\), allowing for the floor.
The first \(2^{\ell_m}\le n_j\) addresses include the entire required event even when \(n_j=1\).
The independent coefficient factor and equal diagonal traces give the faithful normal matrix representation on each starting event.

### Instructions and compression

The degree-three multigraph excludes at most four colors at each edge, and the alternating cycles in C482 allow the \(2d_m-1\) routing layers.
Each layer uses a bounded number of lists of word length \(O(1+d_m)\) with a fixed number of registers.
The complete Boolean list equals its desired projection since \(z-1\) has zero kernel.
The sentence asserting bounded instruction entries in [the time calculation](../../claims/Yin_C_A2309_v1.md#three-cycles-of-time-positions) does not follow for the separate register steps.
In particular \((z-1)^\dagger\) has multiplier \(1/(e^{i\theta}-1)\) on the independent cyclic factor, unbounded even after restricting to the initial markers.
This qualification does not affect (4) or (5), which use only finite products, sums and relative inverses in C837's matrix algebra.

The three residues determine time modulo \(T_m\) without a pairwise coprimality assumption.
The only common divisor loss in the product of lengths is at most two, so the orbit eventually accommodates every quadratic instruction count.
The evaluated instructions preserve the time cylinders, and each fixed-time data matrix commutes with the rotation.
On the reducing orbit \(D_m\), the cut \(Q_*\) kills the advance at time \(T_m-1\).
Consequently \(A=S R_i(1-Q_*)\) satisfies \(A^{T_m}=0\) there, so \(\sum_{k<T_m}A^k\) inverts \(1-A\) in the affiliated ring.
The row \(v^* Z S Q_* R_i\) in (5) completes the ordered product and cancels all \(T_m\) shifts, including the possible nontrivial group power as in C491.
This leaves (4) on the start and zero elsewhere in \(D_m\).

Injectivity survives identity padding and the normal matrix representation.
Taking the relative inverse before compression therefore gives the prescribed scalar corner, and every subprojection of that corner inherits the scalar compression.
Different retained starts are in orthogonal reducing \(D_m\)'s.
The single gap selector kills their joint complement, so equality on these summands identifies the affiliated sum without any uniform norm estimate.
Transport between site groups, finitely many progressions and finitely many exceptional terms yield one regular expression.

### Group and source scope

The HNN normal form in C377 v3 embeds each base and excludes finite order for a cyclically reduced word of positive stable-letter length.
Every finite-order relation in the union would occur at a finite stage.
The finite marking includes the bit shift and the prescribed actions, and right cosets preserve the regular expressions and traces on restriction.
In the recursive case the constants can be fixed existentially.
Finite cancellation certificates for the signed lists can be enumerated, and the remaining permutations, instruction tables and defining relations are enumerable without deciding the word problem.
This is the countably generated recursive scope of the universal group in C1093.

I checked the cited local interfaces, including the recorded normal-form and routing attributions.
I did not re-audit external sources, the complete proofs of the inputs or any Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2309 proposal](../../claims/Yin_C_A2309_v1.md#decision-initial) | Input selection and scope at the initial decision. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2309_v1.md#statement) | All hypotheses, bit actions, exact affiliated sum and both group conclusions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2309_v1.md#argument) | Whole argument through the recursive embedding, with the boundedness qualification above. |
| [Finding](#finding) | [C837](../../claims/Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Finite matrices over the regular closure and relative inverses. |
| [Finding](#finding) | [C377 v3](../../claims/Yin_C_A0377_v3.md#normal-form-source) | HNN base embeddings and powers of cyclically reduced words. |
| [Finding](#finding) | [C2202](../../claims/Yin_C_A2202_v1.md#decision-reviewed-amenable-periods) | First disagreement on the joint spare-site corner. |
| [Finding](#finding) | [C2196](../../claims/Yin_C_A2196_v1.md#decision-reviewed-ineffective-decay) | Stopped shifts, returns and independent powers. |
| [Finding](#finding) | [C482](../../claims/Yin_C_A0482_v1.md#decision-reviewed-fixed-template) | Free lists, weighted matchings and alternating routing. |
| [Finding](#finding) | [C1093](../../claims/Yin_C_A1093_v1.md#decision-reviewed-universal-tails) | Universal group for countably generated recursively presented torsion-free groups. |
| [Finding](#finding) | [C491](../../claims/Yin_C_A0491_v1.md#decision-reviewed-torsion-free-circuit) | Last-position cut and correction for a full turn. |
