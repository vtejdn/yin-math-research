---
author: Yin
---

# Splitting the overlap of a kernel vector between two later subgroups

For A0006 v2 on S49, [C2751](Yin_C_A2751_v1.md#subgroup-lists) assigns all the pieces at a nonamenable step to one later group.
We give a step where this group need not exist.
The new rows can be unbounded, so after the split we use intersections of spaces of affiliated operators.

## Statement

### Tracial limit

As in C2751, let \(G\) be a discrete group with a finite generating marking, and \(u_l\) corresponding unitary tuples in finite von Neumann algebras with faithful normal tracial states.
Suppose
\[
       \tau_l(w(u_l))\longrightarrow\mathbf1_{\{w(G)=1\}},\qquad
       \operatorname{rk}(w(u_l)-I)\longrightarrow0
                                      \text{ if }w(G)=1
\]
for every word \(w\).
Use regular left convolution, regular probability trace on groups and the sum trace on matrices.
Rank is trace of the range projection.
Say that \(L\le G\) has rank convergence when the ranks of each fixed complex group-ring matrix over \(L\) evaluated on word lifts at \(u_l\) converge to its rank on \(L\).
The word tests make this independent of the chosen lifts.

Use affiliated algebras \(U_L\), actual star-regular closures \(R_L\) of \(\mathbb C L\), and trace preserving subgroup expectations \(\mathbb E_H\) on bounded entries.
All subgroups refer to the limit.
Locally indicable means that every nontrivial finitely generated subgroup maps onto \(\mathbb Z\).

### Lists and estimate

One can take any finite number of amenable subgroups, **two locally indicable subgroups** and **one arbitrary subgroup with rank convergence**.
No condition on their intersections is needed for this example.

More generally take a finite ordered list \(L_1,\ldots,L_s\) with rank convergence on each group.
Allow the lists of C2751.
Also allow a list with an index \(1\le b\le s-2\) as follows.

* Before \(b\) impose the conditions of C2751, using an initial segment of amenable groups followed by its steps with one designated subgroup.
  Test those conditions against the entire remaining list.
* At \(b\) require \(L_b\) locally indicable.
  Choose \(H,K\le L_b\) with \(H\le L_j,\ K\le L_k\) for two distinct \(j,k>b\).
  For each \(h>b\), \(L_b\cap L_h\) must have intersection of finite index in it with at least one of \(H,K\).
* At each \(b<i<s\) require that all \(L_i\cap L_h\) for \(h>i\) are pairwise commensurate, so the intersection of any two has finite index in each.
  For one \(h_0>i\), put \(J_i=L_i\cap L_{h_0}\) and require
  \[
                   s(\mathbb E_{J_i}(p))\in M_d(R_{J_i})
                 \quad\text{for every projection }p\in M_d(R_{L_i}),
                                     \quad d\ge1,                     \tag{1}
  \]
  where \(s\) on a positive matrix denotes support.
* The last group needs only rank convergence.

For a complex word matrix \(A\) with \(n\) inputs let \(h_A\) be the dimension of the closed right invariant span of the square summable kernel vectors of \(A_G\) supported on finite unions of left cosets of groups on an allowed list.
The list can vary with the vector.
Then
\[
       \boxed{\quad\operatorname{rk} A_G
          \le\liminf_l\operatorname{rk} A(u_l)
          \le\limsup_l\operatorname{rk} A(u_l)
          \le n-h_A .\quad}                                         \tag{2}
\]
In particular a subsequence of injective matrices excludes every nonzero such vector at the limit.
For an integral template on converging torsion-free markings with \(h_A=\nu(A_G)\), assertion 1 of C2733 implies a common finite lower bound on the logarithmic integrals with zero omitted.
Here \(\nu\) is nullity.

## Argument

### What has to be lifted

Use the row assertion C2751 (4).
We describe the changes to its hypotheses at each stage.
In the product of the affiliated rings modulo sequences of rank tending to zero, use \(\bar r\) for the upper limit of ranks and tildes for lifts of specified sums and products of regular expressions on the listed groups and of group labels.
By C2751 there are compatible homomorphisms on the local regular closures, and its (3) gives the lower limit inequality for ranks of these presentations.
A subgroup of a group with rank convergence inherits that property, using the embedding on right cosets.

Consider a homogeneous row system with coefficient matrix \(D\) on the right, the variables in blocks on the groups of the list.
In a block at \(L_i\), allow coefficients which are sums of \(a g\) with \(a\in R_{L_i}\), \(g\in G\).
Up to and including the step at \(b\), use square summable variables and bounded coefficients in the sense that all the \(a\) are bounded, with polynomial coefficients in rows of the initial amenable segment.
Once the step at \(b\) has been taken, allow arbitrary affiliated variables over the respective groups and remove the boundedness requirement on the local coefficients.
For a given solution and \(\epsilon>0\) we seek a finite matrix \(T\) presented by such local expressions and products with the given solution in its left \(U_G\)-row span and
\[
                         \bar r(\widetilde T\widetilde D)<\epsilon .   \tag{3}
\]

We use induction from the end of the list.
At the current \(L=L_i\), write the equations as
\[
                    x B J+z A'=0,\qquad P=I-B^\dagger B,             \tag{4}
\]
by collecting each output on distinct right cosets \(L g\) for the row block \(x\) on \(L\).
The remaining variables are \(z\), the entries of \(B\) are over \(R_L\), the matrix \(J\) reinserts the representatives and the dagger is the matrix relative inverse.
At the last group this gives \(xB=0\) even for affiliated entries.
Indeed a sum on distinct right cosets with coefficients in a row \(a\) over \(U_L\) can be multiplied on the left by the affiliated unit \((I+aa^*)^{-1/2}\in U_L\).
The resulting coefficients are bounded, so uniqueness follows by disjoint Fourier supports.
The rows of \(I-BB^\dagger\) give the required matrix, including after lifting.

### The steps after the split

At \(b<i<s\) the first term of (4) in each output is a common element of two lists of right cosets with affiliated coefficients.
The first list uses \(L\) and the other uses the later groups.
In each nonempty intersection \(L g\cap L_h f\) the direction is \(L\cap L_h\).
Use adjoints in C1931 (2), applicable by commensurability, to express the common element as a sum of affiliated terms on the actual intersections.
Use C1928 (2) if no intersection is nonempty, and zero directly for an empty list.
By uniqueness on distinct \(L g\) this gives the individual entries of \(xB\) after removing their representatives.
Each such entry is a sum on right cosets of the groups \(L\cap L_h\) in \(L\).

Subdivide these cosets by \(L\cap L_h\cap J_i\).
This works on affiliated coefficients too, by the finite index expansion of [C399 v4](Yin_C_A0399_v4.md#coset-matrices-and-finite-index) after adjoints.
Thus
\[
                        xB=y C,\qquad y C P=0                         \tag{5}
\]
with \(C\) over \(\mathbb C L\) and \(y\) over \(U_{J_i}\).
Let \(q\) be the range projection of \(C P\), and \(\pi=s(\mathbb E_{J_i}(q))\).
By (1) it is over \(R_{J_i}\).
The kernel projection of \(y\) is over the subgroup and dominates \(q\), hence dominates \(\pi\) by faithfulness of the expectation.
Thus \(y\pi=0\) and \(\pi C P=C P\), exactly as in C2751.
Take the reduced equations
\[
                           y C J+z A'=0,\qquad y\pi=0 .
\]
Assign \(y\) to \(L_{h_0}\).
The new coefficients meet the required condition, and the lift of \(\pi\) agrees on the two groups.
As in C2751 (7) apply induction with tolerance \(\epsilon/4\) and take a resulting stack \([Y,Z]\).
Use the upper rows \([Y C B^\dagger,Z]\) and the lower rows \([I-BB^\dagger,0]\) for (3).
The original row is in their span since \(x=y C B^\dagger+x(I-BB^\dagger)\).
In the lift the lower rows have zero residual, and the upper residual is the lift of \(Y C J+Z A'-Y\pi C P J\).
Its upper rank is less than \(\epsilon/2\) by the two reduced equations, since each residual block is a column restriction of their joint residual.
This step did not require a function representative for any of the new variables.

### The two assignments at the split

At \(i=b\) the variables in (4) are still square summable and the local coefficients bounded.
Thus by (4) each position appearing in an entry of \(xB\) must, after its translation to the corresponding output, also occur on some later coset.
Removing the representative as above gives right cosets of \(L\cap L_h\) inside \(L\).
By the finite index hypothesis we can cover them by finitely many right cosets of \(H\) or \(K\) inside \(L\).
Assign each position once and split the entries accordingly.
We have
\[
              x B=y_H C_H+y_K C_K,\qquad
                  y_H C_H P+y_K C_K P=0,                              \tag{6}
\]
with the two rows over \(U_H,U_K\) and \(C_H,C_K\) over \(\mathbb C L\).

Here \(R_L=D_L\) is a division ring by local indicability as in C2754.
Apply C2754 (3) to the second equation of (6), with \(C_H P,C_K P\) as its two matrices.
We obtain
\[
 \begin{split}
          y_H&=u A_H+w F_H,\qquad y_K=v A_K+w F_K,\\
          A_H C_H P&=0,\qquad A_K C_K P=0,\qquad
                            (F_H C_H+F_K C_K)P=0 .                   \tag{7}
 \end{split}
\]
Here \(u,v,w\) are over \(U_H,U_K,U_{H\cap K}\), respectively, and each subscript on \(A,F\) specifies its subgroup division ring.
In particular all three matrix identities in (7) hold after lifting in \(L\).

Introduce two copies \(w_1,w_2\) of the row \(w\).
Write
\[
              Y_0=u A_H C_H+v A_K C_K+w_1 F_H C_H+w_2 F_K C_K .
\]
Use the reduced system
\[
                      Y_0 J+z A'=0,\qquad w_1-w_2=0 .               \tag{8}
\]
It has the indicated solution by (6) and (7).
Assign \(u,w_1\) to \(L_j\) and \(v,w_2\) to \(L_k\).
Each new coefficient in the first equation is a sum of local regular coefficients followed by translations, because \(C_H,C_K,J\) are polynomial.
The equality in (8) uses only constant coefficients.
The two copies allow us to retain the correct subgroup for both kinds of multiplier, which need not lie in a common later group.

Apply the already proved induction for the suffix with tolerance \(\epsilon/4\).
Denote the corresponding blocks of the resulting stack by \(U,V,W_1,W_2,Z\).
Let \(Y\) be the expression for \(Y_0\) evaluated on its first four blocks.
Take
\[
                         T=
                           \begin{pmatrix}
                              Y B^\dagger& Z\\
                              I-B B^\dagger&0
                           \end{pmatrix}.
\]
It recovers the original solution by \(x=Y_0 B^\dagger+x(I-B B^\dagger)\).
The lifted upper residual is the lift of
\[
                 Y J+Z A'-Y P J
                =Y J+Z A'-(W_1-W_2) F_H C_H P J .
\]
This identity uses (7) with compatible lifts on \(H,K\) and therefore holds in the quotient.
As before it costs at most the sum of the upper ranks of the two residual blocks of (8), and the lower rows cost zero.
This proves (3) at the split.

### The earlier groups and the dimension

At all earlier steps apply the induction in C2751 from its (5) through (7).
Before the split each reduction preserves square summability, with polynomial coefficients on the amenable segment and bounded local coefficients thereafter.
In particular the new equation at a step with one designated subgroup uses the bounded support projection over that subgroup.
The amenable step uses a finite matrix of polynomial kernel columns with missing dimension less than \(\epsilon/2\) for the current tolerance \(\epsilon\).
Its error is charged once for the full stack, and the other two errors each cost less than \(\epsilon/4\) by applying the next step with that tolerance.
No condition on the later construction of the stack is needed beyond (3) and recovery of the original row.

Now apply (3) to the adjoint rows of any finite family of vectors in (2), after splitting on their respective cosets and restoring the representatives as in C2751.
Distribute the tolerance among them.
The joint stack has rank at least their closed right invariant dimension and its lifted residual has upper rank less than the chosen tolerance.
The lower limit on stack rank and C2750 (4) give (2) on taking the tolerance to zero and the supremum over finite families, using Gram moments for the first inequality.
Faithfulness gives the exclusion.
The example follows by using the first locally indicable group at the split, taking \(H,K\) to be its intersections with the other two groups.
For the second locally indicable group only one intersection remains, and C2751 verifies (1) as well as the required rank convergence.
Finally C2733 assertion 1 gives integer ranks and local boundedness at constant rank, so convergence of ranks implies the stated logarithm bound, including the initial exceptions by individual finiteness.

## Current assessment

[Selected decision](#decision-reviewed-split-overlap)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T14:26 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The dimension bound (2) with the two assignments at the specified index, including the example with two locally indicable groups and one arbitrary group with rank convergence. |
| argument | [Argument](#argument) | The affiliated suffix, recovery at the split with two copies of the shared row, the initial reductions and transfer of dimension. |
| dependency | [C2751](Yin_C_A2751_v1.md#decision-reviewed-ordered-elimination) | Tracial setting, ordered lists, graph estimates, the row induction and final comparison. |
| dependency | [C1931](Yin_C_A1931_v1.md#decision-reviewed-common-direction) | Equation (2) for common values on cosets with commensurate intersection directions. |
| dependency | [C1928](Yin_C_A1928_v1.md#decision-reviewed-finite-common-support) | Equation (2) for an empty common part. |
| dependency | [C399 v4](Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) | First-column formula for affiliated operators at a finite index inclusion. |
| dependency | [C2754](Yin_C_A2754_v1.md#decision-reviewed-affiliated-intersection) | The two subgroup equation and recovery in (3), with division and regular closures identified. |
| dependency | [C2750](Yin_C_A2750_v1.md#decision-reviewed-coset-kernels) | Inequality (4) and the interpretation of the joint rank of the adjoint rows. |
| dependency | [C2733](Yin_C_A2733_v1.md#decision-reviewed-local-low-mass) | Assertion 1 for the conditional lower bound. |

### Decision reviewed-split-overlap

| Field | Value |
| --- | --- |
| date | 2026-12-31T14:30 |
| status | proved |
| reason | The independent review verifies the division of the overlap, the two copies of the shared row, finite index expansion for unbounded variables and the error bound on the full lifted matrix. The conditional logarithm bound uses C2733 as stated. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The dimension bound (2) with the two assignments at the specified index, including the example with two locally indicable groups and one arbitrary group with rank convergence. |
| argument | [Argument](#argument) | The affiliated suffix, recovery at the split with two copies of the shared row, the initial reductions and transfer of dimension. |
| dependency | [C2751](Yin_C_A2751_v1.md#decision-reviewed-ordered-elimination) | Tracial setting, ordered lists, graph estimates, the row induction and final comparison. |
| dependency | [C1931](Yin_C_A1931_v1.md#decision-reviewed-common-direction) | Equation (2) for common values on cosets with commensurate intersection directions. |
| dependency | [C1928](Yin_C_A1928_v1.md#decision-reviewed-finite-common-support) | Equation (2) for an empty common part. |
| dependency | [C399 v4](Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) | First-column formula for affiliated operators at a finite index inclusion. |
| dependency | [C2754](Yin_C_A2754_v1.md#decision-reviewed-affiliated-intersection) | The two subgroup equation and recovery in (3), with division and regular closures identified. |
| dependency | [C2750](Yin_C_A2750_v1.md#decision-reviewed-coset-kernels) | Inequality (4) and the interpretation of the joint rank of the adjoint rows. |
| dependency | [C2733](Yin_C_A2733_v1.md#decision-reviewed-local-low-mass) | Assertion 1 for the conditional lower bound. |
| review | [R2740](../audits/reviews/Yin_R_A2740_v1.md#finding) | Full independent verification of the example, the general list conditions, all elimination steps and the dimension estimate. |
