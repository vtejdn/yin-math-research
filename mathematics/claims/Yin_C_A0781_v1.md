---
author: Yin
---

# Fixed marked groups for the rank lattice and bounded determinant complexity

This deduction on 16 December 2026 UTC uses the [integral tests of C779](Yin_C_A0779_v1.md#three-equivalent-tests).
For the bounded torsion question the group must retain a prescribed least common multiple of finite subgroup orders.
One can do this for each positive integer simultaneously, with uniform word tests in the halting set.
When the rank lattice fails, the possible normalized nullities of sparse pencils become dense in every interval as the allowed least common multiples run through factorials.
The same fixed groups capture infima for the complexity bounds in [A0006](../tasks/Yin_T_A0006_v2.md#contract).

## Statement

For \(M\ge1\) let \(\mathcal G_M\) consist of all discrete groups whose finite subgroup orders divide \(M\).
Write \(\mathcal G_0\) for all discrete groups.
We use left convolution, the canonical trace summed on matrix diagonals, the kernel dimension \(\nu\), and the logarithmic determinant \(\mathcal P\) integrating the logarithm on strictly positive singular values.
The value at the zero operator is zero.
A word matrix uses coefficients in the integral group ring of a free group of finite rank.
Its variables can be evaluated at any tuple of group elements.

There are fixed groups \(J_M=\langle x_M,y_M\rangle\) for \(M\ge0\), independent of the rank and determinant assertions, with the following properties.

* The word problems have Turing degree \(0'\) and are uniformly decidable in \(0'\), the halting set.
  Each group has all nonidentity conjugacy classes infinite and no nontrivial finite-dimensional linear representation over any field.
  For \(M>0\) one has \(J_M\in\mathcal G_M\) and there is a cyclic subgroup of order \(M\).
* For any finite list of square word matrices on the same variables, the closure of the set of simultaneous \((\nu,\mathcal P)\) values over \(\mathcal G_M\) equals that over tuples in \(J_M\).
  We use the order topology permitting \(\mathcal P=-\infty\).
  A finite list of word equalities and inequalities may be imposed on both sets.
  In particular for fixed size and fixed sum of absolute coefficients, the infimum of \(\mathcal P\) in the class is exactly its infimum on this group.
  This applies with precisely the same size and coefficient norm, and with no change to a fixed template.
  It does not turn an infimum of \(-\infty\) into an attained value.

### Sparse tests of the rank lattice

For a pair \(x,y\) use square matrices of any positive size of the form
\[
    Z=A+xP+yQ,\qquad
       \det(A+XP+YQ)=\pm X^iY^j\quad (i,j\ge0),                     \tag{1}
\]
where \(X,Y\) commute, \(P,Q\) are diagonal projections with disjoint supports and \(A\) is integral scalar.
Require all entries of \(A\) to be \(0,1,-1\) and at most three terms per row and column in the entire displayed pencil, counting coefficients of \(1,x,y\) separately.
There is no inverse hypothesis.
Write \(\mathcal S(x,y)\) for the set of nullities of these tests in the given group.

For **any** choice \(0<a<b<1\) the following tests suffice.

1. [A0001](../tasks/Yin_T_A0001_v1.md#contract) holds if and only if
   \(\mathcal S(x_1,y_1)\cap(a,b)=\varnothing\).
   If A0001 fails, \(\mathcal S(x_1,y_1)\) is dense in \([0,\infty)\).
2. For [A0004](../tasks/Yin_T_A0004_v1.md#contract), replace this set by
   \[
        \bigcup_{l>0\ \mathrm{odd}}\mathcal S(b_0,s^{-l}b_0s^l)
   \]
   in the single finitely presented torsion-free \(U\) of [C413](Yin_C_A0413_v1.md#two-elements-of-a-finitely-presented-group), with its element \(b\) denoted here by \(b_0\).
   Both conclusions hold with this replacement.
3. [A0005](../tasks/Yin_T_A0005_v1.md#contract) holds if and only if for infinitely many positive integers \(n\),
   \[
               (n!)\,\mathcal S(x_{n!},y_{n!})\cap(a,b)=\varnothing .   \tag{2}
   \]
   If it fails, then for **every** nonempty open interval in \((0,\infty)\), the scaled set in (2) meets that interval for all sufficiently large \(n\).

Here A0001, A0004 and A0005 refer respectively to the complex rank lattice on all torsion-free groups, on finitely presented torsion-free groups and on all groups with finite least common multiple of finite subgroup orders.
The groups used for the three tests need not be the same.

## Argument

### Closed conditions on marked groups

Encode a finite marking by the bits of its normal subgroup of relations in a finite-rank free group, as in [C414](Yin_C_A0414_v1.md#choosing-a-single-low-oracle).
An effectively closed class is given by enumerating forbidden finite patterns of bits.
The normal subgroup axioms have this form.
For \(M>0\), enumerate the finite multiplication tables of groups of order not dividing \(M\).
For each such table forbid tuples of words having the displayed multiplication and pairwise distinct values.
This describes exactly the further condition defining \(\mathcal G_M\).
There is no such restriction for \(M=0\).

Enumerate all these closed classes with additional arbitrary computably enumerated forbidden patterns, for every finite marking length.
Emptiness of a class within any cylinder is computably enumerable, by the finite subcover test on binary sequences in C414.
Using \(0'\), on each nonempty class choose the first bit that allows continuation, successively at every position.
The result is a member by closedness.
Use the trivial marked group on empty classes.
All of these choices are uniform in \(M\) and the indices.

For a fixed square word matrix \(B\) take an integer \(D\ge1\) at least the square of its formal sum of absolute coefficients.
The rational finite-word tests
\[
            \operatorname{tr}\big((I-B^*B/D)^h\big)
                          \ \downarrow\ \nu(B)
\]
follow by spectral calculus.
The tests \(\operatorname{tr}p_h(B^*B)/2\) of [C466 (2)](Yin_C_A0466_v1.md#a-rational-logarithm-approximation) decrease to \(\mathcal P(B)\) with the correct value at zero.
Each individual test uses only finitely many word bits and is computable from those bits.
Thus a weak lower bound by a rational number for either quantity is an effectively closed condition.
A strict upper bound by a rational number true at a given tuple already holds throughout some cylinder around it.
To approximate any simultaneous list, use lower and upper rational bounds within the requested neighborhoods, using only an upper bound for any coordinate equal to \(-\infty\).
Add the prescribed finite word conditions to the cylinder.
The resulting closed class contains the starting marking and hence one of the selected representatives.
Restriction to the subgroup generated by the tuple does not change the spectral measures by the right coset decomposition.

### Realizing the representatives

Take the free product of all selected marked groups for \(M\), with \(C_M\) if \(M>0\).
Include for each integer \(j\ge1\) a cyclic factor with generator \(z_j\), trivial for \(j\in0'\) and infinite otherwise, using positive indices.
Use a computable listing \(h_1,h_2,\ldots\) of the formal generators with their factor indices.
This countably marked free product has word problem of degree \(0'\), by free reduction and the words \(z_j\).

Use the embedding in [C774 (7)](Yin_C_A0774_v1.md#two-generators-and-a-scalar-determinant) on the countable list.
In the free product with \(F(u,x)\), adjoin a stable letter \(y\) with
\[
     y^{-1}xy=u,\qquad
     y^{-1}u^{-j}xu^j y=h_j x^{-j}u x^j \quad (j\ge1).
\]
The two lists project to free lists on killing the original factors.
By [the countable rewriting argument of C774](Yin_C_A0774_v1.md#a-single-group-when-uniformity-fails), the HNN extension \(K_M\) is generated by \(x,y\) and still has word problem degree \(0'\).
In detail the prefix exponents in the free projection recover the indices and signs of a proposed word in either list, and comparison of the lifted word with the original one decides membership using the base word problem.
Each reduction removes two stable letters.
The reverse computation uses the displayed words for \(h_j\).
Every finite subgroup is conjugate into the base by the tree action and then into one of the free factors.
This preserves membership in \(\mathcal G_M\).

Let \(\Gamma\) be the fixed torsion-free finitely presented group of [C560](Yin_C_A0560_v1.md#decision-reviewed-identity-augmentation).
Set
\[
                         J_M=V(K_M\times\Gamma)
\]
with the pair given by [C561](Yin_C_A0561_v1.md#decision-reviewed-linear-representations).
The direct product with \(\Gamma\) preserves the finite subgroup bound by projection, and preserves the word problem degree since equalities in a finitely presented group are computably enumerable.
C561 and the [vertex stabilizer argument of C779](Yin_C_A0779_v1.md#a-small-positive-nullity-over-the-integers) give the asserted embedding, word problem, conjugacy classes and representation property.
Together with the previous paragraph on approximation this proves equality of the two closures.
For a matrix of fixed size and coefficient norm, take one variable per distinct group label and keep the inequalities between these variables.
Then no terms coalesce and the norm remains exactly the same.
The reverse inequality on infima follows from \(J_M\in\mathcal G_M\).

### A sparse pencil with the same kernel dimension

Take a square integral matrix \(B\) over one of the selected groups in \(K_M\).
Use [C560 at \(t=2\)](Yin_C_A0560_v1.md#statement) to obtain a square integral matrix \(T\) over \(K_M\times\Gamma\) with \(\nu(T)=\nu(B)\) and augmentation the identity.
All group entries can be written as words in \(x_M,y_M\) with both exponent sums zero.
Indeed the abelianization of \(J_M\) is a finitely generated abelian group with no nontrivial finite quotient, hence trivial.
Write each element as a product of commutators and choose words for their factors.

We detail the size-free sparse version of the [linearization in C774](Yin_C_A0774_v1.md#two-generators-and-a-scalar-determinant).
It uses only kernel equations and works for singular \(T\).
To avoid identifications of variables use new coordinates at each operation.

* For each input coordinate make as many separate copies as it has term occurrences, expanding absolute integer coefficients into repetitions.
  Use a binary tree with that coordinate as root and an equation equating each child to its parent.
  Even for one occurrence use a fresh leaf.
  A coordinate with no occurrence needs no copies.
* Compute a balanced word along the corresponding leaf, starting at the rightmost letter.
  For a positive step impose \(x_M u-v=0\) from the current source \(u\) to a fresh output \(v\).
  For a negative step impose \(x_M v-u=0\).
  Use the same rule for \(y_M\).
  Before each step use a fresh copy of its source, distinct from every previous variable used in a letter term.
  This also separates consecutive negative and positive steps.
* Sum the signed outputs for each original row using binary addition with a fresh output at each addition.
  Impose zero on the final result, using a zero equation for an empty row.
  Signs can enter in the first addition using each term or in a single-term row.

Each new coordinate has one defining equation.
The equations are triangular in the new coordinates with signed group units as pivots.
Projection to the old inputs identifies their solution module with the kernel of \(T\), with the inverse given by the displayed operations.
This preserves the summed kernel dimension, by the support identity for an isomorphism of affiliated column modules.
The system is square.
Every row and column has at most three terms, since a coordinate has one definition at most and at most two uses.
An original input used as a tree root has no defining equation.
The two variable labels occur with coefficient \(+1\) in distinct rows and distinct columns over all steps.
Permute rows and columns to put all these positions on the diagonal.

Over the commuting Laurent ring the triangular pivot determinant is a signed monomial with nonnegative exponents, since inverse letters were implemented by a positive diagonal letter multiplying the fresh output.
Each completed word specializes to one, so the Schur complement is the original augmentation.
Permutations change only the sign.
This proves (1) with exactly the same nullity.

For a finitely presented torsion-free input \(B\) one can instead take \(V(G\times\Gamma)\) with \(G\) the input group.
It is finitely presented and torsion-free by C561.
By [C413](Yin_C_A0413_v1.md#an-orbit-with-prescribed-odd-distances) its marked pair can be realized by the two fixed words on some pair \(b_0,s^{-l}b_0s^l\) in \(U\) with \(l>0\) odd.
Substitute these words **before** linearization.
A word with both exponent sums zero retains this property under substitution, and subgroup inclusion preserves nullity.
This gives the same sparse form on the stated orbit.

### Filling an interval

An affirmative rank assertion gives integer scaled nullities in each of the proposed tests, proving necessity.
If an assertion fails, [C779 (3)](Yin_C_A0779_v1.md#three-equivalent-tests) gives a square integral matrix \(B\) on a finitely generated group \(H\) in the corresponding class with
\[
                       0<\beta=L\,\nu_H(B)<1,\qquad L=\ell(H).
\]
In the finitely presented case \(H\) is finitely presented.
For any \(j\ge1\), on \(H^j\) take the sum of the \(j\) positive matrices that put \(B^*B\) at one tensor coordinate and the identity on the others.
The kernel is the tensor of the kernels, since the coordinate operators commute and a sum of positive terms has kernel equal to the intersection.
Thus the nullity is \((\beta/L)^j\), and \(\ell(H^j)=L^j\) by coordinate projection and products of finite subgroups.
Direct sums of \(q\) copies give scaled nullity \(q\beta^j\).
Choose \(j\), then \(q\ge1\), to put this number strictly inside any given nonempty open interval in \((0,\infty)\).

In the torsion-free cases this suffices.
For all torsion-free groups the open interval condition is reproduced in \(K_1\) by the closed-class construction, and then in the sparse tests at the fixed pair of \(J_1\).
For the finitely presented case use the orbit version above, since finite direct powers preserve finite presentability.

For A0005 fix \(j,q\) as just chosen.
For every sufficiently large \(n\) the number \(h=n!/L^j\) is a positive integer.
Pass to \(H^j\times C_h\) and add to the matrix, now lifted to the product, the positive scalar term \((1-u)^*(1-u) I\) for a generator \(u\) of \(C_h\).
The matrix before this addition is positive.
This intersects its kernel with the constant subspace in the last coordinate and divides the nullity by \(h\).
The least common multiple is \(n!\), so the scaled nullity is unchanged.
Reproduce the strict interval in \(K_{n!}\), asking for the unscaled interval divided by \(n!\), and use the sparse construction in \(J_{n!}\).
This proves the eventual assertion and (2).

## Current assessment

[Selected decision](#decision-reviewed-fixed-sparse)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-16T12:44 |
| status | open |
| reason | The proposed simultaneous spectral approximation and the sparse rank tests await review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The fixed groups give simultaneous approximation and exact infima at fixed coefficient norm. The [sparse tests](#sparse-tests-of-the-rank-lattice) include all three classes and the eventual interval conclusion. |
| argument | [Closed classes](#closed-conditions-on-marked-groups) | Effective finite subgroup restrictions, word tests and simultaneous neighborhoods. |
| argument | [Representatives](#realizing-the-representatives) | The countable free product of chosen groups, the marked pair, its degree, finite subgroups and infima. |
| argument | [Pencil](#a-sparse-pencil-with-the-same-kernel-dimension) | Sparsity in both directions, commutative determinant and the finitely presented orbit. |
| argument | [Intervals](#filling-an-interval) | Tensor powers, scaling by a cyclic factor and the order of quantifiers. |
| dependency | [C779](Yin_C_A0779_v1.md#three-equivalent-tests) | Small positive integral nullities in each class and the [vertex calculation](Yin_C_A0779_v1.md#a-small-positive-nullity-over-the-integers) for the conjugacy classes. |
| dependency | [C414](Yin_C_A0414_v1.md#choosing-a-single-low-oracle) | Coding by binary words and the uniform finite subcover procedure only. |
| dependency | [C466](Yin_C_A0466_v1.md#a-rational-logarithm-approximation) | Rational decreasing tests with the value at zero preserved. |
| dependency | [C774](Yin_C_A0774_v1.md#a-single-group-when-uniformity-fails) | Countable lists and normal forms, with [equation (7)](Yin_C_A0774_v1.md#two-generators-and-a-scalar-determinant) for the embedding and letter substitutions. |
| dependency | [C560](Yin_C_A0560_v1.md#decision-reviewed-identity-augmentation) | Exact nullity and identity augmentation at size factor two, finite presentation and torsion-freeness of the fixed auxiliary group. |
| dependency | [C561](Yin_C_A0561_v1.md#decision-reviewed-linear-representations) | Uniform finite marking construction, finite subgroups, linear representations, word problem and finite presentations. |
| dependency | [C413](Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | Orbit pairs for recursively presented torsion-free marks, subgroup embeddings and the fixed finitely presented group. |
| support | [C399 v4](Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) | Preservation of the summed trace dimension by the explicit isomorphism of column modules. |

### Decision reviewed-fixed-sparse

| Field | Value |
| --- | --- |
| date | 2026-12-16T12:50 |
| status | proved |
| reason | All lower constraints are effectively closed and each strict upper bound has a finite certificate. The triangular copies preserve the full kernel module and the signed commuting monomial. Choosing the tensor and sum counts before the factorial gives eventual interval membership. The trace notation explicitly puts the power inside the trace as in R732. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The fixed groups give simultaneous approximation and exact infima at fixed coefficient norm. The [sparse tests](#sparse-tests-of-the-rank-lattice) include all three classes and the eventual interval conclusion. |
| argument | [Closed classes](#closed-conditions-on-marked-groups) | Effective finite subgroup restrictions, word tests and simultaneous neighborhoods. |
| argument | [Representatives](#realizing-the-representatives) | The countable free product of chosen groups, the marked pair, its degree, finite subgroups and infima. |
| argument | [Pencil](#a-sparse-pencil-with-the-same-kernel-dimension) | Sparsity in both directions, commutative determinant and the finitely presented orbit. |
| argument | [Intervals](#filling-an-interval) | Tensor powers, scaling by a cyclic factor and the order of quantifiers. |
| dependency | [C779](Yin_C_A0779_v1.md#three-equivalent-tests) | Small positive integral nullities in each class and the [vertex calculation](Yin_C_A0779_v1.md#a-small-positive-nullity-over-the-integers) for the conjugacy classes. |
| dependency | [C414](Yin_C_A0414_v1.md#choosing-a-single-low-oracle) | Coding by binary words and the uniform finite subcover procedure only. |
| dependency | [C466](Yin_C_A0466_v1.md#a-rational-logarithm-approximation) | Rational decreasing tests with the value at zero preserved. |
| dependency | [C774](Yin_C_A0774_v1.md#a-single-group-when-uniformity-fails) | Countable lists and normal forms, with [equation (7)](Yin_C_A0774_v1.md#two-generators-and-a-scalar-determinant) for the embedding and letter substitutions. |
| dependency | [C560](Yin_C_A0560_v1.md#decision-reviewed-identity-augmentation) | Exact nullity and identity augmentation at size factor two, finite presentation and torsion-freeness of the fixed auxiliary group. |
| dependency | [C561](Yin_C_A0561_v1.md#decision-reviewed-linear-representations) | Uniform finite marking construction, finite subgroups, linear representations, word problem and finite presentations. |
| dependency | [C413](Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | Orbit pairs for recursively presented torsion-free marks, subgroup embeddings and the fixed finitely presented group. |
| support | [C399 v4](Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) | Preservation of the summed trace dimension by the explicit isomorphism of column modules. |
| review | [R732](../audits/reviews/Yin_R_A0732_v1.md#finding) | Independent review of simultaneous approximation, uniform coding, the sparse matrices and the three interval criteria. |
