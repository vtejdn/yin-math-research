---
author: Yin
---

# Independent review of the single varying entry in C3024 v1

## Finding

At 2027-01-02T04:53 UTC an isolated agent for Yin reviewed the complete [statement](../../claims/Yin_C_A3024_v1.md#statement) and [argument](../../claims/Yin_C_A3024_v1.md#argument) of C3024 v1.
The reviewer had no part in developing the proof and received the fixed mathematics, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract), the specified dependencies and the applicable rules without prior verdicts or development discussion.
I found the argument valid in all three cases, with the two torsion-free conclusions subject to their respective rank hypotheses.
I checked the use of the fixed upstream results at the interfaces below.
This finding gives no separate verdict on their full proofs or on completion of A0006.

### Effective invertible inputs

In [C1222 v1 (5)–(8)](../../claims/Yin_C_A1222_v1.md#an-invertible-output-with-a-small-pivot-cost), the two pivot blocks remain invertible over the rational group ring.
Removing each diagonal of group labels before adding the outer rows works because the corresponding central letter commutes with those labels in its own factor.
The resulting \(c_i=D_0 C_{ii}/Q\) are nonzero and \(\log_2 Q\ge m\lfloor P/m\rfloor\ge P-m\).
Thus \(4\max_i|c_i|\le 2^{-P/4}\) eventually, including the polynomial multiplier.
The two letters generate a free pair, so the real part of \(2-\zeta_1-\zeta_2\) is at least \(2-\sqrt3\), also for its adjoint.
Schur elimination gives bounded invertibility.
Solving the pivot equations gives a closed graph of dimension \(n\) with input norm dominating the last coordinate block and output bounded by the stated threshold times that block norm.
[C448 v1 (4)](../../claims/Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold) applies with no mass at zero.

The [C1114 v1 word tests](../../claims/Yin_C_A1114_v1.md#effective-small-spaces) on the specified torsion-free central extensions extend by free reduction to two copies.
They decide both rational pivot identities and the Schur identity for each proposed circuit.
The remaining tests use exact rational comparisons or positive integer powers.
Doubling the original cost and adding \(O(n)\) gates preserves \(N\le nP^{1-\delta}\) eventually, using the original exponent \(10^{-9}\) and the polynomial bound on \(n\) as in [C1396 v1 (13)](../../claims/Yin_C_A1396_v1.md#keeping-the-exponent-in-a-finite-presentation).
This supplies witnesses for every admissible large \(m\), so fixing \(H\) and a starting index suffices for termination.
[C3023 v1 (1)](../../claims/Yin_C_A3023_v1.md#a-lower-bound-through-a-fixed-number-of-equations) applies to these boundedly invertible inputs and gives threshold \(C2^{-P/2}\) and mass at least
\[
 \frac{n}{CN^{1+\varepsilon}}
 \ge C^{-1}P^{-1+\delta-(H+1)\varepsilon+\delta\varepsilon}.
\]
This implies (4) with positive \(\gamma\) as chosen.

### Markings and the variable

The formal Gram matrix is positive semidefinite on free labels, where [C3022 v1 (3)](../../claims/Yin_C_A3022_v1.md#comparing-the-three-returns) adds a gap \(4-2\sqrt3\).
Setting both extra labels to the identity recovers the other evaluation exactly.
In [C447 v1](../../claims/Yin_C_A0447_v1.md#making-the-groups-available-at-prescribed-distances) the two free lists project to free bases of their images, and solving the relations recovers every marked element by words depending only on list length.
Killing either generator and the marked group leaves the other cyclic retract.
Thus each new vertex in the [C3020 v1 diagram](../../claims/Yin_C_A3020_v1.md#putting-the-table-on-conjugates) joins along a free retract on its neighbors, preserving all pair injections.
The first list is free and the shift on it makes \(s,x\) free.
The stable letter implements the indicated automorphism of this free subgroup, giving \(d y_j d^{-1}=y_j^{-1}\).
Normal forms in the amalgams and HNN extensions, injectivity in the union and projection to the torsion-free shift group preserve the required torsion restrictions.

The [C3017 v1 multiplication equations](../../claims/Yin_C_A3017_v1.md#a-single-entry) use a unitary pivot even for an inverse occurrence.
Lifting with the original input retained preserves dimension and the small norm bound.
In \(H^*H\) the varying terms are \(A^*yB\) and \(B^*d y d^{-1}A\), since \(B\) is scalar-valued entrywise.
Splitting at each coordinate gives precisely (5), and the singular threshold squares.

### Combining the occurrences

[C3021 v1](../../claims/Yin_C_A3021_v1.md#two-endpoint-masses) supplies a bounded expression and positive endpoint masses in the two conditional cases.
Finite support and right cosets reduce a rank failure on a general torsion-free group to a finitely generated one.
In the unconditional case the involution average has both masses \(1/2\).
The independent site factors give trace \(\theta^h\) to \(q=1\), unchanged by adjoining the infinite cyclic rotation.

Write \(D=(I-q^2)^{1/2}\).
For \(a=l-i\ne0\) the two patterns are distinct modulo \(h\), so their probabilities satisfy \(q+q'\le I\) in the joint functional calculus.
Consequently \(qq'\le(1-q)(1-q')\le D(t^aDt^{-a})\).
Dividing \(qq'\) by \(D(t^aDt^{-a})\) in the joint spectrum and setting the ratio to zero where the denominator vanishes gives a contraction \(R\) with \(q t^a q=D R t^a D\).
Thus the mixed quadratic form for \(i,l\) is bounded in absolute value by \(\|B_l\|\|A_i\|\|D\xi\|^2\), applying (6) to \(B_l\xi\) and \(y^*A_i^*\xi\).
There are no mixed terms for \(h=1\).
The diagonal terms give the required \(q^2\) multiplier, so the chosen \(K\) yields \(\operatorname{Re} S\ge\min(1,\inf\sigma(T))I>0\) at each evaluation.
This bounds both \(S\) and its adjoint below.
The mixed operators vanish on \(q=1\), where \(S=T\), so product trace and the dimension comparison retain at least \(\theta^h b_T(u)\) at threshold \(u\).

The [bounded inverse gates of C3021 v1](../../claims/Yin_C_A3021_v1.md#keeping-a-lower-norm-bound) give an invertible auxiliary pivot with Schur complement \(S\).
The only varying row \(w-yz\) needs no denominator.
The copy chains use at most two equality rows and one term per copy column, and binary sums use at most three terms per row.
These identity pivots keep \(w,z\) distinct and leave the moving entry free of fixed terms.
Each lift retains the original coordinates and only fixed row scalings enlarge the output bound.

### Rates, presentations and source use

For the fixed two-copy system either summand supplies the small space.
The negative logarithmic part has summed trace at least \(a'c'P^\gamma\), while the positive part is bounded by the fixed size and coefficient sum.
Each integral is finite separately.
The constants in (7) precede the choice of table, and testing \(P^\gamma>C_1(C_0+n)\) is effective once the finitely many constants are fixed.
The first copy enforces the prescribed strict bound everywhere.
Infinitely many padded programs for each total computable \(g\) give the second bound on the same orbit.
An arbitrary \(g_*\) is allowed in the finitely generated case where the table needs no enumeration.

For the finite presentation cases, C3023 gives uniform recursive presentations and marking words.
Enumerating consequences on those words presents the generated subgroups.
The two factors commute from the outset, and the second list of free labels can receive the additional relators precisely upon halting by dovetailing.
Substituting the pair words and shift conjugates therefore gives recursively enumerable relators on finitely many generators.
The extra direct products and cyclic action preserve this property and the torsion restrictions.
I verified [Chi14, arXiv:1107.1489v4, Definition 2.1 and Theorem 2.2, p. 3](../../literature/pdf/Chi14--arxiv-v4.pdf#page=3) in the original and accept its embedding with equality of nontrivial torsion order sets for this recursive presentation.
I did not recheck Chiodo's proof.
Right cosets preserve the regular bounds and spectral traces under the embedding.
I found no missing source support for these uses.
The implication for rank follows by contraposition and gives no unconditional torsion-free conclusion or individual divergent integral.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C3024 v1 statement](../../claims/Yin_C_A3024_v1.md#statement) | All three group classes, fixed sparse orbit, bounded inverses, simultaneous and prescribed rates, and the rank implication. |
| [Finding](#finding) | [C3024 v1 argument](../../claims/Yin_C_A3024_v1.md#argument) | Complete proof including the arithmetic certificates, spectral transfers, pair embeddings, single occurrence, sparsity, enumeration and torsion-preserving embedding, using the cited upstream results at the stated scopes. |
