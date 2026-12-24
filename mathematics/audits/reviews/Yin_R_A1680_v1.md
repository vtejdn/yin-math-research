---
author: Yin
---

# Independent review of the six-position pencil with exactly two nonperiodic orbits

## Finding

At 2026-12-24T17:06 UTC I found that the full [C1720 proposal](../../claims/Yin_C_A1720_v1.md#decision-initial) follows from the stated embedding in [C1719](../../claims/Yin_C_A1719_v1.md#statement).
I treated that embedding, including its uniform words and finite presentation assertion, as a conditional input.
I reviewed for Yin in an isolated agent context with no role in proof development.
I received the fixed proposal through its initial decision, its mathematical prerequisites and applicable rules, without development dialogue, defenses or prior findings on C1720.

The prescribed heights distinguish \(g,h\), and the inverse cube relation gives both positive substitutions in the proof.
The suffix equations have a unit triangular auxiliary block whose inverse is a finite sum of powers of its strictly triangular part, with the appropriate signs.
Substitution prepends each letter on the left, so the Schur complement has the original multiplication order.
The extra two shears force both \(A_g,A_h\) to be nonzero even for the zero template on an empty marking supplemented by the identity.
No cancellation or equality test in the marked group is needed to choose the coefficients.

The five eliminated positions contribute \(10d\) identity coordinates and the return to position zero contributes \(Hh^3g^3=H\) before subtraction.
The upper right block is therefore \(A_0+A_g g+A_h h\), with all other blocks zero.
Column interchange followed by the auxiliary elimination gives \(d-s\) further identity coordinates and leaves \(B\) and \(0_d\).
Every operation and its inverse is polynomial in the group letters, with integral coefficients in the integral case.
Summing the coefficient norms bounds them independently of the group.

In order of action, an ordinary path has diagonal entries one within its endpoint block.
Loop terms cannot cancel these entries, since a single loop contributes \(E_j\) and two loops annihilate the path even across complete turns.
The ordinary windows give counts \(2,4,6\) at lengths one through three and six thereafter.
A visible run of four forces the loop at its first letter for \(g\) and at its last for \(h\), fixing the phase on both sides.
For \(k\ge4\) each choice of letter and run location gives a distinct word with a unique nonzero path.
This adds \(2(k-3)\) words, starting with the two constant words at length four.
Truncating the exceptional run to at most three letters gives an ordinary window.
Both kinds of paths extend along the cycle indefinitely, and reversing the action order preserves the counts and two-sided extension.
Thus \(a_k=b_k=2k\) in C1715, and (2) forces exactly two nonperiodic orbits.

There are at most \(6(1+2k)\) contributing paths over all words.
Since \(H^l=I+l(H-I)\), the sum of their Hilbert–Schmidt norms grows at most quadratically.
Its square bounds the sum of squared product norms in the trace of the iterated positive map at \(I\).
An ordinary path gives a lower bound of one for this trace.
Positivity bounds the iterate norm by twice that trace, and the trace is at most \(12d\) times the iterate norm.
These estimates give spectral radius one.

Right cosets preserve the input law for the identity-vector trace.
The invertible changes preserve rank, and the identity and zero summands contribute zero to the omitted-zero logarithm.
For a common bound \(D\ge1\) on the changes and their inverses, C1192 (3) bounds the integrated absolute difference of the rearranged logarithms by \(24d\log D\).
Their positive parts are integrable, so the negative parts diverge together or the finite integrals differ by at most this bound.
This also handles \(B=0\).

Passing to the support subgroup suffices for individual finiteness.
For a fixed template the same output coefficients and the same bound work throughout the marked groups.
For rank, zero padding preserves rank, nullity equals width minus rank, and finite presentation passes to the output by the conditional input.
The reverse implications follow by restriction.
The [one-orbit comparison](../../claims/Yin_C_A1718_v1.md#statement) concerns subexponential growth, and the \(d\)-dimensional zero summand excludes [injectivity](../../claims/Yin_C_A1713_v1.md#statement).

I checked the slope and integral estimates at their invoked scopes against their proofs and the coverage in [R1675](Yin_R_A1675_v1.md#finding) and [R1143](Yin_R_A1143_v1.md#finding).
I found no missing source for the remaining elementary steps.
The review excludes the proof and sources of C1719 and completion of either Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1720 statement](../../claims/Yin_C_A1720_v1.md#statement) | All assertions, including both equivalences, conditional on C1719. |
| [Finding](#finding) | [C1720 argument](../../claims/Yin_C_A1720_v1.md#argument) | Linearization, cycle elimination, word counts, extensions, spectral radius, rank, logarithm and uniformity. |
| [Finding](#finding) | [C1719 initial decision](../../claims/Yin_C_A1719_v1.md#decision-initial) | Assumed marked embedding, heights, inverse cubes, torsion-freeness and finite presentation. |
| [Finding](#finding) | [C1715 decision](../../claims/Yin_C_A1715_v1.md#decision-reviewed-orbit-count) | Two-sided language and slope alternatives in (2). |
| [Finding](#finding) | [C1192 decision](../../claims/Yin_C_A1192_v1.md#decision-reviewed-unit-intervals) | Estimate (3) for bounded invertible changes with kernels allowed in the input. |
| [Finding](#finding) | [A0006 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Torsion-free individual and fixed-template finiteness only. |
| [Finding](#finding) | [A0004 contract](../../tasks/Yin_T_A0004_v2.md#contract) | Equivalence of the rectangular kernel question and integer rank for the specified outputs. |
