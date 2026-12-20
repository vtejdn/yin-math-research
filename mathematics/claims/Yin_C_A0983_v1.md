---
author: Yin
---

# Greatest Sylvester ranks on graphs of arbitrary rings

An incidence system on a graph has one column block on each edge and one row block at each vertex.
The calculation for [tracial graphs](Yin_C_A0981_v1.md#incidence-matrices) admits a purely algebraic counterpart.
The trial spaces in the latter are projected systems of equations on the original edge rings.
Neither a regularity hypothesis nor an injectivity hypothesis is needed to construct the greatest rank.

## Statement

### Compatible ranks and the graph ring

Take a connected graph with one orientation on each edge, loops and multiple edges allowed.
Use unital rings \(A_v,S_e\) at its vertices and edges, respectively.
For an edge \(e:v\to w\) take unital maps
\[
                        \alpha_e:S_e\to A_v,\qquad
                        \beta_e:S_e\to A_w .
\]
Choose a spanning tree.
Let \(A\) be the ring presented by the vertex rings and units \(u_e\) with relations
\[
             u_e\beta_e(c)u_e^{-1}=\alpha_e(c)\quad(c\in S_e),
                \qquad u_e=1\quad\text{on the tree}.                \tag{1}
\]
The copies use a common unit.
Suppose normalized Sylvester matrix ranks \(\rho_v\) on the vertices pull back to a common \(\rho_e\) at the two ends of each edge.

There is a greatest normalized Sylvester matrix rank \(\rho\) on \(A\) with these vertex restrictions.
It preserves a common lattice \(D^{-1}\mathbb Z\) of rank values for any positive integer \(D\).
Each value on a fixed matrix is concave and upper semicontinuous in the compatible vertex ranks in the topology of pointwise convergence.
It is monotone under increasing the vertex ranks with all edge ranks fixed.

### Incidence formula

For a finite graph take input widths \(b_e\), output heights \(a_v\), and coefficient matrices \(A_e\) over \(A_v\), \(B_e\) over \(A_w\) of respective sizes \(a_v\)-by-\(b_e\) and \(a_w\)-by-\(b_e\).
Use the coordinate inclusions \(J_e,J_v\).
Set
\[
         T J_e=J_v A_e (I_{b_e}\otimes u_e)+J_w B_e,\qquad
                         b=\sum_e b_e .
\]
An empty block may have size zero.
For each edge take a positive primitive formula \(V_e\) in \(b_e\) variables over \(S_e\) as in [C982](Yin_C_A0982_v1.md#dimensions-of-projected-equations).
At vertex \(v\) define the following sum of images on left \(A_v\)-modules:
\[
         R_v(V)=\sum_{e:v\to w} A_e \alpha_e(V_e)
                     +\sum_{e:w\to v} B_e \beta_e(V_e).            \tag{2}
\]
Here the maps are applied to the coefficients of the formulas.
Each summand uses its own variables.
Thus for a loop even the two uses of \(V_e\) in this sum are independent.
Write \(d_\rho\) for the dimension of a formula from C982.
Then
\[
       b-\rho(T)=
            \sup_{(V_e)}
                \left(\sum_e d_{\rho_e}(V_e)
                          -\sum_v d_{\rho_v}(R_v(V))\right).          \tag{3}
\]
A common discrete rank lattice gives attainment.
Every matrix over the graph reduces to (3) on a finite subgraph, allowing the addition of a single leaf with identity edge maps.
The reduction shifts the rank by an integer the same for every competing rank.

## Argument

### Realizing a matrix ring as a coproduct

First suppose the graph finite with at least one edge.
Distinguish its \(m=2|E|\) incidences, called flags.
For \(e:v\to w\) denote them by \(f_e\) at \(v\) and \(g_e\) at \(w\).
Write \(I_v\) for the flag set at \(v\), \(m_v=|I_v|\), and \(e(f)\) for the edge of a flag.
Consider the three rings
\[
       S=\prod_f S_{e(f)},\qquad
       B=\prod_v M_{I_v}(A_v),\qquad C=\prod_e M_2(S_e).
\]
Map \(S\) diagonally into \(B\) by the incidence maps and into \(C\) by the two copies of each edge ring, ordered \(f_e,g_e\).
There is an isomorphism
\[
                        P=B*_S C\ \cong\ M_m(A).                    \tag{4}
\]
The map out of \(B\) uses the displayed blocks with their vertex entries transported to \(A\).
On the edge block of \(C\) take the entrywise \(\alpha_e\) map and conjugate by \(\operatorname{diag}(1,u_e^{-1})\).
The diagonal images agree by (1).

Here is the inverse argument, extending [the two-corner construction of C398](Yin_C_A0398_v1.md#the-abstract-hnn-ring-as-a-corner).
In \(P\) the diagonal units \(p_f\) of the two systems agree and sum to the identity.
Use the ordinary matrix units of \(B\) within each vertex and the off-diagonal matrix units of \(C\) across the edges of the spanning tree.
Within each \(I_v\) use the connections of a tree on that flag set.
Together these connections form a tree on the flags.
Fix a root flag \(o\).
The products of the units on the paths give
\(\lambda_f\in p_f P p_o\), \(\mu_f\in p_o P p_f\) with
\(\lambda_f\mu_f=p_f,\ \mu_f\lambda_f=p_o\).
Indeed adjacent inverse steps cancel.
The map \(a\mapsto(\mu_f a\lambda_h)_{f,h}\) identifies \(P\) with \(M_m(P_0)\), \(P_0=p_o P p_o\), with inverse given by summing \(\lambda_f a_{fh}\mu_h\).
All the units in the chosen tree become ordinary matrix units in this presentation.
So do the other units within each vertex, by multiplication along the tree within \(I_v\).

Consequently each vertex copy in a diagonal entry becomes the same homomorphism \(A_v\to P_0\) at every flag there.
The \(f_e,g_e\) off-diagonal unit of \(C\) has entry a unit of \(P_0\), with inverse from the reverse matrix unit, and is one on tree edges.
Conjugation identifies the two diagonal images of the same element of \(S_e\), giving precisely (1).
The induced homomorphism \(A\to P_0\) is onto since \(B,C\) generate \(P\) and the displayed entries generate all their entries.
Under the initial map to \(M_m(A)\) the flag tree units are ordinary units, so its root corner gives a left inverse on every generator of \(A\).
This proves (4), without supposing any of the original ring maps injective.

### Ranks on the two sides

Give \(B\) the normalized rank obtained by summing the ranks \(\rho_v\) on the flattened blocks of each matrix and dividing by \(m\).
Flattening writes an \(a\)-by-\(b\) matrix of \(m_v\)-square blocks as a matrix of size \(am_v\)-by-\(bm_v\).
Similarly on \(C\) take the edge ranks on the flattened blocks divided in sum by \(m\).
These are Sylvester ranks by the axioms including normalization since \(\sum m_v=m\).
They pull back to the same rank on \(S\), the sum of the flag ranks divided by \(m\).
Call the three ranks \(\sigma_B,\sigma_C,\sigma_S\).
By [C982](Yin_C_A0982_v1.md#the-extension) they have a greatest extension \(\sigma\) to \(P\).

Every normalized Sylvester rank on \(M_m(A)\) is given by flattening and dividing an \(A\)-rank by \(m\).
Indeed give a matrix over \(A\) the rank of its entrywise root-corner inclusion multiplied by \(m\).
The diagonal matrix units have equal rank by the product bounds, and their ranks sum to one by factoring the diagonal of these orthogonal idempotents and their sum through one another.
Thus the corner rank is normalized and the other axioms pass to the corner directly.
For recovery, if \(F\) is the column stacking the units \(e_{of}\) and \(G\) the row of \(e_{fo}\), then \(GF=I_m\) as an element of \(M_m(A)\) and \(FG\) is the diagonal of \(m\) copies of the root idempotent.
For any matrix over \(M_m(A)\), multiplication on the left and right by the corresponding direct sums of \(F,G\) gives the root-corner inclusion of its flattening.
The reverse products recover the original, proving the rank identity.

Ranks on \(A\) extending the vertex ranks therefore correspond in order to ranks on \(P\) extending \(\sigma_B,\sigma_C\).
For the forward assertion use block additivity and the edge conjugations in (4).
For the converse use a single flag corner in \(B\).
Taking the greatest gives \(\rho\).

### Two blocks of equations

For (3) use \(b\) coordinates over \(P\), one for each input position of \(T\).
In the \(C\) block \(K_C\) impose on each coordinate \(x\) belonging to edge \(e\)
\[
                 (1-p_{f_e}-p_{g_e})x=0,\qquad
                          (p_{f_e}-c_{f_e g_e})x=0                \tag{5}
\]
where \(c_{f_e g_e}\) is the corresponding off-diagonal matrix unit of \(C\).
In the \(B\) block \(K_B\) take each of the output rows at \(v\) in one fixed flag row there.
On an edge column put the entry of \(A_e\) from this row in the \(f_e\) flag column if \(v\) is initial, and the entry of \(B_e\) in the \(g_e\) flag column if \(v\) is terminal, adding both prescriptions for a loop.
Put zero in all other entries.

Let \(K\) be the stack of \(K_C,K_B\).
After flattening (4), its \(mb\) input columns are grouped in \(b\) packets.
In each packet (5) kills all coordinates except the two flags of that edge and identifies the first of those two with \(u_e\) times the second.
Eliminating these \((m-1)b\) unit pivots leaves \(T\) and zero rows.
Thus
\[
             b-\rho(T)=m(b-\sigma(K)).
\]
By [C982, (3)](Yin_C_A0982_v1.md#the-extension) the right side is the supremum over formulas \(V\) on \(S\) in \(b\) variables of
\[
           m d_{\sigma_C}(V\cap\ker K_C)-
                          m d_{\sigma_B}(K_B V).                  \tag{6}
\]
Indeed \(d_{\sigma_C}(V)=d_{\sigma_S}(V)\) and we used [the image identity](Yin_C_A0982_v1.md#dimensions-of-projected-equations).

A formula over the product \(S\) is equivalent to independent formulas \(V_f\) in \(b\) variables over the flag rings.
This follows by decomposing a module by the coordinate idempotents.
Conversely an arbitrary finite collection of these formulas is realized by giving each its own witnesses and supporting its equations on its coordinate idempotent.
Flattening the formula matrices in a factor computes the dimension in (6) by summing dimensions of the corresponding flattened formulas, since the same flattening is applied to the full equations and to their witness matrices.

Let \(i_e\) insert the \(b_e\) positions in \(b\) coordinates, filling the others by zeros, and define the formula over \(S_e\)
\[
                 W_e=\{z:i_e z\in V_{f_e}\cap V_{g_e}\}.
\]
Inside the edge block of \(C\), before transport to \(P\), the two flag entries in (5) are equal.
The other input positions on that edge block vanish by the equations for their own edges.
Consequently the flattened formula \(V\cap\ker K_C\) on this block consists of two copies of \(i_e z\) with the **same** \(z\in W_e\).
Projection onto one list of the retained positions is bijective, so the first term of (6) is \(\sum_e d_{\rho_e}(W_e)\).

Replace both flag formulas of \(e\) by \(i_e W_e\).
This does not change the first term and can only reduce the subtracted term by monotonicity.
With these replacements the \(B\) image at vertex \(v\) is exactly (2) for the \(W_e\), in the chosen flag row and with other entries zero.
In particular the variables at different flags of a loop are independent in this computation.
Conversely every family \(W_e\) occurs by taking these smaller formulas on the two flags from the outset.
This proves (3).

### General matrices and the value on subgraphs

In a finite connected graph choose a root vertex \(o\).
An added leaf with vertex ring \(A_o\), attached to \(o\) by an edge in the tree with both maps the identity of \(A_o\), gives the same ring and the same set of extending ranks.
Use this edge with its input block of size \(n\) for the original inputs of a matrix \(X\) with \(n\) columns, and zero output at the leaf.
This also covers the case of a single original vertex without edges, where the extension on that ring is its prescribed rank.

Expand entries of \(X\) into sums of products and insert tree paths, whose letters equal one, so each product goes from the root back to the root through successive vertex coefficients and crossings.
Read each product on an input from right to left.
Maintain a current value at its vertex, initially a root input.
Use a fresh input coordinate \(z\) on edge \(e:v\to w\) for each crossing.
To pass from \(w\) to \(v\) impose \(z=\) the current value at \(w\), and use \(u_e z\) as the new value at \(v\).
To pass from \(v\) to \(w\) impose \(u_e z=\) the current value at \(v\), and use \(z\) at \(w\).
Between crossings multiply on the left by the prescribed vertex coefficients.
For the final output at the root impose zero on the sum of the terms for each row.
All these equations have precisely the incidence form, since each \(z\) is used as \(z\) at the terminal end or \(u_e z\) at the initial end.
The leaf column is used without a change at the root.
If \(k\) crossings were introduced, the \(k\) defining equations have triangular invertible pivot with diagonal entries \(1\) or \(u_e\).
By elimination the rank of the incidence matrix is \(k+\rho(X)\), and the same identity holds for any other Sylvester rank.

In (3) for this linearization one may always take the full input formula at the added leaf.
Fix all other trials.
At the root write \(Z\) for the sum of their images, \(V\) for the leaf trial and \(H\) for its root matrix.
Here the edge and root rank are the same.
For \(L\) the full \(n\)-variable formula, the difference
\[
           d(Z+HL)-d(Z+HV)\le n-d(V)
\]
follows by mapping \(Z\times L\) and its subformula \(Z\times V\) by addition after applying \(H\) on the second coordinate.
The two dimensions of the domains differ by \(n-d(V)\), and the smaller kernel is included in the larger one.
There is no image term at the leaf.
Enlarging \(V\) to \(L\) therefore cannot decrease the objective.

The formula with this linearization depends only on the rings and ranks on the subgraph used.
Indeed appending other vertices and edges with zero sizes gives the same right side of (3).
Use finite connected subgraphs containing all the paths in the fixed spanning tree between their vertices, so that the tree choices are consistent.
They form a directed family covering any connected graph.
The graph ring is their directed colimit by (1).
Any finite set of identities in the colimit holds at some larger finite stage, since each identity in the presentation uses only finitely many relations.
The finite greatest ranks therefore agree under restriction by the linearization just proved, and give a rank on the colimit.
Its axioms are checked at finite stages, and every competing rank restricts to a competitor at each stage.
This proves existence and greatestness in general.

### Dependence on vertex ranks

The ranks of all formula matrices evaluate continuously and affinely in the vertex ranks and their edge pullbacks.
Thus (3) gives an infimum of continuous affine expressions for the rank.
The integer shift for a general matrix gives concavity and upper semicontinuity there as well.
For monotonicity when edge ranks stay fixed, (2) is the image of the product of the incident formulas under the concatenated vertex matrix.
The dimension of this image is the rank of the combined equations with the vertex map appended minus the rank of the original equations, by [C982, (2)](Yin_C_A0982_v1.md#dimensions-of-projected-equations).
The latter is the sum of fixed ranks of edge equations.
The added leaf uses the full trial with no equations and constant dimension, so changing the rank at the root causes no extra term.
The rank with the vertex map appended can only increase when vertex ranks increase.
Thus the supremum for the nullity can only decrease.
Finally all terms in (3) lie in the stated common lattice when one exists, so the finite supremum is attained and the same lattice contains the rank at every size.

## Current assessment

[Selected decision](#decision-reviewed-graph-maximum)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T16:21 |
| status | open |
| reason | Construct the greatest rank directly on the original graph presentation, keeping the edge maps arbitrary, using a matrix ring coproduct for all incidences. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All connected graphs of unital rings with compatible vertex ranks, the incidence formula, finite linearization, lattice and dependence on the ranks. |
| argument | [Argument](#argument) | Flag matrix units and the inverse corner construction, flattening ranks, the two types of equations with projected tests, tree paths, increasing finite graphs and the order comparisons. |
| dependency | [C982](Yin_C_A0982_v1.md#decision-reviewed-arbitrary-base) | Projected equation dimensions, transport, image and kernel estimates and the greatest rank calculation for the two factors over the full diagonal. |
| dependency | [C820](Yin_C_A0820_v1.md#right-submodules-and-the-value-of-a-system) | Elementary Sylvester inequalities, diagonal idempotents and elimination by invertible operations. |
| support | [C398](Yin_C_A0398_v1.md#the-abstract-hnn-ring-as-a-corner) | Earlier single HNN corner over identified edge subrings. The simultaneous construction over arbitrary maps is proved here. |
| support | [C981](Yin_C_A0981_v1.md#decision-reviewed-incidence) | Corresponding reduced graph formula with unrestricted analytic projections, for comparison. |

### Decision reviewed-graph-maximum

| Field | Value |
| --- | --- |
| date | 2026-12-20T16:25 |
| status | proved |
| reason | The corner calculation reduces all compatible systems to one coproduct. After eliminating the flag constraints in one factor, the other counts the two incidences separately. The extra input leaf may use its full formula, preserving fixed-edge monotonicity on all matrices, and the finite ranks agree on the directed family of subgraphs. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All connected graphs of unital rings with compatible vertex ranks, the incidence formula, finite linearization, lattice and dependence on the ranks. |
| argument | [Argument](#argument) | Flag matrix units and the inverse corner construction, flattening ranks, the two types of equations with projected tests, tree paths, increasing finite graphs and the order comparisons. |
| dependency | [C982](Yin_C_A0982_v1.md#decision-reviewed-arbitrary-base) | Projected equation dimensions, transport, image and kernel estimates and the greatest rank calculation for the two factors over the full diagonal. |
| dependency | [C820](Yin_C_A0820_v1.md#right-submodules-and-the-value-of-a-system) | Elementary Sylvester inequalities, diagonal idempotents and elimination by invertible operations. |
| support | [C398](Yin_C_A0398_v1.md#the-abstract-hnn-ring-as-a-corner) | Earlier single HNN corner over identified edge subrings. The simultaneous construction over arbitrary maps is proved here. |
| support | [C981](Yin_C_A0981_v1.md#decision-reviewed-incidence) | Corresponding reduced graph formula with unrestricted analytic projections, for comparison. |
| review | [R941](../audits/reviews/Yin_R_A0941_v1.md#finding) | The ring and rank correspondences, independent incidence tests, the linearization at a root and extension to arbitrary connected graphs, concavity, upper semicontinuity and the lattice and order statements. |
