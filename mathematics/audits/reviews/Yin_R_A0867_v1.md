---
author: Yin
---

# Expansion and finite support kernels at a minimal fractional matrix

## Finding

At 2026-12-20T09:03 UTC I found the full [statement](../../claims/Yin_C_A0910_v1.md#statement) proved by the [argument](../../claims/Yin_C_A0910_v1.md#argument) in the revision registered [at 2026-12-20T08:57 UTC](../../claims/Yin_C_A0910_v1.md#decision-initial).
I was a separate agent outside proof development, conducting an initial independent review for Yin.
I received the fixed claim, the applicable rules, the specified dependencies and the Task scope, with no proposer discussion, defense or earlier review of this claim.
I checked the argument and its inputs before consulting the linked reviews of the dependencies.

### Minimality and the finite support subspace

In [C892](../../claims/Yin_C_A0892_v1.md#the-size-of-the-witness), writing the rank as \(h+\theta\) with \(0<\theta<1\), deletion of any column leaves integer rank \(h\).
Discarding columns of zero increment among all but the last preserves their closed span by faithfulness.
The retained \(h\) columns and the last therefore force the width to be \(h+1\) by minimality, and the adjoint forces the same height.
Both nullities are \(a=1-\theta\).
For a matrix \(D\) with \(n\) rows and fewer columns, boundedness gives the same closed output under \(B\) from \(\operatorname{im}D\) and its closure.
Thus \(\operatorname{rk}D-\operatorname{rk}(BD)\) is the intersection dimension with \(\ker B\), an integer in \([0,a]\), hence zero.
The adjoint case has the same hypotheses.

For every allowed \(Z\), its finite support solutions are stable under right translations.
Applying the selected columns to point masses gives those translates, so their closed span is the range closure of the column matrix.
A choice outside the span strictly enlarges its projection, by at most one unit of trace.
For the first \(j\le n-r\) choices the total matrix size is \(n+j<2n\), forcing each increment to be one.
At \(n-r\) the span would exhaust \(\ker Z\) by faithfulness, so the procedure terminates and yields exactly \(W\), including the possible empty selection.
By the preceding intersection test \(W\wedge P=0\).
The trace of the join is \(k+a\), since the projection of \(\operatorname{ran}P\) onto \(\operatorname{ran}(I-W)\) has zero kernel there and range dense in the complement of \(W\) in the join.
As \(ZP=0\), this gives \(k+a\le n-r\), hence \(k\le n-r-1\).
No orthogonality of \(W\) and \(P\) is needed.

Left convolution captures the entire output on \(SF\).
The finite kernel lies in the eigenspace of \(E_FWE_F\) at one, whose dimension is at most the ordinary trace by positivity.
Right translation makes the sum of the \(n\) diagonal entries at each site equal to \(\mathrm t(W)=k\).
This gives (2) for every finite nonempty \(F\) without any limiting process.

### Rows and outputs

The argument above used only full row rank and \(ZP=0\).
For \(Z=Y^*B\), the adjoint intersection test gives \(\operatorname{rk}(B^*Y)=r\), and \(BP=0\) gives the annihilation.
If \(ZX=0\), the translated columns of \(X\) yield \(l\le k\), proving (4).
At \(r=n-1\) one has \(W=0\).
Any scalar line containing the coefficients of \(Bx\), including the case \(Bx=0\), would give an annihilating \(Y^*\) with \(n-1\) orthonormal rows, forcing \(x=0\).
All steps apply to \(B^*\) as well.

For \(n\ge2\) every nonzero row or column of length \(n\) has positive rank by faithfulness and integer rank by \(n+1<2n\), hence rank one.
This covers every nonzero \(y\) in \(y^*B\) and gives the two-column assertion at \(n=2\).
For any nonzero row killing \(P\), the output dimension bound \(|SF|\) gives (3).
Proportional scalar coefficients would yield a constant kernel of rank \(n-1\).
A coefficient independent of the others would give a monomial pivot after a scalar basis change.
The remaining coordinates of the resulting solution matrix form an identity block, so its rank is \(n-1\) even after reversing the basis change.
Both cases violate \(k\le n-2\).
Thus at least three labels occur, and a triple spans a plane with no parallel pair.

### Three labels

For every choice of translating label, (3) excludes finite \(H\).
In the contracted graph a reduced relation, read in the order of application of left multiplications, gives a closed walk without successive reversals of the same edge instance.
An opposite traversal between the same two vertices using a different labelled edge is retained, even for an involution or two mutually inverse generators.
A shortest nonempty closed segment gives a cycle, possibly of length two.
At each distinct contracted vertex the two incidences either already meet or are joined by its unique matching edge, lifting the cycle without repeating an edge.
Only finitely many right translates can meet the first cycle.
Two disjoint copies and a connecting path therefore exist.
Taking all edges incident to their left vertices and those of the path adds only attached right vertices and edges.
Deleting one edge of each cycle leaves a connected graph, giving \(3|F|-2\ge |F|+|SF|-1\), contrary to (3).
This verifies freeness for every choice and the four-label consequence.

### Sources and limits

I found the source coverage adequate at the stated uses.
The minimality and dimension checks agree with [R849](Yin_R_A0849_v1.md#minimality-and-the-two-restrictions) and [R791](Yin_R_A0791_v1.md#dimension-and-approximation).
Only the summed traces and closed ranges in [C837](../../claims/Yin_C_A0837_v1.md#dimension-and-a-quantitative-two-scale-limit) enter here.
The [relative inverse convention](../literature/JZ19/Yin_U001.md#regular-closure-definitions) agrees with these supports.
The amenable comparison in [C418](../../claims/Yin_C_A0418_v1.md#group-ring-columns-and-fractions) concerns generation after closure under a finite nilpotence index, as checked in [R360](Yin_R_A0360_v1.md#fractions-and-nonamenability).
A finite scalar rank denominator suffices since [C399](../../claims/Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) bounds the length of the regular module by that denominator, bounding every nilpotence index by the same number.
The comparison supplies no premise of (1)–(4).

This is a necessary test for the canonical trace with \(n\ge2\).
It leaves scalar witnesses and the general denominator lattice outside its conclusions.
I made no completion assessment of [A0009](../../tasks/Yin_T_A0009_v1.md#contract), [A0004](../../tasks/Yin_T_A0004_v2.md#contract) or [A0005](../../tasks/Yin_T_A0005_v1.md#contract).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0910_v1.md#statement) | All hypotheses and conclusions (1)–(4), both adjoints, every row, output spans, size two and every translated triple. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0910_v1.md#argument) | Whole proof including strict codimension, finite compression, row elimination and the two disjoint cycles with labelled edges. |
| [Finding](#finding) | [C892](../../claims/Yin_C_A0892_v1.md#decision-reviewed-minimal-fractional-matrix) | Minimal size, both nullities and intersection with closed images of fewer columns. |
| [Finding](#finding) | [C837](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Tracial dimensions, kernel projections and closed range conventions. |
| [Finding](#finding) | [C418](../../claims/Yin_C_A0418_v1.md#group-ring-columns-and-fractions) | Scope of the amenable comparison only. |
