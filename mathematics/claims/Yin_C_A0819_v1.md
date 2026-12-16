---
author: Yin
---

# Comparing the directions after deleting a column part

For [A0002](../tasks/Yin_T_A0002_v2.md#contract), consider unequal side lengths at equality in the spectral test of [C795](Yin_C_A0795_v1.md#statement).
When the smaller side has a complete mate graph, removing **any one part** on the other side leaves the same multiset of directions up to an orthogonal transformation.
The transformation also specifies the image of each removed label in turn.
This last requirement constrains the maximum multiplicity.

## Statement

Assume the normalized inclusion-minimal complex zero product of [C801](Yin_C_A0801_v1.md#statement) in a torsion-free amenable group, with each product occurring twice and \(\mu_A+\mu_B=0\).
Let the row and column counts be \(m<n\) and suppose every pair of distinct rows occurs on mates.
Use
\[
             t=n-m,\qquad k=n/t,\qquad m=(k-1)t
\]
and the \(k\) column parts of size \(t\) from [C795](Yin_C_A0795_v1.md#the-graphs-at-equality).
Use the unit directions \(X_i,P_i,Y_j,D_j\) of [C801, (1)–(2)](Yin_C_A0801_v1.md#statement).

1. The \(X_i\) and \(Y_j\) take values in the same finite set \(\Omega\), on which the group acts transitively by the linear part of the action.
   The \(P_i,D_j\) also lie in \(\Omega\).
   Every \(X\) value occurs at least twice.
   If \(k\ge t\) and in each column part the \(D_j\) are distinct, then \(|\Omega|=t\), each part contains each direction once and the \(P_i\) take each direction \(k-1\) times.
2. If \(t=2\), then \(\Omega\) consists of two opposite vectors and
   \[
                               (m,n)=(8,10)\ \text{or}\ (10,12).               \tag{1}
   \]
   In the graph on rows joining the pairs occurring **twice**, the two \(X\) colors each induce a cycle of length \(m/2\), with a perfect matching across the two cycles.
   On at least one side both restrictions of the factor to the two \(P\) colors on rows or the two \(Y\) colors on columns are nonzero zero divisors.
   Consequently one such zero divisor has support at most \(n/2<m\).
3. If \(t=3\), then \(\Omega\) consists of three unit vectors summing to zero, with inner products \(-1/2\) between distinct vectors.
   Each of the four lists takes all three values with equal multiplicities within that list.
4. If \(t=4,\ k\ge4\), then either there is a nonzero restriction of one factor to at most \(n/2<m\) labels which is a zero divisor, or all four lists are uniform on the vertices of a regular tetrahedron and the permutation action on these vertices preserves no partition into two pairs.

In particular the conclusion in part 2, and the first alternative of part 4, are impossible if \(m\) is the minimum support size of any nonzero zero divisor in the supporting group.
The new annihilator in a support reduction is unrestricted, so inclusion-minimality of the original rectangle alone gives no such exclusion.

## Argument

### Obtaining a finite transitive action

Write \(U_i,V_j\) for the orthogonal actions of the row and column labels.
For a cell \((i,j)\) with mate \((h,l)\), [C801](Yin_C_A0801_v1.md#the-affine-action) gives
\[
         U_iP_i=X_i,\qquad V_j D_j=Y_j,\qquad
         U_iY_j=X_h,\qquad V_j D_l=P_i .                                      \tag{2}
\]
Each list sums to zero.
Also \(R_B(D_j)_j=0\) by [C795](Yin_C_A0795_v1.md#when-every-product-occurs-twice).
Since the column neighbors of \(j\) are precisely all the labels outside its own part, each occurring once, the \(D\) vectors sum to zero **within each part**.

Let \(S_X,S_Y\) be the sets of distinct \(X,Y\) values.
For every \(i\),
\[
                     U_i S_Y=\{X_h:h\ne i\}
\]
by completeness.
Thus either all \(X_i\) are distinct or every \(X\) value is repeated, since removing one label gives the same cardinality in every row.
In the first case \(\sum_{y\in S_Y}U_i y=-X_i\), hence \(\sum_{y\in S_Y}y=-P_i\) for every \(i\).
This contradicts the zero sum of the unit \(P_i\).
So every value is repeated.
In particular \(m\ge4\), since the unit \(X_i\) sum to zero.

We have \(U_i S_Y=S_X\) for all \(i\), with \(U_1=1\), and thus a common value set \(\Omega\).
The row labels generate the supporting group by [C103](Yin_C_A0103_v1.md#statement), so all \(U_i,V_j\) permute \(\Omega\) and \(P_i,D_j\) lie there.
As in [C801](Yin_C_A0801_v1.md#a-finite-permutation-action), the indicator of any orbit on \(X_i\) plus its indicator on \(Y_j\) is unchanged under mating by (2).
The finite grading in C103 makes each list of indicators constant.
This gives transitivity without using \(m=n\).

### The maximum after a deletion

Write \(p(x)\) for the number of \(P_i\) equal to \(x\), \(d(x)\) for the number of \(D_j\) equal to \(x\), and \(d_c(x)\) for this last count inside column part \(c\).
For every \(j\in c\), as \(i\) runs over the rows, \(l\) in (2) runs exactly once through the complement of \(c\).
Thus
\[
             p(V_j x)=d(x)-d_c(x),\qquad
             p(Y_j)=d(D_j)-d_c(D_j).                                            \tag{3}
\]
In particular all the differences \(d-d_c\) have the same largest entry \(M=\max p\) and the same number of maximizers.
Since \(Y\) exhausts \(\Omega\), choose \(j\in c\) attaining \(p(Y_j)=M\).
Then \(x=D_j\) has \(d(x)>M\).
Any such \(x\) occurs in every part by the first equality of (3).

Suppose now the directions in each part are distinct.
It follows that \(M=k-1\) and that the set \(F\) of directions present in every part is nonempty.
The maximizers of \(d-d_c\) consist precisely of \(F\) and the directions present in all parts except \(c\).
The number \(r\) of these extra directions is independent of \(c\).
Counting these directions within a single part gives
\[
                            |F|+(k-1)r\le t.                                     \tag{4}
\]
For \(k\ge t\), a positive \(r\) forces \(k=t,\ |F|=1,\ r=1\) and equality in (4).
In that case the parts would consist of a fixed direction and all but one of \(k\) extra directions, missing a different one each time.
Their vector sums cannot all be zero, by subtracting any two.
Thus \(r=0\).

For every \(j\), \(V_j F\) is now exactly the maximizer set of \(p\).
Since \(V_1=1\), that set is \(F\).
The column labels too generate the supporting group, so transitivity gives \(F=\Omega\).
This proves part 1.

### Two directions

If there is a partition of \(\Omega\) into two nonempty parts permuted by the action, use the colors of \(X_i,P_i,Y_j\).
The colors of \(X_i,X_h\) agree exactly when those of \(P_i,Y_j\) agree, since the same \(U_i\) acts in both formulas in (2).
Both colors occur in \(X,Y\).
Thus [C801, (4)–(5)](Yin_C_A0801_v1.md#splitting-one-factor-in-half) gives two nonzero zero divisors by restricting one factor to the two colors of \(P\) or of \(Y\).
One support has at most \(n/2\) labels, strictly less than \(m\) when \(k>2\).

For \(t=2\), the two vectors of each part are opposite, so part 1 gives \(|\Omega|=2\).
Each of the four lists uses the two directions equally by its zero sum.
Here \(m\ge4\) forces \(k\ge3\).
By [C818, (3)](Yin_C_A0818_v1.md#statement), \(k\le6\).

For \(k=3\) the row graph is complete on four vertices, with a positive integer on each edge recording its multiplicity.
The common weighted degree \(n\) forces opposite edges to have equal weights, by adding the degrees at the endpoints and subtracting those at the other two vertices.
If the three weights are \(a,b,c\), the centered eigenvalues before division by \(n\) are \(2a-n,2b-n,2c-n\), by using signs constant on the two ends of each of two opposite edges and opposite between those edges.
Two of these cannot vanish since \(a+b+c=n\) and the weights are positive.
This contradicts \(\dim\ker R_A\ge2\) in [C795, (4)](Yin_C_A0795_v1.md#statement).

For \(k\ge4\) the double edges form a cubic graph \(D\), and \(nR_A=\mathbf 1\mathbf 1^{\mathsf T}-I+D\) by [C818](Yin_C_A0818_v1.md#multiplicities-and-the-graph-of-the-double-edges).
With signs for the two \(X\) values, \(R_A X=0\) gives \(DX=X\).
Thus every vertex has two neighbors of its own color and one of the other color.
At \(k=4\) the graph is two triangles joined by a matching.
On vectors summing to zero on each triangle the adjacency of the triangles acts by \(-1\) and the matching has eigenvalues in \(\{-1,1\}\).
On the two-dimensional space of vectors constant on each triangle the eigenvalues of \(D\) are \(3,1\).
Thus \(\ker R_A\) has dimension one, another contradiction.
The remaining color sizes are four and five respectively at \(k=5,6\).
A simple two-regular graph on either size is a single cycle.
This proves part 2.

### Three or four labels per part

For \(t=3\) we have \(k\ge3\) by \(m\ge4\).
Three unit vectors of sum zero have pairwise inner products \(-1/2\), by squaring the sum of each pair.
Apply part 1.
The only linear relation on these three directions up to scaling is their sum, so every zero-sum list on them is uniform.

Suppose \(t=4,\ k\ge4\).
In any part with a repeated vector \(z\), the other two must sum to \(-2z\), so the part consists of two opposite pairs on the same line.
As after (3), choose \(x\) with \(d(x)>M\), present in every part.
Every repeated part then has two copies each of \(x,-x\).
If all parts are repeated, (3) gives \(p(x)=p(-x)=2(k-1)\) by using \(V_1=1\).
For any \(j\) we have \(p(Y_j)=2(k-1)\), so \(\Omega\) has only those two directions.
The two-color argument applies.

If there are \(b\) repeated parts with \(0<b<k\), then \(d(x)=k+b\) and a part without repetitions gives \(M\ge k+b-1\).
After deleting a repeated part the remaining counts at \(x,-x\) are at most \(k+b-2\), and elsewhere at most \(k-b\).
This contradicts the common maximum \(M\).
Thus in the remaining case all parts have four distinct directions.
By part 1 these are the same four vertices of \(\Omega\), with sum zero.

The inner products on opposite pairs of edges of these four vertices agree, by comparing the squared norms of complementary two-vector sums.
If the three resulting values are not all equal, some one occurs just once among the three.
Its two edges give an invariant partition into two pairs, so again the two-color argument applies.
Otherwise the common inner product is \(-1/3\) by the zero sum, giving the regular tetrahedron.
If no such partition is preserved, the only relation up to scaling among these four directions is their sum by this Gram matrix.
Hence the four zero-sum lists are uniform.
This proves part 4.

## Current assessment

[Selected decision](#decision-reviewed-direction-deletions)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-16T18:35 |
| status | open |
| reason | The deletion comparison and the resulting direction and support restrictions await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All four parts for the specified equality case with smaller side complete, including (1) and the scope of the descents. |
| argument | [Argument](#argument) | Direction sets, multiplicity after deleting a part, small graphs and kernels, and the two-color restrictions. |
| dependency | [C795](Yin_C_A0795_v1.md#decision-reviewed-spectral-tests) | Zero sums, walk equations, kernel dimension at least two and the column parts. |
| dependency | [C801](Yin_C_A0801_v1.md#decision-reviewed-affine-descent) | Unit directions, swap identities, the orbit argument and the direct two-color descent for unequal sizes. |
| dependency | [C103](Yin_C_A0103_v1.md#decision-minimal-support-degree) | Both sets generate the supporting group, and the real grading on the pairs is constant on each side. |
| dependency | [C818](Yin_C_A0818_v1.md#statement) | Upper bound on \(k\) for complete rows and the double graph for \(k\ge4\). |

### Decision reviewed-direction-deletions

| Field | Value |
| --- | --- |
| date | 2026-12-16T18:40 |
| status | proved |
| reason | All deletions have the same maximum multiplicity, and every maximizing direction occurs as the image of a deleted label. The resulting constraints and the two-color argument give the stated alternatives, with the absence of an invariant pairing included in the second alternative of part 4. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All four parts for the specified equality case with smaller side complete, including (1) and the scope of the descents. |
| argument | [Argument](#argument) | Direction sets, multiplicity after deleting a part, small graphs and kernels, and the two-color restrictions. |
| dependency | [C795](Yin_C_A0795_v1.md#decision-reviewed-spectral-tests) | Zero sums, walk equations, kernel dimension at least two and the column parts. |
| dependency | [C801](Yin_C_A0801_v1.md#decision-reviewed-affine-descent) | Unit directions, swap identities, the orbit argument and the direct two-color descent for unequal sizes. |
| dependency | [C103](Yin_C_A0103_v1.md#decision-minimal-support-degree) | Both sets generate the supporting group, and the real grading on the pairs is constant on each side. |
| dependency | [C818](Yin_C_A0818_v1.md#decision-reviewed-unequal-sides) | Upper bound on \(k\) for complete rows and the double graph for \(k\ge4\). |
| review | [R772](../audits/reviews/Yin_R_A0772_v1.md#finding) | All four assertions including the interpretation of the tetrahedron alternative, the small graphs and the qualification on the new annihilator. |
