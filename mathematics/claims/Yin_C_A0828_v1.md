---
author: Yin
---

# A second spectral calculation after restricting to matching directions

The repetition in [C827](Yin_C_A0827_v1.md#statement) leaves a possible case with four labels per column part in [A0002](../tasks/Yin_T_A0002_v2.md#contract).
We retain the cells where the middle directions agree and take a new list of differences with separate potentials at the different direction values.
The resulting vectors need not be unit vectors.
Their symmetries on the two sides give the counts needed for a second restriction.

## Statement

In the setting of [C827](Yin_C_A0827_v1.md#statement), let \(m<n\) be the two sizes, \(t=n-m\) and \(k=n/t\).
Thus we have a normalized inclusion-minimal complex zero product in a torsion-free amenable group, each product occurs twice, the two largest centered eigenvalues sum to zero, and every pair of distinct rows occurs on mates.
Then
\[
         t\ge5,\qquad k\in\{2,3,4\},\qquad
             n/m\in\{2,3/2,4/3\},\qquad k=4\ \Longrightarrow\ t\le9.              \tag{1}
\]
This excludes the entire case \(t=4\) without assuming that the shorter factor has globally minimal support.

## Argument

### Two states at each position

By [C827](Yin_C_A0827_v1.md#decision-reviewed-triple-quotients), \(t\ge4\), with some repeated \(D\) value in a column part.
Suppose \(t=4\).
By [C818, (3)](Yin_C_A0818_v1.md#statement) we have \(k\le5\).
Also \(k\ne2\).
Otherwise \(m=4,n=8\), and the symmetric matrix \(nR_A\) has zero diagonal, positive off-diagonal entries and constant row sum eight.
Adding two row sums and subtracting the other two shows that opposite edges have equal weights.
Writing \(a,b,c\) for the three positive weights with sum eight, the centered eigenvalues are \(2a-8,2b-8,2c-8\) by the three vectors with two plus and two minus signs up to negation.
At most one vanishes, contradicting [C795, (4)](Yin_C_A0795_v1.md#statement).

Use the directions \(X_i,P_i,Y_j,D_j\) of [C819](Yin_C_A0819_v1.md#statement).
They take just two opposite values.
Indeed the [repeated-part calculation](Yin_C_A0819_v1.md#three-or-four-labels-per-part) works also at \(k=3\).
A value whose total count exceeds the maximum after a deletion is present in every part.
Each part with repetitions has two copies of this value and two of its negative by its zero sum.
If \(b\) of the parts have repetitions with \(0<b<k\), deleting a part without repetitions leaves at least \(k+b-1\) copies of this value.
Deleting a repeated part leaves at most \(k+b-2\) copies of either sign and at most \(k-b\) of any other value.
This contradicts equality of the maxima.
Thus all parts have repetitions, and [C819, (3)](Yin_C_A0819_v1.md#the-maximum-after-a-deletion) gives \(2(k-1)\) copies of each sign in \(P\) and \(2(k-1)\) copies there of every value of \(Y\).
The list \(Y\) exhausts the direction set.

Write \(x_i=X_i,\ s_i=P_i,\ s'_j=Y_j,\ d_j=D_j\) for these signs, with \(d_j\) denoting a state here rather than a coefficient.
A row is an edge from \(x_i\) to \(s_i\) labeled \(a_i\), and a column is an edge from \(s'_j\) to \(d_j\) labeled \(b_j\).
The first, middle and last positions each have two states.
By the four zero sums each first and middle state is incident to \(M=2(k-1)\) rows and each middle and last state to \(N=2k\) columns.
Every first state is connected to **both** middle states by rows.
Indeed the two-by-two matrix of counts has equal row and column sums.
It has a diagonal entry since \(a_1=1\), and an off-diagonal entry since the row labels generate the group acting transitively on the two signs, by [C819](Yin_C_A0819_v1.md#obtaining-a-finite-transitive-action).

Retain just the cells with \(s_i=s'_j\).
By [C826, (2)](Yin_C_A0826_v1.md#counting-in-a-fixed-direction), a cell with mate \((h,l)\) is retained exactly when \(x_i=x_h\), or equivalently \(d_j=d_l\).
Hence the retained cells are paired, and within each first state all distinct rows still meet, with their full multiplicities \(r_{ih}=nR_A(i,h)\).
At a last state there are two columns from each of \(k\) parts and each pair in different parts meets once, with no other edges.
The retained walks at each first and last state divide the corresponding principal submatrices of \(nR_A,mR_B\) by \(N,M\), respectively.
These are symmetric stochastic matrices nonpositive on centered vectors, by extension by zero and [C795, (4)](Yin_C_A0795_v1.md#statement).

### Differences with six potentials

Use the uniform law on the retained cells.
It is uniform on the rows and on the columns separately.
Conditional on a middle state the two indices are independent and uniform there.
We construct a real orthogonal representation \(\sigma\) of the supporting group \(H\), with \(U_i=\sigma(a_i), V_j=\sigma(b_j)\), and new lists \(F_i,G_j\), not both zero.
Put \(P'_i=U_i^*F_i,\ D'_j=V_j^*G_j\).
We require
\[
 \begin{split}
      Z_{ij}=F_i+U_iG_j&=Z_{hl}\quad\text{on retained mates},\\
      \mathbb E[F_i\mid x_i]&=0,\qquad \mathbb E[D'_j\mid d_j]=0,\\
      \mathbb E[P'_i\mid s_i=s]&=\mathbb E[G_j\mid s'_j=s]=w_s.                 \tag{2}
 \end{split}
\]

To obtain (2), take the real left regular representation \(\lambda\) and the bounded map from six copies of \(\ell^2(H;\mathbb R)\) to row and column lists
\[
   (f,h,g)\longmapsto
     \big((f_{x_i}-\lambda(a_i)h_{s_i})_i,\
                       (h_{s'_j}-\lambda(b_j)g_{d_j})_j\big).
\]
Use the sum of the two mean squared norms on lists.
Every element of the range has the first identity by equality of the products and the common outer states.
The map is injective.
Indeed each middle state has at least four rows incident to it, so two come from the same first state.
A kernel vector there would have its middle component invariant under a nonidentity quotient of the distinct labels.
That quotient has infinite order and a square summable invariant vector must vanish on each infinite orbit.
Thus both middle components vanish and the incident edges give the other four components zero.

The map is not bounded below by putting the same normalized Følner indicator at all six entries.
As in [C795, two lists of differences](Yin_C_A0795_v1.md#two-lists-of-differences), take unit vectors in the spectral subspace of the map's squared modulus for \((0,\epsilon]\), and normalize their images.
The adjoint on these images has norm at most \(\sqrt\epsilon\), giving the last two lines of (2) in the limit by the adjoint formula and the equal probabilities of each middle state.
Taking convergent Gram matrices of all translates along a subsequence gives \(\sigma,F,G\) as there, preserving the first line and total squared norm one.
This uses the same [Følner theorem](../literature/pdf/BHV08--draft-2007.pdf#page=472) and [bounded positive spectral calculus](../literature/pdf/AP18.pdf#page=37) as C795 on the countable amenable supporting group and the bounded operator above.

### Swaps on retained cells

Write \(A=\mathbb E\|F_i\|^2,\ B=\mathbb E\|G_j\|^2,\ W=\mathbb E\|w_s\|^2\).
By conditional independence
\[
     S=\mathbb E\|Z_{ij}\|^2=A+B+2W,\qquad
          \mathbb E\|\mathbb E[Z_{ij}\mid i]\|^2=A+3W
\]
since the conditional mean is \(F_i+U_iw_{s_i}\).
The squared norm averaged over the first states of \(\mathbb E[Z_{ij}\mid x_i]\) is at most \(W\) by (2) and Jensen's inequality.
For the other side use
\[
                 Z'_{ij}=\sigma(a_i b_j)^* Z_{ij}=D'_j+V_j^*P'_i ,
\]
also constant on mates, getting \(B+3W\) for the column mean and at most \(W\) for the last-state mean.

At each first state let \(T\) average a function on mate pairs over a row.
Its adjoint takes the mean of the two row values on a pair.
Thus \(TT^*=(I+R)/2\) with \(R\) the retained row walk there.
This has norm at most \(1/2\) on centered lists, so the conditional mean squared norm there is bounded by the squared norm of the constant term plus half that of the centered part.
Apply this to \(Z\) and do the same at each last state with \(Z'\).
We get
\[
                    A+3W\le(S+W)/2,\qquad B+3W\le(S+W)/2.
\]
Adding gives \(W=0\), and both inequalities must be equalities with \(A=B=S/2>0\).

Now \(Z\) is centered at every first state and its row mean is \(F\).
Equality implies \(T^*TZ=Z/2\) on each such state, by positivity of \(I/2-T^*T\) there on centered functions.
The same applies to \(Z'\) at every last state.
Thus on retained mates
\[
           U_iG_j=F_h,\qquad V_j^*P'_i=D'_l,\qquad
        F_i=F_h\ \Longleftrightarrow\ P'_i=G_j\
                            \Longleftrightarrow\ D'_j=D'_l .                      \tag{3}
\]
Also \(RF=0\) at each first state by applying \(T\) to \(T^*F=Z/2\), and the corresponding column walk kills \(D'\) at each last state.

### Opposite vectors at the first and middle states

At each last state the two \(D'\) entries in each part sum to zero.
Indeed their complement sums to zero by the column walk and the full list there sums to zero by (2).
For any column \(j\) at middle state \(s\), the list \((P'_i)_{s_i=s}\) is carried by \(V_j^*\) to the \(D'\) list at \(d_j\) with the part of \(j\) removed.
This follows from (3) and the single meeting of every two columns in different parts at that state.
In particular each middle \(P'\) list is symmetric under negation, with multiplicities.

The same symmetry holds for the \(F\) list at each first state \(x\).
To see this, extend that list by zero to the other first state.
It is centered and its quadratic form for the full \(R_A\) vanishes by the retained kernel equation.
Since \(R_A\) is nonpositive on centered vectors, it kills the extended list.
Taking the equations at the rows \(h\) of the other state and subtracting the zero sum at \(x\) gives
\[
                         \sum_{i:x_i=x}(r_{hi}-1)F_i=0 .
\]
The weights are nonnegative integers since all rows meet.
Their sum is \(n-N-M=2\), since the retained cells of row \(h\) number \(N\).
Thus this is a sum of two opposite vectors, allowing two copies of zero.
Each \(i\) occurs twice over these equations by the same count in reverse.
This proves the symmetry.

Every nonzero \(F_i\) occurs at least twice at its first state.
Indeed choose \(i'\) at the same middle state with \(P'_{i'}=-P'_i\).
There is a row of value \(-F_{i'}\) at the first state of \(i'\), different from \(i'\).
By completeness and (3), some \(G_j\) at this middle state equals \(-P'_{i'}=P'_i\).
Applying (3) to \((i,j)\) gives the required other occurrence of \(F_i\).
The number of zeros in each first list is even by symmetry and even length, so every occurring value is repeated.

It follows that, for any row \(i\), \(U_i\) maps the set of values of \(G\) at \(s_i\) onto the set of values of \(F\) at \(x_i\), using (3) and all the other rows there.
Also every value of \(P'\) occurs in the \(G\) list of the same middle state, by repetition and (3).
Since both first states connect to both middle states, the four value sets of \(F,G\) have the same size \(v\), and either all contain zero or none does.
Every set contains a nonzero value by \(A>0\).

In fact zero is impossible.
Otherwise each middle \(G\) list contains both zero and a nonzero vector.
Let \(a_s\) be half the number of nonzero \(P'\) entries at \(s\), and \(h_d\) half the number of nonzero \(D'\) entries at last state \(d\).
By the part deletion just proved,
\[
                         h_{d_j}=a_{s'_j}+\mathbf1_{\{G_j\ne0\}}.                \tag{4}
\]
Thus for each \(s\) the two last states must have values \(a_s,a_s+1\).
Both \(a_s\) are the same, say \(a\).
All columns at the lower last state must have \(G_j=0\) and all at the higher one must have \(G_j\ne0\).
Since \(\|D'_j\|=\|G_j\|\), this would give \(a=0,\ a+1=k\), impossible.

### Counting the new values

We now have \(v\) even by symmetry and \(2\le v\le M/2=k-1\le4\) by repetition.
Suppose \(v=4\).
Then \(k=5\) and each first list consists of four pairs.
For any value of \(P'\) at a middle state, say \(P'_i\), its multiplicity in \(G\) there is precisely \(r_{ih}\) for the other row \(h\) of the same first state and same \(F\) value.
This follows from (3).
That multiplicity is at most two by [C818](Yin_C_A0818_v1.md#statement).
Thus \(P'\) cannot use all four \(G\) values, since \(N=10>8\).
By symmetry and the absence of zeros, it uses exactly two opposite values at each middle state.

For \(v=2\) this last conclusion holds as well.
Thus at either \(v\), deleting **any** one part at a last state leaves just two opposite \(D'\) values by (3).
Since \(k\ge3\), every two parts survive some deletion together, so the whole last list uses just one opposite pair, each value occurring once per part.
Consequently every \(G_j=V_jD'_j\) occurs in \(P'\) at \(s'_j\), because \(D'_j\) still occurs after deleting its part.
This rules out \(v=4\).
We are left with two opposite values in each of the six lists of \(F,P',D'\) at their respective states.
Their multiplicities are \(k-1,k-1,k\) respectively.
The two \(G\) values at each middle state are exactly its \(P'\) values.

### Four middle colors

Refine the first, middle and last states by the new vectors.
Write
\[
     \widehat x_i=(x_i,F_i),\quad \widehat s_i=(s_i,P'_i),\qquad
     \widehat s'_j=(s'_j,G_j),\quad \widehat d_j=(d_j,D'_j).
\]
There are four middle colors.
Retain now the cells with \(\widehat s_i=\widehat s'_j\).
By (3) these are exactly the cells with equal refined first states on the two rows, and equally the cells with equal refined last states on the two columns.
Every pair of different rows at one refined first state still meets.
Every pair of different columns at one refined last state meets exactly once since its labels are in different parts.

We detail the use of [the lifted cliques of C826](Yin_C_A0826_v1.md#counting-in-a-fixed-direction) because the second swaps were proved only on the first restriction.
Fix a middle color \((s,z)\).
At a vertex \(u\in H\) use color \((\rho(u)^{-1}s,\sigma(u)^{-1}z)\), where \(\rho\) is the original action on signs.
At that vertex use the cliques
\[
    \{u a_i^{-1}a_h:\widehat x_i=\widehat x_h\},\qquad
    \{u b_j b_l^{-1}:\widehat d_j=\widehat d_l\}
\]
for indices \(i,j\) whose refined middle color equals the vertex color.
Rebasing gives color \(\widehat s_h\) or \(\widehat s'_l\) respectively, just by the definitions of the vectors.
Vertices with unused colors have no edges.
All edges occur in both families by the meeting conditions above.
In each column clique through a vertex, the other vertices are in bijection with the incident row indices by the mates of that column.
The intersection with an indicated row clique away from the vertex is unique since a product occurs twice.

Along an outward step in a component, each row index meeting the preceding sphere at the lower endpoint gives a distinct vertex in a common column clique in the sphere of that lower endpoint.
Indeed its distance is at most that radius by its row clique and at least that radius by adjacency to the upper endpoint.
Together with the lower endpoint these give at least one more incoming index at the upper endpoint.
Thus the radius is bounded by the number of rows and the components are finite.
Two vertices of one color in one component must agree, since the left translation between them preserves both fixed directions and permutes the component, and \(H\) is torsion-free.

Join middle colors on distinct rows of the same refined first state, equivalently on distinct columns of the same refined last state.
Each edge lifts starting at the identity with its first color fixed.
There are no loops by injectivity in the component.
Two row pairs giving the same oriented edge would have equal quotients \(a_i^{-1}a_h\) by the same injectivity.
Then a column pair realizing this quotient would meet twice, impossible.
Thus each color has degree \((k-1)(k-2)\) from its \(k-1\) rows, each joined to \(k-2\) other rows at the same refined first state.
Since there are only four colors, \(k=3\).
But then all degrees equal two and each color belongs to a triangle from a refined last state with its three columns.
A simple graph on four vertices cannot be a disjoint union of triangles.
This excludes \(t=4\).

Now [C818, (1) and (3)](Yin_C_A0818_v1.md#statement) give (1), since \(k\ge5\) with complete rows would require \(t\le4\).

## Current assessment

[Selected decision](#decision-reviewed-second-restriction)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-16T19:41 |
| status | open |
| reason | The conditional spectral calculation, the symmetry and zero counts, and the refined cliques await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exclusion of size four and all parameter bounds in (1). |
| argument | [Argument](#argument) | Entire argument, including the six potentials, (2)–(4), repetition, absence of zeros and the final lifting with two representations. |
| dependency | [C827](Yin_C_A0827_v1.md#decision-reviewed-triple-quotients) | A repeated direction and the bound on the part size. |
| dependency | [C826](Yin_C_A0826_v1.md#decision-reviewed-transported-direction) | The initial restriction and the incoming index argument adapted to refined colors. |
| dependency | [C819](Yin_C_A0819_v1.md#decision-reviewed-direction-deletions) | Generation, the transitive action and the counts on deleting a part. |
| dependency | [C818](Yin_C_A0818_v1.md#decision-reviewed-unequal-sides) | Multiplicities, the column partition and the parameter bounds for complete rows. |
| dependency | [C795](Yin_C_A0795_v1.md#decision-reviewed-spectral-tests) | Nonpositivity on centered lists, nullity, the Gram limit and the conditional expectation argument. |
| dependency | [BHV08](../literature/pdf/BHV08--draft-2007.pdf#page=472) | Theorem G.5.1 for the finite set of row and column labels in the amenable supporting group. |
| dependency | [AP18](../literature/pdf/AP18.pdf#page=37) | Bounded positive spectral calculus for the operator on six copies of the regular space, by complexification if needed. |

### Decision reviewed-second-restriction

| Field | Value |
| --- | --- |
| date | 2026-12-16T19:47 |
| status | proved |
| reason | The spectral calculation on the retained cells gives new swaps. The cross-state equations force symmetry, the deletion counts exclude zero and the refined cliques give an impossible graph. Independent review verifies the argument at every step and the source scope. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exclusion of size four and all parameter bounds in (1). |
| argument | [Argument](#argument) | Entire argument, including the six potentials, (2)–(4), repetition, absence of zeros and the final lifting with two representations. |
| dependency | [C827](Yin_C_A0827_v1.md#decision-reviewed-triple-quotients) | A repeated direction and the bound on the part size. |
| dependency | [C826](Yin_C_A0826_v1.md#decision-reviewed-transported-direction) | The initial restriction and the incoming index argument adapted to refined colors. |
| dependency | [C819](Yin_C_A0819_v1.md#decision-reviewed-direction-deletions) | Generation, the transitive action and the counts on deleting a part. |
| dependency | [C818](Yin_C_A0818_v1.md#decision-reviewed-unequal-sides) | Multiplicities, the column partition and the parameter bounds for complete rows. |
| dependency | [C795](Yin_C_A0795_v1.md#decision-reviewed-spectral-tests) | Nonpositivity on centered lists, nullity, the Gram limit and the conditional expectation argument. |
| dependency | [BHV08](../literature/pdf/BHV08--draft-2007.pdf#page=472) | Theorem G.5.1 for the finite set of row and column labels in the amenable supporting group. |
| dependency | [AP18](../literature/pdf/AP18.pdf#page=37) | Bounded positive spectral calculus for the operator on six copies of the regular space, by complexification if needed. |
| review | [R782](../audits/reviews/Yin_R_A0782_v1.md#finding) | All bounds, the two restrictions, the six potentials, the estimates and the argument on four colors. |
