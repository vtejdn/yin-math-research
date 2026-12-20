---
author: Yin
---

# Extending representations and derivations through relative inverses

## Finding

At 2026-12-20T10:18 UTC an isolated Codex reviewer for Yin checked the full [statement](../../claims/Yin_C_A0922_v1.md#statement) and [argument](../../claims/Yin_C_A0922_v1.md#argument) of C922 v1 as registered in the [open decision](../../claims/Yin_C_A0922_v1.md#decision-initial) of 2026-12-20T10:15 UTC.
The reviewer had no part in proof development and received no proposer discussion, defense or earlier verdict on this claim.
The reviewer formed the initial finding from the fixed argument, its mathematical inputs and the assigned scope, then checked the applicable portions of [R791](Yin_R_A0791_v1.md#finding) and [R172 v2](Yin_R_A0172_v2.md#whole-finding) for the two earlier graph constructions.

**Conclusion.**
The argument establishes the representation theorem and the equivalences for derivations, including uniqueness in both assertions.
No mathematical gap remains in this scope.
The result assumes equality of all original matrix ranks and characterizes extension of a given derivation.
It supplies neither an integrality conclusion for group rings nor a completion assessment of the spectral or strong Atiyah Tasks.

### Transfer of the graphs

For a system with \(a\) visible and \(b\) auxiliary coordinates, the full kernel has dimension \(a+b-\operatorname{rk}B\).
The kernel of coordinate selection on it has dimension \(b-\operatorname{rk}B_w\).
Indeed the full kernel projection is \(P=I-B^\dagger B\), so for coordinate selection \(L\) the image is the range of \((LP)(LP)^\dagger\).
The initial support of \(LP\) is the complement in \(P\) of the kernel of this restriction.
Equality of the two support traces proves (5) with summed diagonal traces, also for the reduced matrix \(f(B)\) with unbounded entries.
All these images are exact on affiliated columns, even when the corresponding Hilbert image fails to be closed.

The intersection uses two independent lists of witnesses for the same visible column.
Its projection is dominated by each of the two original projections, so equality of their respective dimensions detects inclusion by faithfulness.
The tests for full input, zero output at zero input, and equality of presentations therefore transfer.
Right linearity on all free input columns gives a matrix, and projection to the output transfers rank.
The equations for sums, products and blocks give the corresponding operations on these graphs.

In the source, \(y\in\operatorname{im}B^*\) puts \(y\) on the initial support and \(B^*(By-v)=0\) gives \(By=BB^\dagger v\).
These conditions are equivalent to \(y=B^\dagger v\), including for \(B=0\).
The simultaneous graph construction for \(B\) and its adjoint transfers the two equations with \(F(B^*)\) in (1).
It never takes an adjoint of a transferred coefficient to represent the source adjoint.
In the similarity example the image of the projection has off-diagonal entries \(1\) and \(1/4\).
The idempotent equals its transported inverse, whereas its square fails the self-adjointness required for the product with its target relative inverse.

For affiliated columns the orthogonal column remainders in C837 still generate the original right module, and each range projection uses only the column, its adjoint and a scalar relative inverse.
Thus \(HH^\dagger=HK\) with \(K\) over the given star-regular ring and \(H^\dagger H\) in the same ring by applying the construction to \(H^*\).
Multiplication by \(H^\dagger\) gives \(H^\dagger=(H^\dagger H)K\).
In the graph system the existence of solutions at every input gives \(EE^\dagger D=D\), so \(-E^\dagger D\) supplies output and witnesses over the stated target closure.
The same reasoning over \(R\) supplies source solutions at the standard basis columns.
Their images under any extension must have the unique target outputs, which forces the extension entrywise without assuming it preserves ranks or adjoints.

### The kernel condition and the square-zero extension

Put \(Q=I-CC^\dagger\) and \(P=I-C^\dagger C\) for \(C=f(B)\).
In the differentiated product \(BB^\dagger B\), the first term vanishes on the right by \(CP=0\), the last on the left by \(QC=0\), and the middle term on both sides.
This proves necessity without identifying \(F(B^\dagger)\) with \(C^\dagger\).
For \(Cv=0\) one has \(Pv=v\), so (2) gives \(C(-C^\dagger\partial(B)v)=-\partial(B)v\).
Conversely the equations for the columns of \(P\) give (2) upon left multiplication by \(Q\).

The Leibniz rule gives \(\partial(1)=0\), hence every scalar coordinate equation lifts unchanged.
A full reduced solution \(u\) lifts by (3), including all witnesses.
If its visible part is zero, append the rows \(L\) selecting that part to the original system.
The lifted correction \(z\) then satisfies \(Lz=0\) because \(\partial(L)=0\).
Subtracting this lift from any solution with the same full reduction gives a pure \(X\)-solution with exactly the original visible \(X\)-coordinates.
Conversely each pure \(X\)-solution works over \(S\) since the ideal squares to zero.

For a reduced system with \(h\) variables the kernel on \(X^h\) equals \(PX^h\) by \(CP=0\) and \(Px=x\) whenever \(Cx=0\).
Writing \(D=LP\), the equalities \(p=DD^\dagger\) and \(pD=D\) give \(DX^h=pX^a\) for any unital bimodule.
Thus two presentations of the same reduced relation and their intersection have the same pure \(X\)-part.
Surjectivity of reduction for the intersection allows subtraction of a common lift, proving equality over \(S\).
No dimension argument over \(S\) or exactness assumption on \(X\) is needed.

For a graph the same image calculation with the column \(\binom{I}{Y}\) gives the pure \(X\)-graph.
It allows arbitrary correction of the lifted input and forces zero output at zero input.
The lifted right \(S\)-linear graphs therefore yield matrices whose operations agree by equality of presentations.
The second component is a derivation by the multiplication in \(S\), and the same source witnesses at the standard columns force uniqueness over \(S\).

For \(X=V\) the second output of the triangular block ranges over \(\operatorname{im}C\).
At second output zero, the first ranges over \(\operatorname{im}C+\operatorname{im}(\partial(B)P)\).
Restriction of \(Q\) to this sum has kernel \(\operatorname{im}C\) and image \(\operatorname{im}(Q\partial(B)P)\).
Two applications of dimension additivity give total rank \(2\operatorname{rk}_N C+\operatorname{rk}_N(Q\partial(B)P)\), proving (4) by faithfulness.

### Source coverage

The [JZ19 source audit](../literature/JZ19/Yin_U001.md#regular-closure-definitions) and the edition checks in R791 identify Propositions 3.2 and 3.4 on pp. 477–479 for the relative inverse and iteration of star-regular closure.
The affiliated algebras have the required proper involution and support inverses by polar decomposition.
[Corollary 6.2 and Theorem 6.3](../literature/JZ19/Yin_U001.md#epic-rank-linearization) on pp. 492–493 apply for star maps to the closures generated by the marked images with faithful ranks.
They serve as comparison only for that case.
The non-star transfer and the square-zero argument were checked directly.
The named inputs are adequately identified for these uses.
This review reused the recorded source inspection and did not re-audit the article or the analytic foundations of the affiliated algebra.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0922_v1.md#statement) | All matrix sizes, possibly non-star representation, actual closure and (1), arbitrary unital bimodule, (2)–(4) and both uniqueness assertions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0922_v1.md#argument) | Whole argument including (5), unbounded systems, similarity example, constrained witnesses, intersections, lifted graphs and triangular rank. |
| [Finding](#finding) | [C837 v1](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Support inverses, rectangular matrix closure, graph induction, coordinate operations and dimension on affiliated columns. |
| [Finding](#finding) | [C158 v2](../../claims/Yin_C_A0158_v2.md#coordinate-projections-of-finite-systems) | Relative inverse equations with an auxiliary column and simultaneous encoding of expressions and adjoints. |
| [Finding](#finding) | [JZ19 U001](../literature/JZ19/Yin_U001.md#regular-closure-definitions) | Regularity, support projections, relative inverses and generation of the closure. |
| [Finding](#finding) | [JZ19 U001](../literature/JZ19/Yin_U001.md#epic-rank-linearization) | Comparison for the star-preserving special case only. |
