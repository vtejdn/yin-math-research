---
author: Yin
---

# Uniform finite rank tests for complex coefficients

## Finding

At 2026-12-31T22:06 UTC an isolated agent for Yin independently checked the full statement and argument of C2827 v1, including the assertion for general expressions.
The reviewer had no part in developing the proof and received the mathematical texts identified below without earlier assessments, reviews or development discussion.
The argument establishes both assertions with the stated trace convention.
The result concerns ranks and leaves the logarithmic lower bounds in A0006 v2 undecided.

Dividing by any nonzero coefficient preserves range, and the finite union over choices of that coefficient covers all nonzero tuples.
The zero tuple has rank zero.
There are \(\binom{h_*+s}{s}=\binom{sb+1}{s}\) monomials, including just the constant for \(s=0\).
In particular \(h_*\ge1\) even for \(b=1\).

In the ordered quotient the image of \(1\) stays positive because every positive integer multiple of \(v\) is strictly smaller.
A matrix has quotient rank zero exactly when all its entries belong to the scalar rank ideal, by row and column selection in one direction and the sum bound in the other.
The sum bound in both directions then makes rank independent of representatives.
For a support idempotent \(E\), the row and column formed from \(E,I-E\) multiply to \(I\) and to \(\operatorname{diag}(E,I-E)\) in opposite orders, so these two products have equal rank.
Thus full square rank makes both supports the identity by faithfulness.
The constant test gives inverses within \(B\) since the relative inverse of a parameter-free representative is parameter-free.
Taking representatives for each coefficient separately extends the unit conclusion in \(V\) to each nonzero element of \(V_{h_*}\).

Multiplication by a common monomial preserves the lexicographic comparisons of exponents even when some evaluated monomials coincide.
The divisor count therefore gives the stated dimension estimate for the right \(B\)-spaces, and for \(h=sa\) it yields
\[
 (a+1)d_h-a d_{h+1}\ \ge\ \frac{h+1-as}{h+1}d_h>0 .
\]
The map \((p,q)\mapsto Up-wq\) is right \(B\)-linear.
In a nonzero kernel vector \(q\) cannot vanish, and \(q\) is invertible since \(h+1\le h_*\) for \(a<b\).
The Schur entry equals \((cq-lp)q^{-1}\) in this order, so a nonzero entry would enlarge the invertible block.
The cases \(a=0,b\) follow directly from the unit test in degree one and the rank bounds, respectively.

For each \(M\) the finite disjunction of comparisons is both open and closed in the space of sign tables.
On the closed set of allowed tables these increasing sets cover by the definition of the convex subspace, also when \(v=0\).
Compactness first bounds \(M\) uniformly and then excludes failure using finitely many requirements.
The syntax and forbidden patterns are enumerable, so searching pairs of stages and bounds by finite truth tables terminates without deciding any group equalities.
After enlarging \(M\) to cover the selected \(l\), a failure of \(lv<1\) gives \(Mv\ge1\), which covers every actual rank distance.

Coordinate inclusions tensor with identities of trace one and preserve the relative inverse equations.
The graph construction uses only the words in the expression, which can all be taken as kernel words for the trivial quotient.
In particular the graph of \(x=A^\dagger y\) is specified by \(A^*(Ax-y)=0\) and \(x=A^*w\) for an auxiliary \(w\), using the initial and final supports of \(A\).
Recursive substitution thus gives finite word matrices and an output selector, with conjugate parameters allowed for adjoints.
Zero padding preserves the summed rank.
The rank difference costs at most \(2\alpha\le1\) for every nonempty sublist, exactly the hypothesis of C2825 (3) with length \(J\).
Its estimate is simultaneous for all monomial values and gives \(MJ^2(2\alpha)^{1/J}\le 2MJ^2\alpha^{1/J}\), including \(\alpha=0\).
For the two polynomial matrices the independent coefficient bounds still hold on the prescribed parameter values.
Embedding into the larger power preserves both sets of ranks, and increasing \(J\) weakens the bound on \([0,1]\), so the constants add.

The cited input passages suffice for the uses checked here.
I treated them as given and found no further source requirement in this argument.
This review covers neither the underlying proofs of those inputs nor Task completion.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2827 statement](../../claims/Yin_C_A2827_v1.md#statement) | All quantifiers, test construction, bound and parameter extension. |
| [Finding](#finding) | [C2827 argument](../../claims/Yin_C_A2827_v1.md#argument) | Whole proof including the ordered quotient, elimination, effectivity and uniform constants. |
| [Finding](#finding) | [C2825 statement](../../claims/Yin_C_A2825_v1.md#statement) | Application of (3) to all sublists on the product. |
| [Finding](#finding) | [C779 elimination](../../claims/Yin_C_A0779_v1.md#eliminating-one-invertible-submatrix) | Dimension bound (6) and right linear elimination only. |
| [Finding](#finding) | [C1582 comparisons](../../claims/Yin_C_A1582_v1.md#tables-retaining-exact-comparisons) | Finite patterns for ring equations and ordered ranks. |
| [Finding](#finding) | [C1582 graph](../../claims/Yin_C_A1582_v1.md#replacing-the-terms-by-word-matrices) | Rank differences for scalar and matrix expressions. |
| [Finding](#finding) | [C1587 quotient](../../claims/Yin_C_A1587_v1.md#removing-linear-errors) | Convex subspace and rank ideal construction. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Comparison of scope only. |
