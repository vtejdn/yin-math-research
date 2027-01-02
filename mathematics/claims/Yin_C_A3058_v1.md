---
author: Yin
---

# Separating pairs in an abelian quotient with bounded word length

For Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S117](../strategies/Yin_S_A0117.md#route), I considered on 2 January 2027 UTC rows in which two positions can have the same image in an abelian quotient.
They need not commute before projection.
By choosing the words before applying the ordered coset comparison, one can retain a full matching in which every cycle uses at most two rows.

## Statement

### A matrix of translates

Let \(\Gamma=\langle a,b\rangle\) act by automorphisms on a discrete group \(G\).
Take positions \(g_1,\ldots,g_m\) in an invariant subgroup \(D\le G\), and an equivariant homomorphism
\[
                        \pi:D\longrightarrow Z
\]
to a torsion-free abelian group with a \(\Gamma\)-action by automorphisms.
Put \(z_i=\pi(g_i)\).
Suppose the following conditions hold.

* Each value of \(z_i\) occurs at most twice.
  Each nonidentity \(z_i z_j^{-1}\) has infinite orbit.
* Whenever \(i\ne j\) and \(z_i=z_j\), the element \(g_i g_j^{-1}\) has infinite orbit.
  The subgroup \(\ker\pi\) is torsion-free.

For any subgroup \(H\le\Gamma\) of index at most \(b_0<\infty\), there are \(m\) inverse words \(h_j\in H\), meaning words in \(a^{-1},b^{-1}\), of lengths at most
\[
                 l=36b_0^2(m^{2m}+m^3)^2+b_0-1
\]
such that
\[
          M=(h_j(g_i^{-1}))_{j,i=1}^m
             \quad\text{is injective},\qquad \mathcal P_D(M)\ge0.    \tag{1}
\]
The trace in \(\mathcal P\) is the sum of regular traces over the diagonal, with zero omitted.
No order or determinant condition on \(\ker\pi\) is assumed.

### An explicit logarithmic loss

Use \(K=\{g\in G:|\Gamma g|<\infty\}\) and regular left convolution.
Take
\[
      A=\sum_i A_i g_i,\qquad A_i\in M_{k,w}(\mathcal N(K)),\qquad
                  X=AA^*,\qquad Y=E_K X
\]
where the tuple of \(A_i\) has orbit size at most \(b_0\).
Suppose the quadratic inequality
\[
      \langle X\xi,\xi\rangle
         \le e^d\sqrt{\langle (aX)\xi,\xi\rangle
                             \langle (bX)\xi,\xi\rangle},
                             \qquad d\ge0
\]
holds on all vectors.
Write \(\mathrm t\) for the summed regular trace and set
\[
       \epsilon=\exp(-2^{b_0-1}(\log(m b_0)+2d)),\qquad
                      C=m e^{2d}/\epsilon .
\]
Then the kernels of \(X,Y\) agree and
\[
 \begin{split}
      \mathcal D&=\lim_{u\downarrow0}
                 \mathrm t\big(\log(Y+uI)-\log(X+uI)\big),\\
      0&\le\mathcal D\le wm\,2^l\log C .
 \end{split}                                                         \tag{2}
\]
Their omitted logarithms differ by this amount in the extended sense of C2989.
For integral \(A\)
\[
      2\mathcal P_G(A)=\mathcal P_K(Y)-\mathcal D,\qquad
               \|Y\|_{\ell^1}\le\|A\|_{\ell^1}^2 .
\]
The exact scaled identity of C2980 v2 for injective \(X\) and \(d>0\) forces \(\eta=d\), excluding square factors and equal initial projections of the polar factors.

For example, take any action permuting sites with all orbits infinite, any torsion-free lamp group \(B_0\), the restricted direct sum \(D\) and \(G=D\rtimes J\) as in C3056, with arbitrary commuting action of \(J\).
Project the positions onto copies of a torsion-free abelian quotient of \(B_0\) at any invariant subset of sites, or use distinct such quotients on different orbits.
It suffices that each resulting position occur at most twice.
In this example \(K=J,\ b_0=1\) suffices and there is no support size in (2).
For the line and coset action of C3049 v2 with torsion-free lamps, allow arbitrary entries on the line and use one torsion-free abelian subgroup for the coset values.
Each coset part may occur at most twice, with no restriction on heights.
Here one can instead take \(D\) to be the smaller invariant product using this subgroup on the coset sites and project it onto that factor.
No invariance of this smaller \(D\) under \(J\) is necessary.

## Argument

### Choosing the translated labels

Use a return word for each point of the action on the at most \(b_0\) left cosets of \(H\), sending that point to the initial coset \(H\).
Each return has length at most \(b_0-1\) since the inverse letters generate the finite permutation image as a monoid.
In choosing the \(h_j\), impose both of the following requirements.

1. For the set of distinct quotient values \(Z_0=\{z_i\}\), all products
   \[
                       \prod_{j=1}^m h_j(v_j^{-1}),
                               \qquad v_j\in Z_0 ,
   \]
   are distinct for distinct lists of values.
2. For every equal pair \(z_i=z_{i'}\), \(i\ne i'\), the \(m\) images \(h_j(g_i g_{i'}^{-1})\) are distinct.

As in C3050 (5), proceed one row at a time.
Two quotient products with unequal choices in the new row forbid just one value of the image of the corresponding ratio, and equal choices were handled at the preceding step.
This gives at most \(m^{2m}\) tests.
For the second requirement exclude at most \(m^3\) earlier images over all pairs.
For each possible return word \(f\), impose the tests on \(h_j=fv\) before choosing \(v\).
Each forbidden equation on \(v\) specifies at most one left coset of an infinite-index stabilizer by the two orbit hypotheses.
C2983 (6) gives \(v\) of length at most \(36b_0^2(m^{2m}+m^3)^2\) avoiding them all.
Use the return from \(vH\).
This gives both requirements within the stated length.

### The matching after passing to the kernel

Use C1425 (1)–(3) with the normal subgroup \(N=\ker\pi\) in \(D\).
One can first restrict \(D\) to the subgroup generated by the entries of \(M\), intersecting \(N\) accordingly.
Indeed the regular traces agree by right cosets, and the resulting quotient is a finitely generated torsion-free abelian group, hence has a translation invariant total order.
The matrix has one unit entry per cell and the full graph has a perfect matching.
C1425 retains a set of entries including a perfect matching and translates rows on the left and columns on the right so that all retained entries are in \(N\).
Call the resulting matrix \(M_0\) with zeros elsewhere.
It suffices to show that \(M_0\) has full rank and nonnegative logarithm.
Then C1425 gives full rank of \(M\) and its logarithm is at least that of \(M_0\).

For every perfect matching of the retained graph the product of the original labels in the abelian quotient is the same.
Indeed after translation it is the identity and the product of the translation factors is independent of the matching.
By the first requirement on the words, each row therefore uses the same quotient value \(z_i\) of its matched column in every matching.

Permute the columns so a fixed retained matching is diagonal.
View each retained entry as an arrow from its row to its column in the common index set.
Each arrow on a directed cycle belongs to a perfect matching, by using a simple cycle containing that arrow and keeping the other diagonal entries.
Thus throughout each strongly connected component the matched columns have one common quotient value, by following paths in that component.
Its size is at most two.
The directed graph of components is acyclic, since a cycle would join its components.
Successively removing a vertex with no incoming arrows orders them so all arrows go forward or stay in a component.
The matrix is now block upper triangular after simultaneous reordering.

By the constant-level comparison in the proof of C1425 (5), retaining only the diagonal blocks cannot increase either rank or \(\mathrm t\log(I+t M_0^* M_0)\), \(t>0\).
Use the component number as the level on the corresponding rows and columns, independent of the group coordinate.
Once the retained diagonal blocks have full rank, passing to the ordinary logarithm at equal rank as in C1425 proves the required lower bound for \(M_0\).

A singleton block is a group unit.
A component of size two has both off-diagonal entries and both matched entries.
Remove the row and column translations on this block by group unitaries, working back over \(D\).
For its columns \(i,i'\) and rows \(j,j'\), left multiplication in each row by the inverse of its first entry gives
\[
                 \begin{pmatrix}
                    1&h_j(g_i g_{i'}^{-1})\\
                    1&h_{j'}(g_i g_{i'}^{-1})
                 \end{pmatrix}.
\]
Thus multiplying the second column on the right by the inverse of its top entry gives
\[
               \begin{pmatrix}1&1\\1&x\end{pmatrix},\qquad
     x=h_{j'}(g_i g_{i'}^{-1}) h_j(g_i g_{i'}^{-1})^{-1}.
\]
The element \(x\) is nonidentity by the second requirement and belongs to \(N\) by equality of the quotient values.
It has infinite order.
As in C2988, Fourier transformation on its cyclic group gives full rank and logarithm zero by integrating \(\log|e^{i\theta}-1|\).
Therefore the direct sum has full rank and logarithm zero, proving (1).

### Converting the estimate to a loss

All ratios at different positions have infinite orbit, by projection for distinct values and by assumption for equal ones.
Thus the right \(K\)-cosets are distinct.
Use the proof of C2989 with \(H\) the stabilizer of the coefficient tuple.
It gives the common kernel, filling at one position and normalization through an invariant injective square root.
The corresponding normalized Gram \(P\le I\) has diagonal sum at least \(\epsilon I\), using the actual tuple orbit size in that proof and then its upper bound \(b_0\).
On the complement of the original kernel the row test needs only inverse words of bounded length fixing the tuple.
Use the \(m\) words above and the matrix in (1), omitting the optional multiplication of each row by \(h_j(g_1)\), which preserves its norm.

Explicitly, on a unit vector in the lower cut of \(P\) at \(e^{-t}\) orthogonal to the filled kernel, the column of coefficient adjoints in the original \(w\) coordinates has squared norm at least \(\epsilon\).
Its image by \(M\otimes I_w\) has squared norm at most \(m e^{2d}\exp(-2^{-l}t)\) by the inverse step.
The projection estimate of C2989 (4) and its integration therefore give
\[
          \mathcal D\le w\,2^l\big(m\log C-2\mathcal P_D(M)\big).
\]
Here \(C\ge m^2\ge\|M\|^2\) by the stated choices.
Now (1) gives (2).
The original loss formula and coefficient sum estimate follow as in C2989.
For the injective scaled identity the normalized form has finite negative logarithm by the same integration.
The polar loss is invariant in this normalization, so C2980 v2 (7a) proves the stated conclusion.

In the examples, a nonidentity finitely supported function on infinite orbits has infinite orbit by taking the union of supports in a finite orbit.
This applies before and after projection, also when only the coset coordinates are used.
The kernel of the quotient homomorphism is torsion-free as a subgroup of a restricted direct sum of torsion-free lamps.
The coefficient tuple over \(J\) is fixed pointwise.
All claims follow without imposing any invariance under the extra automorphisms on the chosen quotient.

## Current assessment

[Selected decision](#decision-reviewed-quotient-pairs)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-02T08:52 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A square of short inverse translates with full rank and nonnegative logarithm when each abelian image occurs at most twice, an explicit bound for the relative loss and lamp applications independent of the number of sites. |
| argument | [Argument](#argument) | Two simultaneous avoidance conditions, the possible matchings in the ordered coset comparison, cyclic two by two blocks and integration of the inverse word estimate. |
| dependency | [C3050](Yin_C_A3050_v1.md#decision-reviewed-repeated-value) | Construction of words distinguishing all choices of quotient values. |
| dependency | [C2983](Yin_C_A2983_v1.md#decision-reviewed-inverse-word) | Inverse word avoidance with a length bound at zero reciprocal index sum. |
| dependency | [C1425](Yin_C_A1425_v1.md#decision-reviewed-ordered-cosets) | Rank and logarithm comparison with retained matched entries, and comparison at constant levels in (5). |
| dependency | [C2988](Yin_C_A2988_v1.md#decision-reviewed-orbit-rows) | The two by two calculation on an infinite cyclic group. |
| dependency | [C2989](Yin_C_A2989_v1.md#decision-reviewed-row-loss) | Common kernel, normalization on the actual tuple orbit, row test and integration in summed trace. |
| dependency | [C2980 v2](Yin_C_A2980_v2.md#decision-reviewed-coset-count) | Invariant normalization of the polar factors and the two bounds (7a). |
| support | [C3056](Yin_C_A3056_v1.md#decision-reviewed-scalar-test) | General action with permutations of a restricted direct sum and any commuting automorphisms. |
| support | [C3049 v2](Yin_C_A3049_v2.md#decision-reviewed-even-powers) | Action on the line and coset sites. |

### Decision reviewed-quotient-pairs

| Field | Value |
| --- | --- |
| date | 2027-01-02T08:57 |
| status | proved |
| reason | The lengths suffice for both lists of tests. All surviving matched cycles use one quotient value and have at most two rows. R3053 checks the comparisons at equal rank, the order in the cyclic block, the summed trace bound and the examples with distinct original positions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A square of short inverse translates with full rank and nonnegative logarithm when each abelian image occurs at most twice, an explicit bound for the relative loss and lamp applications independent of the number of sites. |
| argument | [Argument](#argument) | Two simultaneous avoidance conditions, the possible matchings in the ordered coset comparison, cyclic two by two blocks and integration of the inverse word estimate. |
| dependency | [C3050](Yin_C_A3050_v1.md#decision-reviewed-repeated-value) | Construction of words distinguishing all choices of quotient values. |
| dependency | [C2983](Yin_C_A2983_v1.md#decision-reviewed-inverse-word) | Inverse word avoidance with a length bound at zero reciprocal index sum. |
| dependency | [C1425](Yin_C_A1425_v1.md#decision-reviewed-ordered-cosets) | Rank and logarithm comparison with retained matched entries, and comparison at constant levels in (5). |
| dependency | [C2988](Yin_C_A2988_v1.md#decision-reviewed-orbit-rows) | The two by two calculation on an infinite cyclic group. |
| dependency | [C2989](Yin_C_A2989_v1.md#decision-reviewed-row-loss) | Common kernel, normalization on the actual tuple orbit, row test and integration in summed trace. |
| dependency | [C2980 v2](Yin_C_A2980_v2.md#decision-reviewed-coset-count) | Invariant normalization of the polar factors and the two bounds (7a). |
| support | [C3056](Yin_C_A3056_v1.md#decision-reviewed-scalar-test) | General action with permutations of a restricted direct sum and any commuting automorphisms. |
| support | [C3049 v2](Yin_C_A3049_v2.md#decision-reviewed-even-powers) | Action on the line and coset sites. |
| review | [R3053](../audits/reviews/Yin_R_A3053_v1.md#finding) | Independent review of the entire comparison, the examples and the return to the original logarithm with the explicit loss. |
