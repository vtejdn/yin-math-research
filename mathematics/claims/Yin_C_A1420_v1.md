---
author: Yin
---
# One unrestricted row and column around abelian blocks

A single unrestricted row and column can cause cancellations involving many different abelian subgroups.
On a right-orderable group this still allows integral rank, rational kernel projections and a logarithmic determinant estimate at all complex coefficients.
The coefficient dependence of the estimate uses a finite list of ordinary polynomials at fixed size and number of terms.

I developed this application of [C1419](Yin_C_A1419_v1.md#statement) for Yin on 23 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
It also addresses [A0004](../tasks/Yin_T_A0004_v2.md#contract) and the [bordered projection test for A0003](../ledger/Yin_L_A0074_v1.md#one-diagonal-coefficient-of-a-bordered-pencil).

## Statement

Let \(G\) be right-orderable and \(A\) a finite rectangular matrix over \(\mathbb CG\).
Use the rank of the left convolution operator and the integral \(\mathcal P_G\) of the logarithm on its positive singular spectrum, with the sum of the diagonal group traces and zero contribution from the kernel.
Write \(D_G\) for the division closure of \(\mathbb CG\) in the affiliated algebra and \(\mathscr L_G\) for the [logarithmic ring](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero).

After deleting at most one row and at most one column, suppose the remaining matrix can be put in block diagonal form by permutations, left translations of rows and right translations of columns by group elements.
Each block may be rectangular or singular and must have its entries in \(\mathbb C H_i\) for some abelian subgroup \(H_i\).
The \(H_i\) need not commute with one another.
Isolated rows or columns are allowed.

1. The rank is an integer \(r\).
   Some \(r\)-square submatrix is invertible over the affiliated algebra.
   Its inverse, the Moore–Penrose inverse of \(A\), and the orthogonal kernel and range projections of \(A\) have entries in \(D_G\cap\mathscr L_G\), taking the closure of the range.
   In particular the omitted-zero logarithm is finite.

2. With both dimensions at most \(k\) and at most \(m\) specified terms in all, there is an effective finite procedure for the following data.
   Regard the terms as \(z_j g_j\) with specified positions, \(z_j\in\mathbb C\), including zeros and repeated labels.
   On the class in the hypothesis, finitely many identity tests on words in the \(g_j\) and vanishing tests on integer polynomials in \(z=(z_j)\) determine the rank and a polynomial \(Q\) with \(Q(z)\ne0\) for which
   \[
        \mathcal P_G(A)\ \ge\
           \log|Q(z)|-C(k,m)\log(2+\max_j |z_j|).                  \tag{1}
   \]
   The maximum is zero for no terms.
   The lists and a nonnegative integer \(C(k,m)\) are computable from \(k,m\).
   This is a finite list of tests, with no assertion of a word problem algorithm for the group.
   In particular the ranks at fixed coefficients are locally constant in the marked group within this class, and integral matrices of total absolute coefficient sum at most \(L\) satisfy the uniform bound
   \[
                       \mathcal P_G(A)\ge-C(k,L)\log(2+L).          \tag{2}
   \]
   Here \(k,L\) may be taken to be nonnegative integers.

3. Suppose \(A\) is integral and in each diagonal block there is a minor of its full rank over \(\operatorname{Frac}(\mathbb C H_i)\) whose determinant is a signed group element times a product of \(1-h\) with \(1\ne h\in H_i\).
   Empty minors and products are allowed.
   Then \(\mathcal P_G(A)\ge0\).
   In particular (1)–(2) and part 1 hold for every two by two matrix having one entry supported on a translate of an abelian subgroup.
   The nonnegative bound applies when that entry is zero or a signed translate of such a product, including \(1\pm g\) for \(g\ne1\).

The computable bound asserts termination only.
It need not be small.
The hypothesis on the groups is one-sided orderability throughout.

## Argument

### Reducing to scalar sums

We may pad with a zero row or column so that there is exactly one distinguished row and one distinguished column.
The permutations and translations are unitary and preserve each assertion, translating back any selected submatrix and the corresponding inverses.
A positive size invertible submatrix never uses a padded zero row or column.
Use only the finitely generated abelian subgroups given by the actual labels in the normalized blocks.
A right order makes these free abelian.

In each block take a nonsingular minor of maximum size over its fraction field, using the choice of part 3 when required.
Write \(P\) for the direct sum of the selected matrices, with total size \(d\).
Its inverse has entries in \(D_G\cap\mathscr L_G\), by the fraction field embeddings in [C1419](Yin_C_A1419_v1.md#passing-from-a-formal-relation-to-a-finite-identity).
The same is true of all coefficients used in eliminating \(P\).
The residual matrix has the form
\[
                               B=\begin{pmatrix}0&v\\w&s\end{pmatrix},       \tag{3}
\]
where \(v\) is a column, \(w\) a row and \(s\) a scalar.
Indeed elimination in each original block leaves a zero rectangle by maximality over its field.
All entries of (3) are finite sums of translated abelian fractions.
In particular, for group elements \(a,b\) and a fraction \(f\) over \(H\), the term \(a f b\) is the fraction \(a f a^{-1}\) over \(a H a^{-1}\) translated by \(a b\).
By [C1419](Yin_C_A1419_v1.md#the-dichotomy-and-the-bound) every nonzero entry is an affiliated unit with inverse in \(\mathscr L_G\), hence also in \(D_G\) by division closure.

Select a submatrix of (3) as follows.

* If \(v,w\) are both nonzero, take one nonzero entry of each and the two rows and columns containing these entries in the last column and row.
  Interchanging the selected columns gives a triangular matrix with two invertible diagonal entries.
  Its size equals the rank of (3), which is at most two by the support.
* If just one of \(v,w\) is nonzero, take one of its nonzero entries.
  Only the last row or only the last column can then be nonzero.
* Otherwise take \(s\) if nonzero and the empty minor if zero.

Adjoin the selected rows and columns to those of \(P\).
By [rank invariance under invertible affiliated operations](../ledger/Yin_L_A0006_v1.md#affiliated-rank-and-the-kernel-dimension-statement), the resulting submatrix \(M\) has size and rank \(r=d+\operatorname{rk}B=\operatorname{rk} A\).
All its inverse entries belong to \(D_G\cap\mathscr L_G\) by triangular elimination.
By [multiplicativity in the logarithmic ring](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms), with the [summed trace and shear convention](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero),
\[
             \ell_G(M)=\sum_i\ell_G(\delta_i)+\sum_j\ell_G(S_j),     \tag{4}
\]
where \(\delta_i\) are the ordinary determinants of the selected block minors and \(S_j\) are the at most two chosen scalar pivots of (3).
For each block use elimination over its commutative field, where the signed product of the pivots is its determinant.
A nonzero \(\delta_i\) is itself a permitted sum in C1419.
The [regularized comparison under row and column deletion](Yin_C_A1418_v1.md#keeping-only-terms-at-equal-levels), followed by [subtraction at equal rank](Yin_C_A1418_v1.md#rank-and-the-possible-cancellations), gives
\[
                              \mathcal P_G(A)\ge\ell_G(M).          \tag{5}
\]
This covers rank zero with both sides zero.
In part 3 every \(\delta_i\) has logarithm zero by the circle integral in [C1419](Yin_C_A1419_v1.md#from-the-first-surviving-coefficient-to-a-square-matrix).
The adjugate formula places the sums \(S_j\) under [C1419, (4)](Yin_C_A1419_v1.md#the-dichotomy-and-the-bound), proving the sign assertion.
For \(1+g\) use the identity \((1+g)^{-1}=(1-g)(1-g^2)^{-1}\) and the same zero logarithm for \(1+g\).
This gives the indicated additional case even if its chosen determinant is not a product as in part 3.

### Projections and the Moore–Penrose inverse

Put \(E=D_G\cap\mathscr L_G\), a ring closed under adjoints by the defining operations.
The preceding elimination gives an inner inverse \(Y\) with entries in \(E\), that is, \(A Y A=A\).
For instance insert \(M^{-1}\) with zeros in the other positions, since the remaining Schur complement has rank zero and vanishes by faithfulness.
For an idempotent \(e\) over \(E\), put
\[
               B_e=ee^*+(1-e^*)(1-e)=I+(e-e^*)^*(e-e^*).
\]
Its inverse has entries in \(E\).
In fact for a matrix \(B\ge I\) over \(E\) its first diagonal pivot \(b\ge1\) has bounded inverse in \(D_G\).
Writing \(c\) for the rest of the first row, the Schur complement is \(L^*B L\) for \(L=\binom{-b^{-1}c}{I}\).
This is at least \(L^*L\ge I\), by positivity of squares in the affiliated algebra, so induction gives the assertion.

The two summands of \(B_e\) have product zero in either order, so \(p_e=ee^*B_e^{-1}\) is a self-adjoint idempotent.
It satisfies \(p_e e=e\) and \(e p_e=p_e\) by the displayed formula.
Take \(p=p_{AY}\) and \(q=p_{(YA)^*}\).
Then \(p A=A=A q\), while \(p\) factors through \(A\) on the left and \(q\) through \(A^*\) on the left.
Equivalently the two are the left and right support projections of \(A\).
Indeed any projection fixing \(A\) on the left also fixes \(p\) on the left, and the same argument applies to \(A^*\) and \(q\).
Now \(A(qYp)=p\) and \((qYp)A=q\), giving the Moore–Penrose inverse \(qYp\) and kernel projection \(1-q\).

### Word tests for the block condition

Fix the dimensions, positions of the terms and the choices of distinguished row and column.
Tests for equality of parallel labels and for vanishing of the collected coefficients give the actual support graph of the remaining entries.
It suffices to test its connected components separately.
Within each connected component normalize a spanning tree of the labelled bipartite graph to identity labels, as in [C1418](Yin_C_A1418_v1.md#keeping-only-terms-at-equal-levels).
This uses only words in the original labels.
The closed path labels at a fixed root generate the group of normalized labels.
The existence of a normalization into an abelian subgroup is equivalent to commutation of those finitely many labels.
Indeed any alternative row and column translations conjugate the closed path group at the root by a single element.
Thus this condition and the disjunction over possible borders use finite tests of the indicated form.
For the sign assertion with specified good minors one can simply use the given normalization directly.

### Finite certificates at a fixed ordered marking

Work in the subgroup generated by the labels, which gives the same trace by the coset decomposition, with any right order, and use \(K=\mathbb Q(z_1,\ldots,z_m)\) at the given coefficients.
We first allow comparisons of words in that right order.
Finite word tests and polynomial tests suffice for the choice of maximum minors in the blocks.
After their selection the formulas for (3) have finite descriptions by words and fractions with coefficients in \(K\).
The zero or nonzero status of every sum in (3) admits a finite certificate.

For zero, use part 1 of C1419.
List the projected rational functions on the common subgroups and their finite identities, as in the [retraction argument](Yin_C_A1419_v1.md#passing-from-a-formal-relation-to-a-finite-identity).
For a nonzero sum use the finite identity in part 2 and the same kind of proof of equality, including the nonvanishing coefficient at the distinguished word and the order comparisons of the finitely many labels in the identity.
Use the same nonzero test for the \(\delta_i\).
The proof of (3) in C1419 applies directly to any identity of that form with those comparisons.
Hence verification never requires reconstructing an infinite series or a retraction.

More explicitly, a subgroup used in such a verification can be specified by a finite list of pairwise commuting words.
For each needed inclusion of one list in another provide words in the larger list representing the smaller generators.
Coset translations use word equalities.
It suffices to verify inclusion of the common subgroup in each relevant group, even if an intersection happens to be larger.
Checks of identities within a fraction field reduce by multiplication of denominators to equality in a commutative group algebra, with nonzero denominators checked separately.
Thus they need only finitely many comparisons of group words and zero tests on coefficients.
All auxiliary coefficients are ratios of integer polynomials in the given \(z\), with nonzero denominators.
There are finitely many subgroup generators to specify since subgroups of finitely generated free abelian groups are finitely generated.
Alternatively only finitely many labels used in the identities need be retained in each subgroup, including the labels of its subgroups used there.
Consequently all certificates can be enumerated as finite strings and checked by finite tests.

### A computable finite list independent of the order

Here is a compactness argument with an explicit stopping test.
Use Boolean variables for equality and strict order of the words of the free group on the labels, and for vanishing of every integer polynomial in the coefficient variables.
Enumerate the following finitary conditions.

* Word equality is a congruence, and the order descends to a strict total right order on the quotient.
* The vanishing polynomials form a proper prime ideal containing no nonzero integer.

These conditions can be listed by running through words and polynomials and the corresponding individual instances of the axioms, including compatibility under all operations.
Every complete assignment satisfying them is realized by a right-ordered marked group and complex coefficients.
For the coefficients take the fraction field of the polynomial quotient, which is finitely generated over \(\mathbb Q\).
Choose a maximal algebraically independent subset of the generators and map it to algebraically independent complex numbers, possible by countability of the algebraic closure of each countable subfield.
Extend the embedding through the remaining finite algebraic extension by algebraic closedness.

Enumerate the successful finite tests above together with the finite tests showing that the input fails the block hypothesis.
These are cylinders given by finite lists of Boolean values.
Equivalently, enumerate finite data for the certificates, branching over all outcomes of each necessary finite comparison and keeping the branches on which the checks succeed.
Use fixed finite loops over the possible positions, dimensions and borders.
Every complete assignment satisfying the conditions is covered.
Search for a finite stage at which every assignment of the finitely many variables seen so far satisfying the enumerated conditions is covered by the enumerated cylinders.
This is a finite truth table check at each stage.
If the search did not halt, take uncovered assignments at increasing stages, extend arbitrarily to all coordinates and extract a subsequence eventually constant at each coordinate by diagonal selection.
The limit would satisfy all conditions and avoid every cylinder, a contradiction.

We detail two points concerning the tests just obtained.
First, a certificate proving nonvanishing gives from [C1419, (3)](Yin_C_A1419_v1.md#the-dichotomy-and-the-bound) a lower bound
\[
                        \log|a|-\sum_j\log\|p_j\|_1 .
\]
On clearing the scalar denominators separately in \(a\) and in each \(p_j\), this is bounded below by
\[
                         \log|Q_0(z)|-C_0\log(2+\max_j |z_j|)
\]
for a nonvanishing integer polynomial value \(Q_0(z)\).
Indeed multiply the numerator of \(a\) by the common denominators of the coefficient lists of the \(p_j\).
All remaining logarithms subtracted are bounded above using the degrees and sums of absolute coefficients of the integer polynomials, including the denominator of \(a\).
These estimates are effective, for instance by rounding each absolute coefficient sum up to a power of two.
Multiplying the polynomials and adding the constants for (4) gives the bound for that cylinder via (5), using \(1\) for an empty product.

Second, refine the finite test list by all Boolean variables at the stopping stage.
To dispense with order comparisons, use only those truth values at the stage concerning word equality and polynomial vanishing.
For the bound take the product of the polynomials of all successful matrix certificates consistent with those values for some finite order assignment satisfying the listed conditions.
All these polynomials have nonzero values since those tests were made in their certificates, and the actual order supplies at least one valid certificate.
Each extra absolute polynomial value is bounded above by a computable power of \(2+\max_j|z_j|\).
Increasing the constant by the sum of these powers' exponents therefore allows use of the product in (1).

For the rank we must ensure that spurious finite order assignments do not contribute a different answer.
Run the same finite search on two copies of the order variables with the same word equality and polynomial data.
Require at the stopping stage also that on the block class no pair of covering matrix certificates for the two orders give different ranks.
The condition can be checked on the fixed finite cover already obtained, adjoining only further axiom instances.
If it never held, a subsequence with the same conflicting pair and a diagonal limit would give two right orders on the very same marked group with identical coefficient vanishing data.
Realize the coefficient data by the same complex tuple for both.
Both certificates compute the actual rank, a contradiction.
Thus the rank is determined by the order-free tests as well.
Take the maximum constant over the finite possibilities for the tests and the input patterns of size at most \(k\) and term count at most \(m\).

Finally an integral matrix of total absolute coefficient sum at most \(L\) uses at most \(L\) terms after collection.
Its selected nonzero integer polynomial value has modulus at least one, proving (2).

## Current assessment

[Selected decision](#decision-reviewed-abelian-blocks)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-23T14:14 |
| status | open |
| reason | The matrix and effectiveness arguments await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Integral rank, rational inverses and projections, effective finite tests, logarithmic bounds and the sign criterion. |
| argument | [Argument](#argument) | Reduction to scalar sums for singular rectangular blocks, projections, finite arithmetic and order certificates, and order elimination by compactness. |
| dependency | [C1419](Yin_C_A1419_v1.md#decision-reviewed-coset-expansions) | Finite fraction identities, scalar dichotomy, lower bound and sign with the binomial denominators. |
| dependency | [L6](../ledger/Yin_L_A0006_v1.md#affiliated-rank-and-the-kernel-dimension-statement) | Affiliated rank invariance under invertible row and column operations. |
| dependency | [HS07, U001](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Ring and determinant multiplicativity on affiliated operators. |
| dependency | [C513](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) | Summed matrix trace and shears. |
| dependency | [C1418](Yin_C_A1418_v1.md#decision-reviewed-ordered-matchings) | Trace comparison at equal rank and tree normalization of labels. |
| support | [L74](../ledger/Yin_L_A0074_v1.md#one-diagonal-coefficient-of-a-bordered-pencil) | Motivation for recovering projection entries. |

### Decision reviewed-abelian-blocks

| Field | Value |
| --- | --- |
| date | 2026-12-23T14:19 |
| status | proved |
| reason | I accept the proof after R1376. Both (2) and the concluding argument now explicitly use the total absolute coefficient sum of A0006. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Integral rank, rational inverses and projections, effective finite tests, logarithmic bounds and the sign criterion. |
| argument | [Argument](#argument) | Reduction to scalar sums for singular rectangular blocks, projections, finite arithmetic and order certificates, and order elimination by compactness. |
| dependency | [C1419](Yin_C_A1419_v1.md#decision-reviewed-coset-expansions) | Finite fraction identities, scalar dichotomy, lower bound and sign with the binomial denominators. |
| dependency | [L6](../ledger/Yin_L_A0006_v1.md#affiliated-rank-and-the-kernel-dimension-statement) | Affiliated rank invariance under invertible row and column operations. |
| dependency | [HS07, U001](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Ring and determinant multiplicativity on affiliated operators. |
| dependency | [C513](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) | Summed matrix trace and shears. |
| dependency | [C1418](Yin_C_A1418_v1.md#decision-reviewed-ordered-matchings) | Trace comparison at equal rank and tree normalization of labels. |
| support | [L74](../ledger/Yin_L_A0074_v1.md#one-diagonal-coefficient-of-a-bordered-pencil) | Motivation for recovering projection entries. |
| review | [R1376](../audits/reviews/Yin_R_A1376_v1.md#finding) | Independent inspection of the full statement and proof, including singular blocks, projections, certificates and the two-order test, with the absolute sum convention clarified. |
