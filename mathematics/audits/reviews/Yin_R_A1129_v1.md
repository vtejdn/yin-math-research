---
author: Yin
---
# Gapped linear systems and the image of algebraic \(K_0\)

## Finding

At 2026-12-21T23:08 UTC I independently inspected the [statement](../../claims/Yin_C_A1178_v1.md#statement) and [argument](../../claims/Yin_C_A1178_v1.md#argument) of C1178 v1 for Yin at Git blob `70c53c01f20753fd6e05df7ad1492a42028eb8fa`.
I worked in a separate agent context and took no part in developing or repairing the proof.
I received the fixed candidate and scope without the proposer's dialogue or defenses.
I formed my initial findings from the mathematics and necessary inputs before consulting assessments or prior reviews.

The proof establishes all three parts.
The order assertion means injectivity and preservation and reflection of the indicated cones, which can define preorders in this generality.
The finding concerns this Claim alone.

### Elimination and inversion

On the orthogonal complement of the kernel, a map with closed range is a bounded bijection onto a Banach space.
Its bounded inverse gives the lower bound there, and a gap in \(|X|\) gives the continuous inverse function on the nonzero spectrum of \(X^*X\) with value zero at zero.
This also gives the zero inverse and full kernel for \(X=0\).
Taking the infimum of \(\|J(v-w)\|\) over \(w\in J^{-1}\ker X\) gives
\[
   \operatorname{dist}(Jv,\ker X)\ge
      \|J^{-1}\|^{-1}\operatorname{dist}(v,J^{-1}\ker X).
\]
The lower bound for \(L\) gives the remaining factor in the gap estimate.

Multiplying out (6), the support equations recover \(C\) and \(E\) and the upper left entry is \(Y+CT^\dagger E\).
The right shear carries the kernel of \(W\) isomorphically to the sum of the two kernels.
Its inverse also has entries over \(R\).
Since \(1-X^\dagger X\) fixes every module column killed by \(X\) and has image killed by \(X\), this proves (3) already on projective modules.

For the iterated system, \(C_2\) kills \(\ker T\) and \(E_2\) takes values in \(\operatorname{ran}T\).
The lower corner therefore factors by (6) with diagonal \(T',T\), proving its gap.
For each input, solving first for \(y\) and then for \(z\) gives existence.
Eliminating \(z\) in both rows leaves \(T'y+E'x=0\) and output \(D'x+C'y\).
Independence of the output under changes in \(y\) now follows from the second support equation for \(C'\).
Together these checks imply both support equations for the combined system.

Block sums and multiplication by coordinate maps over \(B\) assemble arbitrary blocks, including the block used for multiplication with \(T'=I\).
Taking adjoints exchanges the support equations.
Writing \(X=U|X|\) gives \(X^*XX^*=|X|^3 U^*\), with the supports of \(X^*\) and lower bound \(g^3\) on the initial space.
On the positive spectrum the sandwiched inverse has scalar factor \(s\,s^{-3}s=s^{-1}\), and it vanishes on the other summand.
This verifies the inversion step also for rectangular matrices.
Every operation has finitely many inputs, so the union of the finite stages is closed under the required operations.
Conversely the auxiliary inverse in (2) belongs to the prescribed ring by definition.

### Projection classes and pencils

The identities \(\pi e=e\) and \(e\pi=\pi\) give the same image on free \(R\)-columns.
Mutually inverse corner maps remain inverse on the corresponding Hilbert subspaces, giving the partial isometry in the ambient matrix algebra by closed range.
Conversely approximation by \(qbp\) preserves the two corners exactly.
The inequality \(\|x^*x-p\|<1\) makes \(x\) bounded below on the range of \(p\), so \(x^\dagger\) has entries in \(R\).
The projection \(q-xx^\dagger\) gives a complement over \(R\).
In the equivalence case the second estimate forces \(xx^\dagger=q\), including the trivial zero corners.

If \([q]-[p]=[r]\) in the ambient group, add the same stabilizing projection to \(q\) and \(p\oplus r\) and then its complement.
The resulting equivalence restricts to subequivalence of \(p\oplus I_k\) to \(q\oplus I_k\) for the corresponding size \(k\).
Both of these projections are over \(R\) even if \(r\) and the original stabilizer are only over \(A\).
The split injection thus proves reflection of positivity, and \(r=0\) gives an isomorphism after stabilization and hence injectivity.
No cancellation of the projection monoid is used.

For any projection over \(R\), (3) applied to its complement gives the difference of two gapped kernel classes over \(B\).
Replacing each matrix \(X\) by \(X^*X\) preserves its kernel and squares the gap bound.
In C1176 (7)–(9) the finite word expansion is exact for this Hermitian polynomial by symmetrization.
The triangular inverse is a finite geometric sum and the doubled auxiliary block has inverse over \(B\).
The shear factorization applies even at a singular polynomial, with a gapped full pencil and no auxiliary kernel.
An empty word list needs no enlargement.
Direct sums combine each sign separately, using an identity pencil for the zero class.
The reverse inclusion follows from \(p_X=1-X^\dagger X\) over \(R\).

### Trace and source checks

Products of the regular generators and adjoints give all group labels up to nonzero phases.
For \(n\) inputs the summed kernel trace equals \(n-\operatorname{rk}_{\sigma,G}X\), giving the upper inclusion.
The restricted twisted algebra acts on each right coset as a copy of its regular representation.
Each minimal block projection therefore has the same normalized trace \(\dim\rho/|F|\) in the ambient group.
Its complement is gapped, so the reduction to pencils puts this trace in the required image.
The fractions include one and have finite least common denominator \(d_\sigma(G)\) in (4), hence generate its reciprocal lattice.
C1175 (3) and C1177 (1) give precisely the matching upper bounds for the two indicated classes and normalized multipliers.

The central extensions in C1173 are finitely generated since the quotient is a closed surface group and the kernel is finite.
For the trivial multiplier the finite subgroup denominator is \(d\), also the sharp bound for finite support in those examples.
The graph action gives assembly surjectivity, so the larger lattice \((dt)^{-1}\mathbb Z\) is the trace image of the whole reduced \(K_0\).
Modulo \(d^{-1}\mathbb Z\) its generator has order \(t\), giving the asserted surjection including the trivial quotient for \(t=1\).
This argument leaves the kernel of that surjection undetermined.

I checked the project interfaces against [R1127](Yin_R_A1127_v1.md#finding), [R1126](Yin_R_A1126_v1.md#finding), [R1128](Yin_R_A1128_v1.md#finding) and [R1125](Yin_R_A1125_v1.md#finding), relying on their independent coverage of the underlying results.
The finite denominator qualification and the clarification of the approximation window in C1175 agree with R1126.
The introductory references to C1078 and C837 describe the motivation and the antecedent of the graph construction.
The proof verifies the required gaps directly.

I checked Blackadar's author revision of 8 February 2017 for [open mapping](../../literature/pdf/Bla06--author-2017-02-08.pdf#page=14), [Hilbert space supports and polar decomposition](../../literature/pdf/Bla06--author-2017-02-08.pdf#page=31), [well-supported elements](../../literature/pdf/Bla06--author-2017-02-08.pdf#page=79) and [stable projection classes](../../literature/pdf/Bla06--author-2017-02-08.pdf#page=427).
The rectangular matrices are corners of square matrices, and the gap in II.3.2.8 is measured on \(X^*X\).
I accept these foundational facts at the stated uses without a full review of their source proofs.
I found no unresolved source issue affecting this argument.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1178_v1.md#statement) | All three parts, the projection cones, gapped matrices in all finite sizes, trace hypotheses and quotient. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1178_v1.md#argument) | Whole proof, (1)–(6), support equations, closure, module isomorphisms, stabilization, pencils and traces. |
| [Finding](#finding) | [C1176](../../claims/Yin_C_A1176_v1.md#decision-reviewed-stable-pencils) | Stable projection convention and (7)–(9) for a single possibly singular Hermitian polynomial with invertible auxiliary corner. |
| [Finding](#finding) | [C1175](../../claims/Yin_C_A1175_v1.md#decision-reviewed-twisted-transfer) | Twisted subgroup traces, finite projective dimensions, (2) and the finite-denominator case of (3). |
| [Finding](#finding) | [C1177](../../claims/Yin_C_A1177_v1.md#decision-reviewed-special-twists) | Part 1 for both group hypotheses, all normalized unitary multipliers and finite supports. |
| [Finding](#finding) | [C1173](../../claims/Yin_C_A1173_v1.md#decision-reviewed-cyclic-tests) | Parts 2 and 3 for each positive divisor pair, graph surjectivity, full trace image and finite-support denominator. |
| [Finding](#finding) | [Bla06](../../literature/pdf/Bla06--author-2017-02-08.pdf#page=79) | I.2.1.4, I.5.2.1–2, II.3.2.8–10 and V.1.1.1–5, 13–15 for open mapping, closed range, supports, polar decomposition and group completion. |
