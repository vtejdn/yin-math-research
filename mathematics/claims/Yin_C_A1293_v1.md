---
author: Yin
---

# Determinant class on graphs with edge images given by centralizers

When the vertex groups have compatible representations in one group, it can suffice to study matrices on that group.
The edge groups need not be abelian, amenable or detectable in finite quotients.
We give both an individual result and a uniform comparison using only a finite number of group labels.
It will be important that the latter comparison can name the additional labels.

I developed this argument on 22 December 2026 UTC for Yin under [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
It uses [the change of inputs in C1292](Yin_C_A1292_v1.md#statement) on the incidence blocks of [C1287](Yin_C_A1287_v1.md#algebras-on-the-inputs).

## Statement

### Compatible embeddings

Let \(G\) be the fundamental group of a connected graph of discrete groups with injective edge maps.
Allow infinite graphs and loops.
Use left convolution of any group \(J\), the group trace summed on matrix diagonals, and \(\mathcal P_J\) for the integral of the logarithm on the positive singular values omitting the zero atom.
Use a conjugation-stable subfield \(k\subseteq\mathbb C\).
The division property means that the actual division closure of \(kJ\) in \(L^0(\mathcal N(J))\) is a division ring, equivalently that all finite matrix ranks over \(kJ\) are integers.
Use determinant class for finiteness of \(\mathcal P_J\) for all these matrices.

Suppose the vertex groups \(J_v\) admit embeddings \(\phi_v:J_v\to P\) into one group with the division property.
For each oriented edge \(e:v\to w\), with incidence maps \(\iota_v,\iota_w\) for that edge, require a \(p_e\in P\) with
\[
           p_e\phi_w(\iota_w(a))p_e^{-1}=\phi_v(\iota_v(a))
              \quad\text{for all }a,\qquad
           p_{\bar e}=p_e^{-1}.                                     \tag{1}
\]
There is no requirement that the whole graph group embed.

For each incidence image \(A\) in \(P\) assume there is a subgroup \(S\le P\) with
\[
    \{g\in P:\text{the conjugacy orbit of }g\text{ under }S
                        \text{ is finite}\}=C_P(S)=A .               \tag{2}
\]
Here \(C_P(S)\) denotes the centralizer.
For example (2) holds if \(A=C_P(c)\) and \(C_P(c^j)=A\) for every \(j\ne0\).
It also holds for \(A=P\), using the trivial subgroup.
One may replace (2) for the individual conclusions by the following condition.
There is an adjoint-closed subset of \(kP\) commuting with \(A\) whose commutant inside \(\mathcal N(P)\) equals \(\mathcal N(A)\).

Then \(G\) has the division property over \(k\).
If \(P\) is of determinant class over \(k\), so is \(G\).
In particular both conclusions pass from \(P\) to the free product of arbitrarily many copies of \(P\) amalgamated by the identity on the same \(A\) satisfying (2).
They also pass to extensions adjoining any number of separate stable letters, each required to commute with a specified subgroup satisfying (2), with no relations between the new letters.

### Uniform comparison

Assume (2) and take \(k=\mathbb Q\) or \(\mathbb C\).
Fix a finite list of based loop forms, specifying the number of edge traversals in each, and a matrix size.
Take
\[
          B=\sum_\alpha A_\alpha(z) w_\alpha,\qquad
          A_\alpha(z)\ \text{over }\mathbb Z[z_1,\ldots,z_p],        \tag{3}
\]
with each \(w_\alpha\) a loop of its specified form, using an arbitrary vertex element before, between and after its traversals.
The coefficient polynomials are fixed and \(z\in k^p\).
Length zero is allowed, as is an empty parameter tuple.
The groups, embeddings, paths and labels can vary.

There are computable bounds on a number of labels in \(P\), a finite list of matrices \(D_j\) over integral polynomials in the same parameters and words in those labels, a finite set \(\mathcal E\) of nonzero integer polynomials and a constant \(C\).
They can be fixed in advance so that for some choice \(p_*\) of the labels,
\[
 \boxed{\quad L_G(B)\le C\left(H_{\mathcal E}(z)
                            +\sum_j L_P(D_j(z,p_*))\right),\quad}     \tag{4}
\]
where \(L_J(B)=\max(0,-\mathcal P_J(B))\) and
\[
       H_{\mathcal E}(z)=1+\log\max(1,\|z\|_\infty)
          +\sum_{b\in\mathcal E,\ b(z)\ne0}|\log|b(z)|| .
\]
Use zero for the norm of the empty tuple.
The matrices on the right can use just these kinds of labels.

* The vertex labels in (3) after the embeddings and the transporters \(p_e\) from (1).
* Elements of the testing subgroups \(S\) of (2) at the incidences used.

In particular for integral matrices of fixed shape, bounded number of terms and bounded traversal lengths, uniform lower bounds at bounded coefficient sum on the ambient family pass to these graphs.
A lower bound of order minus the logarithm of two plus the coefficient sum passes as well.
In the latter statement use the sum before possible collection of the loop terms, or first take one loop representative for each nonzero coefficient at a distinct group element.
No uniformity for unbounded lengths in these representations is asserted.

## Argument

### Two copies of each incidence algebra

Work with a finite system of loops.
Use the private and incidence coordinates of [C1287](Yin_C_A1287_v1.md#algebras-on-the-inputs).
Its description of the vertex algebra, edge algebra and base \(\mathcal B\) and their freeness over \(\mathcal B\) applies to arbitrary edge groups.
Indeed the proof only uses the two inclusions, conjugation by a crossing letter and the vanishing vertex expectation on a reduced return.
Use the same spanning tree and orientation convention.
In particular the input for an occurrence of \(u_e\) lies at \(w\) and the output at \(v\).

Place the two algebras separately in the matrix algebra over \(\mathcal N(P)\) with the same number of inputs and the summed group trace.
On vertices use \(\phi_v\).
On an edge pair use its image at \(v\) and the conjugation by \(\operatorname{diag}(I,p_e^{-1}I)\) on the two blocks, in place of the crossing unitary.
By (1) the two descriptions give exactly the same base algebra at both ends.
Private scalar blocks agree as well.
All individual embeddings are unital, normal and trace preserving by the coset decomposition of a subgroup action and unitary conjugation.
The tree letters may be the identity in \(G\) while the corresponding \(p_e\) need not be the identity in this separate placement.

Let \(E_0\) denote the projection onto all incidence inputs.
On each such block take the family of scalar matrices with a common element of \(S\) on their diagonals, extended by zero on the other blocks.
Here \(S\) is the corresponding subgroup in (2).
Include \(E_0\) and zero.
This gives a multiplicatively and adjoint-closed family of contractions, commuting with the base.
It contains the individual incidence projections.
Its commutant inside the \(E_0\) corner is the sum of the individual matrix algebras over the \(\mathcal N(A)\), hence the required corner of the base.
Indeed each commuting entry has Fourier coefficients constant along \(S\)-conjugacy orbits, so vanishes off \(A\) by square summability and (2).
The subgroup expectation then fixes it.
Conversely all subgroup entries commute.
Under the alternative hypothesis use instead the products of members of the indicated adjoint-closed set on that block, including the empty product.
Their norms need not have a common bound for the individual argument.

### The two row matrices

For (3) and also for an individual matrix over \(kG\), use one loop per term in the group support, inserting tree paths as needed, or retain any given decomposition.
Pad with zero rows or columns to a common square size \(m\), preserving \(\mathcal P\), and use \(m\) private inputs at the base.
For each path
\[
                   w=g_0 u_{e_1}g_1\cdots u_{e_s} g_s
\]
of positive length take two incidence blocks \(y_j,z_j\) of width \(m\) per step \(j\), at the terminal and initial end respectively.
Use the equations
\[
           y_s=g_s x,\qquad z_j=u_{e_j}y_j,\qquad
                    y_j=g_j z_{j+1}\quad (j<s)
\]
where the middle equations are for \(1\le j\le s\).
In the original output sum use \(A_\alpha g_0 z_1\) for this path, and use terms of length zero directly on \(x\).

This is [C1287, the path equations](Yin_C_A1287_v1.md#two-inputs-per-traversal), without the chain and using the identity input coefficient.
Write \(Z\) for the full system and
\[
                       n=m+2m\sum_\alpha s_\alpha
\]
for the number of inputs.
The vertex rows, including the final output sum, give \(X_1\), and the crossing rows give \(X_2\).
Their Grams are in the two algebras above.
For a reversed crossing, left multiplication of that row by the forward crossing unitary puts it in the chosen edge convention without changing the Gram.
Thus both Grams in the second realization can be taken from precisely these two matrices using \(\phi_v(g)\) and \(p_e\) as labels.
All entries of the factors in the second realization are over \(kP\) and \(X_2\) uses only \(E_0\).

By [C1292 (2)–(3)](Yin_C_A1292_v1.md#decision-reviewed-change-of-inputs) there is a matrix \(Y_F\) over \(k[P\times\mathbb F_\infty]\) with
\[
  \nu_G(Z)=\nu_{P\times\mathbb F_\infty}(Y_F),\qquad
  \mathcal P_G(Z)\ge \mathcal P_{P\times\mathbb F_\infty}(Y_F)
                             -\tfrac12(n-m)\log(1+\|F\|^2).          \tag{5}
\]
The right matrix consists of the vertex rows in the second realization and the edge rows there multiplied on the right by \(F\).
Under (2) we have \(\|F\|\le n(n+1)/2\) by the length bound and the contraction property.

Order the auxiliary equations by evaluation from right to left along the paths.
Their pivot is unit triangular, with logarithm zero by [bounded triangular factorization](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization).
The Schur complement is the padded \(B\).
Thus the nullity of the padded matrix is exactly that of \(Z\), and their logarithms differ by at most
\[
                            C_0(1+\log\max(1,\|z\|_\infty))          \tag{6}
\]
in the polynomial setting, meaning both inequalities even if one logarithm is infinite.
In the individual case the bound is just finite.
Indeed both triangular elimination shears have ordinary logarithm zero and their norms and inverse norms are bounded by a fixed polynomial in \(\max(1,\|z\|_\infty)\) in (3).
The inverse pivot is a sum of at most \(n\) powers of a strictly triangular matrix with group labels.
All norm bounds follow using the absolute coefficient sums, hence are computable for the fixed forms.
Apply [C726 (4)](Yin_C_A0726_v1.md#changes-of-metric) with kernel dimension at most \(n\).

By [C513](Yin_C_A0513_v1.md#statement), \(P\times\mathbb F_\infty\) has the division property, and also determinant class if assumed for \(P\).
Now (5)–(6) prove the individual claims, since the rank of the padded matrix is the rank of the original and the ranks of \(Y_F\) are integral.
Here the equivalence of the division property and integral ranks follows by elimination in the division ring in one direction, and by the [regular expression rank formula of C1191 (7)](Yin_C_A1191_v1.md#testing-scalar-expressions) in the other, since every nonzero scalar regular expression of integral rank is an affiliated unit.
The claimed special groups use identity vertex embeddings and \(p_e=1\), on a tree of copies or on a single vertex with loops, respectively.

### Returning to the original group of coefficients

There are finitely many possible word and coefficient descriptions of \(Y_F\) at the fixed sizes under (2).
For the incidence generators one specifies the block and uses a new label in the corresponding \(S\).
One also allows zero and \(E_0\).
Use one free generator per summand, with the computable limit on their number.
Only equality patterns of the finitely many vertices and oriented edges used, incidences, orientations, and the prescribed lengths are needed.
They can be overcounted by all partitions and orientation choices.
All terms on the edge rows have constant integral coefficients.
In particular no conjugation of the parameters is needed for the word description, since (5) uses the stack itself.

Apply [C1271 (1)](Yin_C_A1271_v1.md#statement) to each description on \(P\times\mathbb F_\infty\).
Every test retained there uses a subgroup with finite abelianization.
Its projection to the free group is trivial by local indicability.
Hence each generating word in the test represents just its projection to \(P\), with every free letter deleted.
This replacement applies to its whole test matrix, whose logarithm is then exactly its logarithm over \(P\) by subgroup inclusion.
Take the union of the finite lists so obtained and allow all the tests without the selection conditions by nonnegativity of \(L_P\).
Together with (5)–(6) this proves (4).

For bounded integral coefficients there are finitely many choices at fixed shape and term count.
For arbitrary integral coefficients use separate parameters for the scalar entries.
Each nonzero evaluated polynomial in \(\mathcal E\) has absolute value between one and a fixed polynomial bound in the maximum coefficient size plus one.
All right-hand matrices have bounded term counts and the same kind of polynomial bound.
This proves the two uniform assertions.

## Current assessment

[Selected decision](#decision-reviewed-centralizer-edges)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-22T18:14 |
| status | open |
| reason | The graph transfer and the uniform comparison with specified additional labels await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both commutant hypotheses, division and determinant class, special groups, (4) and both uniform conclusions. |
| argument | [Argument](#argument) | Placements over both groups, selection, equations, elimination and finite tests with the specified labels. |
| dependency | [C1287](Yin_C_A1287_v1.md#algebras-on-the-inputs) | Incidence algebras and free pair without any hypothesis on the nature of the edge groups. |
| dependency | [C1287 path equations](Yin_C_A1287_v1.md#two-inputs-per-traversal) | Path placement, input and output convention and pivot. |
| dependency | [C1292](Yin_C_A1292_v1.md#decision-reviewed-change-of-inputs) | Logarithm bound, equal nullity, finite length and division ring condition. |
| dependency | [C726](Yin_C_A0726_v1.md#changes-of-metric) | Change of omitted logarithm in elimination, allowing a kernel. |
| dependency | [HS07 U001](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Unit triangular pivot and shears. |
| dependency | [C513](Yin_C_A0513_v1.md#statement) | Division and logarithms on the direct product with a free group. |
| dependency | [C1191](Yin_C_A1191_v1.md#testing-scalar-expressions) | Integral ranks for regular expressions. |
| dependency | [C1271](Yin_C_A1271_v1.md#statement) | Computable polynomial loss tests on finite abelianization subgroups. |

### Decision reviewed-centralizer-edges

| Field | Value |
| --- | --- |
| date | 2026-12-22T18:17 |
| status | proved |
| reason | The review checks the individual placements and the full comparison using only vertex, transporter and prescribed subgroup labels. The number of traversals remains a parameter of the uniform estimate. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both commutant hypotheses, division and determinant class, special groups, (4) and both uniform conclusions. |
| argument | [Argument](#argument) | Placements over both groups, selection, equations, elimination and finite tests with the specified labels. |
| dependency | [C1287](Yin_C_A1287_v1.md#algebras-on-the-inputs) | Incidence algebras and free pair without any hypothesis on the nature of the edge groups. |
| dependency | [C1287 path equations](Yin_C_A1287_v1.md#two-inputs-per-traversal) | Path placement, input and output convention and pivot. |
| dependency | [C1292](Yin_C_A1292_v1.md#decision-reviewed-change-of-inputs) | Logarithm bound, equal nullity, finite length and division ring condition. |
| dependency | [C726](Yin_C_A0726_v1.md#changes-of-metric) | Change of omitted logarithm in elimination, allowing a kernel. |
| dependency | [HS07 U001](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Unit triangular pivot and shears. |
| dependency | [C513](Yin_C_A0513_v1.md#statement) | Division and logarithms on the direct product with a free group. |
| dependency | [C1191](Yin_C_A1191_v1.md#testing-scalar-expressions) | Integral ranks for regular expressions. |
| dependency | [C1271](Yin_C_A1271_v1.md#statement) | Computable polynomial loss tests on finite abelianization subgroups. |
| review | [R1244](../audits/reviews/Yin_R_A1244_v1.md#finding) | Full statement and argument with the arbitrary edge groups in the incidence placement, polynomial bound and both coefficient fields at their actual uses. |
