---
author: Yin
---

# Linear systems with any finite number of subgroup constraints

For A0006 v2 on S49, [C2748](Yin_C_A2748_v1.md#statement) cuts a sum of cosets in two directions down to a locally indicable subgroup.
Here we do this for arbitrarily many directions at once, even with a system of equations over the division ring.
The induction also gives a linear separation result with a uniform bound on the number of terms.
Both steps use the same array of equations with independent free letters.

## Statement

### Restricting the unknowns

Write \(U_G\) for the affiliated algebra of a discrete group \(G\) in the left regular representation, and \(D_G\) for the actual division closure of \(\mathbb C G\) there.
For a locally indicable group \(J\), meaning that each nontrivial finitely generated subgroup maps onto \(\mathbb Z\), \(D_J\) is a division ring.
For a left coset \(aL\) write \(D[aL]=aD_L\), independent of the representative, and set \(D[\varnothing]=0\).
Use the natural inclusions of subgroup algebras by decomposition on right cosets.

Suppose \(J\le G\) is locally indicable.
Let \(H_1,\ldots,H_m\) be arbitrary subgroups of \(G\).
Take \(p\ge1,\ m\ge0\), finite widths \(d_i\ge0\), columns \(b,v_{ij}\in D_J^p\) and elements \(g_{ij}\in G\) for \(1\le i\le m,\ 1\le j\le d_i\).
Then
\[
  \boxed{\quad
  b\in \sum_{i,j} v_{ij}g_{ij}U_{H_i}
   \quad\Longleftrightarrow\quad
  b\in \sum_{i,j} v_{ij} D[J\cap g_{ij}H_i] .
  \quad}                                                               \tag{1}
\]
On each side a column is multiplied on the right by a single scalar unknown, the same in all its rows.
The sums are algebraic, including for unbounded operators.
There is no torsion or rank assumption on \(G\).
In particular, with \(p=1\) and every \(v_{ij}\) equal to the unit, (1) gives the intersection of \(D_J\) with any finite sum of translated subgroup affiliated algebras.

### Separating a point from a sum

Let instead \(H_i\le J\), with \(J\) locally indicable and \(p,m,d_i,b,v_{ij}\) as above.
If
\[
                        b\notin V=\sum_{i,j} v_{ij}D_{H_i},
\]
there is a locally indicable overgroup \(J'\ge J\) and an operator on columns
\[
              L(z)=\sum_{s=1}^{q} A_s z h_s,\qquad
              A_s\in D_{J'}^{1\times p},\quad h_s\in J',
              \qquad L(V)=0,\quad L(b)\ne0.                            \tag{2}
\]
For every integer \(d\ge1\) bounding all \(d_i\), we can take \(q\le B_m(d)\), where
\[
          B_0(d)=1,\qquad N_m(d)=d B_{m-1}(d)+1,\qquad
          B_m(d)=N_m(d) B_{m-1}(N_m(d)d)\quad (m\ge1).
\]
In particular this bound is independent of the column height \(p\).
The operator is complex linear.
We need the form in (2) to control the rank after applying it separately to many columns.

## Argument

We prove both assertions by induction on \(m\), simultaneously for all the indicated groups, sizes and labels.
For \(m=0\) the sum is zero and a nonzero entry can be selected by a single row.
Assume both assertions for \(m-1\).
We first prove a common implication for an array of \(N=N_m(d)\) equations.
We use only the two induction hypotheses in proving that implication.

### The array

Use the data of (1).
Write \(H=H_1,\ r=d_1,\ V_a=v_{1a},\ g_a=g_{1a}\) for \(1\le a\le r\).
Let \(M\) be free on \(N\) disjoint copies of \(G/H\), with \(G\) translating the positions in each copy.
Use the groups
\[
       \widetilde W=M\rtimes G,\qquad W=M\rtimes J,\qquad C=J\cap H,
       \qquad K_i=M\rtimes(J\cap H_i)\quad(i>1).
\]
The group \(W\) is locally indicable.
Indeed a nontrivial finitely generated subgroup either has nontrivial image in \(J\) or lies in a free group and is free by the free action on the basis tree, as in C2748.
For any locally indicable subgroup the assertion about the division ring, which also equals the regular closure, follows from C1436 with trivial kernel.

Let \(t_l\) be the free letter at \(H\) in copy \(l\) and put \(u_{la}=g_a t_l g_a^{-1}\in M\).
For \(i>1\) retain just the pairs \((i,j)\) with \(J\cap g_{ij}H_i\ne\varnothing\) in sums marked by a prime and choose \(c_{ij}\) in that intersection.
For \(i=1\) let \(I\) consist of those \(a\) with nonempty intersection and choose \(s_a\in J\cap g_aH\) for \(a\in I\).

We claim that the right side of (1) follows if we can solve
\[
      b t_l=\sum_{a=1}^{r} V_a u_{la} Y_a+
                     \sum_{i>1,j}' v_{ij}c_{ij} Z_{ijl},
               \qquad 1\le l\le N,                                    \tag{3}
\]
where \(Y_a\in D_W\) is independent of \(l\), and \(Z_{ijl}\in D_{K_i}\).
In particular there is no support requirement on \(Y_a\) within \(W\).

### Differentiation and a simultaneous linear map

For each \(k=1,\ldots,N\) there is a derivation
\[
             \partial_k:D_W\longrightarrow D_W\otimes_{D_C}D_W
\]
with the outer bimodule actions, killing \(D_J\), with \(\partial_k t_l=\delta_{kl}(1\otimes1)\) and vanishing on letters outside the \(J\)-orbit of \(t_k\).
We recall the localization argument of [C2748](Yin_C_A2748_v1.md#differentiation-at-one-orbit).
In a graph with one vertex \(J\) take a loop for each \(J\)-orbit of basis positions, centralizing the stabilizer of the chosen representative.
This gives \(W\) since all translated letters are obtained by conjugation and independence of the translating element is precisely the stabilizer relation.
Choose each \(t_l\) as representative of its own orbit.
Use the actual division rings at the vertex and edges.
Their graph ring has regular closure \(D_W\) in \(U_W\), since the group ring is included and the vertex and edge rings already lie in \(D_W\).
Condition (H) of C398 holds by C1596 part 2 applied to each projection over \(D_W\) as its own range projection, with trivial kernel and bound one.
Hence C398 part 1 realizes \(D_W\) by universal matrix localization.
The indicated derivative respects every edge relation since \(c\otimes1=1\otimes c\) for \(c\in D_C\).
The upper triangular map with evaluation on both diagonals and derivative above them inverts every matrix in the localization list by the diagonal test.
It extends to \(D_W\), and uniqueness on each diagonal gives the stated derivation.

In particular
\[
  \partial_k u_{la}=
  \begin{cases}
     \delta_{kl}(s_a\otimes (s_a)^{-1}) & a\in I,\\
     0 & a\notin I .
  \end{cases}
\]
Also each \(\partial_k Z_{ijl}\) is a finite sum of tensors
\[
                   w h\otimes h^{-1}z,\qquad
                h\in J,\quad w,z\in D_{K_i}.                          \tag{4}
\]
Indeed \(D_{K_i}\) is generated as a division ring by \(J\cap H_i\) and the free letters.
Each nonzero letter derivative is \(h\otimes h^{-1}\) and the asserted span is a \(D_{K_i}\)-bimodule, so the product and inverse rules give (4).

Fix such expansions for all indices, and list the right factors \(x_f=h_f^{-1}z_f\) with their subgroup indices \(i_f\).
There is a single left \(D_C\)-linear map \(\phi:D_W\to D_C\) such that
\[
              \phi(1)=1,\qquad
              \phi(x_f)\in D[C\cap h_f^{-1}K_{i_f}]\quad\text{for all }f.
                                                                         \tag{5}
\]
To see this, take a basis of the left \(D_C\)-linear relations on the finite list \(1,(x_f)_f\).
Write the associated equations with the constant term on the right, using one unknown for each \(f\).
Their columns and right side are over \(D_C\).
They have a solution with each unknown in \(h_f^{-1}U_{K_{i_f}}\), namely the listed factors.
Add a zero equation if necessary.
Apply (1) for \(m-1\) in ambient group \(W\) with distinguished subgroup \(C\) and the remaining groups \(K_i\).
The widths here can be larger than \(d\).
The new values satisfy (5) and respect every relation, so they define the map on the span with the prescribed image of the unit.
Extend by zero on a left vector space complement.

### The rank comparison

Apply \(\partial_k\) to (3) and contract by \(u\otimes v\mapsto u\phi(v)\), well defined by left linearity.
In (4) the contracted tensor lies in \(D_{K_i}\) since \(h\phi(h^{-1}z)\in D_{K_i}\).
Write the contracted derivatives of \(Z_{ijl}\) and \(Y_a\) as \(z'_{ijlk}\in D_{K_i}\) and \(y'_{ak}\in D_W\), respectively.
We get
\[
  \begin{split}
      b_0&=b-\sum_{a\in I} V_a s_a\phi((s_a)^{-1}Y_a)\in D_J^p,\\
      \delta_{lk}b_0-\sum_{i>1,j}'v_{ij}c_{ij}z'_{ijlk}
                 &=\sum_{a=1}^r V_a u_{la} y'_{ak}.                  \tag{6}
  \end{split}
\]
The right-hand side as a \(pN\)-by-\(N\) matrix with \(p\)-row blocks has rank at most \(r\) over \(D_W\) by this factorization.
In particular \(y'_{ak}\) is the same in all block rows.

If \(b_0\notin\sum_{i>1,j}' v_{ij}c_{ij}D_{K_i}\), apply (2) for \(m-1\) in \(W\) with these columns of widths at most \(d\).
Apply the resulting operator separately to each \(p\)-row block of each column in (6).
The left-hand side becomes a diagonal \(N\)-by-\(N\) matrix with the same nonzero entry on every diagonal position.
For each term of (2) the right-hand side is multiplied on the left by a block diagonal matrix with row \(A_s\) in each block and on the right by \(h_s I_N\).
The factorization still bounds the rank of each such term by \(r\) over the larger division ring.
Hence \(N\le r B_{m-1}(d)\), contrary to its choice.

Consequently \(b_0\in\sum_{i>1,j}' v_{ij}c_{ij}D_{K_i}\).
Apply (1) for \(m-1\) in \(W\) with distinguished subgroup \(J\).
Since \(c_{ij}\in J\) and \(J\cap K_i=J\cap H_i\), this gives
\[
                        b_0\in\sum_{i>1,j}' v_{ij}c_{ij}D_{J\cap H_i}.
\]
The terms subtracted in (6) already have the required form \(V_a s_a D_C\).
This proves the implication from (3).

### Obtaining the array for (1)

Suppose the left side of (1) holds with unknowns \(x_{ij}\in g_{ij}U_{H_i}\).
Multiply on the right by \(t_l\) in \(U_{\widetilde W}\) for each \(l\).
Since \(t_l\) commutes with \(H\), it commutes with \(U_H\) by affiliated calculus.
Thus \(x_{1a} t_l=u_{la}x_{1a}\).
For \(i>1\) we have \(x_{ij}t_l\in g_{ij}U_{M\rtimes H_i}\).
Write \(e_l(v)\) for insertion of a column \(v\) in block \(l\) with zeros elsewhere, and let
\[
          A=(V_a u_{la})_{l,a}\in M_{pN,r}(D_W),\qquad
          S(z)=\sum_{l=1}^N e_l(z)t_l .
\]
Choose a square matrix \(P\) over \(D_W\) with kernel the image of \(A\) on right column spaces by projecting onto a complement of that image.
This includes the zero image case.
Since \(PA=0\), the equations give
\[
          P S(b)=\sum_{i>1,j,l} P e_l(v_{ij})\, x_{ij} t_l .          \tag{7}
\]
Apply (1) for \(m-1\) with distinguished subgroup \(W\) of \(\widetilde W\) and the remaining groups \(M\rtimes H_i\).
The right side now uses one scalar unknown per triple of indices.
Projection to \(G\) shows
\[
     W\cap g_{ij}(M\rtimes H_i)=
     \begin{cases}
           c_{ij}K_i&J\cap g_{ij}H_i\ne\varnothing,\\
           \varnothing&\text{otherwise}.
     \end{cases}
\]
Thus (7) holds with \(x_{ij}t_l\) replaced by \(c_{ij}Z_{ijl}\) on the retained indices and zero elsewhere.
The difference \(S(b)-\sum_{i>1,j,l}'e_l(v_{ij})c_{ij}Z_{ijl}\) is now over \(D_W\) and killed by \(P\).
It equals \(AY\) for some \(Y\in D_W^r\), as needed for (3).
The reverse implication in (1) follows from the inclusions on the intersection cosets.

### Obtaining the separator for (2)

Use the same construction with \(G=J,\ g_{ij}=1,\ c_{ij}=1\).
Here \(K_i=M\rtimes H_i\) for \(i>1\).
The map \(T(z)=P S(z)\) kills \(V_a D_H\) for each \(a\), since \(t_l\) centralizes \(D_H\) and \(u_{la}=t_l\).
It maps the remaining summands of \(V\) into
\[
                          V'=\sum_{i>1,j,l} P e_l(v_{ij}) D_{K_i}.
\]
We have \(T(b)\notin V'\), since membership would give (3) by the kernel property of \(P\), and hence \(b\in V\).
Use (2) for \(m-1\) in \(W\) with the widths bounded by \(Nd\).
Compose its separator with \(T\).
In each term the new row coefficients are obtained by multiplying by \(P e_l\), viewing \(e_l\) as the insertion matrix, and the right multipliers become \(t_l h_s\).
There are at most \(N B_{m-1}(Nd)\) terms.
This proves (2) and completes the induction.

## Current assessment

[Selected decision](#decision-reviewed-finite-systems)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T14:05 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equivalence (1) with unrestricted finite systems in any ambient group and the uniform separation bound (2). |
| argument | [Argument](#argument) | Induction using the array (3), a simultaneous contraction for all tensor factors, the rank comparison (6) and elimination (7). |
| dependency | [C2748](Yin_C_A2748_v1.md#decision-reviewed-two-directions) | The graph presentation and the derivation at one orbit, repeated on disjoint copies of the coset space. |
| dependency | [C1436](Yin_C_A1436_v1.md#decision-reviewed-finite-denominator) | Division rings and regular closures for locally indicable groups with complex coefficients. |
| dependency | [C398](Yin_C_A0398_v1.md#decision-reviewed-graph-localization) | Part 1 for the graph ring and extension to the division ring by the triangular map. |
| dependency | [C1596](Yin_C_A1596_v1.md#decision-reviewed-finite-support-formulas) | Part 2 with trivial normal subgroup for the edge support hypothesis. |

### Decision reviewed-finite-systems

| Field | Value |
| --- | --- |
| date | 2026-12-31T14:09 |
| status | proved |
| reason | The independent review verifies the localization and contraction, the common implication from the array, the rank comparison with a uniform number of terms and the two uses of induction. No rank or torsion hypothesis on the ambient group is needed in (1). |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equivalence (1) with unrestricted finite systems in any ambient group and the uniform separation bound (2). |
| argument | [Argument](#argument) | Induction using the array (3), a simultaneous contraction for all tensor factors, the rank comparison (6) and elimination (7). |
| dependency | [C2748](Yin_C_A2748_v1.md#decision-reviewed-two-directions) | The graph presentation and the derivation at one orbit, repeated on disjoint copies of the coset space. |
| dependency | [C1436](Yin_C_A1436_v1.md#decision-reviewed-finite-denominator) | Division rings and regular closures for locally indicable groups with complex coefficients. |
| dependency | [C398](Yin_C_A0398_v1.md#decision-reviewed-graph-localization) | Part 1 for the graph ring and extension to the division ring by the triangular map. |
| dependency | [C1596](Yin_C_A1596_v1.md#decision-reviewed-finite-support-formulas) | Part 2 with trivial normal subgroup for the edge support hypothesis. |
| review | [R2737](../audits/reviews/Yin_R_A2737_v1.md#finding) | Complete independent verification of (1) and (2) including all finite widths, arbitrary ambient groups and the simultaneous induction. |
