---
author: Yin
---

# Finite coefficient tests for free crossed products at all logarithmic depths

We determine a matrix rank in a free crossed product by finitely many ranks in the coefficient algebra, provided certain positive rank differences there are bounded below.
The same list, enlarged effectively, bounds the integral of the negative logarithm on all positive singular values.
The hypothesis is local to the list even when the coefficient algebra has no common rank denominator.
Neither operator norms nor the logarithms of large singular values enter the bound.

I developed this result on 24 December 2026 UTC for Yin under [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [A0004](../tasks/Yin_T_A0004_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
It applies [C1576](Yin_C_A1576_v1.md#statement) after the [two-input construction of C1345 v2](Yin_C_A1345_v2.md#passing-from-paths-to-the-stack).
We compare the positive spectra under the graph construction itself.

## Statement

Let \(\mathcal M\) be a von Neumann algebra with a faithful normal tracial state, inside another with the same trace on \(\mathcal M\).
Take unitaries \(U_1,\ldots,U_l\) normalizing \(\mathcal M\), with
\[
             \tau(xU_w)=0\qquad (x\in\mathcal M,\ 1\ne w\in F_l),
\]
where \(U_w\) is the corresponding product with inverses allowed.
Write \(\alpha_w(x)=U_w x U_w^*\).
Use sums of the trace on matrix diagonals, ranks of range projections, and [the clipped integral \(J_u\) of C1576](Yin_C_A1576_v1.md#statement), including \(J_\infty=L_-\).
All tuples in what follows are finite.

Fix a rectangular matrix \(X\) given by noncommutative integral star polynomials in the \(U_i\) and a tuple \(x\) of bounded elements of \(\mathcal M\).
Fix a positive rational \(\delta\).
An algorithm on the formal matrix and \(\delta\) returns a positive integer \(C\) and a finite list \(\mathcal T\) of matrices with entries
\[
                 0,\quad\pm1,\quad
                 \pm\alpha_w(x_j),\quad\pm\alpha_w(x_j)^*            \tag{1}
\]
together with some pairs \((D,B)\) from this list, \(B\) obtained by adjoining rows to \(D\).
Assume just the tests
\[
            \operatorname{rk}B-\operatorname{rk}D
                      \ \in\ \{0\}\cup[\delta,\infty)                \tag{2}
\]
on those pairs.
Then the following hold.

1. The nullity of \(X\) is the maximum of a computable finite list of integer affine functions of the ranks of the tests in \(\mathcal T\).
   In particular if all test ranks lie in \(d^{-1}\mathbb Z\) and \(\delta=1/d\) for a positive integer \(d\), (2) holds and the rank of \(X\) is in the same group.
2. Simultaneously for all \(0\le u\le\infty\),
\[
                 J_u(X)\le C\left(1+\sum_{T\in\mathcal T}J_u(T)\right).
                                                                      \tag{3}
\]

All variables, the trace preserving action and the algebras can vary after the list is fixed.
There is no gap or determinant hypothesis on coefficient matrices outside the list.
The list depends on the words in the free generators, including the number of their occurrences.

## Argument

### Passing to a stack without increasing small singular values of the original matrix

We can suppose the input size is positive.
Expand the matrix entrywise into signed words, absorbing inverses of \(U_i\) by using the reversed orientations.
For each occurrence of a crossing use two new input coordinates as in [C1345 v2](Yin_C_A1345_v2.md#passing-from-paths-to-the-stack).
More explicitly, on a private input \(\xi\), evaluate a word
\(b_0 V_1 b_1\cdots V_h b_h\)
with \(V_j=U_i^{\pm1}\) and \(b_j\) coefficient words, by
\[
         y_h=b_h\xi,\qquad z_j=V_j y_j,\qquad
                   y_j=b_j z_{j+1}\quad (j<h).
\]
Use the output \(b_0 z_1\) if \(h>0\), and \(b_0\xi\) otherwise.
Sum as prescribed at the original output rows.
Take the output and all coefficient equations as \(Y_1\), and the crossing equations as \(Y_2\).
Put \(Z=(Y_1;Y_2)\).
On a reverse crossing write the equation as \(y_j-U_i z_j=0\) instead of \(z_j-U_i^*y_j=0\), which is a unitary output change.

For a fixed evaluation the graph embedding \(L\) assigning all auxiliary coordinates to the private inputs is bounded, \(L^*L\ge I\), and \(\|ZL\xi\|=\|X\xi\|\).
Every solution of the auxiliary equations lies in this graph, by the evaluation order.
In particular \(\ker Z=L(\ker X)\), with the same dimension by polar decomposition.
The image under \(L\) of the spectral subspace of \(|X|\) in \([0,t]\) is closed, has the same dimension as its source and satisfies \(\|Z\zeta\|\le t\|\zeta\|\).
It cannot meet the spectral subspace of \(|Z|\) in \((t,\infty)\) nontrivially.
Thus by the dimension formula and subtraction of the equal kernels,
\[
                 \mu_{|X|}((0,t])\le\mu_{|Z|}((0,t]).
\]
Integrating over \(t=e^{-v}\) with \(0<v<u\) gives \(J_u(X)\le J_u(Z)\).
No bounds on the graph embedding are used across evaluations.

### Free algebras and their shared projections

Write \(n\) for the total input size of \(Z\).
Use one private block and two blocks for each generator in use.
For \(U_i\) place in the first block the targets and in the second the sources of all the equations written in the forward direction, so the rows are differences after the transport \(D_i=\operatorname{diag}(I,U_i I)\).
Use the following algebras in the matrix algebra on these inputs.

* The first is \(M_n(\mathcal M)\).
* The second is the direct sum of the full private matrix algebra over \(\mathcal M\) and the algebras \(D_i^* M_{n_i}(\mathcal M)D_i\) on the pairs of total sizes \(n_i\).
* The base consists of the individual matrix blocks over \(\mathcal M\), separating both ends of each pair and including the full private block.

The two Grams belong to their respective algebras.
These algebras are free over the base, by the following direct [incidence calculation](Yin_C_A1287_v1.md#algebras-on-the-inputs).
A centered first factor has zero diagonal blocks, and a centered second factor only moves between opposite ends of some pair, with the corresponding generator or inverse and coefficients in \(\mathcal M\).
In an alternating centered product involving such moves, two successive generator steps cannot be inverses, since the intervening centered first factor has zero block on the shared end that would be required.
Thus every term in every base block has a nonempty reduced word after moving the coefficients past the unitaries.
Its expectation vanishes by the trace assumption.
A single centered first factor also has zero expectation, proving freeness.
Block sign changes, with one independent sign per individual block, act by conjugation on both algebras.
Their fixed algebras coincide with the base.

Use all projections of the two algebras as \(L_1,L_2\) in C1576.
The fixed projections are precisely the projections of the base.
This also covers the case of no crossings, where the second measurement is zero.
It remains to implement the finitely many tests and terms of C1576 inside \(\mathcal M\).

### Expressions for coefficient subspaces

Represent projections of the second algebra with the transports removed, taking the direct sum on the same input coordinates.
All calculations of ranks and singular values inside either algebra then take place over \(\mathcal M\) with the original trace.
In those representations the initial kernels are given by coefficient matrices, using the identity and the differences on pairs for the crossing system, with zero columns on the private inputs.
For a bounded matrix \(Y\) its kernel projection is \(I-Y^\dagger Y\), with the actual affiliated relative inverse.
The join of projections \(P,Q\) is the range projection of \([P,Q]\), computed by multiplying the row by its relative inverse on the right.
Take complements for the meet.
Conjugation by signs commutes with the transports.
For transfers, the fixed projection is block diagonal, so going from the first to the second representation applies \(\alpha_i\) on the second block of each pair, with the other blocks unchanged.
The reverse uses \(\alpha_i^{-1}\).
These automorphisms commute with relative inversion, by the defining equations.

It follows that each projection term is given in its representation by a finite expression in the elements (1) using arithmetic, adjoints and entries of matrix relative inverses.
The same is true of the rows of two projections required for \(J_u\), using a unitary on the output and the repeated inverse unitary on the inputs when changing representation.
For each first-list pair \(P,Q\) in C1575 use the projection \(Q-(P\wedge Q)\) as an additional expression.
A gap on its nonzero rank suffices for the required implication when \(P\le Q\).
For (1) of C1576 include all projection terms used in the maximum.

### Tests without relative inverses

We detail the required [graph construction of C516](Yin_C_A0516_v1.md#a-single-graph-for-both-tails) to make the coefficient and rank scopes explicit.
For any of these expressions \(R\), take a finite system \(D\) with distinguished disjoint input and output blocks and possibly nonunique auxiliary coordinates.
On columns over the actual affiliated ring its projected kernel is the graph of \(R\).
For a matrix \(A\), the equations for \(y=A^\dagger v\) are
\[
                        y=A^*w,\qquad A^*(Ay-v)=0.
\]
The first puts \(y\) on the initial support, the second prescribes its image on the range support, by the [relative inverse equations](../audits/literature/JZ19/Yin_U001.md#regular-closure-definitions).
Use graph composition and sums for products and additions, treating adjoints simultaneously, also using \((A^\dagger)^*=(A^*)^\dagger\).
Each individual use of a variable can have its own copy equated to that variable.
Separate outputs, copies and intermediate sums therefore give entries only of type (1), even for a repeated scalar summand.
Let \(J\) select the output coordinates, \(B=(D;J)\), and \(P_0=\pi_{\ker D}\).
Then
\[
                     \operatorname{rk}R=\operatorname{rk}(JP_0)
                                  =\operatorname{rk}B-\operatorname{rk}D.       \tag{4}
\]
Indeed the affiliated image of \(JP_0\) is the output image of the graph and its kernel within \(P_0\) is exactly the kernel of \(B\).
Use the same construction for the gap projections and for all terms in the maximum.
Equation (4) gives the tests (2) and the desired integer affine formulas.

For the bounded rows \(R\) of additions on the second list of C1575, let \(J_0\) select both input and output.
The left support of \(J_0P_0\) is the graph projection of \(R\).
Since \(J_0\) is contractive, \(J_0P_0J_0^*\) is dominated by that projection.
The output block gives
\[
                JP_0J^*\le R(I+R^*R)^{-1}R^*\le RR^*
\]
with equal supports by the graph image.
Hence the positive singular counts up to \(t\) for \(R\) are at most those for \(JP_0\), by spectral order on the common support.
On \(P_0\) the matrix \(B\) acts as \(J\) with zero first component and contains its full kernel in that domain.
The spectral subspace comparison used for \(L\) above now gives the same upper bound by the counts for \(B\), after subtracting the equal kernels within that domain.
This proves \(J_u(R)\le J_u(B)\) at every depth.
These arguments of C516 use only the finite trace and the actual affiliated ring.

Finally \(Y_1\) itself is a coefficient expression, so the same bounded matrix comparison applies to it, and \(Y_2\) has every positive singular value \(\sqrt2\).
Use the union of the constructed tests in (3), increasing the integer constant of C1576 by a computable factor if repetitions are removed.
This proves both conclusions.

## Current assessment

[Selected decision](#decision-reviewed-free-coefficient-tests)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T04:41 |
| status | open |
| reason | The descent and the comparison at every logarithmic depth await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Finite coefficient tests (1)–(2), integer affine description of nullity and uniform estimate (3). |
| argument | [Argument](#argument) | Graph norm comparison, free algebras and fixed parts, projection terms and conversion to ordinary coefficient matrices. |
| dependency | [C1576](Yin_C_A1576_v1.md#decision-initial) | Free stack formula and estimate with two algebras and finite sign groups. |
| dependency | [C1575](Yin_C_A1575_v1.md#decision-reviewed-finite-filtrations) | Syntax of projection terms and the two finite lists. |
| dependency | [C1345 v2](Yin_C_A1345_v2.md#passing-from-paths-to-the-stack) | Two inputs for every crossing, here compared by the graph embedding. |
| dependency | [C1287](Yin_C_A1287_v1.md#algebras-on-the-inputs) | Centered incidence calculation adapted to the full private block. |
| dependency | [C516](Yin_C_A0516_v1.md#a-single-graph-for-both-tails) | Finite graph equations and output comparison, detailed here over the coefficient algebra. |
| dependency | [JZ19 U1](../audits/literature/JZ19/Yin_U001.md#regular-closure-definitions) | Relative inverse and support identities in the affiliated ring. |

### Decision reviewed-free-coefficient-tests

| Field | Value |
| --- | --- |
| date | 2026-12-24T04:44 |
| status | proved |
| reason | I accept the transfer by the graph embedding and by the output-coordinate equations. The finite gap hypotheses suffice at every depth, without a common denominator for the coefficient algebra. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Finite coefficient tests (1)–(2), integer affine description of nullity and uniform estimate (3). |
| argument | [Argument](#argument) | Graph norm comparison, free algebras and fixed parts, projection terms and conversion to ordinary coefficient matrices. |
| dependency | [C1576](Yin_C_A1576_v1.md#decision-reviewed-stack-depths) | Free stack formula and estimate with two algebras and finite sign groups. |
| dependency | [C1575](Yin_C_A1575_v1.md#decision-reviewed-finite-filtrations) | Syntax of projection terms and the two finite lists. |
| dependency | [C1345 v2](Yin_C_A1345_v2.md#passing-from-paths-to-the-stack) | Two inputs for every crossing, here compared by the graph embedding. |
| dependency | [C1287](Yin_C_A1287_v1.md#algebras-on-the-inputs) | Centered incidence calculation adapted to the full private block. |
| dependency | [C516](Yin_C_A0516_v1.md#a-single-graph-for-both-tails) | Finite graph equations and output comparison, detailed here over the coefficient algebra. |
| dependency | [JZ19 U1](../audits/literature/JZ19/Yin_U001.md#regular-closure-definitions) | Relative inverse and support identities in the affiliated ring. |
| review | [R1537](../audits/reviews/Yin_R_A1537_v1.md#finding) | Independent inspection of the full statement, two-measurement interface, algorithms and spectral comparisons. |
