---
author: Yin
---

# A single Banach norm with two unitary marks for all unital operator spaces

The finite probe obstruction in [C2370](Yin_C_A2370_v1.md#statement) concerns observations on the original space.
On 29 December 2026 UTC I asked in [S116](../strategies/Yin_S_A0116.md#route) for a presentation of the [A0009 v6 analytic module](../tasks/Yin_T_A0009_v6.md#completion-criteria) by one ordinary Banach space, with only a finite number of marked vectors and a single fixed test target.
Two unitary marks in addition to the unit suffice.
An ordinary contraction then recognizes complete contractivity.
A second use of the same Banach norm decides whether the recovered space carries an operator algebra product, and supplies that product.

## Statement

### A compact test space from three vectors

Fix any integer \(q\ge3\).
Let \(U\) be the completion of the increasing matrix algebras \(U_n=M_{q^n}(\mathbb C)\) under \(a\mapsto a\otimes I_q\).
Use the representation on \(H=\ell^2(\Omega)\), where \(\Omega\) is the countable set of infinite strings from \(q\) symbols eventually equal to the first symbol.
Matrices in \(U_n\) act on prefixes of length \(n\), keeping the tail unchanged.
Fix \(K=\ell^2(\mathbb N)\).
There are fixed unitaries \(u,v\in U\) specified below.
Use the one fixed target
\[
           W=\mathcal B(H\otimes K),\qquad (I,u\otimes I,v\otimes I).
\]

A unital operator space means a norm closed complex linear subspace \(D\) of bounded operators on a Hilbert space, containing the identity and carrying its matrix norms.
Write \(U\otimes D\) for the norm closure of the finite sums of elementary tensors in the spatial representation.
It is the completion of the increasing spaces \(M_{q^n}(D)\) with the same repeated diagonal embeddings up to permutation.
The construction is therefore intrinsic to the matrix norms.
Give this space just its **Banach norm and three vectors** \(1\otimes1,u\otimes1,v\otimes1\).

Here are converse tests starting from a complex Banach space \(E\) with three specified vectors \(e,e_u,e_v\).
Use all complex linear contractions to \(W\) carrying the vectors in order to the target marks.
They form a compact convex set \(\Phi_E\) in the pointwise weak operator topology.
Use their joint evaluation
\[
        J:E\to\ell^\infty(\Phi_E,W),\qquad J(x)(\phi)=\phi(x).
\]
Write \(U\) also for the constant functions with values \(a\otimes I,\ a\in U\).
Require the following.

1. \(\Phi_E\ne\varnothing\) and \(J\) is isometric.
2. With \(D=J(E)\cap U'\), require
   \[
                         J(E)=\overline{\operatorname{span}}\, U D .
   \tag{1}
   \]
   The commutant and products use only the fixed target and pointwise operations.

These tests characterize exactly the marked Banach spaces \(U\otimes D\) above, up to surjective linear isometry matching the marks.
The unital operator space \(D\) and all its matrix norms are recovered by (1).
Every ordinary linear contraction between such presentations matching the three vectors is
\[
                                I_U\otimes f
   \tag{2}
\]
for a unique unital completely contractive linear map \(f\) of the recovered spaces, and all such \(f\) occur.
Here \(I_U\) denotes the identity map.
Even on \(U\otimes\mathbb C\), one unitary mark in addition to the unit cannot enforce (2).

The points of \(\Phi_E\) are exactly the maps in (2) with \(f:D\to\mathcal B(K)\) followed by the inclusion into \(W\).
Compression of \(f\) to any fixed \(n\)-dimensional subspace of \(K\) gives precisely the unital completely contractive linear probes into \(M_n\).
Morphisms act on the compact test spaces by precomposition.
All statements about nonzero spaces can be supplemented by the zero space with three zero marks and empty test space, with its unique incoming zero maps and no maps preserving the marks from it to nonzero spaces.

### Reading multiplication

Use \(J(E)\) as the copy of the Banach space, with unit \(1=J(e)\).
Fix the first diagonal minimal projection \(p\) of the first factor \(M_q\) of \(U\).
For an element \(a\in D\) in the unit ball, ask for a linear \(L:D\to D\) with \(L(1)=a\) such that the following rule induces an ordinary contraction of \(J(E)\).
\[
      \sum_j b_j x_j\longmapsto
          \sum_j\big(p b_j L(x_j)+(1-p)b_j x_j\big),
               \qquad b_j\in U,\quad x_j\in D .
\tag{3}
\]
Equivalently require the single norm inequality on these finite sums.
The following hold.

* Such an \(L\) is unique whenever it exists.
* Existence for **each** \(a\) in the unit ball is equivalent to \(D\) carrying a unital operator algebra product with the indicated unit and matrix norms.
  That product is unique and equals \(ax=L(x)\), extended by scaling.
  No product, bilinearity or associativity assumption on \(D\) is needed in the test.
* The minimal generated \(C^*\)-cover is obtained on the same recovered vector space by [C2357](Yin_C_A2357_v1.md#generated-covers).
  The selfadjoint case is recognized by testing whether the elements real on every scalar probe span the space over the complex numbers.
  Its state and Bloch tests are obtained by the two compressions \(n=1,2\), with the arrow scopes of [C2357](Yin_C_A2357_v1.md#two-levels-and-the-two-categories-of-arrows).
  In (2) alone, arrows between \(C^*\)-algebras correspond to unital completely positive maps.
  Keeping just the indicated two probe tests on the recovered spaces also allows unital \(2\)-positive maps.

For algebra homomorphisms in (2) require \(f\) to preserve the recovered product.
Equivalently use the pair inclusion of [C2346](Yin_C_A2346_v1.md#why-arrows-use-an-inclusion) on their compact additive duals.
The boundedness and fixed unitary conditions are on the presentation and do not require a designated involution on \(D\).

## Argument

### Two fixed unitaries determine the entire matrix algebra in the limit

Let \((E_{ij})\) be the matrix units of size \(q\), and use a superscript \((n)\) for placement in the \(n\)-th tensor position.
Take the self-adjoint matrices
\[
             d=\operatorname{diag}(0,1,\ldots,q-1),\qquad
             g=\mathrm i\sum_{i<j}(E_{ij}-E_{ji}).
\]
Use the two self-adjoint contractions and unitaries
\[
       h=\sum_{n\ge1}(2q)^{-n}d^{(n)},\quad
       k=\sum_{n\ge1}(2q)^{-n}g^{(n)},\qquad
       u=\exp(\mathrm ih),\quad v=\exp(\mathrm ik).
\]
Indeed \(\|g\|\le q\) by the entry bounds, and the series converge in norm.

The norm closed complex Jordan star subalgebra generated by \(1,u,v\) in \(U\) is all of \(U\).
The Jordan product is \(a\circ b=(ab+ba)/2\).
Powers of a single normal element and its adjoint here give the continuous functional calculus on its spectrum by polynomial approximation, so we obtain \(h,k\).
The digits in \(h\) are separated since the tail after position \(n\) has norm strictly smaller than \((2q)^{-n}\).
The compact set of all digit sums is the continuous injective image of the compact string space, so each digit is continuous there.
Consequently the algebra contains \(E_{ii}^{(n)}\) for each position by functional calculus.
For distinct indices at that position, let \(a=E_{ii}^{(n)}, b=E_{jj}^{(n)}\).
Then \(4a\circ(b\circ k)=akb+bka\) gives a nonzero scalar multiple of \(E_{ij}^{(n)}-E_{ji}^{(n)}\).
Taking the Jordan product of two such skew differences through a third index gives half the symmetric sum for the two outer indices, up to sign.
Thus all matrix units occur.
Products on separate sites are Jordan products because they commute, proving the claim.

Let \(F:U\to W\) be a unital contraction taking \(u,v\) to \(u\otimes I,v\otimes I\).
It is positive and preserves adjoints, since each unit vector state composed with \(F\) is a functional of norm one taking one to one, hence positive.
For instance on the finite matrix stages its trace density is positive by equality in the trace norm bound at the identity, and on \(U\) approximate any square by squares from these stages.

For self-adjoint \(a\in U\) we have \(F(a)^2\le F(a^2)\).
On a stage write \(a=\sum t_i p_i\) by spectral decomposition.
With the column isometry of entries \(F(p_i)^{1/2}\), the two expressions compare the square of a compression with the compression of the square of the diagonal \(t_i\).
Pass to norm limits.
If equality holds at \(a\), apply the inequality at \(a+t b\) for self-adjoint \(b\) and both signs of real \(t\) near zero.
The linear coefficient vanishes on all vector states, giving \(F(a\circ b)=F(a)\circ F(b)\).
This extends to every \(b\) by linearity.
Equality holds at the real and imaginary parts of \(u\) and of \(v\), since for each unitary the two squares sum to one both before and after mapping.
Conversely that Jordan identity for all \(b\) gives the square equality by taking \(b=a\).
It follows that the self-adjoint elements giving equality form a closed real subspace, and each gives \(F(a^m)=F(a)^m\) by induction on powers.
Applying this for \(m=2,4\) proves closure under squaring and hence under Jordan products by polarization.
The elements in this subspace which also satisfy \(F(a)=a\otimes I\) still have these closure properties.
The generation just proved now gives \(F(a)=a\otimes I\) for all \(a\in U\).

### All marked contractions

First suppose \(E=U\otimes D\) in the forward construction.
If \(\phi\in\Phi_E\), it fixes \(U\) in the preceding sense.
For a projection \(p_0\) in a finite prefix algebra, temporarily suppress the identity on the second factor.
If \(z\) lies in the corner \(p_0 E p_0\) with norm at most one, then
\[
                        \|\lambda(1-p_0)+z\|\le1\quad (|\lambda|=1).
\]
The same estimate holds in \(W\) for \(\phi(z)\).
On a unit vector in the range of \(1-p_0\), averaging the squared norm for \(\lambda=\pm1\) forces \(\phi(z)\) to vanish on that vector.
Applying the same argument to the adjoint of the displayed output gives vanishing of the corresponding rows.
By scaling, \(\phi\) takes the entire corner into the corresponding corner.

Decompose \(1\otimes x\) for \(x\in D\) into the two corners for \(p_0\) and its complement.
It follows that \(\phi(1\otimes x)\) commutes with \(p_0\), and \(\phi(p_0\otimes x)=p_0\phi(1\otimes x)\).
The prefix projections span each matrix stage by spectral decomposition.
Their commutant in \(W\) is \(I\otimes\mathcal B(K)\).
Indeed diagonal prefix projections force the operator blocks indexed by distinct strings to vanish, and prefix matrix units force all diagonal blocks equal since all strings agree eventually.
Thus \(\phi=I_U\otimes f\) with \(f:D\to\mathcal B(K)\) unital and linear.
Contractivity at each matrix stage gives complete contractivity of \(f\) by zero padding.
Conversely complete contractivity gives the contraction on the increasing union and hence its completion.

Every unital complete contraction into \(M_n\) appears by taking its infinite repetition on \(K\), with one copy on the prescribed subspace.
The converse follows by compression.
These finite-dimensional compressions norm every matrix over \(D\).
In a concrete realization of \(D\), test that matrix on an arbitrary unit vector of input columns and compress to a finite-dimensional subspace containing its entries and all entries of the output vector.
The compression preserves that test and is a unital complete contraction.
This proves that \(J\) is isometric on each stage and hence throughout the completion.
The compactness assertion follows from closedness of the linear, norm and marking conditions in the product of weak operator compact balls, or directly by taking all bounded matrix coefficients in a product of compact disks.

The map \(J\) respects multiplication on both sides by the constant \(U\) by its formula on elementary tensors.
Inside \(U\otimes D\), commuting with \(U\) is exactly belonging to \(1\otimes D\).
In the concrete representation the prefix computation gives a constant diagonal operator, and one diagonal entry belongs to \(D\) by approximation by finite sums.
This proves (1) with precisely the given space \(D\).

Conversely in the tests the elements commuting with \(U\) have values \(I\otimes f_\phi\) by the same block argument.
Represent their second entries on the Hilbert space direct sum of copies of \(K\) indexed by \(\Phi_E\).
This gives a concrete closed unital operator space, and the norm of every prefix matrix over it is exactly the norm of that matrix in the product.
By (1) the completion is isometrically \(J(E)\) with the required three marks.
A marked contraction between presentations acts on evaluations by precomposition with the test maps, since these remain test maps.
This keeps the commutants and carries products by the constant \(U\) to products by the same constants.
Thus it has form (2), and testing stages gives exactly the asserted correspondence and continuity of precomposition on the compact spaces.
If there is only one unitary mark in addition to the unit on \(U\), conjugate by it when it is noncentral, and otherwise by any noncentral unitary in a matrix stage.
This gives a nonidentity marked isometry, whereas the only unital linear map on \(\mathbb C\) is the identity.

### Why the single contraction test reads a product

For any \(m\), choose \(n\) large enough for \(p\) and its complement in \(U_n\) each to have at least \(m\) rows.
A matrix with \(2m\) rows and \(m\) columns can be placed in the prefix matrix by using \(m\) rows of each kind and padding with zeros.
Thus (3) implies complete contractivity of
\[
                        \binom{x}{y}\longmapsto\binom{L(x)}{y}
                               \quad\text{on }M_{2,1}(D).
\tag{4}
\]
Indeed the padded test applies to arbitrary blocks \(X,Y\in M_m(D)\), using a row permutation in the amplification of (4).
Compare [Blecher, Effros and Zarikian, Theorem 4.6](../audits/literature/BEZ02/readme.md#yin) for the column characterization of contractive left multipliers.

We spell out the use of (4) since \(D\) here has no given product.
Realize \(D\) maximally in \(\mathcal B(G)\) by the [dilation argument of C2357](Yin_C_A2357_v1.md#constructing-a-maximal-dilation-on-the-recovered-vector-space).
It starts with a unital complete isometry, available by the tests just proved, and uses only unital complete linear contractions on that space.
Maximality means \(G\) reduces every such dilation.
Let \(C\) be the \(C^*\)-algebra generated in this realization and write \(x\) for the realized element.

The [rectangular extension in C2363](Yin_C_A2363_v1.md#reading-a-column-in-a-maximal-realization), equation (4) there, uses any linear subspace of a column over a \(C^*\)-algebra.
Applied to (4) here, it gives a unital representation \(\pi:C\to\mathcal B(G')\) and isometries \(R:G\to G'\), \(V:G^2\to(G')^2\), such that
\[
                   \binom{L(x)}{y}
                       =V^*\binom{\pi(x)R}{\pi(y)R}.
\]
Use \(J_i\) for the injections into either double space as determined by the argument.
At \(x=0,\ y=1\) equality of norms gives \(VJ_2=J_2R\).
Hence \(R^*\pi(y)R=y\) for every \(y\in D\).
Maximality gives \(\pi(y)R=Ry\) there.
For the top row we obtain
\[
                   L(x)=J_1^*V^*J_1 R x=L(1)x .
\tag{5}
\]
This determines \(L\) uniquely from its value at one.
If the test holds throughout the unit ball, (5) puts every product of realized elements back in \(D\) by scaling, giving a concrete associative unital operator algebra.

Conversely in any complete isometric unital algebra realization, left multiplication by the realized \(a\) gives (3).
The multiplier on the tensor product is \(p\otimes a+(1-p)\otimes1\), a contraction by orthogonality.
Thus that product must coincide with (5).
The conclusions on the minimal cover and recognition of the selfadjoint case now use [C2357](Yin_C_A2357_v1.md#decision-reviewed-bloch-and-generated-cover) with the recovered matrix norms and unit.
The probes obtained by compression are exactly the ones there.
A unital complete contraction between \(C^*\)-algebras is completely positive, by positivity of the unital contractions at each size as in C2357, and the converse follows from the positive two-by-two block test.
The comparison with the two-size arrows uses the two-size test **on \(D\)**.
The composition rule for the multiplicative arrows follows from the product formula or from [C2346](Yin_C_A2346_v1.md#decision-reviewed-pair-reconstruction).

## Current assessment

[Selected decision](#decision-reviewed-banach-presentation)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T20:19 |
| status | open |
| reason | The Banach recognition, sharpness for unitary marks and recovery of multiplication await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | One Banach presentation with three vectors, the fixed test object, intrinsic converse, marked contractions, sharpness for unitary marks and the single product test. |
| argument | [Argument](#argument) | Jordan generation, square inequalities, fixing all corners, reconstruction from evaluations and the maximal column argument. |
| dependency | [C2346](Yin_C_A2346_v1.md#decision-reviewed-pair-reconstruction) | Comparison for multiplicative arrows on reconstructed unital rings. |
| dependency | [C2357](Yin_C_A2357_v1.md#decision-reviewed-bloch-and-generated-cover) | Maximal complete isometry on a unital space, generated cover, selfadjoint and Bloch recognition and the two restricted arrow classes. |
| dependency | [C2363](Yin_C_A2363_v1.md#decision-reviewed-multiplier-orders) | Rectangular extension and representation of a complete contraction on a column subspace. |
| support | [C2370](Yin_C_A2370_v1.md#statement) | Scope of the earlier finite-level obstruction. |
| support | [BEZ02](../audits/literature/BEZ02/readme.md#yin) | Column multiplier comparison with Theorem 4.6. |
| support | [Con90](../audits/literature/Con90/readme.md#yin) | Continuous functional calculus, positive functionals and operator representations. |
| support | [Mun00](../audits/literature/Mun00/readme.md#yin) | Compactness of products. |

### Decision reviewed-banach-presentation

| Field | Value |
| --- | --- |
| date | 2026-12-29T20:24 |
| status | proved |
| reason | I accept the proof of reconstruction and recognition by marked Banach contractions, including the two-unitary lower bound, product test and indicated arrow distinctions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | One Banach presentation with three vectors, the fixed test object, intrinsic converse, marked contractions, sharpness for unitary marks and the single product test. |
| argument | [Argument](#argument) | Jordan generation, square inequalities, fixing all corners, reconstruction from evaluations and the maximal column argument. |
| dependency | [C2346](Yin_C_A2346_v1.md#decision-reviewed-pair-reconstruction) | Comparison for multiplicative arrows on reconstructed unital rings. |
| dependency | [C2357](Yin_C_A2357_v1.md#decision-reviewed-bloch-and-generated-cover) | Maximal complete isometry on a unital space, generated cover, selfadjoint and Bloch recognition and the two restricted arrow classes. |
| dependency | [C2363](Yin_C_A2363_v1.md#decision-reviewed-multiplier-orders) | Rectangular extension and representation of a complete contraction on a column subspace. |
| support | [C2370](Yin_C_A2370_v1.md#statement) | Scope of the earlier finite-level obstruction. |
| support | [BEZ02](../audits/literature/BEZ02/readme.md#yin) | Column multiplier comparison with Theorem 4.6. |
| support | [Con90](../audits/literature/Con90/readme.md#yin) | Continuous functional calculus, positive functionals and operator representations. |
| support | [Mun00](../audits/literature/Mun00/readme.md#yin) | Compactness of products. |
| review | [R2413](../audits/reviews/Yin_R_A2413_v1.md#finding) | Independent verification of the full statement and argument, including the maximal dilation on spaces without a prescribed product, and the scoped selfadjoint recognition. |
