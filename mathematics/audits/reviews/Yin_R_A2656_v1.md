---
author: Yin
---

# Matrix orders for trace preserving realizations of invariant convolutions

## Finding

At 2026-12-31T04:59 UTC an isolated agent for Yin, uninvolved in developing the proof, independently checked the entire statement and argument of C2674 v1.
The initial inputs were the fixed mathematical texts listed below, the task contract for scope and the applicable rules.
The reviewer received no development discussion, author defenses or prior findings.
The equivalences, the finite exclusion at each failing order and the example hold with the stated quantifiers.

The ring map in condition 2 preserves every word trace on the indicated invariant elements, including the elementary symmetric polynomials.
For condition 3 the differences of the chosen powers are \(z^{n-m}\), with \(L\) distinct translates whenever \(m\ne n\).
The action is by automorphisms, and the moments have exactly the repetitions and normalized target trace of C2673 v2.
Every nontrivial torsion element has zero abelian coordinate and is conjugate to an element \(x\ne1\) of a single factor.
Conjugation by \((yx)^n y\) from the argument gives reduced length \(4n+3\), since the two syllables adjacent to \(x\) lie in the other factor.
The case \(J=1\) is vacuous.
Thus the last assertion of C2673 v2 applies, and restriction to \(J_1\) gives condition 1 on exactly \(sL\) points.

Conversely the free \(A\)-action and the given \(J\)-action need satisfy no mutual relations in \(J*A\).
The quotient of \(P\) used in C2669 has torsion-free kernel, so every nonidentity torsion element maps to a nonidentity conjugate of torsion in one of these two factors and fixes no point.
For a component \(P/K\) of size \(Lr\), identify \(gA\in P/A\) with \(g^{-1}\in G\) for \(g\in G\).
This gives precisely the inverse right translations and automorphisms commuting with invariant left convolution.
The torsion-free \(K\) meets every conjugate of \(A\) trivially, and inversion counts its free orbits by the \(r\) free \(A\)-orbits in \(P/K\).
In the coordinates \(h^{-1}p_i\), the action of \(k\in K\) sends \(h\) to \(hk^{-1}\).
The columns at \(h=1\) are finitely supported and integral, so equivariance gives left convolution by a matrix over \(\mathbb ZK\).
Unitary relabeling preserves products and adjoints.
Every diagonal identity coefficient is the original trace, so taking the blocks with \(\sum r=s\) and embedding their groups into their finite direct product preserves the normalized trace and torsion-freeness.

For condition 4, the trace of \(p^*p\) transfers all polynomial relations, and \(\tau((p^*p)^n)^{1/(2n)}\to\|p\|\) by faithfulness on each side.
Indeed the spectral projection of \(p^*p\) on \((\|p\|^2-\varepsilon,\|p\|^2]\) has positive trace for every \(\varepsilon>0\).
The coefficients of the coordinate polynomial are central and invariant, so its recurrence applies term by term after translation and summation, even with repetitions.
The constant coefficient is a signed central unitary whose adjoint gives the inverse.
This proves extension in both directions from \(L\) consecutive powers and, one exponent at a time, from the entire coordinate box.

In (2) pair the two translating elements as \(\alpha,\alpha\beta\).
For fixed \(\alpha\) and \(\beta\ne1\), the varying coordinate vector has nonzero slope \(e_\alpha-e_{\alpha\beta}\).
The corresponding group elements therefore form an orthonormal sequence in the trace Hilbert space.
The norm of the averaged error is at most \(L(L-1)/\sqrt N\) by the triangle inequality, regardless of crossings between different sequences.
The products have operator norm at most \(L^2\) on both sides.
The trace isometry transfers the Cauchy property of the averages, also for adjoints.
Convergence on the finitely many identity vectors then gives convergence on their right translates, hence strong convergence on the whole space by the common bound.

The unaveraged products converge weakly in the source trace Hilbert space by the same orthogonality.
The isometry of the closed spans transports this weak limit to the limit of the image averages, and every test vector perpendicular to the image span pairs to zero throughout.
In particular, testing against a single matrix unit times a group label recovers the corresponding coefficient divided by \(s\).
The unaveraged coefficients lie in the closed discrete Gaussian lattice, and square summability permits only finitely many nonzero limit coefficients.
This use of the unaveraged sequence is essential for integrality.
Simultaneous bounded strong convergence of the averages and their adjoints permits passage to each finite word trace and preserves all relations on overlaps.
Induction on word length in any given finite symmetric generating set therefore gives the entire family in condition 3 in the same target.

At fixed \(s\), for each tuple entry \(X\) the prescribed moment \(\tau(X^*X)\) multiplied by \(s\) is the sum of squared coefficient moduli over its matrix entries.
For the finite tuple this bounds both the number of nonzero slots and the possible Gaussian coefficients.
After fixing these data, simultaneous stabilization of the countably many word identities on the slots defines a normal subgroup of the free group.
If a positive power is eventually trivial, the word is eventually trivial by torsion-freeness in every target.
The quotient is therefore torsion-free, and each moment uses only finitely many stabilized tests.
This proves finite exclusion separately for each failing \(s\).
The argument supplies neither an effective length bound nor a common finite test across all orders.

For the example, C2590 with input \(C_2\) embeds the involution, preserves finite presentation and places every finite subgroup in a conjugate of \(C_2\).
Every finite permutation group is sofic by its exact free regular action, so the resulting \(J\) acts trivially on every finite set.
Condition 1 fails for all \(s\).
The finite free product and the direct product with \(\mathbb Z^2\) preserve finite presentation.
In C2669 the integer \(d_m(J)\) divides two for every \(m\), giving \(e_m=1\) even for the allowed independent coefficient variables.

The direct mathematical inputs are identified and match their uses.
I found no missing substantive source in C2674 v1 and did not re-audit the underlying sources or the full proofs of the input claims.
The example separates rationality from integral realization.
It gives no sign or lower bound for the omitted-zero logarithm and leaves the individual and uniform questions of A0006 v2 open at this scope.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2674 v1 statement](../../claims/Yin_C_A2674_v1.md#statement) | All quantifiers, traces, equivalences, finite exclusion and example. |
| [Finding](#finding) | [C2674 v1 argument](../../claims/Yin_C_A2674_v1.md#argument) | Whole proof, including both limit arguments, the marked group construction and all direct applications. |
| [Finding](#finding) | [C2673 v2 statement](../../claims/Yin_C_A2673_v2.md#statement) | Orbit hypothesis, Gaussian moments and torsion-free point stabilizers on the prescribed number of indices. |
| [Finding](#finding) | [C2669 v1 statement](../../claims/Yin_C_A2669_v1.md#statement) | Group and coefficient conventions and the rationality exponent for every site count. |
| [Finding](#finding) | [C2669 v1 combined action](../../claims/Yin_C_A2669_v1.md#finite-subgroups-and-the-combined-action) | Free product quotient, finite subgroup conjugacy and the action commuting with invariant convolutions. |
| [Finding](#finding) | [C2590 v1 embedding](../../claims/Yin_C_A2590_v1.md#embedding) | Finite presentation, embedded involution, finite subgroups and absence of nontrivial finite actions for cyclic input of order two. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Comparison with the determinant questions only. |
