---
author: Yin
---

# Independent review of the logarithmic bound for graph products

## Finding

At 2026-12-29T15:19 UTC I found the full [statement and proof of C2359 v1](../../claims/Yin_C_A2359_v1.md#statement) correct under each of its two action hypotheses.
I reviewed the proposal through its [initial decision](../../claims/Yin_C_A2359_v1.md#decision-initial), Git blob 3e129e42390c1502e36b2fcbd7cb410220f1f19b, as an isolated agent for Yin with no role in its development.
I read the proposal and then its three fixed inputs without proposer discussion, defenses or prior findings on the proposal.
I checked those inputs at the interfaces below and relied on their established results without reauditing their full proofs.
This finding concerns the Claim alone.

For \(K=K_0\), retaining finitely many charged orbits preserves the test by equivariant extension of indices and translations by zero.
Both subgroup restrictions preserve the regular trace on words and hence the singular measures.
With no charged orbits the clique product is the direct sum of its vertex groups, so (4) gives the zero-cost bound by zero padding.
In (5), changing \(k\) to \(kh\) for \(h\in K_t\) changes the pullback of a letter at \(kt\) by the inverse transport of \(h\), exactly canceled by conjugation in the second vertex.
This gives a well-defined inverse on the generators, respecting the full action and all link relations because \(I\) is independent.

The action of \(B\) on the earlier vertices has precisely the old orbits.
In the smaller test group the two index factors at \(v\in U\) correspond to the disjoint sets \(I_v\setminus I\) and \(I_v\cap I\).
Pairing them preserves finite support in both directions.
Earlier translations act trivially on every last-orbit factor since \(I_s=I\) for \(s\in I\).
The last-orbit direct sum acts trivially on the earlier factors and translations, while \(K\) transports both index factors and the coefficients.
Thus the identification with (4) respects the semidirect products, even for stabilizers acting nontrivially on coefficients.

The index-zero embeddings agree on \(H\) and are injective by the vertex retractions and the projections onto the acting groups.
For \(r\ne0\), projecting a centralizer element forces \(k\in K_t\) since \(r e_{kt}=r e_t\).
The fixed subgroup in the last-orbit direct sum is trivial by finite support.
At each earlier vertex outside \(L\) the coordinate \(t\) occurs, so a sufficiently high power of the shift moves the indices used there in a finite expression off the original finite sets simultaneously.
Retracting onto those sets and keeping the groups on \(L\) shows that the fixed subgroup in \(P'_U\) is exactly \(P'_L\).
Consequently \(C_X(z^r)=P'_L\rtimes(F_I\rtimes K_t)\) for every such \(r\), with inverse image \(H\) in each vertex.
Since \(z\in B\) has price zero, conjugation by \(z\) gives the required infinite orbits off this subgroup.

All integral matrices admit finite circuits by word expansion and scalar wiring.
Reverse accumulation at reused coordinates costs only scalar addition besides the adjoint gates.
Together with composition, direct sums and the inductive bound this verifies the cost conditions of C2356.
Earlier gates retain their width bound since \(K_v\) still stabilizes \(v\), and the embedding sends \(P_W\rtimes K\) into \(P'_W\rtimes B\) at zero cost.
Conjugation by \(k\) identifies the gate groups at \(t\) and \(kt\).
The gate at \(t\) lies in \(B\), so the only new charge comes from \(n\) inputs and \(m\) outputs crossing the tree edge once each.

For general \(K\), in the block from \(q\) to \(q'=kq\) the residual action \(k_{q'}^{-1}k k_q\) carries \(w_q\) to \(w_{q'}\).
Thus the orbit partition has no cross terms, and \(h_{q'}^{-1}k_{q'}^{-1}k k_q h_q\) fixes \(w\) while the transformed coefficient belongs to \(J_w\).
The changes and their inverses lie over \(K_0\), and \(K\)-invariance of \(W\) keeps the clique gates free.
The charged blocks indexed by parts \(C\) have total width \(\sum_C |C|(m+n)=|S|(m+n)\).
For each fixed Gram moment only finitely many intermediate translations occur, including in the reversed paths.
Outside a set of relative size tending to zero the lifts telescope and the diagonal trace tests exactly the original identity words.
The fixed circuit bounds the norms uniformly, and division by \(|S|\) restores the original input mass.
Truncating \(\log t\) below at \(-M\) for \(t>0\) and assigning zero at zero gives bounded upper semicontinuous majorants for \(M>0\).
Their decreasing limit gives the needed upper limit inequality even with kernels.

When \(K_0\) fixes every vertex it fixes every index, so finite sets of copies are invariant and (3) gives the sign on the kernel of the projection to \(F\).
The same compression for a single square gate over boxes in the finitely many relevant coordinates proves the sign on \(X_0\).
For trivial acting group, subgroup inclusion gives the finite power test and joining the graphs realizes the direct product by commuting inclusions and retractions.
An integer basis of the column subgroup gives an integral factorization through the rational rank, yielding (2) also for rectangular and zero matrices.
For tuples of words with uniformly bounded counts, \(2\log 2\sum_j\sup_i L_j(i)\) suffices as the pencil constant in C726 since adjoints preserve the counts and each coefficient rank is at most the pencil size.
This gives the stated complex rank and closed coordinate image conclusions under joint moment convergence.
Finiteness for each integral matrix passes by denominator clearing and C516 to algebraic coefficients.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2359_v1.md#statement) | Both action tests, circuit and word estimates, products, coefficients and trace limits. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2359_v1.md#argument) | Entire induction, amalgam, actions, embeddings, power centralizers, pricing, compression and consequences. |
| [Finding](#finding) | [C2356 v1](../../claims/Yin_C_A2356_v1.md#decision-reviewed-iterated-cost) | Conditions on the cost, common embeddings and infinite orbits, and the graph circuit bound with reuse. |
| [Finding](#finding) | [C726 v1](../../claims/Yin_C_A0726_v1.md#decision-reviewed-tracial-limits) | Upper limit for the omitted-zero logarithm and the uniform integral pencil hypothesis for complex ranks and coordinate images. |
| [Finding](#finding) | [C516 v1](../../claims/Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Extension of individual determinant class from integral to algebraic group matrices. |
