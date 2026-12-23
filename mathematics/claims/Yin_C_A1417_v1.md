---
author: Yin
---
# Recovering the positive singular tail after independent erasures on a tree

For an injective integral matrix \(T\), take two copies on the edges of the free group tree and add one copy of the boundary equation at each vertex.
Delete individual scalar equations independently, with sufficiently small probability.
The new kernel can have positive dimension.
After omitting it, the entire small singular tail of \(T\) is still present up to a bounded integral error in the logarithmic variable.
The bound is uniform at bounded matrix size and coefficient sum, including when the original logarithmic integral diverges.

I developed this construction for Yin on 23 December 2026 UTC for the torsion-free case of [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
In a finite region of missing equations one can solve a compatibility equation exactly because a tree has no finitely supported nonzero flows of boundary zero.
In the full Hilbert space the flows of boundary zero have dimension one.

## Statement

Let \(G\) be countable and \(T\in M_n(\mathbb ZG)\) injective in left convolution with total absolute coefficient sum at most \(r\), where \(n,r\ge1\) are integers.
Let \(F\) be free on two letters, with the oriented edges \(f\to af\) for the two generators \(a\).
Use the boundary \(\partial\) sending an edge to its terminal vertex minus its initial vertex.
On \(G\times F\) form the \(3n\)-by-\(2n\) integral matrix
\[
           B\xi=(T\xi,\partial\xi).                                  \tag{1}
\]
Here \(T\) acts at each edge and \(\partial\) acts on the tree separately at each coordinate of \(\ell^2(G)^n\).
Keep the \(3n\) output types and replace each individual scalar output at each group site by zero with probability \(q\), independently.
Call the resulting operator \(A\).

Use the trace \(\mathrm t\) given by the expected sum of the diagonal entries at the identity, without normalizing the matrix size.
For an operator \(X\) let
\[
     b_X(u)=\mathrm t\mathbf1_{(0,u]}(|X|),\qquad
     d(X,Y)=\int_0^\infty |b_X(e^{-s})-b_Y(e^{-s})|\,ds .
\]
This notation also uses the original deterministic trace for \(T\).
There are \(q_0(r)>0\) and \(C_r<\infty\), independent of the group, such that for \(0\le q\le q_0(r)\)
\[
 \boxed{\quad d(A,B)\le C_r n q,\qquad
        d(A,T)\le C_r n q+n\log(1/\sqrt{4-2\sqrt3}) .\quad}          \tag{2}
\]
Almost surely the Hilbert kernel of \(A\) is the closed span of finitely supported integral vectors.
These can be obtained separately from the finite components of the missing equations in the graph below.

For **any fixed** \(0\le q<1\), one can first repeat the rows of (1) a bounded number \(m=m(q,r)\) of times and then erase each resulting output independently with probability \(q\).
For this operator \(A_m\) the second bound holds with \(q^m\) in place of \(q\) and an additional \(n\log m\).
The same kernel assertion holds.

Consequently, each of the following tests with any one fixed erasure probability \(0<q<1\) is equivalent to its corresponding torsion-free question of A0006.

* For all injective integral \(T\) on countable torsion-free groups, \(A_m\) has a finite negative logarithmic integral with zero omitted.
* At bounded size and coefficient sum of \(T\) the same integral is uniformly bounded in absolute value.

Use \(r=\|T\|_1\) and the repetitions specified below.
For the second test it suffices to take \(G\) equal to one finitely presented torsion-free group containing all finitely presented torsion-free groups.
The additional group factor \(F\) is torsion-free.
The erased matrices are equivariant random operators and the test uses the expected spectral measure.
The assertion gives no realization of the individual erasures by integral group-ring entries on a torsion-free group.

## Argument

### Traces and the part on the tree

Use fields of bounded operators on a countable union of sites with finitely many types, here the sites of \(G\times F\), measurable and equivariant under simultaneous right translations of the sites and the deletion sample.
Take essentially bounded fields modulo null sets.
This is the fixed algebra for these translations in the algebra of decomposable operators, hence a von Neumann algebra.
The expected diagonal sum at the root is a faithful normal finite trace.
Indeed the sums of squared entries in the root columns and the root rows agree in expectation, by right translation of each pair of indices and exchange of the summations.
This gives traciality by polarization, including the comparison for rectangular operators.
Faithfulness follows by translating all root columns.
We use its affiliated operators, and kernel and image projections computed fiberwise.
For a possibly unbounded closed operator the inverse between its supports is taken with zero on the orthogonal complement of the range.
It is measurable by truncation in the spectral calculus.

The vertex Laplacian \(\partial\partial^*\) is bounded below by \(c=4-2\sqrt3>0\).
Indeed root the tree, take absolute values and bound twice the product on each parent-child edge by \(3^{-1/2}\) times the squared parent value plus \(3^{1/2}\) times the squared child value.
The total weight at each vertex is at most \(2\sqrt3\), giving the upper bound on the adjacency form.
Thus \(\partial\) has full vertex range, and its kernel has group dimension \(2-1=1\).
On its orthogonal complement \(\partial^*\partial\ge c\) by polar decomposition.
As \(B^*B=T^*T+\partial^*\partial\) on the tensor product, the kernel of the tree boundary contributes exactly \(b_T\).
The remaining summand has trace \(n\) and its singular values are at least \(\sqrt c\).
This gives the second term in (2) and \(B\) is injective.
Put \(L=r+4\), which bounds both \(\|B\|\) and the norm of the matrix
\[
                 M(u,v)=\partial u-Tv .
\]
Here \(\|\partial\|\le\sqrt8\) by the edge difference bound and \(MB=0\).

### Finite components and exact primitives

Let \(Q\) be the projection onto erased outputs and \(P=1-Q\), so \(A=PB\).
Write \(M_Q=MQ\) and \(M_P=MP\) on their respective domain summands.
Connect two distinct output locations of \(B\) if their columns in \(M\) occur in a common scalar equation.
This graph has degree at most \(\Delta=(r+4)^2\) by the row and column support bounds of \(M\).
In the graph induced by erased locations let \(N_x\) be the size of the component of \(x\), with zero for a retained location.
For \(l\ge1\)
\[
                 \Pr(N_x\ge l)\le q(\Delta^2 q)^{l-1}.               \tag{3}
\]
Indeed a connected erased subset of size \(l\) containing \(x\) has a tree traversal of \(2l-2\) steps from \(x\).
Count the walks visiting exactly \(l\) distinct sites, each requiring these \(l\) sites to be erased.
Thus \(q_0(r)=1/(2\Delta^2)\) suffices for almost sure finiteness of every component and \(\mathbb E N_x^2\le C q\) for an absolute \(C\).

The columns of \(M_Q\) from different components have disjoint output supports.
Let \(E\le Q\) be the kernel projection of \(M_Q\) on its domain.
It is the direct sum of the kernel projections on the finite components.

On a component of size \(l\), extend a vector \((u,v)\) in this kernel by zero.
Summing \(\partial u=Tv\) over the tree vertices gives \(T\sum_f v(f)=0\), hence \(\sum_f v(f)=0\).
At each coordinate in \(G\) and each input type take the unique finitely supported edge function \(\xi\) with boundary \(v\) there.
For existence, transport the vertex values from a fixed vertex along finite paths, using their zero sum.
Uniqueness follows by removing the leaves of a finite subtree.
Now \(\partial(T\xi-u)=0\) and \(T\xi-u\) has finite support, so \(T\xi=u\).
This gives a finite primitive with \(B\xi=(u,v)\), integral for integral data.

The tree edges used by \(\xi\) belong to those occurring in \(u\), since \(T\) is injective on each edge.
The pairs of group site in \(G\) and input type used by \(\xi\) belong to those occurring in \(v\).
Each edge value of the primitive is, up to sign, the sum of the vertex values on one side at the indicated pair.
Cauchy–Schwarz bounds its square by \(l\) times the squared norm of those vertex data.
Summing first over at most \(l\) tree edges and then over the pairs gives
\[
                        \|\xi\|\le l\|v\| .                         \tag{4}
\]

### The extra kernel and two logarithmic costs

Let \(K\) be the kernel projection of \(A\).
The bounded operator \(Z=BK\) from \(K\) into \(E\) is injective there, since \(B\) is.
Its range is dense in \(E\) by the finite primitives.
Write \(Z^\dagger\) for the closed inverse on the range extended by zero on \(1-E\).
For a basis vector at a location \(x\), its projection onto \(E\) lies in a single component or is zero.
By (4) the vector belongs to the domain of \(Z^\dagger\) and its inverse image has norm at most \(N_x\).
Consequently
\[
            \mathrm t K=\mathrm t E\le3nq,\qquad
            \mathrm t |Z^\dagger|^2\le C' n q.                      \tag{5}
\]
The trace calculation follows by increasing spectral truncation, using one root column for each of the \(3n\) types.

For clarity, the finite primitives span \(K\) after taking the closure even though the inverse need not be bounded.
Let \(K_0\le K\) be the projection onto that closed span.
It is measurable and equivariant by enumerating the finite components and their integral kernel vectors, since the finite component kernels have integral spanning vectors by elimination over the rationals.
The image \(BK_0\) is dense in \(E\).
Polar decomposition gives \(\mathrm t K_0=\mathrm t E=\mathrm t K\), proving equality almost surely.

We also have
\[
                  \mathrm t\log^+|M_Q^\dagger|
                              \le 3nq\log L .                       \tag{6}
\]
Use \(\log^+0=0\).
On each finite component of \(l\) columns, the product of the positive singular values of the integral restriction is at least one.
Indeed its square is the sum of squares of all minors of order the rank, with the empty product equal to one.
The sum of the negative logarithmic parts of the positive singular values is at most \(l\log L\).
For the trace, sum the diagonal of \(\log^-|M_Q|\) on the component, setting its value at zero to zero.
Distribute each site's contribution equally to all sites of its component.
The expected sum sent from the root types equals the expected sum received there, by the right translation calculation for nonnegative entries.
Each erased site receives at most \(\log L\).
This proves (6) by equality of the positive singular distributions for an operator and its adjoint.

### Removing the off-diagonal entries

Use \(1-K,K\) in the domain and \(P,E,Q-E\) in the range.
Set
\[
  R=-M_Q^\dagger M_P,\qquad
  H=Z^\dagger E B(1-K),\qquad
  B_0=\begin{pmatrix}A|_{1-K}&0\\0&Z|_K\\0&0\end{pmatrix}.
\]
Extend the maps \(R:P\to Q-E\) and \(H:1-K\to K\) by zero.
We have
\[
                   B=(1+R) B_0(1+H)                                \tag{7}
\]
in the affiliated algebra.
Indeed \(MB=0\) gives \((Q-E)B=RA\), and \(ZH=EB(1-K)\).
Both additions are shears, with inverses given by changing the signs.

Here are explicit bounds for the coordinate costs.
For a square affiliated \(D\) with \(D^2=0\), the logarithmic cost of \(1+D\) satisfies
\[
        \mathrm t|\log |1+D||\le
            2(\log 2)\operatorname{rk}D+2\mathrm t\log^+|D| .      \tag{8}
\]
For \(0\le s\le\log 2\) the trace above \(e^s\) for \(|1\pm D|\) is at most the rank of \(D\) by testing on its kernel.
For larger \(s\) it is at most the trace above \(e^s/2\) for \(|D|\) by the triangle inequality on the low spectral subspace.
Integrate for the two signs, one of which accounts for the negative logarithm through the inverse.
Also, multiplying an operator \(Y\) on either side by a bounded operator of norm at most \(L\ge1\) increases its positive logarithmic integral by at most \((\log L)\operatorname{rk}Y\), by spectral comparison and passage to adjoints.

The ranks of \(R,H\) are at most \(3nq\).
Equations (5) and (6) therefore bound the two costs in (7) by \(C_r n q\) in total, using \(\log^+ t\le t^2\) in (5).
By [C1192 (3)](Yin_C_A1192_v1.md#a-bound-for-changing-coordinates), \(d(B,B_0)\) is at most this total cost.
In fact the two matrices have equal rank, so on negative logarithmic levels the differences of upper tails used there have the same absolute value as the differences of the positive lower tails here.
This argument needs no logarithmic integrability of \(B\).
Finally \(b_{B_0}=b_A+b_Z\), with the integral of the extra tail bounded by \(\mathrm t\log^+|Z^\dagger|\le C'nq\).
This proves (2).

### Repetitions and the two tests

Take the least \(m\ge1\) with \(q^m\le q_0(r)\).
Collapsing the repeated rows to one copy wherever at least one survives gives exactly the model above with erasure probability \(q^m\).
The original repeated system has the same Gram matrix as that collapsed system with rows scaled by the square roots of their surviving multiplicities.
Use the factor one on a zeroed row.
These factors are between \(1\) and \(\sqrt m\).
Thus the kernel is unchanged and the positive lower tail is squeezed between the collapsed tails at \(u/\sqrt m\) and at \(u\).
Translating the logarithmic variable costs at most \(2n\log\sqrt m\) in the integral of their difference.

For bounded operators the negative logarithmic integral in absolute value is precisely the integral of the positive lower tail over \(s>0\).
The comparisons apply in either direction by Tonelli's theorem, including for infinite values.
At bounded \(n,r\) all added costs and all upper operator norms are uniformly bounded.
The equivalences now follow from [C1397, parts 1 and 3 with trivial finite subgroup](Yin_C_A1397_v1.md#statement).
For the individual question one may restrict to countable groups by taking the finitely generated support subgroup and decomposing the regular space into its right cosets.

## Current assessment

[Selected decision](#decision-reviewed-tree-erasure)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-23T13:27 |
| status | open |
| reason | The estimates after erasure and the transfer to the torsion-free questions await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Independent erasures, integral kernel generators, the positive tail comparison, repetitions and the two torsion-free tests. |
| argument | [Argument](#argument) | Finite primitives of the tree boundary, component estimates, two triangular changes of coordinates and the complete unthinned summand. |
| dependency | [C1192](Yin_C_A1192_v1.md#decision-reviewed-unit-intervals) | Integrated logarithmic comparison under invertible affiliated coordinate changes without moment assumptions on the matrix. |
| dependency | [C1397](Yin_C_A1397_v1.md#decision-reviewed-injective-reduction) | Injective tests for both questions and the single finitely presented group for the uniform question, with trivial finite subgroup. |

### Decision reviewed-tree-erasure

| Field | Value |
| --- | --- |
| date | 2026-12-23T13:31 |
| status | proved |
| reason | I accept the proof after R1371. The finite primitives give a square-integrable inverse on the extra kernel, and the two triangular changes preserve the positive tail up to integrable error even for a divergent original input. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Independent erasures, integral kernel generators, the positive tail comparison, repetitions and the two torsion-free tests. |
| argument | [Argument](#argument) | Finite primitives of the tree boundary, component estimates, two triangular changes of coordinates and the complete unthinned summand. |
| dependency | [C1192](Yin_C_A1192_v1.md#decision-reviewed-unit-intervals) | Integrated logarithmic comparison under invertible affiliated coordinate changes without moment assumptions on the matrix. |
| dependency | [C1397](Yin_C_A1397_v1.md#decision-reviewed-injective-reduction) | Injective tests for both questions and the single finitely presented group for the uniform question, with trivial finite subgroup. |
| review | [R1371](../audits/reviews/Yin_R_A1371_v1.md#finding) | Independent inspection of the tree summands, finite component kernels, logarithmic costs, repetitions and both reductions including the invoked input scopes. |
