---
author: Yin
---

# Uniqueness with the adjoint lines fixed in a rank two commutator equation

One can keep the ordinary rank two of the boundary in [A0003 v3](../tasks/Yin_T_A0003_v3.md#contract), use only rank-one inputs at distinct words, and dispense with both the fraction witnesses and the local commutation test.
The replacement test asks whether the zero tuple is the only homogeneous solution with the given adjoint lines.
It has an equivalent test with the two sides reversed when the two spaces of endpoints both have dimension one more than the length of the list.
Without uniqueness, **those same endpoint dimensions and distinctness conditions are always attainable for the unrestricted equation**.
Thus imposing them alone has exactly the force of the original deletion question.

I obtained the result for Yin on 27 December 2026 UTC along [S13](../strategies/Yin_S_A0013.md#next-discriminating-step-and-decision-conditions), starting with the movable positions in [C1924](Yin_C_A1924_v1.md#deleting-one-term-in-a-minimum-rank-solution).
The construction uses group elements given by arbitrary words in the marking.
It does not assert uniqueness with the original generator list, nor that an arbitrary solution can be made unique.

## Statement

Let \(G\) be a nontrivial finitely generated torsion-free group, \(M=\mathcal N(G)\), \(U=L^0(M)\), \(D=\operatorname{Div}_{U}(\mathbb CG)\), and \(H=L^2(M,\tau)=\ell^2(G)\).
Use the group trace \(\tau\), left convolution and right multiplication \(\rho_g\) by \(g\).
Use ordinary complex dimensions for subspaces of vectors in \(H\), and summed group trace for dimensions of modules or equivariant Hilbert subspaces.
For scalar \(u\) accept directly, which also treats the trivial group.
For \(u\in U\setminus\mathbb C\), consider the following test.

Choose a finite list \(g_i\in G\) and bounded rank-one operators \(T_i\) on \(H\), \(1\le i\le k\).
Use
\[
  B=\sum_i[\rho_{g_i},T_i],\qquad W=\operatorname{Ran}B,\qquad
                                   Z=\operatorname{Ran} B^*.
\]
For a space \(V\subset H\subset U\), full left support means that the left supports of its elements have join one in \(M\).
It suffices to take the join for a basis.
Require the following.

* \(B\) has ordinary rank two and both \(W,Z\) have full left support.
* In the vector space \(W_u=\{w\in W:wu\in W\}\), the polynomial \(w\mapsto w\wedge(wu)\) with values in \(\bigwedge^2 W\) is not identically zero.
  The product is in \(U\).
  This condition tests finitely many coefficients of a quadratic form in at most two complex variables after finding \(W_u\).
* The following homogeneous equation has only the zero solution:
  \[
       \sum_i[\rho_{g_i},S_i]=0,\qquad
         \operatorname{Ran}S_i^*\subseteq\operatorname{Ran}T_i^*
                      \quad(1\le i\le k).                            \tag{1}
  \]
  Thus the new test uses rank at most one at each position.
  There is no comparison of a test operator with the generators on a prescribed subspace.

Then \(u\in D\) **if and only if** this test succeeds.
Dropping just (1) gives exactly solvability of the original equation in the Task.

Each equivalence remains true with all the following extra requirements.
The \(g_i\) can be required to avoid any prescribed finite set, to be nonidentity and to be distinct even up to inversion.
The ranges of \(T_i,T_i^*\) can consist of bounded vectors from \(M\).
The endpoint spaces
\[
 \begin{split}
       V_L&=\sum_i(\operatorname{Ran}T_i+\rho_{g_i}\operatorname{Ran}T_i),\\
       V_R&=\sum_i(\operatorname{Ran}T_i^*+\rho_{g_i}^*\operatorname{Ran}T_i^*)
 \end{split}
\]
can be required to satisfy
\[
                    \dim_{\mathbb C} V_L=\dim_{\mathbb C} V_R=k+1.     \tag{2}
\]
Under (2), condition (1) is equivalent to its version with \(\operatorname{Ran}S_i\subseteq\operatorname{Ran}T_i\) in place of the adjoint inclusions.
In fact the two homogeneous solution spaces have equal trace dimension, measured on the varying vectors after fixing a generator of each prescribed line.

### The value of the two dimensions

Take any square matrix \(L\) of size \(n\ge1\) and column and row \(\beta,\gamma\) over \(\mathbb CG\) with solutions over \(U\)
\[
           Lx=\beta,\qquad yL=\gamma,\qquad u=\gamma x=y\beta .       \tag{3}
\]
These data exist precisely for the unrestricted equation.
An invertible \(L\) over \(U\) is possible precisely for \(u\in D\).
The list satisfying (2) constructed from (3) has **both homogeneous dimensions equal to \(\dim_G\ker L\)**.
Conversely any list passing the first two conditions and (2) gives such a system with \(n=k\) and exactly these dimensions.
For the construction from (3), if \(b\) is the size of the union of the supports of \(L,\beta,\gamma\) and the identity, it suffices to take
\[
                        k\le 9\big((n^2+2n)b+4n+4\big).              \tag{4}
\]
One may use only labels \(g^p h g^{-q}\) for one fixed nonidentity \(g\in G\), integers \(p,q\) and \(h\) in that union.

## Argument

### Recovering the rank two boundary

Use [the tensor identification](Yin_C_A0131_v1.md#balancing-and-ordinary-finite-rank)
\[
   \Theta(l\otimes r)\xi=l\tau(r\xi),\qquad
   \Psi_h(l\otimes r)=lh\otimes r-l\otimes hr
\]
on \(H\otimes_{\mathbb C}H\).
Here \(\Theta\) sends \(\Psi_h\) to commutation with \(\rho_h\), and a rank-one tensor has adjoint line \(\mathbb Cr^*\).
We also use the algebraic tensor product of \(U\) with itself over \(\mathbb C\), in which multiplication kills every boundary.

From the quadratic condition choose \(w\in W_u\) with \(w,wu\) a basis of \(W\).
Since \(wu\) has left support dominated by that of \(w\), full left support gives \(w\in U^\times\) by finiteness.
In this basis the tensor of \(B\) is \(wu\otimes t-w\otimes b_0\) for \(t,b_0\in H\), with \(t^*,b_0^*\) a basis of \(Z\).
Multiplication gives \(b_0=ut\), so full left support on \(Z\) likewise gives \(t\in U^\times\).
Writing \(T_i=\Theta(l_i'\otimes r_i')\), divide on the outside by \(w,t\).
This gives
\[
        l_i=w^{-1}l_i',\qquad r_i=r_i't^{-1},\qquad
        \sum_i\Psi_{g_i}(l_i\otimes r_i)=u\otimes1-1\otimes u.       \tag{5}
\]
Conversely clear such an identity on the outside by a positive bounded affiliated unit \(c\) on each side so \(cu,uc,c l_i,r_i c\) are bounded.
For example \(c=(1+\sum_z(zz^*+z^*z))^{-1/2}\) with the finite list of all these unscaled elements works by the positive summand inequalities.
The resulting boundary has \(W=c\,\operatorname{span}_{\mathbb C}\{1,u\}\) and \(Z=c\,\operatorname{span}_{\mathbb C}\{1,u^*\}\).
It gives the first two conditions and, after reversing the sign, the fractions and commutator equation of the Task on these labels.
For products use
\[
 \Psi_{ab}(l\otimes r)=\Psi_b(la\otimes r)+\Psi_a(l\otimes br),
 \qquad
 \Psi_{a^{-1}}(l\otimes r)=-\Psi_a(la^{-1}\otimes a^{-1}r).
\]
Thus expansion into the given marking and grouping terms gives the original equation, with no uniqueness requirement after expansion.
Conversely a solution on the original marking gives (5) by outer division and sign reversal, splitting the finite ranks into nonzero simple tensors.
These operations explain the equivalence at the level of existence.

### The two spaces of variations

Let \(a,b'\) be the dimensions of \(\operatorname{span}\{l_i,l_i g_i\}\) and \(\operatorname{span}\{r_i,g_i r_i\}\).
These equal the dimensions in (2), since outer division and taking adjoints preserve dimensions.
Both spaces contain \(1,u\) by (5).
Take a basis column \(w_0=(1,u,w_3,\ldots,w_{b'})^{\mathsf T}\) of the second, and constant \(k\)-by-\(b'\) matrices \(C,D_0\) such that
\[
       r=Cw_0,\qquad \Delta r=D_0w_0,\qquad
             \Delta=\operatorname{diag}(g_i),\qquad r=(r_i)_i .
\]
The stacked constant matrix with blocks \(C,D_0\) has independent columns by definition.
Writing \(l=(-l_i)_i\) as a row, comparison of the second factors gives
\[
      J=\Delta C-D_0=[J_1\quad J'],\qquad
      Jw_0=0,\qquad lJ=(-u,1,0,\ldots,0).                            \tag{6}
\]
This is the [endpoint calculation of C1924](Yin_C_A1924_v1.md#deleting-one-term-in-a-minimum-rank-solution) with the sign in (5).

With the right factors fixed the homogeneous equation on the left factors \(z\) is \(zJ=0\), equivalently \(zJ'=0\) because \(Jw_0=0\) with first coordinate one.
The actual Hilbert space test (1) uses the same matrix since \(r_i'=r_i t\) and right multiplication of the second factors by \(t\) does not change complex linear relations.
Thus its dimension on the \(k\) varying vectors is \(k-\operatorname{rk}_G J'\), by the support projection for right multiplication, also the dimension on affiliated rows.
The same reasoning on the other side uses the relation coefficients of the left factors, unchanged by the common outside multiplier.
Here and below the Hilbert and affiliated kernels for a group-ring matrix have the same dimension by the kernel projection as in [C137](Yin_C_A0137_v1.md#testing-a-whole-space-or-a-single-vector).

The system (3) follows with \(L=J'\), \(\beta=-J_1\), \(\gamma=e_1^*\), \(x\) the last \(b'-1\) entries of \(w_0\), and \(y=l\), initially allowing a rectangle.
Pad the smaller side with zero rows or columns and pad the data and solutions by zeros to get a square system.
Under (1), \(J'\) has full row rank, so \(l=e_1^*(J')^*(J'(J')^*)^{-1}\) and \(u=-lJ_1\) belong to \(D\) entrywise by [Gram elimination](Yin_C_A0132_v1.md#argument).
Also an invertible instance of (3) gives \(u\in D\), and every \(u\in D\) has such a realization by [C131 v2](Yin_C_A0131_v2.md#linear-pencils-for-scalar-rational-operations).

For (2) we have \(a=b'=k+1\).
The constant relations among the entries of the row \((l\Delta,-l)\) have dimension \(2k-a=k-1\).
By (6) the last \(k-1\) columns of the stacked constant matrix above are such relations, and hence form a basis.
In general the count \(b'-2\le2k-a\) also gives the [endpoint inequality of C189](Yin_C_A0189_v1.md#endpoint-spaces).
Let \(C_2,D_2\) be the two blocks restricted to these last \(k-1\) columns in case (2).
A homogeneous variation \(z\) of the right factors satisfies precisely
\[
                \binom z{\Delta z}=\binom {C_2}{D_2}v
\]
for a column \(v\), by equating coefficients in the first factor of the zero tensor.
Such columns \(v\) are exactly the kernel of \(\Delta C_2-D_2\), and determine \(z\) bijectively by independence of the stacked columns.
A constant left inverse of the stack works also on Hilbert space coordinates.
But \(\ker J'\) has first coordinate zero since \(lJ'=e_1^*\) over \(U\).
It is therefore precisely this kernel with a zero prefixed.
The two dimensions agree since \(J'\) is square.
This proves the converse dimension assertion, including the case \(k=1\) of no remaining columns.

### Equations on a directed graph

We now construct lists from (3).
The important point is to avoid additional scalar linear relations at **both** ends of the edges without changing the square kernel dimension.
Use a directed graph with input \(s\), output \(t\), and internal vertices \(1,\ldots,n\).
Initially allow loops and parallel edges.
Give each edge \(e:j\to i\) a weight \(c_e h_e\) with \(c_e\in\mathbb C^\times\), \(h_e\in G\).
There are no edges into \(s\) or out of \(t\).
Use forward and backward values satisfying
\[
 \begin{split}
      x_s=1,\quad x_i&=\sum_{e:j\to i}c_e h_e x_j
                                             &&(i\ne s),\\
      y_t=1,\quad y_j&=\sum_{e:j\to i}c_e y_i h_e
                                             &&(j\ne t).
 \end{split}                                                          \tag{7}
\]
The two sums use respectively the edges entering the indicated \(i\) and leaving the indicated \(j\).
We want \(x_t=y_s=u\).
For a matrix with internal edge sums \(A_{ij}\), the internal forward matrix is \(I-A\) and the internal backward equation uses that same matrix on rows.

First change scalar bases so that all entries of the chosen \(x,y\) in (3) are nonzero.
They are nonzero as columns and rows since \(u\ne0\).
Use \(Sx,yT\) for independent invertible constant matrices, replacing \(L,\beta,\gamma\) by \(T^{-1}LS^{-1},T^{-1}\beta,\gamma S^{-1}\).
One can choose bases of linear forms avoiding the proper subspaces giving zero.
Keep the same notation.
Expand \(A=I-L\), \(\beta,\gamma\) in group elements for the internal edges, the edges from the input and the edges to the output respectively.
This gives (7) with at most \((n^2+2n)b\) edges.
In particular its internal nullity is the one in (3).

At each internal vertex \(i\) add two edges from \(s\) with weights \(h,-h\), with \(h\) outside the line of \(x_i\).
Also add two edges from \(i\) to \(t\) with weights \(h',-h'\), with \(h'\) outside the line of \(y_i\).
Finally add two edges from \(s\) to \(t\) with opposite weights using a group element outside the line of \(u\).
The choices exist by independence of the infinitely many group labels.
All sums in (7) are unchanged.
Now each incoming list of summands at an internal vertex or the output spans dimension at least two, since it spans both its total and the new direction.
The same is true of every outgoing list at an internal vertex or the input.
All summands and all these totals are nonzero.

We use the following elementary fact.
A list of nonzero vectors spanning at least two dimensions, with nonzero sum, can be added by a binary tree in which every addition is of two linearly independent vectors.
For length two this holds directly.
Otherwise choose one vector outside the line of the total.
If the others span at least two dimensions, merge two independent others.
The resulting list still spans the chosen vector and the total.
If the others span just one dimension, merge the chosen vector with one of them.
Their sum is independent of every remaining vector.
In both cases the shorter list meets the induction hypotheses.

Apply such trees first to all incoming sums.
Each intermediate sum uses a new vertex, with its result passed toward the root by an edge of weight one.
The old terms are used at their prescribed leaves with their original weights.
In the backward equations all the new vertices in this tree carry the old \(y_i\), so the outgoing summands at every old vertex are unchanged.
Next apply the same procedure to the outgoing sums in the backward equations at the old vertices.
In the forward equations the new vertices now carry the old \(x_j\), so the incoming summands already arranged are unchanged.
The new vertices from the first subdivision had only one outgoing edge, and those from the second have only one incoming edge.
All forward and backward values remain nonzero.
Both operations preserve the dimension of the internal kernel, since the new variables are uniquely determined in the forward system by the old ones, by taking sums or making copies, and eliminating them recovers the old equations.
This argument applies also to internal loops.

Insert a single edge of weight one before the input and another after the output, taking the new outer vertices for \(s,t\).
Finally subdivide **each** edge into a path of length three using two fresh intermediate vertices, putting its old weight in the middle and weights one on the outside.
These copy equations again preserve internal nullity.
At each internal vertex both the incoming forward summands and the outgoing backward summands are now independent lists of length one or two.
The outer vertices have degree one.
The added edges before the trees number \(4n+2\).
A binary tree on \(d\) summands adds at most \(d\) edges, so the first collection adds at most the edge count before either collection.
The second adds at most the same number because the old outgoing lists retain their sizes.
Including the two new terminal edges and the final factor of three gives (4).

### Placing the vertices

At a vertex \(i\) let \(F_i\) be the span of \(x_i\) and the incoming \(h_e x_j\).
Let \(D_i\) be the span of \(y_i\) and the outgoing \(y_j h_e\), using \(e:i\to j\) for this second list.
At internal vertices these respective dimensions are the indegree and outdegree, by (7) and independence.
At \(s,t\) each space is a line.
The two terminal lines on each side are independent because \(u\) is nonscalar.

Assign \(a_s=a_t=1\) and use powers \(a_i=g^{p_i}\) of the fixed infinite-order group element at the internal vertices.
Replace
\[
         x_i\longmapsto a_i x_i,\qquad
         y_i\longmapsto y_i a_i^{-1},\qquad
         h_e\longmapsto a_i h_e a_j^{-1}\quad(e:j\to i).
\]
This preserves (7) and the kernel dimension by a diagonal change of variables.
Choose the powers so the spaces \(a_i F_i\) are in direct sum, and so are the spaces \(D_i a_i^{-1}\).

Indeed first multiply all the \(F_i\) on the right and all the \(D_i\) on the left by a common clearing unit as after (5).
These changes commute with the proposed translations of the spaces.
Between fixed vectors in \(H\), matrix coefficients of translation by \(g^p\) on either side go to zero as \(|p|\to\infty\), by approximation by finitely supported vectors.
Work in orthonormal bases for each cleared space, combining the two terminal spaces first on each side.
All cross inner products are arbitrarily small for large enough mutual distances between exponents, including distance from zero.
For either total basis list of length \(N\), cross inner products smaller than \(1/(2N)\) in modulus give a positive definite Gram matrix by the triangle inequality.
This gives the two direct sums simultaneously.

One may also impose the requirements on the labels.
After identifying the two terminals, the unordered pairs of vertices of the final edges are all distinct, each with two different vertices and at least one internal vertex.
This follows from the fresh vertices on each path of length three, even when it came from a loop.
For equality of two labels up to inversion, some internal vertex occurs just once in the proposed equality.
For equality to a fixed forbidden value there is also such a vertex.
With all other exponents fixed, that exponent has at most one possible value since \(g\) has infinite order.
Give each exponent a finite choice of the same size larger than the total number of forbidden equalities, including the identity as a forbidden label.
Choose the sets of choices at the required distances from zero and one another.
Each equality excludes at most the reciprocal of that size as a fraction of all assignments.
The union cannot exhaust them.
This proves all the placement assertions, including the stated form of the labels.

### The resulting rank-one list

Use the translated graph with the new labels, denoted again by \(h_e\), and take
\[
                  l_e=c_e y_i,\qquad r_e=x_j\qquad(e:j\to i).
\]
All are nonzero.
The first terms of the boundaries in (5) sum by tails to \(\sum_{j\ne t}y_j\otimes x_j\).
The subtracted terms sum by heads to \(\sum_{i\ne s}y_i\otimes x_i\).
The difference is exactly (5).
Clearing the two sides gives the required rank-one operators.
The right endpoint span is the direct sum of the forward spaces by construction.
Its dimension is the sum of all internal indegrees plus two, namely \(k+1\), since the output has indegree one.
The sum of the backward dimensions likewise uses the outdegrees and gives \(k+1\).

It remains to identify the dimension in (1).
Write \(z_e\) for a left variation, and at each vertex \(i\) put \(d_i=\sum_{e:i\to j} z_e h_e\), so \(d_t=0\).
The zero boundary, separated by the forward spaces on the right, says
\[
             d_s=0,\qquad
             d_i\otimes x_i=\sum_{e:j\to i}z_e\otimes h_e x_j
                                      \quad(i\ne s).
\]
At every such \(i\), including the output, independence of the incoming summands and (7) give exactly \(z_e=c_e d_i\) at its incoming edges.
Thus the internal \(d_i\) solve the homogeneous backward system with terminal value zero.
Conversely any such internal row gives these \(z_e\) and also \(d_s=0\).
Indeed the latter output is the internal row times the column of input edge weights.
That column is in the image of the internal forward matrix by the actual solution with \(x_s=1\), so the row annihilates it.
The two assignments are inverse and preserve the module operations.
The homogeneous dimension is therefore the nullity of the internal square matrix, equal throughout to \(\dim_G\ker L\).
The equality for the other side follows from (2) and (6).
This completes the proof.

In particular, for a list of words one can test (1) by the full row rank of \(J'\) built from the **right** endpoints.
This test uses the given adjoint lines and does not compute local maps on the left witness space.
The construction for singular systems shows precisely why the dimensions in (2) alone cannot be used to infer uniqueness from an arbitrary solution.
To establish complete deletion by this method one still has to remove both homogeneous spaces for some choice of witnesses whenever the unrestricted equation is solvable.

## Current assessment

[Selected decision](#decision-reviewed-adjoint-lines)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-27T05:57 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Existence with both endpoint dimensions maximal, either uniqueness condition, the fraction-free implementation and the prescribed nullities from a square system. |
| argument | [Argument](#argument) | Endpoint matrix test, encoding in both directions, subdivision, avoidance by powers, and the rank of the two spaces of variations. |
| dependency | [C1924](Yin_C_A1924_v1.md#decision-reviewed-critical-lists) | The tensor form, endpoint row system, variation of the left factors and the coefficient comparison. |
| dependency | [C131 v1](Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Finite-rank tensor identification and normalized commutator equation. |
| dependency | [C131 v2](Yin_C_A0131_v2.md#decision-division-closure-criterion) | Affine invertible realization of a scalar in the division closure. |
| dependency | [C132](Yin_C_A0132_v1.md#decision-maximal-fiber) | Matrix inversion by scalar Gram elimination. |
| dependency | [C137](Yin_C_A0137_v1.md#decision-two-vanishing-tests) | Systems over affiliated columns and the local criterion. |
| dependency | [C189](Yin_C_A0189_v1.md#decision-low-witness-ranks) | Bound on the sum of endpoint dimensions. |

### Decision reviewed-adjoint-lines

| Field | Value |
| --- | --- |
| date | 2026-12-27T06:04 |
| status | proved |
| reason | I accept the two equivalences and the transfer of both homogeneous dimensions after R1998. The distinct labels use an auxiliary word list. Grouping contributions on the original generators preserves the unrestricted equation, with no assertion of uniqueness after grouping. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Existence with both endpoint dimensions maximal, either uniqueness condition, the fraction-free implementation and the prescribed nullities from a square system. |
| argument | [Argument](#argument) | Endpoint matrix test, encoding in both directions, subdivision, avoidance by powers, and the rank of the two spaces of variations. |
| dependency | [C1924](Yin_C_A1924_v1.md#decision-reviewed-critical-lists) | The tensor form, endpoint row system, variation of the left factors and the coefficient comparison. |
| dependency | [C131 v1](Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Finite-rank tensor identification and normalized commutator equation. |
| dependency | [C131 v2](Yin_C_A0131_v2.md#decision-division-closure-criterion) | Affine invertible realization of a scalar in the division closure. |
| dependency | [C132](Yin_C_A0132_v1.md#decision-maximal-fiber) | Matrix inversion by scalar Gram elimination. |
| dependency | [C137](Yin_C_A0137_v1.md#decision-two-vanishing-tests) | Systems over affiliated columns and the local criterion. |
| dependency | [C189](Yin_C_A0189_v1.md#decision-low-witness-ranks) | Bound on the sum of endpoint dimensions. |
| review | [R1998](../audits/reviews/Yin_R_A1998_v1.md#finding) | Independent review of both directions, the endpoint dimension calculation and the bounded graph construction. |
