---
author: Yin
---

# First occurrences of cyclic pole sequences and closure of the power spans

## Finding

At 2026-12-29T23:08 UTC I independently checked the full statement and argument of [C2477 v1](../../claims/Yin_C_A2477_v1.md#decision-initial) through its initial decision, Git blob `4156b004ab86619cc31024a5ffd4d3e29fd8dee8`.
I worked in a separate agent context with no role in developing the proof.
I read the fixed proposal and then its mathematical inputs at their cited scopes, without proposer discussions, defenses or prior findings on the proposal.
The argument establishes the stated conclusions.

**First occurrences.**
Multiplication verifies (7) in the indicated order, and inverting (8) puts \(M^{-1}\) on the left and \(L^{-1}\) on the right of \((D-W)^{-1}\).
On each nontrivial double coset malnormality identifies the two exponents with independent Laurent variables, so evaluation at \((\alpha,\beta)\) has exactly the required kernel.
On \(H\) the quotient is zero for distinct phases and one dimensional otherwise.
Thus \(L_iD+DM_i-W_i\) solves the coefficient equation, and reduction of the last column uses just left division with \(X(0)=0\).
These choices can all be made over the coefficient field before embedding it at a prime.

For fixed interior labels there is one product of scalar series in (10) per terminal coordinate.
A nonzero constant terminal entry makes the first coefficient the product of nonzero leading coefficients of the transitions and that entry.
A missing transition forbids the word.
Left translation can remove only a prefix, so any longer source for the same suffix would have strictly greater order.
At the minimum only \(F'(0)\) contributes and the outer \(z\) adds one.
This gives (3) first for fixed labels and then by minimizing independently over the labels at each step.
It includes singletons and loops, and the empty pole set gives only ordinary powers.
Since every finite walk occurs, cycles are exactly the obstruction to bounded levels.

**Spans and multipliers.**
Equation (11) gives scalar action of \(g\) on each new row modulo the preceding left module.
Conjugating the selectors by \(y\) separates the rows in \(Z^n\) there, and translating back recovers each row since the earlier module is already available.
Translates by representatives have disjoint support across distinct first cosets and phases, proving (4) without any independence assumption within a span.

At \(n=1+d_P(\alpha,\beta)\), no earlier left translate and no longer word at order \(n\) can supply that consecutive pair.
The expression for \(S\) gives (12) by commuting \(Q\) past \(P^{n-1}\), with \(S\) itself handling the first power.
For paired \(\alpha\), replacing \(P_\alpha\) by an element of \(R+RQ\) would therefore erase the nonzero part preserved by its selector.
For unpaired \(\beta\), deleting the final inverse of \(S\) in \(P^{n-1}S\) can leave only a prefix of an earlier list, even in a partial fraction reduction at the trivial coset.
A surviving inverse carries its original terminal row.
Taking a functional equal to one on the \(P\) row and zero on the other row at \(\beta\) thus gives \(u_\beta=\lambda^{n-1}u_\alpha\) on a nonzero interior coordinate.
Reversal scales both multipliers by the same factor and inverts \(\lambda\).
These comparisons require no arithmetic restriction after the lift.

**Closure and support.**
Persistence survives scalar extension by finite linear systems.
The projection \(\pi\) is contractive and preserves \(B_{n-1}^P\), so \(a_n\) equals the distance from \(p_n\) to the finite-dimensional space \(\pi B_{n-1}^P\).
This distance is positive because persistence excludes membership even in \(T_{n-1}\).
Right multiplication in (12) leaves only \(Kq_1\) as a possible extra direction after projection modulo the earlier space.
For \(p\mid t\), the quotient norm of the leading term eventually exceeds \(2\|Q\|a_n\).
The ultrametric inequality then forces the \(c_nq_1\) term to have the same quotient norm.
Dividing by \(c_n\) gives the stated bound tending to zero, with \(a_n\) canceled.
The closed span now contains \(q_1\) and is invariant under \(X\mapsto\pi(XQ)\) by (12) and boundedness.
The image of \(q_n\) differs from \(q_{n+1}\) by a linear combination of the first \(n\) rows for \(Q\), proving (6) by induction.

Continuity of each coordinate transfers nonvanishing to some row for \(P\), which by (10) suffices for occurrence with the same interior labels.
The argument gives no equality of first exponents across the two members.
A nonzero multiplier propagates along unpaired successors and cannot return on a cycle by (5).
Paired vertices terminate, and the inclusion transfers the exclusion of reachable cycles to \(Q\).
If all \(v_\alpha\) vanish, C2475 supplies the persistent starting phase with nonzero \(u_\alpha\).
Otherwise a nonzero \(v_\alpha\) suffices directly.
The resulting terminal vertex in the unpaired graph may still lead to a paired phase, giving the stated two-inverse bound.

**Inputs and limits.**
The fixed basis, product arrays, persistence statements and norm estimates apply at the scopes below.
I found no missing source for a substantive step of C2477.
I used the established inputs at those interfaces without a fresh audit of every antecedent proof.
This finding gives neither a finite test for absence of an edge nor a resolution of the remaining scaling cases or of A0006.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2477_v1.md#statement) | Both settings, exact first exponents with and without fixed labels, spans, transitions, closure, support and graph consequences. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2477_v1.md#argument) | Full series reduction, first coefficients, selector induction, comparison in both orders and closure at every denominator prime. |
| [Finding](#finding) | [C2303](../../claims/Yin_C_A2303_v1.md#decision-reviewed-separate-pole-sets) | Simple basis (5), two-sided normalization and the trivial and nontrivial double cosets. |
| [Finding](#finding) | [C2475](../../claims/Yin_C_A2475_v1.md#decision-reviewed-prime-power-comparison) | Formal lift, product rows and selectors, power identities, persistence and sharing, scalar extension and the weighted ultrametric norm. |
