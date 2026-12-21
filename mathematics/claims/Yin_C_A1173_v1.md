---
author: Yin
---
# Trace denominators from cyclic fixed sets in dimensions at most three

Let \(d\) be the least common multiple of the orders of the finite subgroups.
For groups with a model of dimension at most three for proper actions, the trace image of complex assembly has a denominator between \(d\) and \(d^2\) in the divisibility order.
Every intermediate multiple of \(d\) dividing \(d^2\) occurs.
Our examples act properly and cocompactly on the same hyperbolic square complex.
Their ranks for exponentially decaying complex coefficients can require a denominator \(d\) times as large as for finite support.

I developed this argument for Yin on 21 December 2026 UTC as a delegated researcher on [A0005](../tasks/Yin_T_A0005_v1.md#contract) along [S103](../strategies/Yin_S_A0103.md#route).
In [C1171](Yin_C_A1171_v1.md#statement) the determinant of a regular representation bundle detects an extra factor of two when the two-cells are free.
With general stabilizers one must also examine the determinants on the eigenspaces of each finite-order element.
The integral calculation below explains why a second factor of \(d\) suffices even though the eigenspace dimensions and the sizes of the stabilizers both enter the formula.

## Statement

Let \(G\) be countable discrete with \(d=\ell(G)<\infty\).
Use the [index conventions of C1171](Yin_C_A1171_v1.md#index-and-bundle-conventions).
Thus \(B_X\) is the identity trace of the reduced analytic index on \(K_0^G(X)\), and \(I_X\) is the integer index obtained by applying the trivial representation to the full analytic index.
For a proper \(G\)-CW complex put
\[
 q_X=\operatorname{lcm}\{|F_s|:s\text{ an open two-cell of }X\},
 \qquad b_X=\operatorname{lcm}\big(\gcd(2,d),q_X\big),               \tag{1}
\]
where \(F_s\) denotes the stabilizer and the empty least common multiple is one.

1. For a finite proper \(G\)-CW complex \(X\) of dimension at most two and any positive multiple \(m\) of \(d\), use an equivariant complex bundle \(E\) of rank \(m\) whose fiber at each \(w\) is \(m/|G_w|\) copies of the regular representation of \(G_w\).
   Such bundles always exist.
   For a finite cyclic subgroup \(C\), including the trivial one, put
   \[
        Z_C=Z_G(C),\quad Q_C=Z_C\backslash X^C,\quad
        M_{C,V}=(E|_{X^C}\otimes V)^C
   \]
   for each one-dimensional representation \(V\) of \(C\).
   In the invariant space use the diagonal \(C\)-action.
   The action of \(Z_C\) on \(M_{C,V}\) uses only its action on \(E\).
   Define
   \[
       c_{C,V}(E)=\frac1d\,c_1\!\left(
              (\det M_{C,V})^{\otimes d}/Z_C\right)
                      \in H^2(Q_C;\mathbb Q).                       \tag{2}
   \]
   Then \(m B_X\) is integer-valued **if and only if** one can choose \(E\) so that all the classes (2) vanish.
   For that choice \(m B_X(x)=I_X(E\cap x)\) for all \(x\).
   For an arbitrary choice of \(E\), the difference is given by the [cellular formula](#the-index-difference) below.
   In particular \(d b_X B_X\) is integer-valued.

2. Suppose \(P\) is a \(G\)-CW model of dimension at most three for \(\underline EG\).
   Let \(\mu_G\) denote ordinary complex reduced assembly.
   Its trace image in degree zero satisfies
   \[
                 \tau\operatorname{im}(\mu_G)
                  =\frac{1}{d t}\mathbb Z,\qquad
                   t\mid b_P\mid d .                              \tag{3}
   \]
   Here \(t\) is the least positive integer for which the bundle condition of part 1 holds with \(m=dt\) on each finite subcomplex of the two-skeleton, allowing separate choices.
   Under surjectivity in degree zero, (3) is the trace image of \(K_0(C_r^*(G))\).
   If \(G\) acts freely on the vertices of a nonempty connected bounded-valence hyperbolic graph, this surjectivity holds and \(dt\) is the least common denominator for ranks of ordinary complex matrices with exponential square summability in the orbit length, allowing any positive exponent as in [C1162, (1)](Yin_C_A1162_v1.md#statement).
   The upper bound covers all families of rows with finitely many columns and a common positive exponent.

3. For each \(d\ge1\) and each \(t\mid d\) the value in (3) occurs for a central extension of a fixed closed orientable surface group by the cyclic group of order \(d\).
   The examples have a proper cocompact action on a two-dimensional hyperbolic \(\mathrm{CAT}(0)\) square complex with all stabilizers equal to that cyclic kernel.
   They satisfy the graph hypothesis of part 2.
   Their least common denominator for finite matrices over the complex group ring is \(d\).

In part 3 the quotient of the two rank denominators can therefore be any positive integer.
This does not give a counterexample to the finite-support assertion of A0005.

## Argument

### Fixed sets and bundles

Throughout the finite calculation, finite means finitely many orbits of cells and \(\dim X\le2\).
A \(G\)-cell is \(G/F\times D^i\) with trivial action on the disk.
For any cyclic \(C=\langle h\rangle\), the fixed part of an orbit \(G/F\) consists of the \(aF\) with \(a^{-1}ha\in F\).
Its \(Z_C\)-orbits correspond bijectively to the conjugacy classes in \(F\) of elements conjugate in \(G\) to \(h\).
It follows that \(X^C\) is a finite proper \(Z_C\)-complex.
Only finitely many conjugacy classes of \(h\) have nonempty fixed set.

For an equivariant line \(L\) on \(X^C\) write
\[
                 c(L)=d^{-1}c_1(L^{\otimes d}/Z_C).
\]
The tensor power descends since all its point stabilizers act trivially on the fibers.
Indeed near a given point take a neighborhood invariant under its finite stabilizer and disjoint from translates by elements outside the stabilizer, using properness.
Average a local frame over the stabilizer and shrink around the point so the result is nonzero.
This gives a frame on the quotient.
Consequently \(c\) is additive on tensor products and equals the ordinary first Chern class of the descended line whenever \(L\) itself descends.
For a \(Z_C\)-equivariant map from a free \(Z_C\)-complex the pullback of \(c(L)\) on quotients is the first Chern class of the pulled-back line after descent.
All these statements also hold for \(C=1\).

Construct \(E\) on the vertices and edges as in [C1171](Yin_C_A1171_v1.md#twisting-by-regular-representations), using rank \(m\) in place of \(d\).
On the boundary of a representative two-cell with stabilizer \(F\) the pulled-back \(F\)-bundle has constant fiber type \((m/|F|)\mathbb C F\).
It is a direct sum of irreducibles tensored with multiplicity bundles, obtained by finite group averaging.
These ordinary bundles on the circle are trivial since their unitary groups are connected.
Choose a unitary equivariant trivialization and glue in the constant \(F\)-bundle on the disk, translating over the cell orbit.
The same averaging on \(X^C\) gives the bundle \(M_{C,V}\) of rank \(m/|C|\).

### Integer cycles with representation coefficients

Orient the representatives of the cell orbits and translate the orientations.
Let
\[
 A_i(X)=\bigoplus_s R_{\mathbb C}(F_s),\qquad
             \mathcal Z_2(X)=\ker(\partial:A_2(X)\to A_1(X)).
\]
Here \(s\) runs through the \(i\)-cell representatives.
In the boundary use signed incidences with coefficient maps given by conjugation and induction.
Concretely, the attaching loop of a chosen face with stabilizer \(F\) lies in the \(F\)-fixed graph.
Homotope it there to an edge path.
At each traversal of a translate \(a e\), conjugate the coefficient from \(F\) to \(a^{-1}Fa\), induce to \(F_e\) and multiply by the traversal sign.

We need the following integral fact and the normalization of the coefficient at a face.
There is a surjection
\[
            u: K_0^G(X)\longrightarrow\mathcal Z_2(X)                \tag{4}
\]
whose kernel is generated rationally by the images of the vertex orbits.
For cellular maps the coefficients transform by topological degrees, conjugation and induction on faces.
This is the two-dimensional cellular calculation underlying the equivariant spectral sequence of [Lück and Reich, p. 823](../literature/pdf/LR05.pdf#page=121).
We give a direct proof to specify (4) on analytic classes.

Write \(D_T=C_0(T)\rtimes G\) for the full crossed product on a locally compact \(G\)-space.
Write \(X^i_{\rm sk}\) for the \(i\)-skeleton and \(U_i\) for the union of open \(i\)-cells.
The extensions
\[
  0\longrightarrow D_{U_i}\longrightarrow D_{X^i_{\rm sk}}
          \longrightarrow D_{X^{i-1}_{\rm sk}}\longrightarrow0
\]
are exact.
A nondegenerate covariant representation of the invariant ideal extends to one of the larger algebra by the multiplier action, and representations killing the ideal are the covariant representations of the quotient.
This proves exactness by the universal property.
The cell terms are finite sums of compact matrices over \(C^*(F_s)\otimes C_0(\mathbb R^i)\), by the [orbit calculation of C1171](Yin_C_A1171_v1.md#orbits-and-free-actions).
Thus all algebras in these extensions are separable and in the bootstrap class, by stable isomorphism, finite sums and closure under extensions.
Their \(K\)-groups are finitely generated by the six-term sequences.
We use [Blackadar, V.1.2.19–22](../literature/pdf/Bla06--author-2017-02-08.pdf#page=438) for Bott periodicity and those sequences, and [V.1.5.4–8](../literature/pdf/Bla06--author-2017-02-08.pdf#page=445) for the bootstrap class and the universal coefficient theorem.

By dual Green–Julg and the latter theorem, evaluation of \(\widehat x\in KK_0(D_X,\mathbb C)\) on \(K_0(D_X)\) realizes every integer functional, with torsion kernel.
Indeed the kernel is the Ext term for finitely generated groups.
Restrict this functional along \(K_0(D_{U_2})\to K_0(D_X)\).
On a representative face \(s\) write its values as multiplicities of the irreducibles of \(F_s\), evaluating on a minimal projection in each matrix block times the compactly supported Bott class of the open disk.
Use the generator with first Chern number \(+1\) on the oriented one-point compactification.
This defines \(u_s(x)\).

The group \(K_0(D_{X^1_{\rm sk}})\) embeds in \(K_0(D_{X^0_{\rm sk}})\) since \(K_0(D_{U_1})=0\).
It is therefore free abelian.
As \(K_1(D_{U_2})=0\), the cokernel of \(K_0(D_{U_2})\to K_0(D_X)\) is precisely this free group.
So a functional on \(K_0(D_{U_2})\) extends integrally exactly when it kills the image of
\[
           K_1(D_{U_1})\longrightarrow K_1(D_{X^1_{\rm sk}})
                              \longrightarrow K_0(D_{U_2}).
\]
The first arrow is onto since \(K_1\) vanishes at the vertices.
A functional zero on the two-cell image extends from the one-skeleton group to the vertex group over \(\mathbb Q\).
Vertex cycles realize these rational functionals by the orbit calculation.
This proves the assertion about the kernel.

The transpose of the displayed composite is the described \(\partial\), up to a common sign.
Indeed restrict the extension to each attaching disk with its orbit.
The connecting homomorphism for disk and boundary sends winding one to the Bott generator up to a sign fixed by the common convention, as follows also from exactness on each matrix block.
A generator on an edge is the loop \(1+(e^{2\pi i r}-1)p\), \(0\le r\le1\), on a minimal projection \(p\) of the orbit algebra, extended by one.
Its pullback counts oriented traversals with the corresponding orbit pullback on projections.
On functionals the latter is induction, by grouping induced sections over the fibers as in C1171.
This verifies (4).
Likewise the pullback on face classes for a cellular map counts the degrees on the lifted faces, since the Bott generator is determined by its Chern number on the two-sphere.
One sees this on a representative disk by collapsing its boundary and the target one-skeleton, using the fixed set of the source stabilizer and the finitely many target cells met by the disk.
The orbit pullbacks again transpose to induction.

For \(G=1\), \(u(w)\) is an integral two-cycle on an ordinary finite two-complex \(W\).
For a bundle \(D\) of constant rank \(r\) on \(W\) this normalization gives
\[
       \langle [D]-r[1],w\rangle
           =\langle c_1(D),u(w)\rangle,\qquad w\in K_0(W).          \tag{5}
\]
The left pairing is the Kasparov product over \(C(W)\).
Trivialize \(D\) on the one-skeleton.
The determinant windings on the faces give its first Chern cocycle.
The sum of these multiples of the open-disk Bott classes maps to \([D]-r[1]\), since rank and first Chern class determine the stable class on a two-complex as in [C1171](Yin_C_A1171_v1.md#orbits-and-free-actions).
This proves (5).

### Test classes on the fixed sets

Choose a finite free \(Z_C\)-CW complex \(Y\) of dimension at most two and a cellular \(Z_C\)-map \(\phi:Y\to X^C\).
Write \(W=Y/Z_C\) and \(p:W\to Q_C\) for the quotient map induced by \(\phi\).
As \(Y,\phi\) vary, the images \(p_* H_2(W;\mathbb Q)\) span \(H_2(Q_C;\mathbb Q)\).
Indeed
\[
           (EZ_C\times X^C)/Z_C\longrightarrow Q_C
\]
is an isomorphism on rational homology by the cell filtration and finite covering transfer [used in C1171](Yin_C_A1171_v1.md#generation-by-vertices-and-free-actions).
Take \(Y\) to be the preimage of a finite subcomplex of the two-skeleton supporting a cellular cycle, and \(\phi\) the projection.

Define a proper finite \(G\)-complex \(T\) over \(W\) and a line \(D\) on it by the quotients
\[
   T=(G\times Y)/(Z_C\times C),\qquad
   D=(G\times Y\times V)/(Z_C\times C),
\]
using
\[
       (z,c)\cdot(a,y,v)=(a z^{-1}c^{-1},zy,V(c)v).
\]
Here \(V\) also denotes its character.
The action of \(G\) is by left translation on \(a\).
A choice of lift in \(Y\) identifies each fiber of \(T\) with \(G/C\), with the associated line of \(V\).
Over the open cells of \(W\) these identifications give the cell structure.
There is a cellular \(G\)-map \(f:T\to X\) given by \(f[a,y]=a\phi(y)\).

Let \(\mathcal H_D\) be the Hilbert \(C(W)\)-module obtained by completing the compactly supported sections of \(D\) with inner products summed over each fiber of \(T\to W\).
Multiplication and translation give an action of \(D_T\) by compact operators.
Indeed a compactly supported multiplier is a sum of local multipliers supported on individual sheets by a partition of unity, and these are compact by finite rank on each sheet.
Translation is unitary.
Thus the module with zero operator gives a correspondence class.
Given \(w\in K_0(W)\) take \(y_V\in K_0^G(T)\) corresponding under dual Green–Julg to
\[
                     [\mathcal H_D]\otimes_{C(W)}w,
                   \qquad x_V=f_*y_V .
\]
On each face of \(W\) the corresponding face coefficient of \(y_V\) is the coefficient of \(u(w)\) times \(V\).
Indeed the local orbit module is the induced space of sections for \(V\), so a minimal block projection acts with rank one in the matching block and zero in the others.
Pairing the open-face Bott class then gives the assertion by (4).
In particular \(u(x_V)\) is computed by pushing those coefficients along \(f\).

The two indices on this class satisfy
\[
 \begin{split}
       B_X(x_V)&= |C|^{-1}\langle[1],w\rangle,\\
       I_X(E\cap x_V)&=
                \left\langle[(\phi^*M_{C,V})/Z_C],w\right\rangle .
 \end{split}                                                       \tag{6}
\]
To see the first identity use [C1171, (5)](Yin_C_A1171_v1.md#index-and-bundle-conventions) with \(A=C_r^*(G)\), regular unitaries \(\lambda_g\) and cutoff \(b\) on \(T\).
The cutoff projection on \(\mathcal H_D\otimes A\) has range the vectors
\[
      t\longmapsto |C|^{1/2} b(t)v(t),\qquad
      v(gt)=(g_D\otimes\lambda_g)v(t),
\]
where \(g_D:D_t\to D_{gt}\) is the bundle action.
Indeed the projection sends a vector \(\xi\) at \(t\) to
\[
        b(t)\sum_g b(g^{-1}t)(g_D\otimes\lambda_g)\xi(g^{-1}t).
\]
The sum transforms equivariantly, and the projection fixes the displayed range by \(\sum_g b(g^{-1}t)^2=1\).
Each point of a fiber occurs \(|C|\) times in this sum of squares, giving the isometric normalization above.
Evaluation at \([1,y]\) identifies this module with sections of the flat bundle
\[
            \big(Y\times(V\otimes A)^C\big)/Z_C ,
\]
where \(C\) acts by \(V(c)\otimes\lambda_c\) and \(Z_C\) by \(1\otimes\lambda_z\) on the coefficient module.
The averaging projection onto the invariant module has trace \(1/|C|\).
The flat bundle trace pairing [C1171, (8)](Yin_C_A1171_v1.md#orbits-and-free-actions) now gives the first identity of (6).

For the second identity first pull \(E\) back along \(f\), using [C1171, (4)](Yin_C_A1171_v1.md#index-and-bundle-conventions).
Under dual Green–Julg the cap action is left product by the full descent of the bundle correspondence.
Indeed the Green–Julg map here is descent followed by the trivial representation on the right, by [Land, Proposition 4.7](../literature/pdf/Lan15.pdf#page=9) after applying the counit to the coaction.
Descent respects the product by [Lemma 2.1](../literature/pdf/Lan15.pdf#page=3).
The descended correspondence tensored over \(D_T\) with \(\mathcal H_D\) is \(\mathcal H_{f^*E\otimes D}\).
Explicitly
\[
                  (s[g])\otimes\xi\longmapsto s\otimes(g\cdot\xi)
\]
for a section \(s\) of \(f^*E\) and a group symbol \([g]\).
The inner products agree by the descended inner product
\([g]^{-1}\langle s,s'\rangle[g']\) on elementary sections.
The image is dense by local frames and the map intertwines multiplication and translation.
Apply the same cutoff calculation with trivial scalar unitaries and \(f^*E\otimes D\) in place of \(D\).
Evaluation at \([1,y]\) now gives \((E_{\phi(y)}\otimes V)^C\), with \(Z_C\) acting through \(E\).
This gives the second identity.

Write \(\Delta_E(x)=I_X(E\cap x)-m B_X(x)\).
It vanishes on the vertex images by the orbit calculation.
Since \(M_{C,V}\) has rank \(m/|C|\), (5) and (6) give
\[
              \Delta_E(x_V)=
                  \langle c_{C,V}(E),p_*u(w)\rangle .                \tag{7}
\]

### The index difference

Choose one \(h\) in each conjugacy class of finite-order elements with nonempty fixed set.
For \(C=\langle h\rangle\) define \(\Xi_h\) on face and edge chains by putting on the cell represented by \(a s\) in \(Q_C\) the coefficient
\[
             \frac{\chi_{v_s}(a^{-1}ha)}
                         {|Z_{F_s}(a^{-1}ha)|}                      \tag{8}
\]
for \(v=(v_s)\in A_i(X)\), using the character of \(v_s\).
Together these maps identify the complexified boundary \(\partial\) with the direct sum of ordinary cellular boundaries on the \(Q_C\), with one summand for each chosen \(h\).
Indeed, in a finite group \(F\) the class function \(\xi_{F,k}\) equal to \(|Z_F(k)|\) on the class of \(k\) and zero elsewhere is a basis element of the space of class functions, as \(k\) runs through the classes.
In the complexified representation group
\[
                 \xi_{F,k}=\sum_\rho\overline{\chi_\rho(k)}\,\rho
\]
by character orthogonality.
Induction carries this basis element to the basis element with the same label in the larger group.
This follows immediately by testing against each irreducible of the larger group by restriction.
The orbit correspondence in the first section matches these basis elements with the cells of the fixed-set quotients.
Each traversal in the attaching path contributes the lift of that same traversal in the appropriate fixed set.
This proves the assertion about boundaries and the corresponding naturality on face maps.
In particular \(\bigoplus_h\Xi_h\) identifies the complexified group in (4) on the right with \(\bigoplus_h H_2(Q_{\langle h\rangle};\mathbb C)\).

Fix \(h\) and combine the tests \(x_V\) for the same \(Y,\phi,w\) with weights \(\overline{V(h)}\).
The resulting coefficient on each lifted face of \(T\) is the ordinary coefficient times \(\xi_{C,h}\).
After pushing to \(X\) this gives exactly \(p_*u(w)\) in the \(h\)-summand and zero in all other summands.
In fact the chosen local lift \([1,y]\) maps into \(X^C\) by \(\phi\) and the label after induction is the class of \(h\) at that lifted face.
The maps \(p\) considered above realize a spanning set of homology classes, and (4) for \(W\) realizes the cycles by \(w\).
Thus the vertex and test classes span \(K_0^G(X)\) after complexification.
As the individual tests are integral classes they span together with the vertices over \(\mathbb Q\) as well.
In particular (7) proves rationality of \(\Delta_E\).

Define
\[
         \Phi_h(E)=\sum_{V\in\widehat C}\overline{V(h)}\,c_{C,V}(E)
                               \in H^2(Q_C;\mathbb C),
              \qquad C=\langle h\rangle.
\]
By the preceding combined tests and (7) we have
\[
 \boxed{\quad I_X(E\cap x)-m B_X(x)=
         \sum_h\langle\Phi_h(E),\Xi_h u(x)\rangle .\quad}            \tag{9}
\]
The pairing on the right is complex bilinear.
In particular \(\Delta_E\) vanishes identically if all the classes (2) vanish.
Conversely if \(\Delta_E=0\), (7) for the separate tests shows that each (2) pairs to zero with every rational two-cycle, hence is zero over \(\mathbb Q\).

### Choosing the bundle integrally

We show that integrality of \(m B_X\) allows us to arrange \(\Delta_E=0\).
For a given \(E\), (9) makes \(\Delta_E\) a functional of \(u(x)\).
If \(m B_X\) is integer-valued, this functional is integral on \(\mathcal Z_2(X)\) by (4).
It extends to an integer functional on \(A_2(X)\), since the quotient is the image of \(\partial\) in the free abelian group \(A_1(X)\).
We can realize any such correction to \(\Delta_E\) by changing the clutching over the faces.

Indeed choose integers \(k_{s,\rho}\) on each face representative \(s\) and irreducible \(\rho\) of \(F_s\).
Change the boundary trivialization in the multiplicity space of \(\rho\) by a loop of determinant winding \(k_{s,\rho}\), with sign chosen to add this first Chern number.
This is possible since every irreducible occurs, by the regular fiber condition.
Call the new bundle \(E'\).
Then
\[
     \Delta_{E'}(x)-\Delta_E(x)=
            \sum_{s,\rho} k_{s,\rho}\,\dim\big(u_s(x)\otimes\rho\big)^{F_s}.
                                                                    \tag{10}
\]
To check it on a test use (7).
On the face represented by \(a s\) in \(Q_C\), the change of (2) is represented by the winding
\[
              \sum_\rho k_{s,\rho}\,\dim(V\otimes{}^a\rho)^C.
\]
Here \({}^a\rho\) is transported to \(aF_sa^{-1}\) and restricted to \(C\).
The formula follows by taking invariants on each multiplicity summand, then taking the determinant.
The \(d\)-th tensor power in (2) multiplies the winding by \(d\) before division by \(d\).
The old and new lines agree over the one-skeleton, so these changes do represent the difference of the classes.
Pairing with \(p_*u(w)\) gives precisely (10), since induction of the transported \(V\) is adjoint to restriction under the invariant tensor pairing.
Both sides vanish on vertices, completing the verification.
The functionals \(v\mapsto\dim(v\otimes\rho)^{F_s}\) are the coordinate functionals on the basis of dual irreducibles.
Choose the \(k_{s,\rho}\) to cancel the extended functional.
This proves the equivalence in part 1, including equality of the indices.

### The denominator bound

Take \(m=d\), write \(q=q_X\), and put \(R=\mathbb Z[e^{2\pi i/d}]\).
An integral cohomology class below means its image from integral coefficients, so it admits an integral cellular representative.
By (8), \(q\Xi_h u(x)\) is a cycle over \(R\).
For \(h=1\),
\[
         2\Phi_1(E)=B,\qquad
          B=c_1\!\left((\det E)^{\otimes2}/G\right)
                      \in H^2(X/G;\mathbb Z)
\]
in rational cohomology, since the stabilizer determinants are permutation signs.
If \(d\) is odd, \(\det E\) itself descends and \(B\) is twice an integral class.

Let \(h\) have order \(n>1\), \(C=\langle h\rangle\), and choose a faithful character \(\nu\) of \(C\).
Write \(c_j=c_{C,\nu^j}(E)\) for \(0\le j<n\).
If \(g\in Z_C\) fixes \(w\in X^C\), let \(k\) be the order of \(gC\) in \(\langle C,g\rangle/C\).
On \((M_{C,\nu^j})_w\) the determinant of \(g\) is
\[
           \left((-1)^{k-1}\nu(g^k)^{-j}\right)^{d/(nk)}.             \tag{11}
\]
Indeed restrict to \(\langle C,g\rangle\), of order \(nk\).
In each regular copy the \(\nu^{-j}\)-space for \(C\) has a basis indexed by \(1,g,\ldots,g^{k-1}\) modulo \(C\).
Translation by \(g\) cycles this basis with the last coefficient \(\nu(g^k)^{-j}\).
Consequently the classes
\[
          2c_0,\qquad A=n(c_1-c_0),\qquad
               A_j=c_j-c_0-j(c_1-c_0).                              \tag{12}
\]
admit integral representatives.
In each case the indicated tensor product of determinant lines has trivial stabilizer action by (11), so descends.
With \(\omega=\overline{\nu(h)}\), summing (12) gives
\[
             \Phi_h(E)=\sum_{j=0}^{n-1}\omega^j A_j
                              -\frac{A}{1-\omega},                   \tag{13}
\]
since \(\sum_j j\omega^j=-n/(1-\omega)\).

We first show \(2q\Delta_E(x)\in\mathbb Z\).
The \(h=1\) contribution to this expression is integral.
For \(h\ne1\) take representatives in (13) with \(A,A_j\) integral cochains.
Every coefficient of \(q\Xi_h u(x)\) is an integer times a character value \(\chi\) at an element of order \(n\).
The difference \(\chi-\dim u_s(x)\) is divisible by \(1-\omega\) in \(R\), since the eigenvalues are powers of \(\omega\), also for differences of representations by linearity.
Moreover
\[
                \frac1{1-\omega}+\frac1{1-\overline\omega}=1.
\]
Thus every term of \(q\Delta_E(x)\) plus its complex conjugate belongs to \(R\).
The sum \(2q\Delta_E(x)\) is rational by (7) and rational generation.
A rational algebraic integer is an integer, proving the assertion.

If \(q\) is even or \(d\) is odd, this integer is even.
To see this reduce at any maximal ideal of \(R\) containing 2, using its local ring for the separate terms.
Such an ideal exists because \(1/2\) is not an algebraic integer.
For \(n>2\), \(2/(1-\omega)\) maps to zero in the residue field.
If \(n\) has an odd factor greater than one, some power of \(\omega\) has odd order greater than one and cannot reduce to one, by summing all its powers in one period.
Thus \(1-\omega\) is a unit locally.
If \(n\) is a power of two greater than two, \(\omega\) reduces to one and \(2/(1-\omega)=1+\omega+\cdots+\omega^{n/2-1}\) reduces to zero.
Hence by (13) only the identity and the involutions can contribute to the reduction.
This already proves evenness for odd \(d\).

Suppose \(q\) is even.
For an involution \(h\), the map \(\pi_C:Q_C\to X/G\) satisfies \(2(c_0+c_1)=\pi_C^* B\), by the decomposition of \(E\) into the two eigenspaces.
Consequently
\[
                  2\Phi_h(E)=4c_0-\pi_C^* B.
\]
The term \(4c_0\) is twice an integral class by (12).
Choose a cellular integral representative \((B_s)\) for \(B\).
Combining the identity and involutions in (8) now gives the reduction of \(2q\Delta_E(x)\) as the reduction of
\[
        \sum_s B_s\,\frac{q}{|F_s|}
            \left(\dim u_s(x)+
              \sum_{\substack{k\in F_s\\ |k|=2}}\chi_{u_s(x)}(k)\right).
                                                                    \tag{14}
\]
Indeed the cells above \(s\) for each involution class in \(G\) enumerate its constituent \(F_s\)-classes.
The factor \(|F_s|/|Z_{F_s}(k)|\) converts each class to the sum over its elements.
The minus sign disappears in characteristic two.
For odd \(|F_s|\) the integer \(q/|F_s|\) is even.
For even \(|F_s|\) there are an odd number of involutions, by pairing each other nonidentity element with its inverse.
Each involution character value agrees with the dimension modulo two.
This makes (14) even and completes the reduction.

We have proved \(b_X\Delta_E(x)\in\mathbb Z\) in all cases.
Since \(I_X\) is integer-valued, this proves the remaining bound of part 1.

### Assembly and ranks

Each finite subcomplex of \(P\) receives all its equivariant \(K_0\) from its two-skeleton by the [three-cell argument in C1171](Yin_C_A1171_v1.md#passing-to-the-classifying-space).
Thus the trace image of assembly lies in \((d b_P)^{-1}\mathbb Z\) by the colimit description.
It contains \(d^{-1}\mathbb Z\) since for every finite \(F\) a map \(G/F\to P\) gives the value \(1/|F|\) on the trivial representation of \(F\).
This gives (3).
A multiple of \(d\) clears the traces exactly when it clears \(B_X\) on every finite subcomplex of the two-skeleton, proving the criterion for \(t\).

The assertion under surjectivity is immediate.
Under the graph hypothesis use [C1165](Yin_C_A1165_v1.md#assembly-and-ranks) for surjectivity and [C1162](Yin_C_A1162_v1.md#decision-reviewed-projection-tests) to express each rank as the trace of a reduced projection.
Conversely each projection in a matrix algebra over \(C_r^*(G)\) can be replaced without changing trace by a projection with the stated decay, by the [approximation and deformation in C1169](Yin_C_A1169_v1.md#decay-of-the-projections).
Such a projection is a matrix whose rank is its trace.
Since differences of projection classes generate \(K_0\), the common denominator for the ranks is exactly \(dt\).

### All divisors occur

Start with the [square model of C1169](Yin_C_A1169_v1.md#the-square-model) for
\[
                    H_2=\langle a,b\mid[a,b]^2=1\rangle .
\]
Call its simply connected hyperbolic \(\mathrm{CAT}(0)\) square surface \(Y_0\).
The homomorphism onto the quaternion group of order eight given by \(a\mapsto i,\ b\mapsto j\) sends \([a,b]\) to \(-1\).
Its kernel \(K\) acts freely on \(Y_0\), since all nontrivial point stabilizers are conjugate to \(\langle[a,b]\rangle\).
The kernel is torsion-free since every finite subgroup fixes a point.
The quotient \(S=K\backslash Y_0\) is a connected closed orientable surface, with compatible square orientations from the model.
It has four vertices, sixteen edges and eight faces, so has genus three.

We need a homomorphism \(K\to\mathbb Z^2\) with a specified effect on a surface relation.
Collapse a spanning tree of the vertex graph of \(S\) and combine the faces along a dual spanning tree disjoint from the first tree in the sense that their edges do not cross.
Such a dual tree exists.
Otherwise a nonempty proper collection of faces would have boundary supported on the first tree, hence zero since it is a one-cycle.
The connected dual graph and consistent orientations exclude this.
Equivalently one may first join the face polygons along the dual tree, then contract the original tree on the boundary.
This gives a presentation of \(K=\pi_1(S)\) with six generators and one polygon relation \(R_0\) in which each generator occurs once with each sign.
All corners are identified to a single vertex.
Two pairs of occurrences must alternate around the boundary.
Otherwise the noncrossing pairing would include an adjacent inverse pair, whose intermediate vertex is identified only to itself.
Map those two generators to the coordinate vectors in \(\mathbb Z^2\) and the others to zero.
This defines a homomorphism \((x,y):K\to\mathbb Z^2\).
Keeping just those two generators in \(R_0\) leaves a commutator up to cyclic permutation and inversions.

For \(t\mid d\) put \(a_0=d/t\).
On \(K\times\mathbb Z/d\) use the multiplication
\[
             (k,c)(l,e)=(kl,c+e+a_0 x(k)y(l)).
\]
Bilinearity gives associativity, and this defines a central extension \(G\) with kernel \(C_d=\langle z\rangle\), \(z=(1,1)\).
Lifting all six generators with second coordinate zero, the relation \(R_0\) evaluates to \(z^{\pm a_0}\).
Indeed the extra coordinate only depends on the projected word in the chosen two generators, and their lifts in the corresponding extension of \(\mathbb Z^2\) have commutator \((0,a_0)\).
Since the exponent sum of every generator in \(R_0\) is zero, we have
\[
                         z^{a_0}\in[G,G].                            \tag{15}
\]

The action via \(K\) on \(Y_0\) gives a finite model for proper \(G\)-actions, since every finite subgroup lies in the central kernel, all stabilizers equal that kernel, and \(Y_0\) is contractible.
Thus \(\ell(G)=q_{Y_0}=d\).
Suppose \(m=d r\) clears the assembly traces.
Apply part 1 with \(X=Y_0\), \(C=C_d\) and \(V(z)=e^{2\pi i/d}\).
The line \(L=\det M_{C,V}\) for the resulting bundle has \(L^{\otimes d}/G\) of rational first Chern class zero on \(S\).
As \(H^2(S;\mathbb Z)=\mathbb Z\), also immediate from the one-face presentation, this line is trivial.
Pull back a unit section to an invariant unit section of \(L^{\otimes d}\).
It has a continuous \(d\)-th root section of \(L\) since \(Y_0\) is contractible, by lifting through the circle power map.
The action on this root defines a character of \(G\) with values in the \(d\)-th roots of unity, since the ratio of any two such sections is constant on connected \(Y_0\).
The value at \(z\) is \(V(z)^{-r}\), by the multiplicity \(r\) on that eigenspace and the convention for \(Z_C\).
By (15) we obtain \(d\mid a_0 r\), or \(t\mid r\).

For the reverse divisibility let \(\zeta=e^{2\pi i/d}\).
For each \(j=0,\ldots,d-1\) choose unitaries \(U_j,V_j\) on \(\mathbb C^t\) satisfying \(U_jV_j=\zeta^{a_0j}V_jU_j\).
On the cyclic basis indexed by \(i\bmod t\) take \(U_j\) diagonal with entries \(\zeta^{a_0ji}\) and \(V_j\) the shift \(i\mapsto i+1\).
Then
\[
          (k,c)\longmapsto
                    \zeta^{jc} V_j^{\,y(k)} U_j^{\,x(k)}
\]
is a representation by the multiplication law above.
Their direct sum restricts to \(t\) copies of the regular representation of the kernel.
Use the product bundle with this action on \(Y_0\).
For every cyclic subgroup of the kernel the eigenspaces are constant subspaces with the action of \(G\).
The \(d\)-th power of each determinant character kills the kernel, so its descended line on \(S\) is flat and has rational first Chern class zero by [C1171](Yin_C_A1171_v1.md#orbits-and-free-actions).
Part 1 therefore gives the upper denominator \(dt\).
This proves exactness.

Finally \(G\) has the graph action of part 2.
On the hyperbolic Cayley graph of \(H_2\) with right translations, the right \(K\)-set of vertices consists of eight free orbits.
Over these orbits take eight copies of \(G\) mapping to the respective orbits via projection to \(K\) and a choice of basepoint.
Join distinct vertices upstairs if their images are equal or adjacent.
This gives a connected graph of bounded valence with free right \(G\)-action on vertices.
Distances differ by at most one from the projected distances, so the four-point hyperbolicity inequality persists.
This verifies the rank assertion for exponential decay.
For finite support use [C1167, part 3](Yin_C_A1167_v1.md#decision-reviewed-square-actions) on \(Y_0\), whose hyperbolicity excludes Euclidean planes and whose vertex stabilizers are finite.
The sharp group-ring denominator is \(d\), as claimed.

## Source checks

I used the analytic conventions, orbit, free and flat trace calculations, bundle action and colimit argument in [C1171](Yin_C_A1171_v1.md#decision-reviewed-character-test).
I checked the descent product in [Land, Lemma 2.1](../literature/pdf/Lan15.pdf#page=3) and the coaction factorization in [Proposition 4.7](../literature/pdf/Lan15.pdf#page=9) for the full crossed product of a discrete group.
In [Blackadar](../literature/pdf/Bla06--author-2017-02-08.pdf#page=438) I checked the Bott and six-term statements, the [bootstrap closure properties](../literature/pdf/Bla06--author-2017-02-08.pdf#page=445), the product map to graded homomorphisms and the [universal coefficient sequence](../literature/pdf/Bla06--author-2017-02-08.pdf#page=447).
The latter is used for the proper space crossed products with scalar second variable.
These checks concern the results and hypotheses, without re-auditing their general proofs.

For comparison I checked [Lück and Reich, Theorem 172](../literature/pdf/LR05.pdf#page=115) on the contribution of finite cyclic subgroups and their centralizers under Baum–Connes and [p. 823](../literature/pdf/LR05.pdf#page=121) on the cellular spectral sequence and equivariant Chern characters.
The rational decomposition alone does not determine the integral lattice in the trace calculation.
The coefficient normalization, realization of cycles, determinant terms and arithmetic bound were proved directly here.

## Current assessment

[Selected decision](#decision-reviewed-cyclic-tests)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-21T22:45 |
| status | open |
| reason | I submit the determinant criterion, the integral calculation of the denominator and the family realizing every divisor for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All three parts, including sharpness for every pair of positive integers with the stated divisibility. |
| argument | [Argument](#argument) | Equations (1)–(15), analytic realization of face classes, determinant corrections, arithmetic and all examples. |
| dependency | [C1171](Yin_C_A1171_v1.md#decision-reviewed-character-test) | Analytic and bundle conventions, orbit calculation, index formulas (4)–(8), rational transfer and three-cell reduction. |
| dependency | [Lan15](../literature/pdf/Lan15.pdf#page=3) | Lemma 2.1 and Proposition 4.7 in the calculation of the twisted index (6). |
| dependency | [Bla06](../literature/pdf/Bla06--author-2017-02-08.pdf#page=438) | V.1.2.19–22 and V.1.5.4–8 for the integral surjection (4). |
| dependency | [C1169](Yin_C_A1169_v1.md#decision-reviewed-skew-pairing) | Exponential approximation of projection traces, square model, stabilizers and hyperbolic Cayley graph. |
| dependency | [C1165](Yin_C_A1165_v1.md#decision-reviewed-graph-ranks) | Assembly surjectivity for the graph hypothesis. |
| dependency | [C1162](Yin_C_A1162_v1.md#decision-reviewed-projection-tests) | Reduced projections representing ranks of matrices and row families. |
| dependency | [C1167](Yin_C_A1167_v1.md#decision-reviewed-square-actions) | Sharp group-ring denominator for the action on the square model. |
| support | [LR05](../literature/pdf/LR05.pdf#page=115) | Comparison with Theorem 172 and the cellular calculation on p. 823. |

### Decision reviewed-cyclic-tests

| Field | Value |
| --- | --- |
| date | 2026-12-21T22:53 |
| status | proved |
| reason | I accept the proof and R1125, including integral realization on two-cells, cancellation of the half term and the examples. The trace statement concerns the assembly image until surjectivity is used. The rank comparison retains the distinction between exponential decay and finite support. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All three parts, including sharpness for every pair of positive integers with the stated divisibility. |
| argument | [Argument](#argument) | Equations (1)–(15), analytic realization of face classes, determinant corrections, arithmetic and all examples. |
| dependency | [C1171](Yin_C_A1171_v1.md#decision-reviewed-character-test) | Analytic and bundle conventions, orbit calculation, index formulas (4)–(8), rational transfer and three-cell reduction. |
| dependency | [Lan15](../literature/pdf/Lan15.pdf#page=3) | Lemma 2.1 and Proposition 4.7 in the calculation of the twisted index (6). |
| dependency | [Bla06](../literature/pdf/Bla06--author-2017-02-08.pdf#page=438) | V.1.2.19–22 and V.1.5.4–8 for the integral surjection (4). |
| dependency | [C1169](Yin_C_A1169_v1.md#decision-reviewed-skew-pairing) | Exponential approximation of projection traces, square model, stabilizers and hyperbolic Cayley graph. |
| dependency | [C1165](Yin_C_A1165_v1.md#decision-reviewed-graph-ranks) | Assembly surjectivity for the graph hypothesis. |
| dependency | [C1162](Yin_C_A1162_v1.md#decision-reviewed-projection-tests) | Reduced projections representing ranks of matrices and row families. |
| dependency | [C1167](Yin_C_A1167_v1.md#decision-reviewed-square-actions) | Sharp group-ring denominator for the action on the square model. |
| support | [LR05](../literature/pdf/LR05.pdf#page=115) | Comparison with Theorem 172 and the cellular calculation on p. 823. |
| review | [R1125](../audits/reviews/Yin_R_A1125_v1.md#finding) | All cyclic fixed-set tests, integral clutching, the exact denominator and its realization for each divisor, plus the cited source uses. |
