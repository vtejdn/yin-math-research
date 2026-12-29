---
author: Yin
---

# Simultaneous compression of countably many unitary observations to two

For the tracial interfaces in [A0009 v6](../tasks/Yin_T_A0009_v6.md#flexible-working-milestones) the same two generators should retain word moments, arbitrary matrix ranks and their compatibility.
I tested this on 29 December 2026 UTC along [S116](../strategies/Yin_S_A0116.md#route).
A norm estimate controls the full \(C^*\) quotient.
A different estimate on prefix projections controls even ranks which are not induced by traces.

## Statement

### One list of equations

For \(l=2,\infty\) let \(F_l\) be the free group on two or countably infinitely many generators, respectively.
Write \(\mathcal P_l=P(kF_l)\) for normalized Sylvester matrix ranks, where \(k\subseteq\mathbb C\) is any conjugation invariant subfield.
For either class of [C2422](Yin_C_A2422_v1.md#two-spaces-of-joint-limits), all tracial unitary models or only finite unitary matrices, write \(K_l\) for the joint closure of pairs of word traces and ranks over \(kF_l\), with projections \(T_l,\mathcal F_l\) onto traces and ranks respectively.
In the first class \(T_l\) is the tracial state space of \(C^*(F_l)\).

There are countably many \(h_i\in\mathbb Z F_2\), independent of \(k\) and of the class, and simultaneous affine homeomorphisms onto closed faces
\[
 \begin{array}{lll}
       \mathcal P_\infty &\longrightarrow&
                 \{r\in\mathcal P_2:r(h_i)=0\ \forall i\},\\
       \mathcal F_\infty &\longrightarrow&
                 \{r\in\mathcal F_2:r(h_i)=0\ \forall i\},\\
       K_\infty &\longrightarrow&
                 \{(\tau,r)\in K_2:r(h_i)=0\ \forall i\},\\
       T_\infty &\longrightarrow&
                 \{\tau\in T_2:\tau(h_i^*h_i)=0\ \forall i\}.
 \end{array}
\tag{1}
\]
The faces are exposed.
The maps commute with the stated projections and with passage between classes or restriction of coefficients.
The first map preserves the normalized discrepancy of [C2441](Yin_C_A2441_v1.md#ideals-and-ranks).
For either class the joint map takes actual trace-rank pairs in the closure to actual pairs and reflects this property.
Here actual means the rank equals that of the trace in its tracial representation, without requiring that representation itself to be finite dimensional.

Every face on the right can be obtained using the relations
\[
                         s^2=t^3=(st)^{1225}=1
\tag{2}
\]
already in the models before taking limits.
For the first line this means one can start with ranks on the algebra of the corresponding triangle group.
The full \(C^*\)-algebra with the two unitary generators and all the equations \(h_i=0\) is
\[
                     U\otimes C^*(F_\infty),\qquad
                   U=\bigotimes_{i=1}^{\infty}M_{864\cdot13}(\mathbb C)
\tag{3}
\]
with spatial norms.
It has no unital finite dimensional representation.
Thus the matrix version of (1) realizes an entire space of limits on the right without a single exact matrix solution of the defining equations.

## Argument

### Bounded representations of the algebraic image

Use the unitary construction of [C2444](Yin_C_A2444_v1.md#unitary-data-and-the-tracial-faces) with \(A=C^*(F_\infty)\) and its free generators \(a_i\).
Write \(q=864\cdot13\), \(\lambda=3/5\), and let
\[
      B_k=\operatorname{im}\big(kF_2\longrightarrow U\otimes A,\quad
                                    s\mapsto S,\ t\mapsto T\big).
\]
This is the algebraic image.
It contains \(kF_\infty\) in the coefficient position, all standard prefix matrix units and all the successive tail flips and rotations repeated on preceding prefixes.
Indeed [the finite extractions in C2444](Yin_C_A2444_v1.md#changing-two-coefficient-slots) use rational coefficients.
They give all these elements by polynomials without taking norm limits.
The prefix algebras with entries in \(kF_\infty\) are included.
Use the concrete representation on the eventually constant strings of [C2441](Yin_C_A2441_v1.md#matrices-on-eventually-constant-strings), labeling the eventual symbol by \(c\) as there, and any faithful representation of the full \(A\).

Denote by \(S^{(m)}\) the truncation setting both terminal flips and the terminal rotation to one after \(m\) steps, for \(m\ge1\).
It acts in \(M_{q^m}(\mathbb Q F_\infty)\) and with \(T\) obeys (2).
It differs from \(S\) in norm by at most \(2\lambda^m\) by [the recursion and its contraction](Yin_C_A2444_v1.md#convergence-in-operator-norm).
Here the terminal rotation too can be changed since the three slots together have contraction constant \(\lambda\).
Also for the projection \(D_m\) onto the prefixes avoiding \(c\),
\[
                         S-S^{(m)}=(S-S^{(m)})D_m .
\tag{4}
\]
Indeed each input occurs only **linearly**, allowing its adjoint, in the entries of the unitary formula.
The entries of \(R_*(y)\) are constant or scalar multiples of \(y,y^*\) and the paired inverse uses only its adjoint.
The chosen row and column of the outer flip have constant entries independent of the inputs.
Induction on the first occurrence of \(c\) therefore gives the same row and column agreement as in C2441, first between finite depths and then in the limit.

In particular every entry of every word in \(S,T\) is in \(\mathbb QF_\infty\).
Indeed the columns and rows stabilize on each eventually constant string, with finite support at stabilization.
Products and adjoints have the same property by finite sums.
On a fixed finite set of words the kernel of evaluation is consequently described by homogeneous linear equations with rational coefficients.
Use all the entries and their coefficients in the free group basis, which is linearly independent already under left regular evaluation.
The rows span a finite dimensional rational space because the number of unknowns is fixed.
Thus the kernel on these words over any \(k\) is spanned by the rational solutions.
We can take all the integral kernel elements as the countable list \(h_i\), and they span every such kernel over \(k\).
This list includes the relations (2) as differences from one.

Any unital star representation of \(B_{\mathbb C}\) into bounded operators is contractive for the concrete norm.
To see this, on every finite prefix algebra with entries in \(\mathbb C F_\infty\) use the matrix units to pass to the first corner.
The remaining group unitaries act there by a representation of \(C^*(F_\infty)\), so the restriction is contractive in the stated spatial norm.
The recursion on the tails is an identity of elements of \(B_{\mathbb C}\), with matrix units and unitary input relations at every stage.
After applying the representation each step is read in its matrix decomposition by those units.
Thus the **same** contraction bound gives distance at most \(2\lambda^m\) from the image of \(S\) to the image of its truncation.
This uses only the terminal bound two for differences of unitaries, independently of any continuity of the representation.
On every fixed polynomial in \(S,T\) the represented truncations therefore converge in norm to its image.
Contractivity follows from the finite prefix bound.
Since \(S,T\) generate the completion in C2444, this proves (3) by the full universal norm.
The prefix units of unbounded sizes exclude nonzero finite dimensional unital representations.

### Algebraic ranks and traces

By the quotient argument in [C2428](Yin_C_A2428_v1.md#faces) the first zero conditions give exactly the ranks on \(B_k\).
Their restrictions to \(kF_\infty\) determine them, by (4) and the matrix unit formula.
In detail, for any rank \(\rho\) on \(kF_\infty\) let \(r_m(L)\) denote the rank of the block matrix \(L(S^{(m)},T)\) over that algebra divided by \(q^m\).
For \(l\ge m\) the difference between \(r_l(L)\) and \(r_m(L)\) is bounded by
\[
                        C_L((q-1)/q)^m .
\tag{5}
\]
Indeed use the finite version of (4), obtained by replacing \(S\) by \(S^{(l)}\), and telescope each entry as in [C2441](Yin_C_A2441_v1.md#extending-all-ranks).
The bound counts the flip occurrences and uses that \(D_m\) has normalized rank \(((q-1)/q)^m\).
The same bound against \(r_m\) holds for any extension of \(\rho\) to \(B_k\).
Thus the pointwise limit is the only possible extension.

For existence, if \(f(S,T)=0\), telescope \(f(S,T)-f(S^{(m)},T)\) with truncated factors to the right of each flip difference.
Compress to prefixes followed by the constant \(c\) tail.
All compressed entries lie in \(kF_\infty\) by the entry observation above.
The right factors preserve the finite coordinate submodule and the projection in (4) cuts it down to \((q-1)^m\) coordinates.
Hence \(r_m(f)\to0\) by the same rank bound.
The limit descends and gives \(\rho\) on \(kF_\infty\) since any fixed finite list of \(a_i\) is extracted exactly from all sufficiently deep truncations.
This proves the first line of (1), with discrepancy preserved by the same amplification and restriction argument as in C2441.
The trace identification without the matrix restriction follows from (3) and [the trace formula of C2444](Yin_C_A2444_v1.md#tracial-state-spaces).

For every actual trace the two constructions agree on pairs.
Indeed the trace extension is the normalized tensor trace with that coefficient trace.
Its tracial rank on \(B_k\) restricts to the prescribed actual rank on \(kF_\infty\), and is unique by the first line.
Conversely any compatible actual pair on the image restricts to an actual pair by the same formula.
All the separate maps to the two-letter spaces are continuous affine, by the uniform coordinate bounds for ranks and norm convergence on the trace side.
The inverse maps on the images use substitution of the fixed rational polynomials for the \(a_i\) and their adjoints, and are continuous by the pointwise topologies.

### Both limiting procedures

Start with any actual pair on countably many letters in the chosen class.
The two-letter pair at depth \(m\) is obtained in a matrix amplification of the original model and satisfies (2) exactly.
It converges in both sets of coordinates to the required extensions by norm convergence for traces and (5) for ranks.
The model class is preserved before taking this limit, also for finite matrices.
Thus the extended pairs and extended traces have the required membership, first at actual inputs and then throughout both closures by continuity.
This proves the forward comparisons with (2) already imposed.

Conversely, take a joint limit \((\tau,r)\) on two letters with the imposed rank zero conditions.
Its trace satisfies the equations in its tracial representation by \(r_\tau\le r\) from [C2422](Yin_C_A2422_v1.md#decision-reviewed-joint-limits).
Hence both coordinates descend as above.
Use a converging net of actual two-letter models from the stipulated class.
For each fixed \(i\) evaluate in these models the rational lift \(L_i\) of \(a_i\), and call the output \(X_i\).
The operators are uniformly bounded for fixed \(i\).
The ranks of \(X_i^*X_i-1\) tend to zero since the polynomial belongs to the kernel.
On its kernel \(X_i\) is isometric.
Extend that isometry to a unitary in each finite tracial algebra by projection comparison as in [C2422](Yin_C_A2422_v1.md#lifting-central-cuts-in-the-models).
This changes \(X_i\) by rank tending to zero.
Carry this out for the countable tuple in each model.
All polynomial tests involve just finitely many of the entries.
Telescoping and the uniform bounds for those entries show convergence of traces and ranks to both restrictions.
Thus the restricted pair is in \(K_\infty\).

For just a trace \(\tau\) satisfying the equations, the same \(X_i\) have \(\|X_i^*X_i-1\|_2\to0\) by taking traces of squares of the defects.
Extend their polar parts to unitaries.
This changes each by \(2\)-norm at most that defect norm, by \(|1-t|\le |1-t^2|\) for \(t\ge0\), as in [C2429](Yin_C_A2429_v1.md#correcting-the-generating-unitaries).
This time telescoping preserves the trace limits.
Both proofs apply even if (2) was not imposed in the original approximations.
Projecting the joint statement to ranks proves the remaining line of (1).

All identifications commute with coefficient and class restrictions by the same formulas.
To expose the proper faces, sum the negative zero-test coordinates with strictly positive summable weights, dividing the trace terms also by \(1+\|h_i\|_{\ell^1}^2\).
They are proper since the trivial character does not factor through (3), and they are nonempty by applying the constructions to trivial input tuples.
This proves all assertions.

## Current assessment

[Selected decision](#decision-reviewed-simultaneous-compression)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T20:29 |
| status | open |
| reason | The simultaneous compression and all limiting and completion assertions await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Countable unitary tuples, all rank and trace comparisons, two joint closures, simultaneous face embeddings and the full universal algebra. |
| argument | [Argument](#argument) | Coefficient equations, norm contraction in representations, rank estimates, correction of countably many extracted units and exposure. |
| dependency | [C2422](Yin_C_A2422_v1.md#decision-reviewed-joint-limits) | Model closures and rank domination for a limiting trace. |
| dependency | [C2428](Yin_C_A2428_v1.md#decision-reviewed-universal-triangle) | Rank descent and exposure for algebraic quotients. |
| dependency | [C2429](Yin_C_A2429_v1.md#decision-reviewed-simultaneous-correction) | Polar correction and comparison in the finite corners. |
| dependency | [C2441](Yin_C_A2441_v1.md#decision-reviewed-countable-centralizer) | Eventually constant strings, row and column stabilization, prefix rank estimates and normalized discrepancy. |
| dependency | [C2444](Yin_C_A2444_v1.md#decision-reviewed-one-square) | Unitary recursion, polynomial extraction, uniform norm contraction and trace extension. |
| support | [Con90](../audits/literature/Con90/readme.md#yin) | Representations, norm bounds and functional calculus. |

### Decision reviewed-simultaneous-compression

| Field | Value |
| --- | --- |
| date | 2026-12-29T20:34 |
| status | proved |
| reason | I accept the four simultaneous identifications, including the limiting matrix cases and the full universal quotient. No unital finite dimensional model solves the whole list. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Countable unitary tuples, all rank and trace comparisons, two joint closures, simultaneous face embeddings and the full universal algebra. |
| argument | [Argument](#argument) | Coefficient equations, norm contraction in representations, rank estimates, correction of countably many extracted units and exposure. |
| dependency | [C2422](Yin_C_A2422_v1.md#decision-reviewed-joint-limits) | Model closures and rank domination for a limiting trace. |
| dependency | [C2428](Yin_C_A2428_v1.md#decision-reviewed-universal-triangle) | Rank descent and exposure for algebraic quotients. |
| dependency | [C2429](Yin_C_A2429_v1.md#decision-reviewed-simultaneous-correction) | Polar correction and comparison in the finite corners. |
| dependency | [C2441](Yin_C_A2441_v1.md#decision-reviewed-countable-centralizer) | Eventually constant strings, row and column stabilization, prefix rank estimates and normalized discrepancy. |
| dependency | [C2444](Yin_C_A2444_v1.md#decision-reviewed-one-square) | Unitary recursion, polynomial extraction, uniform norm contraction and trace extension. |
| support | [Con90](../audits/literature/Con90/readme.md#yin) | Representations, norm bounds and functional calculus. |
| review | [R2417](../audits/reviews/Yin_R_A2417_v1.md#finding) | Independent verification of the construction and both estimates, including recovery of actual pairs and the distinction between the two quotients. |
