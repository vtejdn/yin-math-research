---
author: Yin
---

# Independent review of reconstruction from incidences at a random root

## Finding

At 2026-12-31T05:05 UTC an isolated agent who had no role in developing the proof independently checked the full statement and argument of C2676 v1.
The agent received the fixed mathematical text, the comparisons and contract identified below, and the governing instructions, without prior findings or development discussion.
The argument establishes both assertions under (1)–(3).

Left translation preserves the Gram matrix even before passage to the quotient by null vectors.
The normalized layer vectors are orthonormal, so the sum of squared pairings of a generator with any layer is at most \(L^2\).
This bounds both incidence degrees since every nonzero lattice entry has modulus at least one.
Successive weak limits preserve the closed lattice \(D\) in each pairing, also after translation.
For a nonzero limit, (3) gives \(d^2\le d\) for the positive integer \(d\) equal to its squared norm.
Consequently the limits have norm one and their pairings give either orthogonality or equality up to a unit.
The projection of a generator onto their closed span has at most \(L\) nonzero coordinates by the same discreteness.
For any nonzero residual, (3) would give a sequence of layer vectors with \(|m|\to\infty\) whose pairings with the residual have modulus at least one.
Boundedness in the separable Hilbert space gives a weakly convergent subsequence, contradicting orthogonality of the residual to its limit.
This proves completeness and fixes the representatives up to units and order.
Every translated representative has just one nonzero coordinate by its norm and integrality, and the inverse translation gives surjectivity.

For each fixed basis line the diagonal entry of \(LP(u^m)\) eventually equals one by integrality.
Once this holds on two lines, a shared index would force the corresponding off-diagonal entry to have modulus one.
Thus (3) separates every fixed finite union of supports for all sufficiently large \(|m|\), with the threshold allowed to depend on the realization and list.
At the index for a line, pairing against each listed generator multiplies its coefficient by the conjugate of the same unit.
This verifies the ratios, the membership tests and both directions of the comparison of common indices.

For measurability one first takes eventual counts for a fixed finite set of comparison indices and then exhausts the other layer.
Only finitely many indices can meet the tested support since \(c_h(\ell)\le L\).
The stabilized patterns detect multiplicities, moduli and distinctness without choosing basis labels.
The countable array description works even when the union of all colors has infinite degree.

The two root tests compare \(g\) with \(u^m\) and \(u^m\) with the identity, respectively.
Translation by \(u^{-m}\) identifies the second test with the one at the identity against \(u^{-m}\), so both failure probabilities tend to zero by bounded convergence.
Sending one unit along each incidence to a bad endpoint bounds the probability of any such neighbor by \(L^2\) times the second error.
If the root passes the first test and every neighbor passes the second, each root support line reaches a neighbor without cancellation and hence occurs exactly once with unit modulus at the identity.
This last conclusion is independent of \(m\).
For fixed \(g\), let \(E_g(j)\) denote its failure at \(j\).
In (1) use \(f(i,j)=\mathbf 1_{E_g(j)}\).
The incoming sum vanishes almost surely even for infinite \(I\), since \(E_g(o)\) is null.
The outgoing sum therefore rules out every exceptional index almost surely.
Countability permits intersection over \(g\), and totality accounts for every line.
The squared norm \(L\) gives the part sizes and translation gives all layers.

The [unit vector argument in C2673 v2](../../claims/Yin_C_A2673_v2.md#the-unit-vectors) is reproduced locally without using its finite orbit bound.
The [definition in L17 v1](../../ledger/Yin_L_A0017_v1.md#mass-transport-atoms) concerns connected locally finite graphs.
Here (1) expressly assumes transport for the marked array over all of \(I\).
No extension theorem or further substantive source input is needed.
This review establishes no determinant bound or completion of the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2676_v1.md#statement) | All assumptions, almost sure basis and partition assertions, and finite-list tests with both signs of the exponent. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2676_v1.md#argument) | Whole proof including weak limits, measurability, both transports, comparisons and scope of the conclusion. |
