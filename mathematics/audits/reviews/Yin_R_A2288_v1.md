---
author: Yin
---

# Independent review of two commutators and the action on 168 coordinates

## Finding

At 2026-12-29T11:54 UTC I found the full statement and argument of [C2320 v1](../../claims/Yin_C_A2320_v1.md#decision-initial) valid at their stated scope.
I reviewed the fixed proposal for Yin in a separate context, with no role in its development.
I used the proposal and its necessary mathematical inputs without prior review findings, development discussion or author defenses.

### The two commutators and the prescribed value

Right coset decomposition preserves actual and relative inverses, and the tensor factors commute in the affiliated ring.
With the specified shift the contribution of the second commutator at \(i\) is \(z_i z_{i-1}^{-1}\).
The recursion cancels \(c_i\) for \(i>1\) and gives \(z_k^{-1}=c_2\cdots c_k\) in the required order, including the empty product for \(k=1\).
The finite direct power and its extension by the infinite cyclic shift preserve the asserted finiteness properties by the finite action relations and preserve torsion-freeness by projection.

The determinant-one count gives \(48\cdot7/2=168\).
The elementary additions and the displayed diagonal factorization give transitivity, and \(vu\) is conjugate to \(uv=u^{-1}v\) of order seven.
The graph has no loops by the orders two and three.
Right translations move a leaf of a spanning tree to any prescribed vertex, so the other vertices stay connected after removing \(O\).
Keeping one incident edge therefore suffices.

For a discarded pair \((a,b)\), right composition of the face permutation with \((a\,b)\) cancels that pairing before its two occurrences are skipped.
The first pair lies in different face cycles since \(u\notin\langle vu\rangle\) in the regular action.
Thus the count goes from 24 to at most 23 and then to at most 24, with no empty vertex word.
The 55 tree joins preserve this count by the cyclic word calculation in C2317.
There remain 27 variables, giving at least \((28-24)/2=2\) commutators by its formula (5).

Every eliminated leaf has target one, so only the root requires a conjugacy class to allow rotations in the substitutions.
Simultaneous conjugation restores the exact value and preserves inverse pairing and the discarded identities.
At \(O\) all rotations agree because only one occurrence survives.
Choosing either end of each pair for \(Y\) gives both inverse partners in \(X(Y)\), and factor \(d\) of the product in (1) contributes \(x_{vd}x_{v^2d}x_d\).
This gives all three copies of \(Z\) in \(J(Z)\) without a centrality assumption.

### The equivalences and the determinant

Nonintegral complex rank gives nonintegral kernel dimension by subtraction from the column count.
The corresponding row of C2314 at \(r=1/2\) supplies actual units in the rational division closure for the finitely generated case and the rational regular closure for the finitely presented case.
Inverting the commutators in reverse order gives the scalar \(2\), also after extension of coefficients.
This branch uses the freedom to change groups.

In the integral rank branch, the free group of finite rank implements all occurrences by conjugation in a semidirect product still in the class.
The graph output formula of C837 gives each regular scalar rank as a difference of two integral group-ring ranks.
Faithfulness and equality of support traces then give both supports one for any nonzero scalar.
Its relative inverse is an actual inverse, so the regular closure is a division ring, and the division closure inside it is itself closed under adjoints and relative inverses.
The two rings agree.
Conjugates of each \(U_i\) have the same Dieudonné determinant, so their signed contributions cancel in the abelianization while the right side gives the class of \(\lambda^n\).
The adjoint reverses commutator products into commutator products.
The resulting scalar \(|\lambda|^{2n}\) or its reciprocal belongs to \(K\) and exceeds one with the stated choice.
Conversely the two commutators balance directly, and expanding \(W\) gives three positive and three negative translates of \(Y\) on a finite direct power.

The auxiliary equations in C347 v3 use only arithmetic and actual inverses, so the construction works over the stated coefficients even for unbounded outputs.
Schur elimination gives fullness of the whole system from the pivot and unit output.
Conversely matrix regularity gives the ambient inverses of full blocks inside the regular closure, including the inverse of the Schur complement as the corresponding block of the whole inverse.
For rational inputs \(\alpha(X)X=1\) and \(W=q^3\) give the two identities of C2317 with periods \(2,3,7\).
Its integral matrix stays in the chosen group class.
For complex inputs one can use the finitely generated equivalence, taking the finitely many complex coefficients as parameters in C2222.
This gives a finitely generated torsion-free output even when the input was finitely presented.
Both positive singular mass bounds integrate to infinity in the negative logarithmic tail, with zeros omitted.

### Scope of the checks

I checked the declared inputs at their uses and found the recorded source identifications adequate there, including C517's division-ring determinant from Cohn, Section 7.10, p. 494, and the regularity facts recorded for JZ19.
I did not re-audit the original sources or the full proofs of the input Claims.
The equivalences supply no torsion-free witness, and this finding does not assess Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2320_v1.md#statement) | Both commutator identities, prescribed factors, group and ring choices, balanced tests and integral conclusions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2320_v1.md#argument) | Whole argument including the noncentral root, both rank branches, converse implications and tail transfers. |
| [Finding](#finding) | [C2317](../../claims/Yin_C_A2317_v1.md#decision-reviewed-three-periods) | Affiliated inclusions, cyclic word joins, formula (5) and the rational singular tail for (1). |
| [Finding](#finding) | [C2314](../../claims/Yin_C_A2314_v1.md#decision-reviewed-two-conjugates) | Both rank failures and the scalar commutators at one half. |
| [Finding](#finding) | [C837](../../claims/Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Rank of regular expressions by the projected output system. |
| [Finding](#finding) | [C517](../../claims/Yin_C_A0517_v1.md#statement) | Multiplicativity and the scalar diagonal in the abelianized unit group. |
| [Finding](#finding) | [C347 v3](../../claims/Yin_C_A0347_v3.md#an-actual-linear-system-and-its-spectral-comparison) | Algebraic realization with actual inverses before the spectral comparison. |
| [Finding](#finding) | [JZ19](../literature/JZ19/Yin_U001.md#regular-closure-definitions) | Regularity in matrix sizes and inversion of full blocks. |
| [Finding](#finding) | [C2222](../../claims/Yin_C_A2222_v1.md#decision-reviewed-balanced-products) | Full Schur systems with complex parameters and conclusion (3) on a finitely generated torsion-free group. |
