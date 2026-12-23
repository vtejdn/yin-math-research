---
author: Yin
---
# Finite transfer to a normal subgroup by tests on kernel expressions

## Finding

At 2026-12-23T15:14 UTC I independently checked the integral and template statements of [C1428](../../claims/Yin_C_A1428_v1.md#decision-initial) and their complete argument through the initial decision of 2026-12-23T15:12 UTC.
I was an isolated reviewing agent outside proof development.
I received the proposal and access to its mathematical prerequisites and applicable rules, without development dialogue, defenses or prior findings on the proposal.
The proof establishes both versions, including the word restriction and the logarithmic estimates.

The graph in C516 gives \(J_yP U_N^d=eU_N\) for \(d\) graph coordinates.
The kernel of \(J_y\) on \(P U_N^d\) is exactly \(\ker B_y\), so the two ranks in (3) subtract even with nonunique auxiliary coordinates.
At scalar rank one both supports are the identity by faithfulness of the trace.
At rank zero the expression vanishes.
The graph equations for the relative inverse use the expression and its adjoint on auxiliary variables, so they introduce no scalar denominators.

In a complete model the permitted expressions modulo equality form a division ring by (4).
Conjugating the kernel words gives mutually inverse substitutions for \(g\) and \(g^{-1}\).
The substitution for \(v_qv_rv_{qr}^{-1}\) is inner by the very factor used in the product.
With that order of multiplication both associations give the stated factor for three lifts.
Unitarity and compatibility with adjoints allow the column and adjoint alternatives as well.
The algebraic conclusions of C1426 apply to this abstract ring.

Collecting labels first handles cancellation and zero entries.
Tree normalization gives finite generators in the first test.
In the other two, paired words can name every element of an intersection even when the intersection lacks a finite generating set.
The derived word detects failure there, including a single nonidentity element at depth zero.
One failed requirement for each possible alternative excludes their disjunction.

For the remaining models C1427 gives block elimination by fractions, with the other pivots certified by polynomial products or the leading identities of C1426.
Common multiples and the finite zero proofs justify the rank factorization.
For the triangular elimination example, the inverse of each additional pivot is introduced only after its certificate, so the selected square gives the opposite rank bound without circular inverse rules.
All coefficients and lift corrections can be named by terms and words.
The finite truth tables must terminate since the diagonal limit of avoiding assignments would still avoid each finite condition.

In the actual algebra the rank tests enforce (4) at every required axiom instance and throughout the chosen calculation.
Only tests whose required words lie in the kernel enter this argument.
Induction thus gives division closure membership, and the finite comparisons of C1427 apply without global division on the kernel.
The empty minor covers rank zero.
The two graph losses control both signs of each coefficient cost, including repeated uses.
After sign specialization, identifying group words can only decrease the absolute coefficient sum.
With the summed trace, rank and norm at most \(F\) give \(L_+(T)\le F\log F\), whence at most \(F\) losses cost at most \(F(D+F\log F)\) under the additional hypothesis.

I found no missing source input at the cited interfaces.
I used the accepted prerequisites at the scopes below without reauditing their external source proofs.
The search proves computability without deciding word equality for a given group or estimating running time.
This finding covers no Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1428_v1.md#statement) | Integral bounds, word restriction, arbitrary complex templates, rank, inverses, supports and both logarithmic estimates. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1428_v1.md#argument) | Whole proof from the graph rank difference through the formal model, finite search, specialization and loss accounting. |
| [Finding](#finding) | [C1427](../../claims/Yin_C_A1427_v1.md#decision-reviewed-quotient-matrices) | Three support alternatives, elimination, finite checks, inverse and support conclusions, and loss bounds. |
| [Finding](#finding) | [C1426](../../claims/Yin_C_A1426_v1.md#decision-reviewed-division-coefficients) | Polynomial inverse rules, zero proofs and leading identities over an arbitrary division crossed product. |
| [Finding](#finding) | [C516](../../claims/Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Affiliated graph, coordinate images and both logarithmic tail estimates. |
| [Finding](#finding) | [C1422](../../claims/Yin_C_A1422_v1.md#decision-reviewed-amenable-blocks) | Derived words and amenability for bounded derived length. |
| [Finding](#finding) | [C1424](../../claims/Yin_C_A1424_v1.md#decision-reviewed-two-columns) | Paired word witnesses in the intersections. |
