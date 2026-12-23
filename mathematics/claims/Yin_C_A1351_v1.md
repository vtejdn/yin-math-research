---
author: Yin
---

# Uniform logarithmic bounds at bounded displacements on products of trees

At fixed matrix size and fixed number of terms, the loss for integral coefficients is at most logarithmic in their size if the group labels have bounded displacement on a fixed number of trees and each tuple stabilizer has a locally indicable subgroup of bounded index.
The groups, trees, points and labels can vary together.
On a single tree this gives a uniform result for arbitrary injective edge homomorphisms when the paths have bounded length.
There is no requirement of local finiteness or a bound on the number of orbits.

I developed these estimates on 23 December 2026 UTC for Yin under [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
They use [C1345 v2](Yin_C_A1345_v2.md#argument) with the subspace trials of [C1350](Yin_C_A1350_v1.md#statement).
For two or more trees, representatives for the quotient of one tree can require arbitrarily long movements in another.
We keep a separate point in the remaining factors at every occurrence of a crossing.

## Statement

### Displacements and coefficients

Fix integers \(l\ge0,\ d\ge1,\ m,n\ge1,\ u\ge1\) and a real \(D\ge0\).
Use all discrete groups \(G\) acting on a product \(X\) of \(l\) simplicial trees by isomorphisms of the factors and permutations of the factors.
Use tuples of vertices as points, and the sum of the combinatorial distances for \(\operatorname{dist}\).
An empty product is a point.
Assume that **every** vertex tuple stabilizer contains a locally indicable subgroup of index at most \(d\).
A group is locally indicable if every nontrivial finitely generated subgroup maps onto the infinite cyclic group.

Use matrices \(B\) of size \(m\)-by-\(n\) with entries
\[
                        B_{ab}=\sum_i z_i g_i ,
\]
where the displayed indices \(i\) are private to the entry, there are \(u\) terms in all, \(g_i\in G\) and \(z_i\in\mathbb C\).
Labels can repeat and coefficients may vanish.
Suppose one can give a point \(y_a\) to each output and a point \(x_b\) to each input such that
\[
                  \operatorname{dist}(y_a,g_i x_b)\le D             \tag{1}
\]
for each term in that position.
In particular one point common to all the labels is allowed.

Use left convolution with the group trace summed on matrix diagonals, and write \(\mathcal P_G\) for the integral of the logarithm on positive singular values omitting the kernel.
There are a finite set \(\mathcal B\) of nonzero polynomials over \(\mathbb Z\) and a finite \(C>0\), depending only on \(l,d,m,n,u,D\), such that with \(x=(\operatorname{Re}z,\operatorname{Im}z)\)
\[
 \boxed{\quad \mathcal P_G(B)\ge -C H_{\mathcal B}(z),\qquad
       H_{\mathcal B}(z)=1+\log\max(1,\|x\|_\infty)
          +\sum_{b\in\mathcal B,\ b(x)\ne0}|\log|b(x)|| .\quad}     \tag{2}
\]
In particular with at most \(u\) occupied pairs of matrix positions and group labels, integral entries and (1) on the support, one has
\[
                        \mathcal P_G(B)\ge
                            -C'\log(2+\|B\|_{\ell^1})               \tag{3}
\]
with the same parameter dependence.
Here \(\|B\|_{\ell^1}\) is the absolute coefficient sum after collection.
No effectivity is claimed for \(C,C'\) or the list.

### Two consequences

1. Consider arbitrary graphs of groups with injective edge homomorphisms and a locally indicable subgroup of index at most \(d\) at each vertex.
   Then (2) holds if every label is given by a based loop of at most \(D\) edge traversals, with \(l=1\).
   The same applies to (3) on the integral support.
   In particular the labels within the vertex groups have no length restriction.
2. On any sequence as above at a fixed placement of the terms the ranks at arbitrary moving \(z\) obey [C1348 (3)](Yin_C_A1348_v1.md#ranks-at-moving-parameters), with exact equality on a set in the ultrafilter for the limiting rank over the algebraic ultraproduct of the groups.
   The finite collection of algebraic rank sublevels there works simultaneously across the family for that placement.

The bounds apply to groups with torsion as well.
They do not give a bound independent of \(D\) for arbitrary markings.

## Argument

### Reductions at bounded cost

It suffices first to prove (2) for factor-preserving actions without edge inversions and for one common point.
Here are the reductions.

Pass to the kernel of the permutations and then the subgroup preserving each color in each of the tree bipartitions.
This costs index \(q\le l!2^l\) and removes inversions.
Subgroups of the original stabilizers inherit the index bound by intersection.
Use representatives \(r_c\) for the left cosets of this subgroup.
For \(g_i r_c\) in the coset represented by \(r_f\), the label of the corresponding block is \(r_f^{-1}g_i r_c\).
Use \(r_c^{-1}x_b\) and \(r_f^{-1}y_a\) as its points.
Their distance in (1) with the new label is unchanged by the isometry.
Both matrix sizes and the number of terms are multiplied by \(q\), as is the full singular trace by [finite-index restriction](../audits/literature/Luc22/Yin_U001.md#transfers-and-finite-group-calculations).
This multiplies \(\mathcal P\) by \(q\).
The repeated parameters result in a finite polynomial list on the original variables by substitution, discarding identically zero polynomials.
One can take a union of lists and a maximum of constants over these finitely many indices and placements.

For the next reduction consider the bipartite graph on row and column coordinates with one edge for each term.
Within a component choose a spanning tree and a root with given point \(p\).
Use group multipliers \(h_c\) at all its coordinates, starting with the identity at the root and imposing \(h_a=g_i h_b\) for each tree edge from an input \(b\) to an output \(a\).
If \(p_c\) is the original point at that coordinate, then \(\operatorname{dist}(p_c,h_c p)\le uD\), by (1) along the tree.
The change by \(h_a^{-1}\) on outputs and \(h_b\) on inputs preserves the singular laws and every resulting label moves \(p\) by at most \((2u+1)D\).
Add \(\mathcal P\) over components, since zeros add nothing.
There are only finitely many patterns, and the sum of bounds on subtuples is bounded by a fixed multiple of \(H\) for the combined list.
Components without terms have zero logarithm.

### Groups for the induction

For the factor-preserving actions without inversions, all the groups with the stated tuple stabilizer assumption belong to the [class of C399 v4](Yin_C_A0399_v4.md#an-iteration-and-its-consequences) denoted there by \(\mathcal B\), independently of the polynomial list notation.
Their complex rank denominators divide \(d!\).
Indeed a locally indicable group is in the initial stage with integral ranks by [C399 v3](Yin_C_A0399_v3.md#conclusions).
Its extension of finite index \(q\le d\) belongs to the class and has rank denominator dividing \(q\) by [C399 v4 (4)](Yin_C_A0399_v4.md#the-two-operations).
From the tuple stabilizers use the [induction without inversions in C1347 v2](Yin_C_A1347_v2.md#products-of-trees) with common multiple \(d!\).
In particular each group has individual determinant class for complex matrices.

The same class and denominator conclusions hold on the subgroup \(K(p)\) of the algebraic ultraproduct of any such sequence of groups given by bounded displacement of a sequence of points \(p_j\), in the sense of [C1350](Yin_C_A1350_v1.md#allowed-labels-at-a-list-of-points).
Indeed in each tree take sequences of vertices at bounded distance from its given point on a set in \(\omega\), modulo equality there.
Give them the distance which occurs on a set in \(\omega\).
Bounded integer distances have this value uniquely.
These vertices form a tree, with edges at distance one.
The finite path in the tree at the sites gives a path of the required length, and a cycle would give a cycle at the sites by finitely many equality, inequality and adjacency tests.
The ultraproduct subgroup acts coordinatewise without inversions.
A tuple stabilizer is the ultraproduct of the corresponding tuple stabilizers, since fixing a tuple at bounded distance implies bounded displacement of the given tuple.
It still has a locally indicable subgroup of index at most \(d\), by taking the ultraproduct of the chosen subgroups.
The index follows by testing \(d+1\) potential coset representatives.

For local indicability, if a nontrivial tuple generated a group with finite abelianization, finitely many relators on that tuple would have exponent vectors of full rational rank.
Indeed these vectors generate the relations in the abelianization, and full rank is witnessed by finitely many vectors.
All those relators and nontriviality hold simultaneously on a set in the ultrafilter, contradicting local indicability there.
An infinite finitely generated abelianization maps onto the integers, giving the assertion.

We also need the group of copies \(\Omega=*_{H,\,i\ge1}J_i\) for any subgroup \(H\le J\) of a group \(J\) acting in this way, acting through the fold onto \(J\).
It satisfies the very same tuple stabilizer assumption.
The fold kernel acts freely on the tree of copies since the fold is injective on the conjugates of all copies.
Thus the kernel is free by [the tree presentation of C399 v3](Yin_C_A0399_v3.md#classes-and-tree-actions).
It is locally indicable, since its subgroups act freely on that tree too.
The preimage of a locally indicable subgroup of a tuple stabilizer of \(J\) is locally indicable.
Indeed each nontrivial finitely generated subgroup of that preimage either has nontrivial image, giving a map onto the integers, or lies in the free kernel.
Taking a preimage preserves the index here.
Thus the same conclusions also apply to bounded displacement subgroups for sequences of such groups of copies.

### A sequence violating the bound

Induct on \(l\) for the factor-preserving actions without inversions, using the common point reduction when necessary.
At \(l=0\) use [C1271 (2)](Yin_C_A1271_v1.md#statement).
For its polynomials \(f(z)\) use the real-coordinate polynomials \(|f(z)|^2\), with integer coefficients.
The norms of \(z\) and its real coordinate tuple differ by at most a factor \(\sqrt2\) in the upper bound.
This gives (2) in the present convention.

Let \(l\ge1\) and suppose (2) fails for fixed data using one point at each site.
Use one placement, since there are finitely many.
Exhaust the integer polynomials in the real coordinates by increasing finite lists \(\mathcal B_j\) of nonzero polynomials.
Take examples \(G_j,B_j,z_j\) with
\[
              M_j=-\mathcal P_{G_j}(B_j)>j H_{\mathcal B_j}(z_j).
\]
These logarithms are finite by the individual assertion above.
Use any nonprincipal ultrafilter \(\omega\) and take
\[
 L=\{(a_j)_\omega:\lim_\omega |a_j|/M_j=0\}.
\]
It is a proper convex subgroup of \(\mathbb R^\omega\) containing all bounded elements.
The countable field generated by the real coordinates of the \(z_j\) as sequences and by \(\mathrm i\) is conjugation-stable and satisfies [C1349 (1)](Yin_C_A1349_v1.md#scalar-field).
Indeed any nonzero value is a quotient of Gaussian integer polynomial values nonzero on a set in \(\omega\), and their squared moduli occur eventually on the lists.
Choose \(E,\iota\) by that claim and use this choice on every block.

Write the given point at site \(j\) as \((o_j,p_j)\) in the first tree and the remaining product \(Y_j\).
For each first-tree vertex stabilizer \(J_j\), its action on \(Y_j\) and the folded actions of copies over any subgroup meet the induction hypotheses on \(l-1\) factors.
For a sequence of these actions the hypotheses of [C1350](Yin_C_A1350_v1.md#hypotheses-and-agreement) hold on \(Y_j\).
Indeed the common denominator and subgroup intersection follow from the preceding group argument and [C399 v4, conclusion 3](Yin_C_A0399_v4.md#an-iteration-and-its-consequences).
For a polynomial word matrix on a finite list in a bounded displacement subgroup, all the words move the same point by bounded distances on a common set in \(\omega\), by subadditivity with the given finite word lengths.
Apply the induction bound (2) there with one parameter per term and then substitute the prescribed integer polynomials.
The resulting real-coordinate polynomials still have integer coefficients, and the logarithmic norm term after substitution is bounded by a fixed multiple of \(1+\log\max(1,\|x\|_\infty)\).
This is the other hypothesis of C1350.

### The first tree and the other points

At one site omit its index.
Use the quotient graph of the first tree, choosing the vertex representatives to include \(o\) and to lift a spanning tree.
For each oriented edge orbit \(e:v\to w\), take a representative from \(v\) to \(u_e w\), and use \(u_e^{-1}\) and the translated reverse edge for the opposite orientation.
On the spanning tree take \(u_e=1\).
An edge group is the stabilizer of the chosen edge, embedded at \(v\) by inclusion and at \(w\) by conjugation by \(u_e^{-1}\).
We use the [tree presentation](Yin_C_A0399_v3.md#classes-and-tree-actions), from [Diekert and Weiß, arXiv v3, pp. 25–31](../literature/pdf/DW13--arxiv-v3.pdf#page=25).

For each label \(g\) use the geodesic from \(o\) to \(go\).
It gives
\[
            g=a_0 u_{e_1} a_1\cdots u_{e_h} a_h,\qquad h\le D ,
\]
where the \(a_i\) lie in the corresponding vertex stabilizers.
In fact after transporting the current vertex back by the prefix to its representative, the next edge is a translate of the chosen edge by an element fixing that vertex, giving the next \(a_i\).
At the end the prefix and \(g\) send \(o\) to the same vertex, so the final difference belongs to its stabilizer.
The finite patterns of these paths, including identifications of visited vertices and edges and their orientations, can be held fixed on a set in \(\omega\).
No bound on the displacements of the individual \(a_i,u_e\) in \(Y_j\) is asserted.

Use the [auxiliary equations of C1345 v2](Yin_C_A1345_v2.md#passing-from-paths-to-the-stack), evaluating each path from right to left, with the scalar coefficient at the original output.
Give each private input and original output the point \(p\) in \(Y\).
Assign to each auxiliary input the image of \(p\) under the suffix which that variable represents.
In detail the auxiliary values for a path of positive length applied to the input \(\xi\) are
\[
            y_h=a_h\xi,\qquad z_i'=u_{e_i}y_i,\qquad
                   y_i=a_i z_{i+1}'\quad(i<h).
\]
Here primes distinguish variables from the scalar parameter tuple.
Compute their points by the same formulas with \(\xi\) replaced by \(p\) and the action used at every step.

Each equation defining \(y_i\) is given its output variable's point.
Both its terms transport the corresponding input points exactly to that point.
At the original output the last operation \(a_0\) carries the point of \(z_1'\) to \(gp\), within \(D\) of \(p\).
This also holds for a term with no crossings by using the original input instead.
Thus the rectangular vertex matrices \(X_1\) have entries as in [C1350 (1)](Yin_C_A1350_v1.md#allowed-labels-at-a-list-of-points) over their respective vertex stabilizers.
This includes the scalar entries in \(E\).
For a crossing \(e\), transport the terminal incidence to the initial one by \(u_e\) on the operators and on the assigned points.
On the edge row the two resulting input points coincide, so the integer difference has allowed entries over the edge group.
For a reversed crossing first multiply that row by \(u_e\) for the chosen forward orientation, giving the same pair of points in reverse order.
Use the common point of the two terms for that row.
These are the rows \(X_2\) of C1345 with their unitary changes.

Conjugation by \(u_e\) takes the trials of the edge group represented at \(w\) to its trials at \(v\) with the transported points.
Indeed it takes allowed labels to allowed labels in both directions by isometry, and therefore takes their regular operations to the corresponding ones.
All coset inclusions preserve the spectral data by [C373 v3](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients).

### The stack with the new trials

We verify the use of [C1345 v2 (2)–(5)](Yin_C_A1345_v2.md#subordination-on-a-fixed-list-of-inputs) because the allowed entries now depend on both indices of the matrix.
Use the same full base algebra of the private scalar blocks and the separate incidence blocks over the respective edge von Neumann algebras.
Its freeness calculation and positive subordination inequality apply unchanged to the two row systems, which are bounded at each site.
Write \(Z=(X_1;X_2)\), \(T=Z^* Z\), \(A_i=X_i^* X_i\), and \(\nu_j\) for the kernel dimension of \(Z_j\).
Choose arbitrary \(0<s_j\le1\) and use the metric \(C_j=E_{\mathrm{base}}((T_j+s_j I)^{-1})^{-1}\).

It has lower bound \(s_j I\) and an upper bound \((\|T_j\|+1)I\) whose logarithm has zero class modulo \(L\), by the finite lists of terms and the choice of \(E\).
Writing \(\ell=\mathrm t\log\) in the sum trace, [C1345 v2 (2)](Yin_C_A1345_v2.md#subordination-on-a-fixed-list-of-inputs) gives
\[
             [\ell(T+sI)]\ge
                       [\ell(C)]+\sum_{i=1}^2[\ell(A_i+C)-\ell(C)].
\]

For each vertex use the trials of C1350 on its whole list of points.
They have the measurement and direct sum properties of [C1344](Yin_C_A1344_v1.md#a-finite-flag-and-a-measurement), including for a vertex having no crossings in use.
The optimizer therefore splits along the private and incidence blocks of the metric, since the trials admit all signs and direct sums along **that** partition.
On each incidence it equals the optimizer over the edge with that incidence's points by C1350.
After the above transport, the two incidence flags are exactly the flags on a pair for the edge calculation of \(X_2\), again by block signs and direct sums.
On private coordinates the contribution to the second difference of logarithms is zero.
This reasoning never splits the metric within an incidence.

Consequently for \(W_t\) the combined flag, \(b=[-\log s_j]\), one has
\[
           [\ell(T+sI)]\ \ge\
              \int_0^b \big(r(X_1 W_t)+r(X_2 W_t)-d(W_t)\big)\,dt .
\]
Here \(d(W_t)\) is the trial dimension and \(r\) denotes the ranks of the restrictions.
These finite sums are precisely [C1345 v2 (3)](Yin_C_A1345_v2.md#matching-the-optimizing-subspaces).
Indeed kernel trials, addition costs and measurement logarithms for the specified rows are supplied by C1350.
At each interval the integrand is at least \(-\nu_j\) on a set in the ultrafilter by intersecting the two kernels within the trial.
Use ordered representatives of the finitely many endpoints before passing to classes as in C1345 v2 (4)–(5), with a vanishing interval of zero class costing zero since the dimensions are bounded.
Thus \([\ell(T+sI)-\nu_j\log s_j]\ge0\).

The same expression before brackets is at most the input size times \(\log(1+\|T_j\|)\).
It decreases at each site to \(2\mathcal P(Z_j)\) as \(s_j\downarrow0\).
The stack is a group ring matrix in the individual determinant class already proved.
Taking the \(s_j\) small enough to approximate these finite limits within one gives \([\mathcal P(Z_j)]=0\).
The [unit triangular elimination in C1345 v2](Yin_C_A1345_v2.md#passing-from-paths-to-the-stack) now gives \([\mathcal P(B_j)]=0\), since all auxiliary sizes are fixed and every scalar and group entry has positive log norm of zero class.
This contradicts \(\mathcal P(B_j)=-M_j\).
It completes the induction.

### Integral entries, loops and rank

At integral entries the nonzero polynomial values on the real coordinates have modulus at least one.
Their upper bounds by fixed powers of two plus the coefficient sum, with fixed multipliers, give (3), taking the finite maximum for at most \(u\) terms and using \(\mathcal P(0)=0\).

For graphs, the Bass–Serre action has the given vertex stabilizers up to conjugation.
A based path word moves the chosen lift of the base vertex by at most the number of traversals, by successively lifting those traversals.
This proves consequence 1.
For consequence 2 use the rank denominator bound above with the additional index factor dividing \((l!2^l)!\) for the reduction to actions without permutations or inversions, by [C399 v4 (4)](Yin_C_A0399_v4.md#the-two-operations).
Finite group words have the same identity tests on a set in the ultrafilter as in the algebraic ultraproduct.
This gives joint star moment convergence, and the letters are unitary.
Thus (2) gives both conclusions by [C1348](Yin_C_A1348_v1.md#statement).

## Current assessment

[Selected decision](#decision-reviewed-bounded-displacements)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-23T02:32 |
| status | open |
| reason | The uniform induction with a different point at each occurrence and the consequences await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All actions and label choices, bounds (2)–(3), graphs and moving ranks. |
| argument | [Argument](#argument) | Reductions, bounded displacement subgroups and copies, induction with the new trials, stack estimate and consequences. |
| dependency | [C1350](Yin_C_A1350_v1.md#statement) | Measurements, common incidence flags and direct sums with distinct points per coordinate. |
| dependency | [C1349](Yin_C_A1349_v1.md#scalar-field) | Scalar choice at a proper error scale and ring hypotheses for C1350. |
| dependency | [C1348](Yin_C_A1348_v1.md#statement) | Simultaneous rank loci and exact ranks at moving parameters. |
| dependency | [C1347 v2](Yin_C_A1347_v2.md#products-of-trees) | Class membership, denominator induction without permutations or inversions, individual determinant class. |
| dependency | [C1345 v2](Yin_C_A1345_v2.md#argument) | Row placement, subordination estimate, ordered sum and elimination with the lattice hypotheses verified here. |
| dependency | [C1344](Yin_C_A1344_v1.md#a-finite-flag-and-a-measurement) | Finite sums, direct sum trials and the logarithmic inequality. |
| dependency | [C1271](Yin_C_A1271_v1.md#statement) | Polynomial bound for the initial case of zero trees. |
| dependency | [C399 v4](Yin_C_A0399_v4.md#statement) | Rank denominators, hierarchy and regular subgroup intersection. |
| dependency | [C399 v3](Yin_C_A0399_v3.md#classes-and-tree-actions) | Tree presentation, free actions and the locally indicable initial case by conclusion 1. |
| dependency | [Diekert and Weiß](../literature/pdf/DW13--arxiv-v3.pdf#page=25) | Pages 25–31 on paths, stabilizers and tree actions. |
| dependency | [C373 v3](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Preservation of spectral laws on passing to an overgroup. |
| dependency | [Luc22 U1](../audits/literature/Luc22/Yin_U001.md#transfers-and-finite-group-calculations) | Restriction of scalars at finite index. |

### Decision reviewed-bounded-displacements

| Field | Value |
| --- | --- |
| date | 2026-12-23T02:39 |
| status | proved |
| reason | I accept (2) and (3) and their rank consequences. The induction matches the two sets of trials at each crossing by carrying the points in the remaining factors along the actual suffixes. The constants are existential and can depend on the displacement bound. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All actions and label choices, bounds (2)–(3), graphs and moving ranks. |
| argument | [Argument](#argument) | Reductions, bounded displacement subgroups and copies, induction with the new trials, stack estimate and consequences. |
| dependency | [C1350](Yin_C_A1350_v1.md#statement) | Measurements, common incidence flags and direct sums with distinct points per coordinate. |
| dependency | [C1349](Yin_C_A1349_v1.md#scalar-field) | Scalar choice at a proper error scale and ring hypotheses for C1350. |
| dependency | [C1348](Yin_C_A1348_v1.md#statement) | Simultaneous rank loci and exact ranks at moving parameters. |
| dependency | [C1347 v2](Yin_C_A1347_v2.md#products-of-trees) | Class membership, denominator induction without permutations or inversions, individual determinant class. |
| dependency | [C1345 v2](Yin_C_A1345_v2.md#argument) | Row placement, subordination estimate, ordered sum and elimination with the lattice hypotheses verified here. |
| dependency | [C1344](Yin_C_A1344_v1.md#a-finite-flag-and-a-measurement) | Finite sums, direct sum trials and the logarithmic inequality. |
| dependency | [C1271](Yin_C_A1271_v1.md#statement) | Polynomial bound for the initial case of zero trees. |
| dependency | [C399 v4](Yin_C_A0399_v4.md#statement) | Rank denominators, hierarchy and regular subgroup intersection. |
| dependency | [C399 v3](Yin_C_A0399_v3.md#classes-and-tree-actions) | Tree presentation, free actions and the locally indicable initial case by conclusion 1. |
| dependency | [Diekert and Weiß](../literature/pdf/DW13--arxiv-v3.pdf#page=25) | Pages 25–31 on paths, stabilizers and tree actions. |
| dependency | [C373 v3](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Preservation of spectral laws on passing to an overgroup. |
| dependency | [Luc22 U1](../audits/literature/Luc22/Yin_U001.md#transfers-and-finite-group-calculations) | Restriction of scalars at finite index. |
| review | [R1306](../audits/reviews/Yin_R_A1306_v1.md#finding) | Independent verification of the full statement and argument, including individual point choices, the uniform hypotheses on the groups of copies, the stack and moving ranks. |
