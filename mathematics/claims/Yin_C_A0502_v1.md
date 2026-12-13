---
author: Yin
---

# Exact complex nullities from rational linear combinations of integral nullities

The main agent for Yin developed this consequence of [C497](Yin_C_A0497_v1.md#decision-reviewed-scalar-recovery) for the coefficient and recovery questions of [S24](../strategies/Yin_S_A0024.md#route) and [S13](../strategies/Yin_S_A0013.md#route) on 13 December 2026 UTC.
The purpose is to list a supply of possible numerical values for all complex ranks using integer matrices alone.
Using the regular closure for the intermediate scalars avoids the introduction of groups whose relations depend on the unknown nullities.

## Statement

Let \(\mathcal F\) be a nonempty family of discrete groups.
From its members and \(\mathbb Z\) form a class \(\mathcal J\) by finitely many operations of the following two kinds.

* Take the direct product of two groups already obtained, allowing the two groups to agree.
* Take the free product of one of the groups with \(\mathbb Z\).

For a conjugation-stable subfield \(K\subseteq\mathbb C\), write \(R_K(J)\) for the \(*\)-regular closure of \(KJ\) in \(U(J)=L^0(\mathcal N(J))\), with left convolution and the group trace summed on matrix diagonals.
Use actual relative inverses in this closure.
Write \(\nu_J\) for the dimension of the kernel on affiliated columns, equivalently the trace of the kernel projection.
Let
\[
           V(\mathcal J)=\operatorname{span}_{\mathbb Q}
            \{\nu_J(Y): J\in\mathcal J,\ Y\text{ a square matrix over }\mathbb ZJ\}.
\]

1. Every finite matrix over \(R_{\mathbb C}(J)\), \(J\in\mathcal J\), has nullity and rank in \(V(\mathcal J)\).
   In particular the span is unchanged if one allows arbitrary complex coefficients and relative inversions in the test matrices.
   The identity has the following more explicit form for every such nullity \(r\).
   Some \(J'\in\mathcal J\), integer \(d\ge1\) and square integral matrices \(Y_1,Y_2\) on \(J'\) satisfy
   \[
                         d r=\nu_{J'}(Y_1)-\nu_{J'}(Y_2).            \tag{1}
   \]
   No determinant, computability or integrality hypothesis is imposed.
2. Suppose \(\mathcal F\) is a sequence of finitely generated marked groups with finite markings of computably specified lengths and uniformly decidable word problems relative to an oracle \(X\).
   Assume that the integral nullities on \(\mathcal J\) are uniformly computable in \(X\) from a construction of the group by the indicated operations and a word matrix.
   Then one sequence of uniformly \(X\)-computable real numbers contains **every** nullity and rank in part 1, for all matrix sizes and complex tuples simultaneously.
   The algorithm need not assign a term of the sequence to a given complex input.
   The sequence can include numbers that are not nullities.

The class stays torsion-free if all the starting groups are torsion-free.
Formula (1) is an identity of numbers.
An integer lattice for the integral inputs would not by division alone prove the same lattice in (1).
For a different mechanism giving integrality on powers see [C96](Yin_C_A0096_v1.md#statement).

## Argument

### Graphs over the coefficient field

For \(J\in\mathcal J\), the nullity of a matrix over \(R_K(J)\) is a difference of two nullities of matrices over \(KJ\).
We recall the [coordinate system argument of C158](Yin_C_A0158_v2.md#coordinate-projections-of-finite-systems) at this coefficient scope.
The actual relative inverse of a matrix \(A\) is denoted by \(A^\dagger\).
Over a \(*\)-regular subring of the affiliated algebra the finite matrix relative inverses and support projections stay in the corresponding matrix rings by [matrix regularity](../audits/literature/JZ19/Yin_U001.md#regular-closure-definitions).
The closure is obtained by finite formulas, since the union of the finite stages of adjoining the scalar relative inverses and taking the \(*\)-ring generated is already \(*\)-regular.
One may push adjoints into such formulas using \((A^\dagger)^*=(A^*)^\dagger\), since \(K\) is conjugation-stable.

A finite expression has a graph on affiliated columns described by homogeneous linear equations with auxiliary variables over \(KJ\).
For a relative inverse use
\[
                y=A^\dagger x
       \quad\Longleftrightarrow\quad
                y=A^*z\text{ for some }z,\qquad A^*A y=A^*x .
\]
The image of \(A^*\) is the initial support module of \(A\), and the second equation there specifies the unique preimage of the range component of \(x\).
Sums and products introduce only intermediate variables.
After imposing zero output, project the solution module onto the original input coordinates.
Its dimension is the nullity of the whole system minus that of the same system with these input coordinates set to zero.
Both are group-ring systems.
This argument uses dimensions of images of maps of finite projective affiliated modules, for which the relative inverse gives an isomorphism between the initial and final support modules.

In particular it suffices to treat ordinary complex group-ring matrices.
For any \(K\) the same reasoning shows that a finite number of coefficients in the field
\[
                   F_K=\bigcup_{J\in\mathcal J}
                                    \big(R_K(J)\cap\mathbb C\big)    \tag{2}
\]
can be used at no cost other than such differences and a direct product.
Indeed (2) is a field by taking direct products and using the relative inverse of a nonzero scalar.
Each scalar is unchanged in the product and commutes with the original group.
Subgroup inclusions preserve the actual operations, kernels and traces by [C373](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients).
We need no uniform test for which formulas evaluate to scalars.

### Finite exceptional sets do not require new word problems

For every rectangular one-variable polynomial matrix \(A(z)\) over \(KJ\), the monic polynomial of any nonempty proper rank sublevel has coefficients in \(F_K\).
Such a sublevel \(S\) is finite by pencil linearization and the [interpolation bound of C488](Yin_C_A0488_v1.md#pencils-and-the-total-size-of-their-rank-drops).
Here the polynomial of a finite set has its distinct members as simple roots.

We explain precisely the change from [C497](Yin_C_A0497_v1.md#argument).
The [free rows and columns](Yin_C_A0497_v1.md#cutting-out-a-finite-exceptional-set) give a square pencil \(B(z)\) which is an affiliated unit outside \(S\) and singular on \(S\).
All starting coefficients can be in \(KJ\), since the choice of a rational threshold and the rank comparisons use only dimensions.
The two adjoints in adding columns cancel on the parameter.
The new group \(J_1\) is obtained by successive free products with infinite cyclic groups.
Choose a rational \(a\notin S\).
For \(B_1\) the linear coefficient of the pencil, \(T=-B(a)^{-1}B_1\) lies over \(R_K(J_1)\).
Its nonzero eigenvalues are exactly \((z-a)^{-1}\) for \(z\in S\).

On \(J_1^2\) take the difference \(D=T\otimes I-I\otimes T\).
Both kernel projections \(p=\pi_{\ker D}\) and \(q=\pi_{\ker D^*}\) now belong to matrices over \(R_K(J_1^2)\), directly by matrix regularity.
In particular the [supplementary group step in C497](Yin_C_A0497_v1.md#recovering-two-kernel-projections) is omitted.
For the finite set \(\Lambda\) of all eigenvalues of \(T\), including zero if present, [C497, (6)](Yin_C_A0497_v1.md#detecting-distinct-eigenvalues-in-a-tensor-difference) says
\[
         q f(T\otimes I)p=0\quad\Longleftrightarrow\quad
                     f|_\Lambda=0\qquad(f\in\mathbb C[t]).
\]
It applies to any affiliated \(T\) having only finitely many eigenvalues and has no field hypothesis.

Writing \(m=|\Lambda|\), the first \(m\) matrices \(q(T\otimes I)^j p\) starting at \(j=0\) are therefore linearly independent over \(\mathbb C\).
The next one gives the coefficients of the monic polynomial of \(\Lambda\) as coordinates up to sign.
The [alternation and free conjugates of C497](Yin_C_A0497_v1.md#coefficients-of-the-polynomial-of-distinct-eigenvalues) put each coordinate in \(F_K\).
In detail the alternating tensor is nonzero and replacing one entry of the list by the next matrix multiplies that tensor by the corresponding coordinate.
Thus a nonzero scalar matrix entry \(v\) of the tensor and each coordinate times \(v\) are in the regular closure on the \(m\)-fold product of \(J_1^2\).
A finite sum of free conjugates of \(v^*v\) is an affiliated unit.
The same sum formed with the second factor multiplied by the coordinate recovers that scalar after left multiplication by the inverse of the first sum.
This uses just one more free cyclic factor, and all operations stay in the regular closure.
Deleting the zero root if present and performing the inverse rational change \(z=a+1/\lambda\) now proves the assertion about \(S\).

### Removing one scalar at a time

For a fixed \(z_0\in\mathbb C\), consider \(\nu_J(A(z_0))\) for a polynomial matrix over \(KJ\).
Let \(\nu_0\) be the infimum of the nullities over all parameters.
If \(\nu_J(A(z_0))=\nu_0\), this value is the nullity of \(A(t)\) on \(J\times\mathbb Z\), where \(t\) is the infinite cyclic generator.
Indeed only countably many parameters have larger nullity by the same interpolation bound.
Fourier transformation on \(\mathbb Z\) integrates the fiber nullities over Haar measure, as in [C453, (9)](Yin_C_A0453_v1.md#an-arbitrary-rectangular-pencil).
The resulting matrix is over \(K[J\times\mathbb Z]\).

Otherwise the sublevel at the rank of \(A(z_0)\) is finite and proper.
The preceding step puts its polynomial in \(F_K[z]\), hence \(z_0\) is algebraic over \(F_K\).
Every conjugate of \(z_0\) over \(F_K\) has exactly the same rank for \(A\).
In fact the irreducible polynomial of \(z_0\) divides any sublevel polynomial having that root.
If the rank were strictly smaller at a conjugate, use that smaller sublevel to get the opposite inequality as well.

Let \(f\) be this irreducible polynomial of degree \(d\), and \(C_f\) the matrix of multiplication by the residue variable on \(F_K[z]/(f)\) in the power basis.
Replace each term \(z^i A_i\) by \(C_f^i\otimes A_i\).
Over \(\mathbb C\) a scalar change of basis diagonalizes \(C_f\) with the distinct conjugates of \(z_0\), so the new nullity is \(d\,\nu_J(A(z_0))\).
The coefficients of \(C_f\) are available in the regular closure on some direct product by (2).
The graph argument now gives \(d\,\nu_J(A(z_0))\) as a difference of nullities over group rings with coefficients in \(K\), on a group in \(\mathcal J\).
This also covers \(d=1\).

Start with a matrix over \(\mathbb CJ\).
Write every coefficient as a polynomial over \(\mathbb Q\) in \(\mathrm i\) and in its finitely many real and imaginary parts.
Remove the real parameters successively by the preceding two cases, leaving the other real parameters and \(\mathrm i\) in the coefficient field.
That field is stable under conjugation.
At the last step use \(K=\mathbb Q\) to remove \(\mathrm i\).
Each descent leaves a finite rational combination of nullities over the smaller coefficient field.
The last constant rational denominators in each matrix can be cleared.
No algebraic independence of the listed parameters was required.

Ranks are obtained by subtracting nullities from the number of inputs.
Rectangular nullities can be kept exactly by filling missing rows with zeros or by adjoining extra zero columns and correcting for their number in the rational combination.
Integers already belong to the span by using a scalar zero matrix.
Clear denominators in a finite rational combination of square integral nullities and use direct sums for positive and negative integer coefficients, with scalar identities for empty sums.
Use the direct product of the finitely many groups to place every block on a single group \(J'\).
This proves (1).

### Listing the values

Enumerate the finite product constructions and all pairs of square integral word matrices over each with all integers \(d\ge1\).
For every triple evaluate the difference in (1) divided by \(d\).
The uniform algorithm in the hypothesis gives a uniformly \(X\)-computable sequence, without ever having to choose \(f\), decide a rank drop, or recognize scalar membership in a regular closure.
The sequence need not omit negative numbers.
This proves part 2.

## Current assessment

[Selected decision](#decision-reviewed-integral-list)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-13T22:02 |
| status | open |
| reason | The reduction through regular rather than division closures, the coefficient elimination and the uniform listing need independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact rational span using only finite products and free cyclic extensions, and a countable supply of values under a uniform computation hypothesis. |
| argument | [Argument](#argument) | Whole proof including the change of closure in the finite exceptional set calculation, conjugate ranks, cyclic integration and enumeration. |
| dependency | [C158](Yin_C_A0158_v2.md#coordinate-projections-of-finite-systems) | Graphs by finite equations, including the use of relative inverses over conjugation-stable fields. |
| dependency | [Matrix regularity](../audits/literature/JZ19/Yin_U001.md#regular-closure-definitions) | Finite matrix relative inverses in the regular closure with the inherited involution. |
| dependency | [C373](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Preservation of relative inverses, supports and traces under subgroup inclusion. |
| dependency | [C488](Yin_C_A0488_v1.md#pencils-and-the-total-size-of-their-rank-drops) | The interpolation argument and its extension by polynomial linearization, without determinant assumptions. |
| dependency | [C497](Yin_C_A0497_v1.md#decision-reviewed-scalar-recovery) | Cutting out a finite sublevel, (6), and alternating tensors and free conjugates, with both projections supplied directly by regularity here. |
| dependency | [C453](Yin_C_A0453_v1.md#an-arbitrary-rectangular-pencil) | Fiber rank calculation on a direct product with an infinite cyclic group. |

### Decision reviewed-integral-list

| Field | Value |
| --- | --- |
| date | 2026-12-13T22:16 |
| status | proved |
| reason | The regular closure on the tensor square supplies both projections directly. Companion matrices and finite graph systems then eliminate one scalar at a time. This gives the numerical span and a uniform list without having to process an unknown complex tuple. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact rational span using only finite products and free cyclic extensions, and a countable supply of values under a uniform computation hypothesis. |
| argument | [Argument](#argument) | Whole proof including the change of closure in the finite exceptional set calculation, conjugate ranks, cyclic integration and enumeration. |
| dependency | [C158](Yin_C_A0158_v2.md#coordinate-projections-of-finite-systems) | Graphs by finite equations, including the use of relative inverses over conjugation-stable fields. |
| dependency | [Matrix regularity](../audits/literature/JZ19/Yin_U001.md#regular-closure-definitions) | Finite matrix relative inverses in the regular closure with the inherited involution. |
| dependency | [C373](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Preservation of relative inverses, supports and traces under subgroup inclusion. |
| dependency | [C488](Yin_C_A0488_v1.md#pencils-and-the-total-size-of-their-rank-drops) | The interpolation argument and its extension by polynomial linearization, without determinant assumptions. |
| dependency | [C497](Yin_C_A0497_v1.md#decision-reviewed-scalar-recovery) | Cutting out a finite sublevel, (6), and alternating tensors and free conjugates, with both projections supplied directly by regularity here. |
| dependency | [C453](Yin_C_A0453_v1.md#an-arbitrary-rectangular-pencil) | Fiber rank calculation on a direct product with an infinite cyclic group. |
| review | [Independent finding R445](../audits/reviews/Yin_R_A0445_v1.md#finding) | All groups and coefficient steps in (1), the allowed group operations and the precise hypothesis and conclusion of the enumeration. |
