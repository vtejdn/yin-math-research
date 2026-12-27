---
author: Yin
---

# Uniqueness for a finite-rank tuple on a marking fixed before the input

The test in [C2031](Yin_C_A2031_v1.md#statement) allows the words carrying its rank-one operators to depend on the input.
Expanding a word into generators changes the endpoint spaces in its homogeneous equation.
Here a single fixed marking suffices, with at most one short word added to the given generators.
When the Cayley graph remains connected on deleting the identity, the original generators suffice.

I obtained the result for Yin on 27 December 2026 UTC for [A0003 v3](../tasks/Yin_T_A0003_v3.md#contract) along [S13](../strategies/Yin_S_A0013.md#next-discriminating-step-and-decision-conditions).
The construction adds a polynomial to each coordinate of a solution of a linear system.
It then recovers the necessary corrections by following a finite tree that avoids selected group elements.
These omissions make the endpoint vectors independent even if the old solution had scalar relations.

## Statement

Let \(G\) be a finitely generated torsion-free discrete group with a marking of \(d\) generators.
Write \(H=\ell^2(G)=L^2(M,\tau)\) for \(M=\mathcal N(G)\) with group trace \(\tau\), \(U=L^0(M)\), and \(D=\operatorname{Div}_{U}(\mathbb CG)\).
Use left convolution and right multiplication \(\rho_g\) by \(g\).
Use the undirected Cayley graph with edges from \(v\) to \(gv\) for each marked generator \(g\).
We ignore loops and call the graph with the identity removed the punctured graph.

Fix a marking \(\mathcal A\) as follows, **before** choosing \(u\in U\).

* If the punctured graph is connected, take the given marking.
* The given marking also suffices if it contains a generator of the whole group or if the original punctured graph has \(2d\) components.
* In all other nontrivial cases it suffices to add **one word of length at most \(2d-1\)** in generators and their inverses, chosen [below](#joining-the-components).
  More generally any enlargement giving a connected punctured graph works.

Then \(u\in D\) if and only if there are witnesses for the original equation of the Task on \(\mathcal A\) with the following uniqueness property.
For the very same finite-rank tuple \((T_g)_{g\in\mathcal A}\),
\[
 \boxed{\quad
   \sum_{g\in\mathcal A}[\rho_g,S_g]=0,\qquad
   \operatorname{Ran}S_g^*\subseteq\operatorname{Ran}T_g^*
   \ \text{for all }g
                 \quad\Longrightarrow\quad S_g=0\ \text{for all }g .
       \quad}                                                       \tag{1}
\]
The \(S_g\) range over bounded operators on \(H\), automatically of finite rank under the inclusions.
Each position of a marking is counted separately.
One can use a common positive contractive denominator in the two fractions.

There is also a version without the fraction witnesses.
Accept every scalar directly, which covers the trivial group.
For a nonscalar input take just the tuple \(T_g\) satisfying (1) and form
\[
  B=\sum_g[\rho_g,T_g],\qquad W=\operatorname{Ran}B,\qquad Z=\operatorname{Ran}B^* .
\]
Require ordinary rank two of \(B\), full left support of both \(W,Z\) and nonvanishing of the polynomial
\[
            w\longmapsto w\wedge(wu)\quad
        \text{on }\{w\in W:wu\in W\}.                              \tag{2}
\]
Here nonvanishing means that the polynomial is not identically zero.
Products are in \(U\), and full left support means that the left supports of a basis have join one in \(M\).
These requirements and (1) again characterize \(u\in D\).
In both tests the ranges of the tuple and of its adjoint can be required to consist of bounded vectors from \(M\).

Omitting (1) gives exactly solvability of the original equation on the original marking, even when the new word was used.
This does not decide complete deletion in A0003.
The assertion with (1) is about existence of a tuple, without prescribing the tuple for a given input.
It does not say that expanding the additional word preserves (1).

## Argument

### Boundary coordinates

Use the [normalization of C2031 (5)](Yin_C_A2031_v1.md#recovering-the-rank-two-boundary) with
\[
    \Psi_g(l\otimes r)=lg\otimes r-l\otimes gr,\qquad
                    \delta u=u\otimes1-1\otimes u .
\]
The tensor products here are algebraic over \(\mathbb C\).
For a nonscalar the fraction witnesses or the conditions on \(B,W,Z\) give, after outer division and a possible common sign change,
\[
                  \delta u=\sum_i\Psi_{h_i}(l_i\otimes r_i)
                     \qquad(l_i,r_i\in U).                          \tag{3}
\]
For each position \(g\) use a minimal rank decomposition of its operator, with \(h_i=g\) on the resulting list.
Indeed \(\Theta(l\otimes r)\xi=l\tau(r\xi)\) has adjoint line \(\mathbb Cr^*\) for nonzero factors in \(H\).
In the version (2), a basis \(w,wu\) gives \(B=\Theta(wu\otimes t-w\otimes b)\), where \(b=ut\) by multiplication of the tensor, and full supports give units \(w,t\).
Thus the outer divisions act by a common left unit on the left factors and a common right unit on the right factors.
Conversely clear the outside of (3) on the left and right by the same positive contraction
\[
             c=\left(1+\sum_z(zz^*+z^*z)\right)^{-1}
\]
with \(z\) running over \(u\) and all factors.
It is an affiliated unit, and \(cz,zc\) are bounded by the positive summand inequalities.
This gives the claimed fractions with the sign of the original equation or the rank two form with (2).
For the latter the two ranges are \(c\,\operatorname{span}\{1,u\}\) and \(c\,\operatorname{span}\{1,u^*\}\).
The formulas for products and inverses of labels in C2031 expand any additional word into the original marking.
The reverse implication without uniqueness takes the extra operator zero.

In the minimal decomposition the \(r_i\) for each position are independent.
Condition (1) means that
\[
                     \sum_i\Psi_{h_i}(z_i\otimes r_i)=0              \tag{4}
\]
has no nonzero solution over \(U\).
Indeed the factors before outer division on the right span exactly the adjoints of the prescribed vectors in (1).
Every finite list of affiliated left variations can be multiplied on the left by a common affiliated unit to make the list bounded.
The resulting tensors with independent right factors at each position detect all the variations.
Outer multiplication of all right factors by a fixed unit has no effect on (4).

Take a basis of the right endpoints \(r_i,h_i r_i\) starting with \(1\), which lies in their span together with \(u\) by (3).
For \(r_i=C_i v\) and \(h_i r_i=D_i v\) in the basis column \(v\), let \(J\) have rows \(h_i C_i-D_i\), using scalar coordinate rows \(C_i,D_i\).
As in [C2031 (6)](Yin_C_A2031_v1.md#the-two-spaces-of-variations), (4) says \(zJ=0\).
Since \(Jv=0\), it suffices to test the matrix \(J'\) omitting the first column.
If (1) holds, \(J'\) has full row rank over \(U\).
Using \(u\) as second basis element, (3) gives \(lJ=(u,-1,0,\ldots,0)\).
The right inverse \((J')^*(J'(J')^*)^{-1}\) has entries in \(D\) by [Gram elimination](Yin_C_A0131_v2.md#linear-pencils-for-scalar-rational-operations).
It recovers \(l\) from \(lJ'\), and then \(u\) from the first column.

### A sufficient construction with independent coordinates

For the forward implication it suffices to find a finite independent list \(v\) in \(U\) starting with \(1\), containing \(u\) in its span, and a list of pairs
\[
          r_i=C_i v,\qquad h_i r_i=D_i v,\qquad
                      h_i\in\mathcal A^{\pm1},                      \tag{5}
\]
such that the rows \(h_i C_i-D_i\) give a **square invertible** \(J'\) over \(U\) on omitting the first column.
Here and below the \(C_i,D_i\) are scalar rows.
In this construction \(v\) may contain more than the span of the endpoints.
Indeed the coordinates of \(\delta u\) in its second factor give a row \(b\) over \(U\) with \(bv=0\).
Solve \(lJ'=b'\) on the remaining columns.
The omitted column agrees too since \(v_1=1\) and \(Jv=0\).
This gives (3) by matching coefficients and it gives uniqueness in (4) by invertibility.

Reverse any inverse label in (5) by swapping the two endpoints.
The corresponding row is multiplied by \(-h_i^{-1}\) on the left, so invertibility is preserved.
Now solve for \(l\) and group the cleared tensors at each position into a single \(T_g\).
Even if some terms vanish or some left factors are dependent, each \(\operatorname{Ran}T_g^*\) is contained in the span of the adjoints of the cleared right factors at that position.
Hence a tuple in (1) has a representation by variations in (4).
Those variations vanish, and (1) follows.

A scalar has zero tuple and denominator one.
For \(u\in\mathbb CG\), choose a finite tree in the Cayley graph containing the identity and the support of \(u\).
Use its vertices for \(v\), and its directed edges away from the identity for (5).
The remaining matrix is triangular with diagonal \(-1\) in order of increasing depth.
If a single marked element generates the whole group, use [the affine pencil criterion](Yin_C_A0131_v2.md#statement) and (3) just on that element, with every other position zero.
For an infinite cyclic generator no nonzero finite-rank operator commutes with its right translation.
Its range would be a nonzero finite-dimensional invariant space and give an eigenvector, impossible by square summability along each infinite orbit.
Thus (1) holds.
The remaining construction assumes \(u\in D\setminus\mathbb CG\), a connected punctured graph and no single generator in the original marking generating the whole group.

### One marked letter in each row

Choose an inclusion-minimal generating subset \(S\) of the original marking, so \(|S|\ge2\).
Its elements are nonidentity, with none in the subgroup of the others.
We will use
\[
  Lx=\beta,\qquad L=\operatorname{diag}(a_i)-B_0,\qquad
                  u=u_0+\gamma x ,                                 \tag{6}
\]
where \(L\) is invertible over \(U\), \(1\le i\le n\), \(a_i\in S^{\pm1}\), and \(B_0,\beta,\gamma,u_0\) are numerical.
In particular \(\gamma\ne0\).

Start with the affine invertible realization of [C131 v2](Yin_C_A0131_v2.md#linear-pencils-for-scalar-rational-operations) using \(S\).
Replace every product \(g x_j\) in the pencil by an auxiliary variable with equation \(g x_j-y_{gj}=0\).
The resulting square coefficient matrix is still invertible by elimination of the auxiliary variables.
The original rows are now numerical and independent, so solve them for as many variables as rows using a constant invertible minor.
The remaining square system is invertible by the same block elimination.
It has coefficient rows \(g_i C_i-D_i\) with \(g_i\in S\) and numerical \(C_i,D_i\), and right sides in \(\mathbb C+\mathbb Cg_i\).
The output is a constant plus a numerical linear form in the remaining unknowns.
An empty system would give a scalar.

From each pair \(C_i,D_i\) we may select one row so that the resulting rows are independent.
This is the instance of the [rank-one matroid intersection theorem in Gurvits, Theorem 2.7](../audits/literature/Gur04/Yin_U001.md#edmonds-rado-property) with the other vectors the coordinate columns \(e_i\) repeated for the two choices.
Here is the argument in this case.
On any set of \(m\) indices the combined numerical rows have dimension at least \(m\), since the corresponding rows of the invertible system factor through this dimension and have rank \(m\) with the summed trace.
Induct on the number of pairs, the single pair case following from the bound.
If a proper nonempty set attains equality, first make the selection there and then select for the remaining pairs modulo that span.
The same dimension bound in the quotient follows by adjoining the equality set.
Otherwise choose any nonzero vector from the first pair and pass to the quotient by its line.
Every nonempty subset of the remaining pairs had at least one unit of slack, so induction again applies.

If \(D_i\) was selected, multiply the equation on the left by \(-g_i^{-1}\), interchanging the choices with new letter \(a_i=g_i^{-1}\).
Otherwise keep \(a_i=g_i\).
The rows multiplying the letters now give an invertible numerical matrix, which we absorb into the variables.
Translating the \(i\)-th new variable by a constant absorbs the coefficient of \(a_i\) on the right, with only numerical changes in the other right sides and in the constant output.
This proves (6).

### Two successive translations

Let \(f=(f_i)\) be a column of group polynomials to be chosen.
Put
\[
 \begin{split}
      X_i&=x_i+f_i,\qquad Y_i=a_i X_i,\\
      q_i&=(Lf)_i=Y_i-(B_0 X)_i-\beta_i,\qquad
      q_0=\gamma f,\\
      u&=u_0+\gamma X-q_0 .
 \end{split}                                                         \tag{7}
\]
Choose \(j_*\) with \(\gamma_{j_*}\ne0\), and \(a_0\in S\) different from both \(a_{j_*}\) and its inverse.
For each \(0\le i\le n\) choose \(b_i\in S\) different from \(a_i\) and its inverse.
Set
\[
                P_i=a_i q_i,\qquad R_i=b_i P_i
                       \qquad(0\le i\le n).                           \tag{8}
\]
We will construct a finite tree \(\mathcal T\) containing the identity and the supports of **all** the \(R_i\).
The intended independent list is
\[
    \text{vertices of }\mathcal T,\quad
      X_1,\ldots,X_n,\quad Y_1,\ldots,Y_n,\quad q_0,\quad
                      P_0,P_1,\ldots,P_n .                           \tag{9}
\]
In particular each \(R_i\) has numerical coordinates just on the tree.
The individual \(q_i\) for \(i>0\) have the coordinates in (7).

Assuming independence, use as (5) the tree edges directed away from the identity together with
\[
       a_i X_i=Y_i\quad(1\le i\le n),\qquad
       a_i q_i=P_i,\quad b_i P_i=R_i\quad(0\le i\le n).               \tag{10}
\]
The number of equations is the length of (9) minus one.
On setting the identity coordinate equal to zero in the homogeneous system, all tree variables vanish.
The last equations force all \(P_i\) and then all expressions \(q_i\) to vanish.
Thus the remaining variables satisfy \(Y=B_0 X\) and \(Y_i=a_i X_i\), giving \(LX=0\).
By (6) they vanish too.
Invertibility of the square matrix follows by finiteness of the trace, or directly by reversing the eliminations for arbitrary right sides.
This gives the required construction.

### Choosing the polynomials and the tree

Let \(V\) be the complex span of the \(x_j,a_jx_j\).
Choose a finite set \(F\) covering the supports of every element of \(V\cap\mathbb CG\), by taking a basis, and include the identity in \(F\).
No support assumption is made on \(V\) itself.
For each \(1\le j\le n\) use the separate labels
\[
      E_j=\{1_G,a_j,a_j^2\},\qquad
                 \text{also including }a_0\text{ when } j=j_* .
\]
The labels within each \(E_j\) are distinct by torsion-freeness and minimality of \(S\).
The labels multiplying \(f_j\) in the \(R_i\) are contained in
\[
            \{b_j a_j^2\}\ \cup\
                         \{b_i a_i:0\le i\le n\}.                     \tag{11}
\]
None of these belongs to \(E_j\).

Indeed a product \(b_i a_i\) of the two indicated different generators, with possible inversion of the second, cannot be a power of any one generator.
If that generator is one of the two, the other would be redundant.
For a third generator, solve the equality for \(b_i\) to get the same contradiction.
Also \(b_j a_j^2\) cannot be a power of \(a_j\).
For \(j=j_*\) it cannot be \(a_0\), since \(b_j=a_0\) would give \(a_j^2=1_G\) and otherwise \(a_0\) would be redundant.
Here both \(b_j\) and \(a_0\) are taken in \(S\) itself.

For each pair \(j,h\) with \(h\in E_j\), choose a different group element \(w_{jh}\) and put
\[
              f_j=\sum_{h\in E_j}w_{jh},\qquad p_{jh}=h w_{jh}.
\]
Take these elements sufficiently far apart that the translates of the finite list of all multipliers occurring in (7)–(11) and the \(E_j\), by the different \(w_{jh}\) on the right, are disjoint and avoid \(F\).
We also require the \(p_{jh}\) to be mutually far apart in the Cayley graph of \(\mathcal A\), as specified next.
All these choices are possible because each earlier choice excludes only finitely many elements of the infinite group.

The punctured graph is connected, so there is a number \(r\) such that paths between any two neighbors of the identity avoiding it exist in the ball of radius \(r\).
There are only finitely many neighbors, ignoring loops.
Right translation gives the same assertion about each vertex.
Require distances between distinct \(p_{jh}\) greater than \(2r+2\).
The graph with all \(p_{jh}\) deleted is still connected.
In a finite path between remaining vertices, replace every passage through a deleted vertex by the indicated path between its neighbors, which encounters none of the other deleted vertices.
By (11) and the separation, the identity and every label of every \(R_i\) remain.
Connecting these finitely many vertices and taking a tree in the finite connected union gives \(\mathcal T\).

Finally consider a numerical linear relation on (9).
The part involving \(x_j,a_jx_j\) is then polynomial, so it is supported in \(F\).
All tree terms vanish at each \(p_{jh}\), and in the other polynomial terms the coefficient there comes exactly from the multiplier \(h\) of \(f_j\).
At \(h=a_j^2\) this eliminates the coefficient of \(P_j\) for every \(j>0\), since no single letter \(a_i\) equals \(a_j^2\).
At \(j=j_*,h=a_0\) it next eliminates the coefficient of \(P_0\), using \(\gamma_{j_*}\ne0\).
At \(h=a_j\) it eliminates every coefficient of \(Y_j\).
At \(h=1_G\) the coefficients of the \(X_j\) must therefore be \(-c\gamma_j\) if \(c\) is the coefficient of \(q_0\).
The remaining expression off the tree is
\[
                     c(q_0-\gamma X)=c(u_0-u).
\]
Since \(u\notin\mathbb CG\), \(c=0\).
Independence of the tree vertices finishes the proof of (9).

### Joining the components

Suppose the original punctured graph has \(m>1\) components.
Each contains an original neighbor of the identity, so \(m\le 2d\).
Write \([s]\) for the component of a nonidentity letter \(s\) in the symmetric marking.
Choose such a first letter \(s_1\).
Inductively maintain a forest on the \(m\) components, initially without edges.
After choosing \(s_i\), while the forest is disconnected choose \(s_{i+1}\) with \([s_{i+1}]\) in a different tree from \([s_i^{-1}]\), and join those two vertices of the forest.
After \(m-1\) such choices put
\[
                         h=s_m\cdots s_1 .
\]

The walk starting at the identity with steps \(s_1,\ldots,s_m\) visits distinct vertices.
At each intermediate vertex \(v\), the preceding and following vertices belong to different components after deleting \(v\), by right translation of the choice of the components.
In a shortest segment between two visits to a vertex, the length would be at least two and the rest of the segment would connect the neighbors of an internal vertex while avoiding it.
This is impossible.
The same separation at an intermediate vertex precludes an original edge from the first to the last vertex of the walk.

Add \(h\) to the marking.
The new edge closing the walk produces a simple cycle.
Translating the \(i\)-th intermediate vertex to the identity and deleting it from the cycle joins \(s_i^{-1}\) to \(s_{i+1}\) in the enlarged punctured graph.
Thus every edge of the final spanning tree of components is realized, giving connectivity.
This uses a word of length \(m\), as required when \(m\le 2d-1\).

If \(m=2d\), each of the \(2d\) letters gives a distinct neighbor and no two belong to the same component.
The given marking is free, since a shortest nonempty reduced relation would give a simple cycle through the identity, joining two of its neighbors on deleting the identity.
In this case the [homogeneous boundary is injective on all finite-rank tuples](Yin_C_A0131_v4.md#a-free-marking-or-a-finite-group).
For clarity, invert the vertices to use right edges and take the diagonal projection \(P\) onto the component of a specified generator \(g\) in the punctured graph.
For a positive marked letter \(s\), the commutator \([P,\rho_s]\) is zero except for \(s=g\), when it sends the identity vector to \(\delta_g\) and vanishes on all other basis vectors.
Only edges incident to the identity can cross the cut, and \(g^{-1}\) lies in a different component.
Testing a zero sum of commutators against \(\lambda_a P\lambda_b\) by ordinary operator trace and using cyclicity gives
\[
          0=\operatorname{Tr}\big(\lambda_a[P,\rho_g]\lambda_b S_g\big)
           =\langle \lambda_b S_g\delta_{ag},\delta_e\rangle
                \quad(a,b\in G).
\]
Here the inner product is linear in the first variable.
This kills every entry of \(S_g\).
Thus the original witnesses obtained from the affine realization already pass (1), with no extra word.

The minimal subset supplies the letters for the system and the disjointness check in (11).
The tree itself may use the entire fixed marking, including the additional letter.
It is the possibility of avoiding the prescribed vertices with that marking that carries the uniqueness argument.

## Current assessment

[Selected decision](#decision-reviewed-fixed-marking)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-27T08:48 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Existential uniqueness test (1) on the original marking when the punctured graph is connected, or on its extension by at most one fixed short word in general. Ordinary rank two and the equivalent version without fraction witnesses, including the scope without uniqueness. |
| argument | [Argument](#argument) | Boundary coordinates, recovery of the original equation and its rational solution, the independent row selection, the two translations per auxiliary vector, construction of the tree and grouping by generator. |
| dependency | [C2031](Yin_C_A2031_v1.md#decision-reviewed-adjoint-lines) | Rank two conditions on the two ranges, normalization by their units, and right endpoint calculation (5)–(6) applied to a rank decomposition at each generator. |
| dependency | [C131 v2](Yin_C_A0131_v2.md#decision-division-closure-criterion) | Affine invertible linear realization with constant input and output and inversion over the division closure. |
| dependency | [C131 v1](Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Finite-rank tensor identification and the meaning of the equation without the additional test. |
| dependency | [C131 v4](Yin_C_A0131_v4.md#decision-prescribed-space) | Injectivity for free markings, checked here with the branch projections. |
| support | [Gur04 U001](../audits/literature/Gur04/Yin_U001.md#edmonds-rado-property) | Attribution for independent row selection, a special case of the rank-one matroid intersection theorem. The needed case is proved in the argument. |

### Decision reviewed-fixed-marking

| Field | Value |
| --- | --- |
| date | 2026-12-27T08:54 |
| status | proved |
| reason | I accept both equivalences with the marking fixed before the input. R2021 verifies the construction and identifies the local row sign, now corrected here and clarified by the negative row convention in C2031 (6). The homogeneous equation and both underlying arguments are unchanged. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Existential uniqueness test (1) on the original marking when the punctured graph is connected, or on its extension by at most one fixed short word in general. Ordinary rank two and the equivalent version without fraction witnesses, including the scope without uniqueness. |
| argument | [Argument](#argument) | Boundary coordinates, recovery of the original equation and its rational solution, the independent row selection, the two translations per auxiliary vector, construction of the tree and grouping by generator. |
| dependency | [C2031](Yin_C_A2031_v1.md#decision-reviewed-adjoint-lines) | Rank two conditions on the two ranges, normalization by their units, and right endpoint calculation (5)–(6) applied to a rank decomposition at each generator. |
| dependency | [C131 v2](Yin_C_A0131_v2.md#decision-division-closure-criterion) | Affine invertible linear realization with constant input and output and inversion over the division closure. |
| dependency | [C131 v1](Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Finite-rank tensor identification and the meaning of the equation without the additional test. |
| dependency | [C131 v4](Yin_C_A0131_v4.md#decision-prescribed-space) | Injectivity for free markings, checked here with the branch projections. |
| support | [Gur04 U001](../audits/literature/Gur04/Yin_U001.md#edmonds-rado-property) | Attribution for independent row selection, a special case of the rank-one matroid intersection theorem. The needed case is proved in the argument. |
| review | [R2021](../audits/reviews/Yin_R_A2021_v1.md#finding) | Independent review of the construction and both directions, including changes of marking, the coefficient sign, all exceptional cases and the source interfaces. |
