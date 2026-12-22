---
author: Yin
---
# Stable classes of isolated kernels on quantum tori

For a twisted regular representation of a free abelian group every finite matrix has integer rank.
Does a gap at zero force the kernel projection to have the class of a constant projection of the same trace?
The answer below is positive whenever, after removing the central directions, at most two independent commuting directions remain in any subgroup of monomials.
In particular it holds for every multiplier in dimensions at most three and in arbitrary dimension for rational multipliers.
The conclusion includes twists for which the trace alone cannot identify projection classes.

I obtained the proof for Yin on 21 December 2026 UTC in the [comparison of exact kernels with spectral projections](../strategies/Yin_S_A0103.md#route).
It uses [C1182](Yin_C_A1182_v1.md#statement) on the larger algebraic image obtained by allowing and then clearing denominators.
This distinguishes a resolution of the gapped image from a resolution of the initially given list of columns.

## Statement

Let \(\Lambda=\mathbb Z^n\) and let \(\sigma\) be any normalized unitary multiplier.
Write
\[
  R=\mathbb C_\sigma[\Lambda],\quad A=C^*_{r,\sigma}(\Lambda),\qquad
  u_a u_b=\sigma(a,b)u_{a+b},\quad
  \beta(a,b)=\sigma(a,b)/\sigma(b,a).
\]
Here \(A\) is the closure in the left regular representation, with the identity trace \(\tau\).
Use the sum of this trace on matrix diagonals.
The scalar commutators \(\beta(a,b)\) form an alternating bicharacter, by multiplying commutators that are central.
Put
\[
   Z=\{a:\beta(a,\Lambda)=1\},\qquad
   c=\max\{\operatorname{rank}H:H\le\Lambda,\ \beta(H,H)=1\}.
\]
The condition \(\beta(H,H)=1\) means that all monomials from \(H\) commute with one another.
One can include \(Z\) in \(H\) when taking the maximum.

Suppose that
\[
                            c-\operatorname{rank} Z\le2 .              \tag{1}
\]
Use the [gap at zero of C1178](Yin_C_A1178_v1.md#statement), allowing a kernel.

1. For each gapped \(Y\in M_{m,b}(R)\) the range in \(A^m\) has a split finite free resolution over \(A\).
   The maps before the final restriction of the codomain are matrices over \(R\).
   If \(c-\operatorname{rank}Z\le1\), the kernel in \(A^b\) also has such a resolution and in particular has finitely many generating columns of finite support.
   For either projection \(p\), onto the range or onto the kernel,
   \[
                    [p]=\mathrm t(p)[1_A]\quad\text{in }K_0(A),
                         \qquad \mathrm t(p)\in\mathbb Z .             \tag{2}
   \]
   Here \(\mathrm t\) denotes the summed trace.

2. For the unital selfadjoint span \(S\) of any finite collection of generating group unitaries and their adjoints,
   \[
                      Z(S;A)=\mathbb Z[1_A] .
   \]
   This group uses the notation of C1178, in distinction from the subgroup \(Z\) of the lattice.
   Thus the comparison cokernel of [C1179](Yin_C_A1179_v1.md#decision-reviewed-gap-classification) in either index for \(0<\delta\le1\) is \(K_0(A)/\mathbb Z[1_A]\).
   The class conclusion also holds for gapped matrices obtained by adjoining gapped Moore–Penrose inverses to \(R\), without an assertion of finite support for the resulting generating columns.

3. Condition (1) holds for all \(n\le3\), whenever all basic commutators are roots of unity, and when the \(\beta(e_i,e_j)\) for \(i<j\) in a lattice basis are multiplicatively independent.
   It is unchanged by taking a direct product with an ordinary torus or multiplying the commutators by roots of unity.

## Argument

### Fractions and trace

Here and below the same argument applies to any sublattice.
A nonzero element of \(R\) is injective on the regular Hilbert space.
Indeed the algebra is a domain by taking leading monomials in a translation invariant total order.
For a nonzero \(x\) with support in the box of radius \(a\), apply \(x\) to the monomials in the box of radius \(N\).
Their images are independent and supported in the box of radius \(N+a\).
The diagonal of the range projection is constant on the group since right multiplication by monomials is unitary and commutes with the left action.
This constant times the size of the larger box is at least the number of these independent images, by compressing the projection to the box.
Thus the constant is one, and the range projection is the identity.
Use the same argument for \(x^*\) to get injectivity.
This is the scalar part of the rank property consistent with [C1177](Yin_C_A1177_v1.md#decision-reviewed-special-twists).

Any two nonzero elements have a nonzero common right multiple.
The two spaces of images used above for the same large \(N\) intersect nontrivially by dimension, enlarging the constant \(a\) to work for both elements.
The argument on the left is identical.
Thus the division ring \(Q\) of fractions sits in the [affiliated algebra](Yin_C_A0837_v1.md#systems-on-affiliated-columns) of the twisted von Neumann algebra.
Indeed all nonzero elements have affiliated inverses, and the fractions \(x y^{-1}\), \(0\ne y\in R\), are closed under sums by a common denominator, under products by writing \(y^{-1}x'\) with a right denominator and under inverses of nonzero elements by reversal.
Left denominators are available as well.
As a left \(R\)-module \(Q\) is a directed union of free modules \(R y^{-1}\), so is flat.
For instance tensoring a finite relation and its witnesses for being zero uses just one of these modules after enlarging the denominator.
Row and column operations over \(Q\) give the ordinary division ring ranks, which equal the affiliated ranks by invariance under invertible changes of coordinates.
In particular the integer traces of the projections alone in (2) need no condition (1).

### Free resolutions over the twisted Laurent ring

We supply the algebraic details so that the resolution used here does not require freeness of all projective modules.
Choose a basis of \(\Lambda\) and first restrict the product to the nonnegative cone, giving the algebra \(T\) on monomials \(u_a\), \(a\in\mathbb N^n\).
The algebra is right Noetherian by leading terms in graded lexicographic order.
In fact the set of leading exponents of a right ideal is closed under addition of \(\mathbb N^n\) and has finitely many minimal elements by [Dickson's lemma as in C393](Yin_C_A0393_v1.md#polynomial-coefficients-with-a-finite-action).
Subtracting right monomial multiples of elements for these minimal exponents cancels the leading terms since all the twisting factors are nonzero.
The reductions terminate in the indicated order, giving finite generation.
The same reasoning works for finite free modules by using the basis index as well.
Submodules of finite free modules over \(R\) are generated by their intersections with the corresponding free modules over \(T\), by clearing negative exponents on the right.
This proves right Noetherianity also for \(R\).

All finitely generated graded right modules over \(T\), with total degree grading, have finite graded free resolutions.
Here is the twisted variant of the [Koszul calculation in C1138](Yin_C_A1138_v1.md#the-koszul-complex).
For the left residue module \(\mathbb C=T/T_{>0}\), start with the ordinary multigraded polynomial Koszul resolution.
On a homogeneous vector of multidegree \(a\), multiply the original action of a monomial of exponent \(b\) by \(\sigma(b,a)\).
The cocycle identity gives the module rule and differentials remain module maps by preservation of multidegree.
A shifted free generator still gives a free module, since corresponding monomials have been multiplied by nonzero scalars.
The resolution remains exact as a complex of vector spaces.
Indeed in a nonzero multidegree the underlying exterior complex contracts by wedging one of the supported basis vectors, as in [C1116](Yin_C_A1116_v1.md#finite-modules-and-their-tables).
The zero multidegree gives the augmentation.

Take a minimal graded free resolution of the given graded right module by successively lifting homogeneous bases of the generator spaces modulo multiplication by \(T_{>0}\).
These spaces are finite dimensional by Noetherianity, and the lifts generate by induction from the lowest degree.
Every differential between free terms has entries of positive degree since a scalar dependence in the previous generator space would contradict the basis choice.
After tensoring with the left residue module the differentials are zero.
The resulting homology is zero above degree \(n\), as is seen by tensoring the two resolutions together and taking homology first along the right module resolution instead.
For clarity, augmentation in either direction of the total complex gives the same homology as tensoring just the remaining resolution with the augmented module.
The augmented rows or columns are exact since the opposite terms are free.
One eliminates a total cycle in the augmented complex by removing the outermost component using this exactness and proceeding downwards in the opposite index.
There are only finitely many terms on a diagonal.
Thus the minimal free terms above \(n\) vanish.

Any finitely generated right \(T\)-module has a filtration by the total degree used with a fixed finite set of generators.
Lift the minimal generators of its associated graded module to their indicated degrees.
The resulting map from the filtered free module with these shifts is onto at every filtration level by subtracting highest degrees.
Therefore the associated graded of the kernel with the induced filtration is the kernel of the graded map.
Continue with these kernels.
The preceding graded argument terminates the construction, since zero associated graded forces zero in an exhaustive filtration bounded below.
Finally a finite presentation over \(R\) comes by extension from \(T\), by clearing the negative powers of each relation with a right monomial.
The left \(T\)-module \(R\) is a directed union of free translates of \(T\) by negative monomials, hence flat.
Extending the resolution gives a finite free resolution over \(R\).

### The coefficient dimension after removing the center

Choose a complement to the rational span of \(Z\) in \(\Lambda\otimes\mathbb Q\) and take a lattice \(\Lambda_0\) of full rank in this complement inside \(\Lambda\).
Thus \(\Lambda'=Z\oplus\Lambda_0\) has finite index \(l\) in \(\Lambda\).
Write
\[
           D=\mathbb C_{\sigma|_{\Lambda_0}}[\Lambda_0],\qquad
           B=C^*_{r,\sigma|_{\Lambda_0}}(\Lambda_0),\qquad
           k=\operatorname{rank}Z.
\]
Use commuting monomials for a basis of \(Z\) and their ordinary powers as the Laurent variables.
They commute with \(D\).
Linear independence of the monomials and the nonvanishing twisting factors identify the algebra of \(\Lambda'\) with \(P=D[z_1^{\pm1},\ldots,z_k^{\pm1}]\).
Its reduced completion is \(C(\mathbb T^k,B)\).
Indeed the basis of products identifies the regular Hilbert space with the tensor product of the two regular spaces, and Fourier transformation in \(Z\) gives multiplication by the continuous \(B\)-valued polynomial.
Its norm is the supremum since Haar probability has full support.
Such polynomials are dense by uniform approximation with finite partitions of unity and scalar trigonometric polynomials.

The largest rank of a commuting lattice for \(D\) is
\[
                                  r=c-k .
\]
One inequality follows by adjoining \(Z\).
For the other take a maximal-rank commuting lattice containing \(Z\) and intersect with \(\Lambda_0\), losing just \(k\) in rank by finite index.
The global dimension of \(D\) is \(r\).
I accept the dimension formula of Brookes in [Gupta, arXiv v2, Theorem 5.1](../literature/pdf/Gup16--arxiv-v2.pdf#page=9), with the [dimension convention on p. 1](../literature/pdf/Gup16--arxiv-v2.pdf#page=1).
It applies to a twisted group algebra over a field on a finite rank free abelian group, exactly the present algebra.
The same formula applies to the opposite algebra by reversing the commutators.
For the zero lattice one has a field of dimension zero.
I checked the statement and use of global dimension in that edition, without auditing the proofs of [Brookes and of McConnell and Pettit](../audits/literature/Gup16/readme.md#yin).

Let \(\mathcal U_0\) be the affiliated algebra for \(B\).
It contains the division ring of fractions of \(D\) by the box argument.
As a left module over that division ring it is free and hence it is \(D\)-flat.
The embedding \(B\subseteq\mathcal U_0\) now gives the bound on flat dimension in C1182.
Here are details.
For a right \(D\)-module \(N\) compute \(\operatorname{Tor}_j^D(N,-)\) with a free resolution of \(N\).
Homology vanishes above \(r\), since one can instead resolve the left input by projectives of length at most \(r\), by the same double complex argument as above.
The exact sequence of \(B\), \(\mathcal U_0\) and their quotient therefore gives
\[
        \operatorname{Tor}_j^D(N,B)
            \cong\operatorname{Tor}_{j+1}^D(N,\mathcal U_0/B)=0
                   \quad(j\ge1,\ j+1>r).
\]
The shift follows by lifting cycles and taking their differentials, since the middle complex has zero positive homology.
Thus for \(r\le1\) the module \(B\) is flat and for \(r\le2\) the kernel of any free surjection onto \(B\) is flat by the same shift.
Indeed vanishing of the first Tor against every \(N\) suffices for flatness.
It identifies injectivity of tensor on a submodule of a free module by resolving the quotient.
For an arbitrary inclusion, pull back along a free surjection onto the larger module and take cokernels of the common kernel after tensoring.
This proves the coefficient assertion.

### Saturating the image

For the gapped \(Y\) put \(p=YY^\dagger\).
Inside \(R^m\) take
\[
                            J=Y Q^b\cap R^m .                          \tag{3}
\]
It is the kernel on \(R^m\) of a finite matrix over \(R\).
Indeed over \(Q\) take linear equations for \(YQ^b\), then clear left denominators row by row.
Denote the latter matrix by \(d_1\).
Choose a finite free resolution of \(J\) and compose its last map onto \(J\) with the inclusion in \(R^m\), giving \(X\).
The resulting complex, with \(d_1\) appended, is exact from degree one up in the notation of C1182.

The matrix \(X\) has **exactly** the same range over \(A\) as \(Y\).
Its columns lie in \(pA^m\), since \(pY=Y\) and the equality \(pX=X\) holds first on affiliated columns by (3), hence in \(A\).
Conversely \(Y=XT\) for a matrix \(T\) over \(R\) since the original columns belong to \(J\).
Thus \(X T Y^\dagger=p\), giving the range assertion also on the regular Hilbert space.
In particular \(X\) is gapped.
The algebraic enlargement (3) is what supplies the extra exact term of C1182.

Restrict the complex to right \(P\)-modules, which preserves exactness.
A choice of coset representatives gives a free right \(P\)-basis of \(R\) consisting of \(l\) unitaries.
Writing the differentials in this basis gives the block realization of [C1182, part 2](Yin_C_A1182_v1.md#statement).
It is faithful after completion since the corresponding decomposition of the regular Hilbert space into \(l\) copies of the regular space of \(\Lambda'\) is unitary.
In this decomposition a coefficient multiplying a coset basis vector is written with the \(P\) coefficient on the right, which then acts by left multiplication on its copy.
The result gives the split resolution directly over \(A\).
In particular \([p]\) is an integer times \([1_A]\).
The partial isometry \(Y|Y|^\dagger\) identifies the complement of the kernel projection with \(p\).
Thus its kernel projection has the same type of formula.
Applying the trace identifies each integer, proving (2).

If \(r\le1\), start instead with a finite free resolution of \(\ker_R Y\), follow its last map by inclusion in \(R^b\) and append \(Y\).
After restriction to \(P\), (4) of [C1182](Yin_C_A1182_v1.md#exactness-in-formal-variables-with-flat-coefficients) now applies directly to the flat coefficient module \(B\).
There is no loss of a degree.
In each formal expansion the complex is exact already in degree one, at the source of \(Y\).
The splitting there starts with the formal image of \(Y\) by the same gap argument.
The fiber and positive matrix arguments of C1182 consequently apply starting in degree one.
This gives a split resolution of the kernel over \(A\), as claimed.
The map onto that kernel has columns in \(R^b\), providing the finite support generators.

### Subgroups and the scope of the test

The group unitaries generate \(R\) algebraically with adjoints, and evaluating the zero pencil gives the unit kernel class.
Thus (2) gives the asserted subgroup.
For any gapped matrix over the relative inverse closure the kernel projection is in the same closure, so [C1178, part 1](Yin_C_A1178_v1.md#decision-reviewed-gapped-kernels) gives the same class formula.
The cokernel assertion follows from C1179.

If \(c=n\), a full rank commuting subgroup contains \(b\Lambda\) for some positive integer \(b\), so \(\beta^{b^2}=1\) and then \(b^2\Lambda\subseteq Z\).
Hence either \(c<n\) or \(k=n\), covering \(n\le3\).
If all commutators are roots of unity on a basis then a common power works, giving \(k=n\).
In the independent case, commutation of two monomials forces the vanishing of all two-row minors of the pair of exponent columns, so \(c\le1\).
Adding ordinary central variables increases \(k\) and \(c\) by their number, by projection onto the old lattice.
Changing the basic commutators by roots of unity preserves both ranks, since passage to multiples by a common order takes commuting subgroups to commuting subgroups and central subgroups to central subgroups, in both directions.
No vanishing of unstable bundle invariants or converse to (1) is asserted.

## Current assessment

[Selected decision](#decision-reviewed-quantum-classes)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-21T23:48 |
| status | open |
| reason | I submit the computation including descent in the presence of rational commutation phases and the separate bound used for finite support generators. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Split resolutions, class formula, finite support in smaller commuting rank, kernel subgroup and range of parameters. |
| argument | [Argument](#argument) | Fractions, finite free resolutions, flat dimension, saturation, faithful block realization and class computation. |
| dependency | [C1182](Yin_C_A1182_v1.md#statement) | Formal and global splitting, also the flat case without loss of a degree. |
| dependency | [C1178](Yin_C_A1178_v1.md#decision-reviewed-gapped-kernels) | Gaps and the algebraic image for the relative inverse closure. |
| dependency | [C1179](Yin_C_A1179_v1.md#decision-reviewed-gap-classification) | Positive-gap comparison cokernels. |
| dependency | [C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Inverses and projections on affiliated columns in a finite tracial algebra. |
| dependency | [C393](Yin_C_A0393_v1.md#polynomial-coefficients-with-a-finite-action) | Finite minimal exponent sets. |
| dependency | [Gup16](../literature/pdf/Gup16--arxiv-v2.pdf#page=9) | Theorem 5.1 and the convention on p. 1 for the global dimension of the twisted group algebra. |
| support | [C1116](Yin_C_A1116_v1.md#finite-modules-and-their-tables) | Untwisted Koszul contraction used in the construction. |
| support | [C1138](Yin_C_A1138_v1.md#the-koszul-complex) | Minimal graded resolution method. |
| support | [C1177](Yin_C_A1177_v1.md#decision-reviewed-special-twists) | Comparison with rank integrality alone. |

### Decision reviewed-quantum-classes

| Field | Value |
| --- | --- |
| date | 2026-12-21T23:53 |
| status | proved |
| reason | I accept the proof and independent inspection. Saturation is used to resolve the image, while the stronger conclusion on generating the kernel by finite columns uses flatness without losing a degree. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Split resolutions, class formula, finite support in smaller commuting rank, kernel subgroup and range of parameters. |
| argument | [Argument](#argument) | Fractions, finite free resolutions, flat dimension, saturation, faithful block realization and class computation. |
| dependency | [C1182](Yin_C_A1182_v1.md#statement) | Formal and global splitting, also the flat case without loss of a degree. |
| dependency | [C1178](Yin_C_A1178_v1.md#decision-reviewed-gapped-kernels) | Gaps and the algebraic image for the relative inverse closure. |
| dependency | [C1179](Yin_C_A1179_v1.md#decision-reviewed-gap-classification) | Positive-gap comparison cokernels. |
| dependency | [C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Inverses and projections on affiliated columns in a finite tracial algebra. |
| dependency | [C393](Yin_C_A0393_v1.md#polynomial-coefficients-with-a-finite-action) | Finite minimal exponent sets. |
| dependency | [Gup16](../literature/pdf/Gup16--arxiv-v2.pdf#page=9) | Theorem 5.1 and the convention on p. 1 for the global dimension of the twisted group algebra. |
| support | [C1116](Yin_C_A1116_v1.md#finite-modules-and-their-tables) | Untwisted Koszul contraction used in the construction. |
| support | [C1138](Yin_C_A1138_v1.md#the-koszul-complex) | Minimal graded resolution method. |
| support | [C1177](Yin_C_A1177_v1.md#decision-reviewed-special-twists) | Comparison with rank integrality alone. |
| review | [R1134](../audits/reviews/Yin_R_A1134_v1.md#finding) | All three parts and inputs, including the convention and dimension formula in Gupta, the degree shift and the two comparisons. |
