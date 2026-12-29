---
author: Yin
---

# Uniform finiteness for two cyclic denominators with commuting powers

## Finding

At 2026-12-29T08:28 UTC I found the full statement and argument of [C2291 v1](../../claims/Yin_C_A2291_v1.md#statement) mathematically sound at the 08:26 UTC initial decision, Git blob `905615b924f60200debf9f12390b5374ef6d7fbd`.
I reviewed the proposal independently for Yin in an isolated agent context, with no role in proof development.
I read the fixed proposal through its initial decision and checked the four inputs below at their points of use, without proposer discussion, defenses or prior reviews.

The two products in (2) have the same left factor \((1-h^q)(1-g^p)\) after substitution, since the chosen powers commute.
Each difference is an affiliated unit by infinite order.
The common factor acts diagonally, so its cancellation works on a single entry even when distinct entries use different pairs.
The ray functions apply to \(X,Y\) and their finite translates, with at most \(M=B^2\) slot pairs per input entry.
No expansion of \(PQ\) is needed.

Two hits on \(\langle k\rangle x\) have index difference in the subgroup of integers \(a\) with \(g^a\in\langle k\rangle\).
For finite period \(r\) and \(w_1,w_2\in\langle g\rangle\langle k\rangle x\), the element \(w_1w_2^{-1}\) lies in the centralizer of \(g^r\).
Thus a second hit of that union along an \(h\)-orbit supplies a commuting positive power of \(h\), impossible for \(r<p_0\) even if the eligible list was empty.
Each replacement preserves commutation and uses a strictly smaller \(Y\)-period, so at most \(M\) replacements give \(p\le (2M)^M p_0\).
All other \(X\)-lines contribute at most \(1+p/p_0\) hits each, including infinite periods.
With the roles exchanged, two hits of one exceptional \(Y\)-union at distance from \(1\) through \(2Mp\) would allow another replacement.
Outside those unions each remaining line contributes at most once in \(q\) steps, also when its period equals \(q\).

The two intervals of \(g\)-indices starting at \(0,p\), each of length \(2M+1\), separately fit the spacing bound even for \(p=1\).
At most \(2M\) choices are lost, and both surviving endpoints stay outside the exceptional \(Y\)-unions under every \(h\)-shift.
Equation (4) costs at most \(2M\) terms per unit step.
In (2) the second endpoint at step \(l\) is \(g^{-p}h^{-lq}u=h^{-lq}g^{-p}u\), so each step again costs at most \(2M\).
At least one of the \(M+1\) distinct \(h^q\)-positions avoids every exceptional \(X\)-union, giving \(C'=C+4M^2+2M^2\).
The last \(M+1\) positions spaced by \(p\) have index diameter \(Mp\), so the reverse use of (2) gives \(M+2MC'\).

For each fixed orbit the rays meeting it twice have a common orientation by C2286, including after left translation.
The other rays remove only finitely many possible zero locations.
The chosen zero therefore witnesses absence of every summand for every slot assignment, independently of any cancellation at the original point.
Each candidate differs from the actual sum by an orbit constant by the corresponding unit-step equation, and that zero forces the constant to vanish.
Faithfulness now applies to (2) for the actual sums.
The signed expressions need only agree at the original point before imposing the equations.
Their bounded lengths in at most \(2B\) slots and the scalar variables leave finitely many rational equations and hence finitely many systems, regardless of the labels and powers.

On each component through the original point both polynomial numerators attain rank \(n\).
C128 and countable avoidance give simultaneous fullness on a dense subset.
For example the Schur system for \(P\) has blocks \((1-g)I_n,b,-I_n,0\) in row order, so its internal and whole matrices are full there, as are those for \(Q\).
C2222 applies to the balanced word \(PQP^{-1}Q^{-1}\) with identity automorphisms and fixed labels.
A dense subset with finitely many scalar values forces constancy on the irreducible component.
Taking constant values from all components of all systems preserves invariance under field automorphisms, which gives algebraicity without any invariance assumption on fullness.

Nontrivial cyclic intersection gives equal positive powers up to inversion.
For trivial intersection C2289 covers both stated alternatives for the generated subgroup with the same numerator convention.
The union of the finite sets precludes infinitely many distinct multipliers at fixed bounds.
The cited fixed inputs suffice at the inspected interfaces.
This finding accepts those inputs at their stated scopes and does not re-audit their full proofs, decide any specified multiplier or establish Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2291_v1.md#statement) | Uniform algebraic finiteness at fixed numerator and size bounds over countable discrete groups with commuting powers, and both alternatives for the generated subgroup. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2291_v1.md#argument) | Whole proof including entrywise choices, both estimates, orbit zeros, coefficient variation and the final union. |
| [Finding](#finding) | [C128](../../claims/Yin_C_A0128_v1.md#decision-rank-strata-at-fixed-support) | Generic full rank of the two polynomial numerators on each component through a full point. |
| [Finding](#finding) | [C2222](../../claims/Yin_C_A2222_v1.md#decision-reviewed-balanced-products) | Fixed Schur systems for the balanced word, countable avoidance and algebraicity of the finite invariant set. |
| [Finding](#finding) | [C2286](../../claims/Yin_C_A2286_v1.md#decision-reviewed-moving-denominators) | Faithfulness, left translation, common missing ends of orbits and the finite polynomial systems. |
| [Finding](#finding) | [C2289](../../claims/Yin_C_A2289_v1.md#decision-reviewed-disjoint-directions) | Trivial cyclic intersection with torsion-free or nonamenable generated subgroup. |
