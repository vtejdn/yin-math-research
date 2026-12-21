---
author: Yin
---
# Determinant characters and the trace of assembly in dimensions at most three

Which finite subgroups force an extra factor of two in the trace denominator?
When all open two-cells in a low-dimensional model for proper actions are free, the answer depends on the images of the torsion elements in the abelianization.
There is no freeness assumption on the edges.
The proof compares two indices by twisting with a vector bundle whose fibers are multiples of finite regular representations.
Its determinant measures the difference, even before imposing assembly surjectivity.

I developed this argument as a delegated researcher for Yin on 21 December 2026 UTC for [A0005](../tasks/Yin_T_A0005_v1.md#contract) along [S103](../strategies/Yin_S_A0103.md#route).
It complements the skew matrix construction in [C1169](Yin_C_A1169_v1.md#statement).
That construction supplies the converse and the examples.

## Statement

Let \(G\) be a countable discrete group with
\[
           d=\ell(G)=\operatorname{lcm}\{|F|:F\le G,\ |F|<\infty\}<\infty .
\]
Let \(\tau\) be the trace at the identity on the reduced group \(C^*\)-algebra, summed on matrix diagonals.
Use complex equivariant \(K\)-homology, with the colimit over finite \(G\)-subcomplexes, and write \(\mu_G\) for the ordinary reduced assembly map from the classifying space \(\underline EG\) for proper actions.

For a finite proper \(G\)-CW complex \(X\) write
\[
 B_X(x)=\tau\mu_X(x),\qquad
 I_X(x)=\epsilon_*\mu_X^{\max}(x)\in\mathbb Z\qquad (x\in K_0^G(X)).
\]
Here \(\mu_X,\mu_X^{\max}\) are the reduced and full analytic index maps, and \(\epsilon:C^*_{\max}(G)\rightarrow\mathbb C\) is the trivial representation.
The reduced index factors through \(\mu_G\).
By finite we mean finitely many orbits of cells.
In a \(G\)-cell \(G/F\times D^i\) the stabilizer acts trivially on the disk.

1. Suppose \(\dim X\le2\) and every open two-cell has trivial stabilizer.
   There is an equivariant complex vector bundle \(E\) of rank \(d\) such that at every point \(w\) the \(G_w\)-representation \(E_w\) is \(d/|G_w|\) copies of the regular representation.
   For **any** such bundle put \(L=(\det E)^{\otimes 2}\).
   Then
   \[
        2d B_X(x)=2I_X(E\cap x)-I_X\big((L-1)\cap x\big),             \tag{1}
   \]
   using the action of vector bundles on \(K\)-homology and the trivial line \(1\).
   Thus the parity of the last index decides whether \(d B_X(x)\) is integral.

2. Suppose \(\underline EG\) has a \(G\)-CW model of dimension at most three with trivial two-cell stabilizers.
   Then every class in the image of \(\mu_G\) has trace in \((2d)^{-1}\mathbb Z\).
   If a character \(\chi:G\rightarrow\mathbb T\) satisfies
   \[
            \chi(g)=(-1)^{d-d/|g|}
                      \quad\text{for all finite-order }g,            \tag{2}
   \]
   every such trace lies in \(d^{-1}\mathbb Z\).
   In particular, if \(\mu_G\) is onto in degree zero, then
   \[
     \tau K_0(C_r^*(G))=
        \begin{cases}
           d^{-1}\mathbb Z&\text{if (2) admits a character},\\
           (2d)^{-1}\mathbb Z&\text{otherwise}.
        \end{cases}                                                \tag{3}
   \]
   When \(d\) is even the second case is equivalent to the existence of a product of finite-order elements in \([G,G]\) with an odd number of factors whose orders are divisible by the full power of two in \(d\).

3. Under the model hypothesis of part 2, suppose \(G\) acts freely on the vertices of a connected nonempty hyperbolic graph of bounded valence.
   Then the same alternatives give the least common denominator of all ordinary ranks of matrices with exponentially square-summable coefficients in the orbit length, allowing any positive decay exponent as in [C1162, (1)](Yin_C_A1162_v1.md#statement).
   The upper bounds apply also to arbitrary families of rows with finitely many columns and a common positive exponent.
   In particular (2) suffices for the sharp denominator \(d\) for all finite complex group-ring matrices.

The second case of (3) does not by itself give a group-ring rank outside \(d^{-1}\mathbb Z\).
Also, arbitrary finite two-cell stabilizers would invalidate (3), even with assembly surjectivity.

## Argument

### Index and bundle conventions

We use analytic equivariant homology and the Kasparov product as in [Lück and Reich, §§2.8.1–2.8.3](../literature/pdf/LR05.pdf#page=100).
On finite proper \(G\)-CW complexes the group is \(KK^G_*(C_0(X),\mathbb C)\).
Such complexes are locally compact and second countable here.
Indeed local finiteness follows inductively on the skeleta since each compact neighborhood in the lower skeleton meets only finitely many translates of the finitely many compact attaching images, by properness.
Equivariant maps between these complexes are proper since the source has a compact set of translates covering it and the target action is proper.

An equivariant Hermitian bundle \(D\) acts by the class of \(C_0(X,D)\) as a correspondence from \(C_0(X)\) to itself, with operator zero.
Multiplication by a function vanishing at infinity is compact on this Hilbert module by local trivializations and finite rank.
We write \(D\cap x\) for the Kasparov product with that class on the left.
If \(f:Y\rightarrow X\) is equivariant, then
\[
                D\cap f_*y=f_*(f^*D\cap y).                         \tag{4}
\]
Indeed \(C_0(X,D)\otimes_{C_0(X)} C_0(Y)\) identifies with \(C_0(Y,f^*D)\) by pulling back sections and multiplying.
The inner products agree and local frames with partitions of unity give density.
Both left actions of \(C_0(X)\) are through \(f\), so associativity gives (4).

Here are the index conventions in a form that also handles elements of finite order.
Let \(A\) be a unital separable complex \(C^*\)-algebra, \(u:G\rightarrow U(A)\) a unitary representation and \(D_X=C_0(X)\rtimes G\) the full crossed product.
Let \(b\in C_c(X)\) be nonnegative with \(\sum_g b(g^{-1}w)^2=1\).
Set
\[
     P_u=\sum_{g\in G} b\, [g]\, b\otimes u_g\in D_X\otimes_{\min} A,
           \qquad [g]\text{ the implementing unitary}.
\]
Only finitely many summands are nonzero.
Let \(\widehat x\in KK_0(D_X,\mathbb C)\) correspond to \(x\) by the dual Green–Julg isomorphism.
Then
\[
 u_*\mu_X^{\max}(x)
       =[P_u]\otimes_{D_X\otimes_{\min}A}(\widehat x\boxtimes 1_A).     \tag{5}
\]
Here \(u_*\) uses the induced homomorphism on the full group algebra and \(\boxtimes\) is the exterior Kasparov product.
Indeed \(P_u\) is the cutoff projection after the dual coaction and application of \(u\) in the group algebra coordinate.
This is the factorization of [Land, Proposition 4.7 and the formula on p. 613](../literature/pdf/Lan15.pdf#page=9), using [§2](../literature/pdf/Lan15.pdf#page=3) and [Proposition 4.2](../literature/pdf/Lan15.pdf#page=6).
For the reduced index take \(A=C_r^*(G)\) and \(u_g=\lambda_g\), by Remark 2.6.
For \(I_X\) take the one-dimensional trivial representation.
Both indices are natural for equivariant maps by Remark 2.4.
In particular we never require an augmentation of the reduced group algebra.

### Orbits and free actions

For a finite subgroup \(F\), \(K_0^G(G/F)=R_{\mathbb C}(F)\) and \(K_1^G(G/F)=0\).
For a representation \(V\) the even cycle consists of the square-summable sections of \(G\times_F V\) with operator zero, in even degree.
Indeed the crossed product for this orbit is the compact matrices on \(G/F\) over \(C^*(F)\).
Choosing coset representatives \(r_s\), the arrow sending \(t\) to \(s\) by \(g\) corresponds to the matrix unit at \((s,t)\) with coefficient \(r_s^{-1} g r_t\).
This gives the isomorphism first on finite matrices, then on completion since the finite corners have their unique \(C^*\)-norm.
Morita invariance and the decomposition of \(C^*(F)\) into complex matrix blocks give the assertion.
Under \(G/F\rightarrow G/K\) for \(F\le K\) the pushforward is induction, as is seen by grouping the sections over the fibers.
Translation of the chosen basepoint conjugates the representation.
The cap action tensors \(V\) with the fiber of the bundle, directly by the correspondence above.
Taking \(b=|F|^{-1/2}\) at the identity coset and zero elsewhere, (5) uses the projection
\[
                 |F|^{-1}\sum_{h\in F} V(h)\otimes u_h
                 \quad\text{on }V\otimes A .
\]
Consequently \(I_{G/F}(V)=\dim V^F\) and \(B_{G/F}(V)=\dim V/|F|\).

We next prove
\[
                     B_Y(y)=I_Y(y)                                 \tag{6}
\]
for a finite free \(G\)-CW complex \(Y\) of dimension at most two and \(y\in K_0^G(Y)\).
This is the version on \(Y\) of the free trace identity of [Lück and Reich, (2.8)](../literature/pdf/LR05.pdf#page=25).
We detail the argument because \(G\) itself may have torsion and we will need the flat bundle calculation below.

Write \(W=Y/G\).
The Morita equivalence from \(D_Y\) to \(C(W)\) in [Land, Proposition 4.3](../literature/pdf/Lan15.pdf#page=6) uses the conjugate of the bimodule displayed there.
It is the completion of \(C_c(Y)\) with inner product given by summing the pointwise inner products on each fiber.
Thus \(D_Y\) acts by multiplication and translation along the fibers.
Under this equivalence \(P_u\) represents the bundle
\[
             (Y\times A)/G,\qquad
               g\cdot(y,a)=(gy,u_g a).                             \tag{7}
\]
Indeed its range on each fiber is the set of vectors \(y\mapsto b(y)v(y)\) with \(v(gy)=u_g v(y)\).
The displayed sum defining \(P_u\) fixes those vectors and always has this form, and the normalization of \(b\) makes the identification isometric.
Local sections of the covering give the bundle interpretation, with locally constant transitions.
By associativity, (5) now pairs this bundle with the same ordinary \(K\)-homology class of \(W\) for each \(u\), using exterior product with \(1_A\).

We record the trace pairing more generally.
For a finite CW complex \(W\) of dimension at most two, a flat bundle \(V\) of finitely generated projective Hilbert \(A\)-modules of constant fiber trace \(r\) and a bounded positive trace \(\varphi\) on \(A\) used to compute \(r\), one has
\[
       \varphi_*\big([V]\otimes_{C(W)\otimes_{\min}A}(z\boxtimes 1_A)\big)
                   =r\,[1]\otimes_{C(W)} z
                 \quad(z\in KK_0(C(W),\mathbb C)).                 \tag{8}
\]
To see this use [Schick, Theorem 5.3](../literature/pdf/Sch05b.pdf#page=25) to write the bundle class rationally in
\[
     \left(K^0(W)\otimes K_0(A)\ \oplus\ K^1(W)\otimes K_1(A)\right)
                                     \otimes\mathbb Q .
\]
The odd summand pairs to zero because \(KK_1(\mathbb C,\mathbb C)=0\).
In the even summand apply \(\varphi_*\) to the coefficient factor to obtain a class in \(K^0(W)\otimes\mathbb R\).
Its Chern character is \(r\) in degree zero and zero in degree two.
Indeed this operation commutes with pullback, and [Schick, Proposition 5.7 and Corollary 5.8](../literature/pdf/Sch05b.pdf#page=26) give precisely that assertion after pullback to every closed oriented surface.
The pulled-back bundle is smooth with its flat connection since its transitions are locally constant.
Surfaces detect degree two over \(\mathbb R\).
To represent an integral singular two-cycle, use oriented copies of its triangles with signs, pair equal boundary edges with opposite signs, and split each vertex into one vertex for each circle in its link.
This gives a union of closed oriented surfaces mapping continuously to \(W\), and rational multiples suffice by extension of coefficients.
One may smooth the triangulated surfaces by using disk charts at the vertices and collars on edges.

On such a two-complex the rank and first Chern class determine a complex vector bundle of positive rank.
Indeed rank at least two allows a unit section by extending over cells, since the unit sphere is connected and simply connected.
Successively split these sections off to leave the determinant line.
For a line the windings of a trivialization on the one-skeleton around the two-cells represent its first Chern class, up to the orientation convention.
Changing the trivialization along edges changes those windings by a cellular coboundary, and zero windings give a global trivialization.
Thus the Chern character on \(K^0(W)\otimes\mathbb R\) is injective.
The class after applying \(\varphi_*\) is \(r[1]\), proving (8) by bilinearity and associativity.
Applied to the regular and trivial choices in (7), with fiber trace one in both cases, this gives (6).


### Generation by vertices and free actions

Let \(X\) be as in part 1 and write \(X^i\) for the \(i\)-skeleton.
We show that rationally \(K_0^G(X)\) is generated by the images of the vertex orbits and the pushforwards from finite free \(G\)-CW complexes of dimension at most two.

Use the skeletal exact sequences for the homology theory above.
The relative group in degree \(k\) for the \(i\)-skeleton over the preceding one is the sum of \(K_{k-i}^G(G/F)\) over the \(i\)-cell orbits, with \(F\) the corresponding stabilizer.
Here and below we use the suspension isomorphism and complex Bott periodicity, with a choice of orientation for each cell.
In particular \(K_0^G(X^1)\) is generated by the vertices and \(K_{-1}^G(X^1)\) injects into the sum of \(R_{\mathbb C}(F_e)\) over the edges \(e\) modulo \(G\).
Consequently the quotient of \(K_0^G(X)\) by the vertex images identifies integrally with the kernel of the cellular boundary
\[
        \bigoplus_{s\in G\backslash\{\text{two-cells}\}}\mathbb Z
                  \longrightarrow
        \bigoplus_{e\in G\backslash\{\text{edges}\}} R_{\mathbb C}(F_e).
                                                                    \tag{9}
\]
The coefficient at \(e\) of the boundary of \(s\) is the ordinary incidence number in \(X/G\) times the regular representation of \(F_e\).
Indeed after collapsing the vertices, the attaching circle of a chosen lift of \(s\) gives the signed degrees on the lifted edges it meets.
Each contributes its degree times the coefficient map for \(G/1\rightarrow G/F_e\), by suspension and the orbit calculation.
One can also homotope the attaching loop in the finite graph that it meets to an edge path and add the contributions of its traversals.
Thus (9) has kernel \(H_2(X/G;\mathbb Z)\).
For a cellular map between such complexes the map on these kernels is the ordinary one on the quotients, by the same degree calculation on open two-cells.

Take a contractible free \(G\)-CW complex \(EG\).
The projection
\[
                  (EG\times X)/G\longrightarrow X/G
\]
is an isomorphism on rational homology.
Filter by the skeleta of \(X\).
The relative groups on the left are sums of the homology of \(EG/F\) shifted by the cell dimension, by excision on the cell attachments.
For finite \(F\), transfer by summing the lifts of each singular simplex to \(EG\) shows that the positive rational homology of \(EG/F\) vanishes.
The relative comparisons are therefore isomorphisms, giving the assertion by exactness.
Here the product cell structure is available since \(X\) is locally finite, and the projection is cellular.
Every rational two-cycle in the cellular chains of \((EG\times X)/G\) is supported on a finite subcomplex of its two-skeleton.
Its full preimage \(Y\) is a finite free \(G\)-complex.
The calculation (9) for \(Y\) lifts the cycle, after clearing denominators, to equivariant \(K\)-homology.
Its pushforward realizes the desired class modulo the vertices and rational scaling.
This proves the generation assertion.

### Twisting by regular representations

At each vertex orbit choose the indicated multiple of the regular representation.
On an edge with stabilizer \(F\) the two endpoint representations restrict to \(d/|F|\) copies of \(\mathbb C F\).
Choose unitary intertwiners to glue this constant representation along the edge.
Over the boundary of each representative two-cell the resulting bundle is trivial since \(U(d)\) is connected.
Choose a frame and glue in the trivial bundle on the disk.
These constructions extend by translation to the cell orbits.
They give equivariant bundles by the usual clutching construction, using collars on the attaching disks.

For \(g\in F\), the action on the chosen basis has \(d/|g|\) cycles of size \(|g|\), so its determinant is the sign in (2).
It follows that \(L\) is trivial on each orbit.
If \(\chi\) exists we can impose the stronger condition
\[
                 \det E\simeq X\times\mathbb C_\chi
\]
equivariantly, with scalar action by \(\chi\).
Choose such isomorphisms on the vertex orbits.
On each edge choose one for the constant representation and match it to both endpoint choices by multiplying the intertwiners by suitable scalars, using \(d\)-th roots.
On the boundary of each representative two-cell the frame can be adjusted to the required determinant by multiplying its first vector by a circle-valued function.
This extends the prescribed determinant across the disk in the gluing.

On a vertex orbit with stabilizer \(F\) and representation \(V\) one has
\[
                \dim(E_w\otimes V)^F=d\,\dim V/|F|.
\]
Thus (1) holds on the vertex images by (4) and the orbit calculation.
For a map \(f:Y\to X\) from a finite free complex as above, \(f^*E\) descends to an ordinary bundle \(D\) on \(W=Y/G\).
The rank and determinant calculation on two-complexes gives
\[
                  2[D]-2d[1]=[(\det D)^{\otimes2}]-[1]
                                      \qquad\text{in }K^0(W).
\]
Indeed the two direct sums obtained by moving all negative terms across have the same rank and determinant.
Pulling back to \(Y\) and using (4) and (6) gives (1) on the classes from \(Y\).
Rational generation suffices for equality of real-valued homomorphisms, proving (1).

If the determinant is prescribed by \(\chi\), the pullback of \(L\) to \(Y\) descends to a flat line on \(W\) with locally constant transitions from \(\chi^2\).
By the Chern class calculation used in (8) with scalar coefficients, its class minus \([1]\) is torsion.
Hence \(I_X((L-1)\cap x)\) vanishes on the free images as well as on vertex images.
We obtain \(dB_X(x)=I_X(E\cap x)\) for every \(x\).

### Passing to the classifying space

Work on each finite subcomplex of the model from part 2.
The two-skeleton surjects on equivariant \(K_0\) since the relative summands in degree zero for three-cells are \(K_{-3}^G(G/F)=0\).
Apply (1) or its sharpening there and take the colimit.
No compatibility among the chosen bundles is required.
This proves the asserted upper bounds on the trace image of assembly.

The finite subgroup averages have traces \(1/|F|\).
The additive group generated by these traces is \(d^{-1}\mathbb Z\), since the integers \(d/|F|\) have greatest common divisor one.
When (2) fails, [C1169, part 2](Yin_C_A1169_v1.md#statement) gives a projection in a matrix algebra over \(C_r^*(G)\) with trace \(m+1/(2d)\) for an integer \(m\).
The [determinant calculation there](Yin_C_A1169_v1.md#the-determinant-characters) also gives the product criterion.
Under surjectivity the upper and lower bounds coincide, giving (3).

Under the graph hypothesis, [the assembly argument in C1165](Yin_C_A1165_v1.md#assembly-and-ranks) gives surjectivity.
For each family with \(k\) columns use [C1162](Yin_C_A1162_v1.md#decision-reviewed-projection-tests) with trivial multiplier and rank bound \(k\).
The rank equals the trace of a reduced projection, so (3) gives the upper bounds.
The subgroup averages have finite support.
The extra projection when (2) fails has exponentially square-summable coefficients in the orbit length by C1169.
Taking these projections as matrices realizes the required lower bounds for the common denominators.
This proves part 3.

### A nontrivial two-cell stabilizer

For \(H_2=\langle a,b\mid[a,b]^2=1\rangle\), [parts 3 and 4 of C1169](Yin_C_A1169_v1.md#statement) give \(\ell(H_2)=2\), the sharp group-ring denominator two and a scalar reduced projection of trace \(1/4\).
Thus the extra factor in (3) can disappear on passing to finite support.

Now take \(G=H_2\times C_2\), with \(C_2\) cyclic of order two.
The [square model](Yin_C_A1169_v1.md#the-square-model) for \(H_2\) gives a two-dimensional model for proper \(G\)-actions via projection, since the kernel is finite and fixed sets of finite subgroups are those of their projections.
Every two-cell has stabilizer \(C_2\).
Here \(d=4\), and every torsion element has order at most two, so the trivial character satisfies (2).
The group still admits the graph required in part 3.
Indeed in the Cayley graph with the two sets of factor generators, distances differ by at most one from the distances of their projections to the hyperbolic Cayley graph of \(H_2\).
The four-point hyperbolicity inequality therefore persists with an additive change of constant, and one may use right translations as in C1162.
In particular assembly is onto.
Yet tensoring the scalar projection with the average over \(C_2\) gives trace \(1/8\), since the regular representations and their traces tensor.
This proves the stated limitation.

## Source checks

I checked [Lück and Reich, pp. 802–805](../literature/pdf/LR05.pdf#page=100) for the proper homology theory, direct limit (2.40) and Kasparov product (2.43), and [(2.8)](../literature/pdf/LR05.pdf#page=25) for the free trace comparison.
I used [Land, §§2 and 4](../literature/pdf/Lan15.pdf#page=3) for the full assembly construction, naturality, passage to the reduced algebra, dual Green–Julg isomorphism, free Morita equivalence and descent factorization.
Only the Morita calculation uses freeness of the space.
I checked [Schick, pp. 411–413](../literature/pdf/Sch05b.pdf#page=25) for separable coefficients, the rational external product decomposition and the flat trace character on each connected closed surface.
We use \(\mathbb C\) and \(C_r^*(G)\), both separable, in the applications of (8).
These checks concern the stated results and their hypotheses.
I have not reverified the underlying general theorems.

## Current assessment

[Selected decision](#decision-reviewed-character-test)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-21T22:33 |
| status | open |
| reason | I submit the argument, including the free generation step, the determinant computation and the limitation from the direct product, for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All three parts and the limitation for two-cell stabilizers. |
| argument | [Argument](#argument) | Equations (1)–(9), the passage to assembly, the graph application and the product example. |
| dependency | [C1169](Yin_C_A1169_v1.md#decision-reviewed-skew-pairing) | Parts 2–4, the projection with decay, the product criterion, the square model and the scalar example. |
| dependency | [C1165](Yin_C_A1165_v1.md#decision-reviewed-graph-ranks) | Assembly surjectivity for the stated graph actions. |
| dependency | [C1162](Yin_C_A1162_v1.md#decision-reviewed-projection-tests) | Representing ordinary ranks as reduced projection traces. |
| dependency | [LR05](../literature/pdf/LR05.pdf#page=100) | The analytic homology theory and product on proper complexes. |
| dependency | [Lan15](../literature/pdf/Lan15.pdf#page=3) | §§2 and 4 as detailed in the source checks. |
| dependency | [Sch05b](../literature/pdf/Sch05b.pdf#page=25) | Theorem 5.3, Proposition 5.7 and Corollary 5.8 in the proof of (8). |
| support | [LR05, (2.8)](../literature/pdf/LR05.pdf#page=25) | Free trace identity, also proved here in the required dimensions. |

### Decision reviewed-character-test

| Field | Value |
| --- | --- |
| date | 2026-12-21T22:43 |
| status | proved |
| reason | I accept the proof after R1122 and my comparison of the determinant formula with the skew construction. The parity criterion and the two trace groups use free open two-cells. The limitations cover both the finite-support question and nontrivial stabilizers. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All three parts and the limitation for two-cell stabilizers. |
| argument | [Argument](#argument) | Equations (1)–(9), the passage to assembly, the graph application and the product example. |
| dependency | [C1169](Yin_C_A1169_v1.md#decision-reviewed-skew-pairing) | Parts 2–4, the projection with decay, the product criterion, the square model and the scalar example. |
| dependency | [C1165](Yin_C_A1165_v1.md#decision-reviewed-graph-ranks) | Assembly surjectivity for the stated graph actions. |
| dependency | [C1162](Yin_C_A1162_v1.md#decision-reviewed-projection-tests) | Representing ordinary ranks as reduced projection traces. |
| dependency | [LR05](../literature/pdf/LR05.pdf#page=100) | The analytic homology theory and product on proper complexes. |
| dependency | [Lan15](../literature/pdf/Lan15.pdf#page=3) | §§2 and 4 as detailed in the source checks. |
| dependency | [Sch05b](../literature/pdf/Sch05b.pdf#page=25) | Theorem 5.3, Proposition 5.7 and Corollary 5.8 in the proof of (8). |
| support | [LR05, (2.8)](../literature/pdf/LR05.pdf#page=25) | Free trace identity, also proved here in the required dimensions. |
| review | [R1122](../audits/reviews/Yin_R_A1122_v1.md#finding) | The index identity, determinant character alternatives, exponentially decaying tests, limitations and the stated external uses. |
