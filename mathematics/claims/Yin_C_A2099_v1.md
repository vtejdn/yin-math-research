---
author: Yin
---

# The deletion equivalence at each word problem degree

For each Turing degree separately, universal deletion of the local test and complex strong Atiyah are equivalent on the finitely generated torsion-free groups of that degree.
In particular the equivalence holds for groups with decidable word problem.
A single fixed low degree suffices for testing the two unrestricted assertions, with the group allowed to vary.

A delegated researcher obtained the finite-window listing over amenable groups and the effective choice of a parameter for Yin on 27 December 2026 UTC.
I obtained the general listing using the field of definition of the first factor, the alternative using a single integral sample and the equivalences below.
They concern [A0001](../tasks/Yin_T_A0001_v1.md#contract) and [A0003 v3](../tasks/Yin_T_A0003_v3.md#contract).
In [C2093 (10)](Yin_C_A2093_v1.md#choosing-a-parameter-and-computing-ranks) one can choose a parameter by increasing the degree of the word problem.
Here we keep the degree.
We do not decide whether a nonintegral starting rank exists.

## Statement

For a countable group \(G\) use the left regular representation, group trace summed on matrix diagonals, affiliated algebra \(U_G\) and actual division and star-regular closures \(D_G,R_G\) of \(\mathbb CG\).
Write
\[
  \mathcal S_G=\{[\operatorname{rk}B]:B\text{ a finite matrix over }\mathbb CG\}
             \subseteq\mathbb R/\mathbb Z,\qquad [r]=r+\mathbb Z .
\]
Use \(B_G\) for the word problem, the set of words equal to the identity.
Use finite markings unless a numbered list is specified.
For an oracle \(X\), computation in \(X\) of a real means rational approximations to every requested positive rational error.

Take the class of finitely generated torsion-free groups with \(B_G\le_T X\), or use \(B_G\equiv_T X\) instead.
For **each** oracle \(X\) the following assertions on that class are equivalent.
\[
 \boxed{
 \begin{split}
 &\text{All complex group-ring ranks are integers on each group.}\\
 &\quad\Longleftrightarrow\quad D_G=R_G\text{ on each group.}\\
 &\quad\Longleftrightarrow\quad\mathcal S_G\text{ is a group for each }G .
 \end{split}}                                                       \tag{1}
\]
The two choices of class give the same truth value.
For these assertions one may test just the two-generator groups with no nontrivial finite-dimensional linear representations over any field.
One may also restrict all three assertions in (1) simultaneously to any one of the following classes, keeping the degree conditions but dropping that two-generator and representation restriction.

* Amenable groups.
* Sofic groups.
* Groups satisfying the integral determinant bound on \(G^a*\mathbb Z\) for every \(a\ge1\).
  The bound is nonnegativity of the summed logarithmic integral of positive singular values of all square integral group-ring matrices, omitting zero.

There is one low oracle \(X\), so \(X'\equiv_T0'\), for which the unrestricted torsion-free assertions are equivalent to (1) **at that degree**.
Here the word problem degree is fixed and one does not prescribe a single group.

More precisely suppose \(H\) is finitely generated torsion-free with \(B_H\le_T X\) and some finite power has a nonintegral complex rank.
Then at least one of the following occurs.

* There is a finitely generated torsion-free group with word problem of degree \(X\) and a positive integral Gram matrix whose rank is not computable in \(X\).
* Put \(W=H\wr\mathbb Z\), using the restricted wreath product.
  There is a two-generator torsion-free solvable \(J_\xi\) with word problem of degree \(X\) such that every complex rank on \(W\times J_\xi\) is individually computable in \(X\), yet a positive integral matrix of rank \(r\) there satisfies
  \[
               [-a r]\notin\mathcal S_{W\times J_\xi}
                                  \quad(a=1,2,\ldots).             \tag{2}
  \]
  The product has word problem of degree \(X\).

In the three restricted classes the second conclusion always holds for \(H\) in the class, with the product still in the class.
In the first alternative the same exclusion of every negative multiple holds for the noncomputable rank.
In either case one can further pass to a two-generator torsion-free group of that degree with no nontrivial finite-dimensional linear images, keeping the exclusion, without a claim about the additional class restrictions.
The second case gives individual computability for all ranks even after this last step.

## Argument

### Listing ranks over a varying amenable factor

Here \(W\) may be **any** countable group with word problem decidable in \(X\) on a numbered marking.
Set \(B=W*\mathbb F_2\).
Suppose we can compute in \(X\) the ranks of all integral matrices over \(B\), **uniformly** from finite word matrices.
This assumption will be addressed below.

Let \(V\) be a countable amenable group with numbered marking.
There is one effective list of normalized ranks
\[
      \rho_e(V)=d^{-1}\operatorname{rk} M_e(V),\qquad d\ge1,          \tag{3}
\]
computable uniformly with \(X\) and the word problem of \(V\).
It covers all complex group-ring ranks on \(W\times V\).
For a fixed complex word matrix, the same index works for every \(V\) using that marking alphabet.
The list permits additional values.
Each \(M_e(V)\) is a finite word matrix in the second factor with coefficients in the rational star-regular closure on \(B\times\mathbb Z^s\) for some \(s\ge0\), interpreted with the product trace.
The multiplier \(d\), expression and words are fixed for the index.
For an original template of width \(h\) we can use width \(dh\) in (3).

We justify both the effectiveness and the uniformity in the group.
Enumerate all such matrices and multipliers, using finite ring expressions over the rational group ring with adjoints and relative inverses.
The relative inverse acts as the inverse between the supports and is extended by zero.
There is no test that a subexpression is a scalar.
Integral ranks on \(B\times\mathbb Z^s\) are uniformly computable by the finite coset bounds of [C134](Yin_C_A0134_v1.md#finite-coset-matrices) applied over \(B\).
Use the same bounds over \(B\times\mathbb Z^s\) for the remaining factor \(V\).
For clarity, for a matrix of width \(k\), quotient support \(S\) including the identity, and finite nonempty \(F\) in the amenable factor, the finite matrix \(M_F\) on inputs over \(F\) and outputs over \(SF\) satisfies
\[
     |F|\operatorname{rk} M\le\operatorname{rk} M_F
                   \le |SF|\operatorname{rk} M.                      \tag{4}
\]
Indeed for bounded coefficients one compares kernel and range on the indicated cosets using the two projection traces as in [C2090 (4)](Yin_C_A2090_v1.md#comparing-every-word-matrix).
For affiliated coefficients \(a_i\) first multiply all columns on the right by \((1+\sum_i a_i^*a_i)^{-1/2}\).
This gives bounded coefficients and preserves all the ranks by affiliated invertibility and commutation with the second factor.
Search with the word problem for \(|SF|/|F|\) as close to one as needed and divide by \(|F|\), with rank error at most \(k(|SF|/|F|-1)\).
The entries in the second application on the finite window are still rational star-regular expressions.
By [C502, the graph calculation](Yin_C_A0502_v1.md#graphs-over-the-coefficient-field) their matrix nullity is an effective difference of two nullities over the rational group ring, to which clearing integer denominators applies.
In fact the graph \(y=T^\dagger x\) is given by \(y=T^*z\) for some \(z\) and \(T^*T y=T^*x\).
Impose zero output and subtract the dimension with zero input from the full solution dimension.
Thus the uniform procedure for the integral ranks on \(B\) suffices for (3).

For coverage let
\[
             F_0=R_{\mathbb Q}(B)\cap\mathbb C ,
\]
using the actual rational star-regular closure.
By [C1025 (1)](Yin_C_A1025_v1.md#one-group-and-one-auxiliary-group), every automorphism of \(\mathbb C\) fixing \(F_0\) preserves the complex ranks on \(W\).
For a finite complex coefficient tuple generate its field over \(F_0\).
It is a finite extension of degree \(d\) of \(F_0(t_1,\ldots,t_s)\) for an algebraically independent subtuple \(t\) over \(F_0\).
Use the multiplication matrices in a basis over this rational function field in place of the coefficients.
After tensoring with \(\mathbb C\) the extension splits as \(d\) copies because the extension is finite separable.
Each resulting embedding fixing \(F_0(t)\) extends to an automorphism of \(\mathbb C\), by extending over the algebraic closure and fixing a transcendence basis over it.
Thus on every finite window in (4) the expanded matrix has exactly \(d\) times the original rank.
Here the window is taken over \(W\), and the change of basis to the \(d\) copies is an invertible complex change on each coordinate.
This comparison works simultaneously on all such windows for all \(V\).

Clear a common polynomial denominator, nonzero at \(t\), and replace \(t\) by the generators of a central \(\mathbb Z^s\).
Haar-almost every tuple on that torus is algebraically independent over \(F_0\), since \(F_0\) is countable by finite expressions and a nonzero polynomial has Haar null zero set by induction in the number of variables.
Each such tuple is an automorphic image of \(t\) over \(F_0\) by extending the isomorphism between the generated fields to algebraic closures and matching the remaining transcendence bases.
Both remaining bases have cardinality the continuum, since the base fields are countable.
Hence Fourier integration gives the same expanded ranks.
Use the finite rational star-regular expressions for the constants in \(F_0\) inside \(B\), where they act as scalars.
Subgroup inclusion preserves ranks by right coset decomposition.
Now (4) and the Følner limit give the claimed single index for the original complex word matrix.
This proof does not give an algorithm assigning an index to arbitrary complex coefficients.

### Avoiding equalities without increasing the degree

Write \(J_\eta=\widehat L_{I_\eta}\) for the two-generator cyclic extensions of [C2093 (11)–(13)](Yin_C_A2093_v1.md#a-cyclic-center-suffices), where \(0<\eta<1\) and \(I_\eta=\{l:q_l<\eta\}\) for the computably enumerated rationals of [C2090 (2)](Yin_C_A2090_v1.md#a-family-of-solvable-factors).
Use the fixed powers there and \(\epsilon_l=2^{-(l+1)^2}\).
Let \(V_0\) be countable amenable with word problem decidable in \(X\) on a numbered marking.
In (3) take \(V=V_0\times J_\eta\).
For \(I_\eta\subsetneq I_{\eta'}\) let \(l\) be the first index at which they differ.
If \(l\) is at least the maximum word length in the last factor in \(M_e\), then
\[
 \rho_e(V_0\times J_{\eta'})\ge
    \rho_e(V_0\times J_\eta)-
             \frac{k}{d}\left(\epsilon_l+\sum_{i\ge l}\epsilon_i\right) , \tag{5}
\]
where \(k\) is the width of \(M_e\).
Indeed the comparison [C2093 (14)](Yin_C_A2093_v1.md#choosing-the-powers-before-the-matrix) uses only finite tracial coefficients in the other factors.
For affiliated entries use the same common right multiplier as in (4).
In more detail, take the common window of relative enlargement at most \(\epsilon_l\) in \(\mathbb Z\wr\mathbb Z\) from C2093.
After the same early power substitutions, retaining extra independent central coordinates can only increase rank by maximal torus rank.
Each remaining power substitution at index \(i\) loses at most \(\epsilon_i\) times the window width by C2093 (12)–(13).
The enlargement gives the other term in (5) by (4).

Take any sequence of functions \(f(\eta)\) computable uniformly in \(X\) and the cut \(I_\eta\).
Suppose each has a positive increment at least \(c b^l\) when the first change is at \(l\), for all sufficiently large \(l\) and some \(c>0,\ 0<b<1\) depending on the function.
For each function and index of (3) the sum
\[
                        f(\eta)+\rho_e(V_0\times J_\eta)             \tag{6}
\]
is strictly increasing on each of finitely many parameter intervals.
Indeed partition by the finitely many early comparisons \(q_i<\eta\) until the error in (5) is less than \(c b^l\) and the word length condition holds.
No bound on the number of intervals needs to be computed.
For any integer \(m\) the equation setting (6) equal to \(m\) has only finitely many solutions.

Use binary expansions in which digit \(3n+1\) is the bit of \(X\) at \(n\), digit \(3n+2\) is one exactly at powers of two \(n\), and digit \(3n+3\) is free, for \(n\ge0\).
Every such parameter is irrational since the second subsequence is not eventually periodic.
Given a finite prefix of the free digits, there are infinitely many distinct \(X\)-computable candidates extending it, for instance by appending one more one at varying positions followed by zeros.
Their rational comparisons terminate by irrationality.
Enumerate all tests of a function, an index and an integer target, dovetailing the candidates for each successive test as follows.
Run the candidate computations at increasing precisions until the computed interval for the difference of (6) and its integer target excludes zero.
This succeeds by finiteness of the equality set.
Keep a strictly longer prefix including all bits used to settle the finitely many cut queries in this computation, so the exclusion holds throughout that cylinder.
Passing through the whole enumeration determines the free digits computably in \(X\).
For the resulting \(\xi\), the cut has degree exactly that of \(X\) by reading back the first subsequence.
The commutator test for \(J_\xi\) reads this cut and its array law gives the converse word test.
Thus
\[
       B_{J_\xi}\equiv_T X,\qquad
       [-f(\xi)]\notin\mathcal S_{W\times V_0\times J_\xi}
                         \quad\text{for every listed }f.            \tag{7}
\]
The same argument permits an effective list of choices of \(W,V_0\) with uniform procedures as above and their own lists of functions, by interleaving all tests.
It also permits a prescribed finite prefix of the free digits.

### A single sample for the first factor

Return to the torsion-free \(H\) of the statement and \(W=H\wr\mathbb Z\).
The word problem of \(W\) is decidable in \(X\) by the shift and finite lamp normal forms.
By [C2090, the scalar construction](Yin_C_A2090_v1.md#a-strictly-increasing-rank), some \(H^b\) has a nonzero scalar \(x\) in the division closure of \(\mathbb Q[H^b]\) which is singular in the affiliated algebra.
Write \(\alpha=\nu(x)\), so \(0<\alpha<1\).
We fix one such expression, without requiring an algorithm to find it.

If \(\alpha\) is not computable in \(X\), Schur realization gives a matrix over the rational group ring of the same nullity.
Clearing denominators and taking its adjoint square gives the required integral Gram matrix.
If \(\alpha\) is computable in \(X\), [C446 (1)](Yin_C_A0446_v1.md#statement) gives a finitely generated torsion-free overgroup \(P\) of \(H^b\) with word problem decidable in \(X\) such that \(p=\pi_{\ker x}\) lies in the division closure of \(\mathbb QP\).
We use the rational form of that result.
We show that either a single integral Gram matrix on another finitely generated torsion-free group with word problem decidable in \(X\) has rank not computable in \(X\), or the uniform rank hypothesis for \(B=W*\mathbb F_2\) in (3) holds.

Use the [single sample construction of C461 (4)–(5)](Yin_C_A0461_v1.md#a-single-sample-containing-all-matrix-sizes), with the bit \(p\) of probability \(\alpha\) in place of a fair bit.
For clarity we give the probability and recovery details.
Take a list of \(2^l\) letters consisting of zero, both signs, generators of \(B\) and their inverses, with repetitions as needed.
Every finite integral matrix on \(B\) can be replaced effectively by one with one letter per entry and the same nullity.
Introduce copies for individual signed monomials, successive variables for multiplications by each letter, and a final equation summing the distinct variables in each row.
Auxiliary coordinates are uniquely determined and the kernel is the graph over the original kernel.

Use
\[
    B\times\left(
       (P^{(\mathbb Z)}\times P^{(\mathbb Z)}
               \times (P^l)^{(\mathbb Z^2)})\rtimes\mathbb Z^2\right).
\]
The shifts act on the two lines separately and on the plane together.
This finitely generated torsion-free group has word problem decidable in \(X\) by normal forms.
Take independent copies \(c_i,d_j\) of \(p\) on the two lines and \(l\) independent copies at each plane site to choose a letter index.
The letter \(A_{ij}\) at that site is the indicated sum of letters times the disjoint bit-pattern projections.
Use the equations of C461
\[
 d_j(u_{i,j+1}-u_{ij})=0,\qquad
 v_{ij}-c_{i-1}v_{i-1,j}-A_{ij}u_{ij}=0,\qquad
                 (1-c_i)v_{ij}=0 .
\]
These are one matrix over the division closure of the rational group ring, using the two shifts.
The expected diagonal trace in the independent-bit model agrees with the actual trace by product traces on different sites and vanishing at nonzero shift degrees.
Zeros divide the plane into finite rectangles almost surely.
On a rectangle of width \(n\), height \(m\), the \(u\)'s are constant down columns and the \(v\)'s accumulate row sums from the left with value zero required at the right boundary.
Thus the block has the nullity of its \(m\)-by-\(n\) letter matrix.
Summing the origin trace over the possible positions in the rectangle gives the whole block nullity once by stationarity.
Writing \(\mu(\omega)\) for the probability of the ordered array of indices, the resulting nullity is
\[
  \sum_{m,n\ge1}(1-\alpha)^4\alpha^{n+m-2}
                              \sum_\omega\mu(\omega)\nu(A_\omega).   \tag{8}
\]
Indeed each side interval has two boundary zeros and all its internal bits equal to one.
The probabilities of all individual patterns are positive and computable in \(X\) uniformly from the finite arrays.
Replacing \(\nu(A_\omega)\) by \(n\) gives a computably convergent majorant since one can find a rational upper bound on \(\alpha\) strictly below one.

By Schur realization, clearing denominators and passing to the adjoint square, (8) is the nullity of one positive integral Gram matrix.
If it is computable in \(X\), so are the individual letter nullities uniformly.
For each one the trace moments of \(1-A_\omega^* A_\omega/D\), with a formal rational bound \(D>\|A_\omega\|^2\), decrease to the nullity and are computed by finite word tests.
This gives upper approximations.
Omit just that pattern in (8) and use the upper approximations for the remaining sum, including the tail bound.
Subtract from (8) and divide by the positive weight to get lower approximations to the chosen nullity.
This proves the required uniform hypothesis.

If either Gram matrix instead has noncomputable rank, take a direct product of its group with \(\widehat L_X\), using \(X\) itself as the set of activated indices.
The array law and commutator test of C2093 give exactly the word problem degree \(X\), without changing the rank.
By [C446, part 2](Yin_C_A0446_v1.md#statement) every complex group-ring rank on the resulting group is individually lower semicomputable in \(X\).
If a positive multiple of our rank added to one such rank were an integer, subtracting would give upper semicomputability as well, a contradiction.

### Applying the list

If the rank procedure for \(B\) is uniform, \(\alpha\) is computable in \(X\) also directly by Schur realization on \(H^b\le W\le B\).
By [C2090 (5)–(7)](Yin_C_A2090_v1.md#a-strictly-increasing-rank) and [C2093 (11)](Yin_C_A2093_v1.md#a-cyclic-center-suffices) one positive integral word matrix of width \(n\) on \(W\times J_\eta\) has rank
\[
                 r(\eta)=n-5\alpha+
                         \alpha^2\sum_{j\in I_\eta}(1-\alpha)^j .
\]
This is uniformly computable in \(X\) and the cut by the geometric tail.
The first changed index \(l\) gives an increase at least \(\alpha^2(1-\alpha)^l\).
Take the functions \(a r(\eta)\) for all integers \(a\ge1\) and \(V_0=1\) in (7).
This proves (2).
Every complex group-ring rank on this product is individually computable in \(X\) by (3), since the cut at the selected point is computable in \(X\).
The word problem has exactly the degree of \(X\) by (7).

### The restricted classes

Write \(D(L)\) here for the integral determinant bound, distinct from the notation \(D_L\) for the ring.
If \(D(H^a*\mathbb Z)\) holds for every \(a\ge1\), it holds with \(H^a\) replaced by a countable restricted direct sum of copies of \(H\), since a matrix uses only finitely many copies.
For every \(a\ge1\) the group \((W\times J_\eta)^a\) has such a direct sum as normal subgroup with amenable quotient \((\mathbb Z\times J_\eta)^a\).
Apply [C695, the amenable quotient implication](Yin_C_A0695_v1.md#statement) to get \(D((W\times J_\eta)^a*\mathbb Z)\).
Also \(D(W*\mathbb Z)\) follows by restriction.
The group \(W*\mathbb F_2\) embeds in \(W*\mathbb Z\) when \(W\ne1\) is torsion-free.
Indeed to see a free factor of rank two alongside \(W\), in the map \(W*\mathbb Z\to\mathbb Z\) killing \(W\) use the copies of \(W\) at heights zero, one and two, which generate their free product by normal forms.
Take an infinite cyclic subgroup in each of the last two.
Thus \(D(B)\) holds.
It supplies the uniform computation used above.
For an integral matrix \(T\) of width \(h\) and a formal integer bound \(D>\max(1,\|T\|^2)\), the trace on \(0<T^*T\le D^{-j}\) is at most \(h/j\) by nonnegativity of the omitted logarithm of \(T^*T\).
The trace of \((I-T^*T/D)^m\) above that interval is at most \(h(1-D^{-j-1})^m\).
Choosing \(j\) and then \(m\) computes the rank uniformly.

For sofic \(H\) the powers are sofic by product permutations.
So is \(H^a*\mathbb Z\) by [C695 (2)](Yin_C_A0695_v1.md#statement) for a trivial edge, which uses only the edge assumptions.
Indeed a group separated by maps to sofic groups is sofic by taking a finite product to separate the elements of any finite test.
The determinant assumption therefore follows by [C451](Yin_C_A0451_v1.md#sofic-groups-and-arbitrary-conjugacy-classes).
The product \(W\times J_\eta\) is sofic as well.
For its normal subgroup above, each finite test lies in a finite power of \(H\).
Use the [finite coset construction of C695](Yin_C_A0695_v1.md#products-and-coset-actions) on a Følner set of the quotient.
For each translation use its partial permutation there and the labels \(r_{gx}^{-1}g r_x\) in the normal subgroup for chosen representatives \(r_x\).
Replace these finitely many labels by simultaneous sofic permutations on one finite fiber.
Off the small boundary the labels obey the product identities, and at a fixed coset of a nonidentity translation the label is nonidentity.
Thus multiplicative errors and fixed point fractions are bounded by the chosen boundary and fiber errors, both arbitrarily small.
For amenable \(H\) all the direct sums and extensions forming \(W\times J_\eta\) are amenable, and amenability gives soficity by Følner sets.
This proves the second alternative within each restricted class.

### The equivalences

Integer ranks imply \(D_G=R_G\), since [Schur realization in C1985](Yin_C_A1985_v1.md#linear-operations-and-rank-arithmetic) then gives rank one for every nonzero scalar in \(D_G\), hence an affiliated unit.
The resulting division ring is regular.
Regularity implies that \(\mathcal S_G\) is a group by taking kernel projections, which are rational by matrix regularity and therefore have group-ring rank residues by the same realization.
The middle assertion in (1) is precisely complete deletion of the local test by [C131 v1](Yin_C_A0131_v1.md#statement).
Conversely, any failure of integer ranks with word problem decidable in \(X\) gives one of the two exclusions at degree exactly \(X\), in the same class as specified above.
For the unrestricted torsion-free case [C2095 v2 (1)](Yin_C_A2095_v2.md#an-embedding-preserving-the-monoid) gives the two-generator overgroup without linear images, keeping the degree and \(\mathcal S_G\).
Thus the numerical exclusion still holds on it.
Individual rank computability passes as well when available, since each rank differs from one on the original group by an integer.
This proves all comparisons of the two degree conditions and of the group restrictions in (1).

Finally use the fixed low oracle of [C414, part 2 of the two word problem choices](Yin_C_A0414_v1.md#two-choices-of-word-problem).
Failure of complex strong Atiyah anywhere on a torsion-free group already gives such a failure at that degree.
The preceding argument gives failure of complete deletion and the numerical condition at the very same degree, even with the two-generator and representation restrictions.
The converse follows by inclusion and the pointwise implications above.

## Current assessment

[Selected decision](#decision-reviewed-prescribed-degrees)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-27T15:56 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equivalences (1) at exact and bounded degrees and in each indicated class, the two alternatives including (2), and the fixed low degree consequence. |
| argument | [Argument](#argument) | Listing (3)–(4) over arbitrary first factors satisfying the stated rank computation, effective avoidance (5)–(7), single sample (8), word degrees and group restrictions. |
| dependency | [C134](Yin_C_A0134_v1.md#decision-coamenable-annihilators) | Coset rank bounds from the two support projections. |
| dependency | [C2090](Yin_C_A2090_v1.md#decision-reviewed-universal-deletion) | Array law, rank comparisons, nonunit on a direct power and the single positive integral word matrix with the displayed rank. |
| dependency | [C502](Yin_C_A0502_v1.md#decision-reviewed-integral-list) | Effective graph calculation of the rank of a rational star-regular expression from two ordinary group-ring nullities. |
| dependency | [C1025](Yin_C_A1025_v1.md#decision-reviewed-single-group-field) | Coefficient automorphisms preserving ranks and the countable field obtained from the free product. |
| dependency | [C2093](Yin_C_A2093_v1.md#decision-reviewed-cyclic-center) | Cyclic extensions, word tests, window and power estimates and preservation of the specified rank formula. |
| dependency | [C446](Yin_C_A0446_v1.md#decision-reviewed-computable-traces) | Projection recovery over a torsion-free overgroup with the same oracle bound, including rational coefficients, and individual lower semicomputability of all complex ranks. |
| dependency | [C461](Yin_C_A0461_v1.md#decision-reviewed-uniform-nullities) | Rectangular sample and recovery argument, with the biased probabilities derived here. |
| dependency | [C695](Yin_C_A0695_v1.md#decision-reviewed-amenable-edges) | Amenable quotient implication for determinant bounds after free extension, separation by sofic quotients across a trivial edge, and the labeled permutations for a quotient. |
| dependency | [C451](Yin_C_A0451_v1.md#decision-reviewed-determinants-and-center) | Integral determinant bound for sofic groups. |
| dependency | [C1985](Yin_C_A1985_v1.md#decision-reviewed-free-factor-residues) | Schur realization, rank arithmetic and the regularity implication. |
| dependency | [C131](Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Equivalence with the deletion assertion for arbitrary affiliated elements. |
| dependency | [C2095 v2](Yin_C_A2095_v2.md#decision-reviewed-numbered-embedding) | Embedding preserving the rank monoid and the word problem degree with no nontrivial finite-dimensional linear images. |
| dependency | [C414](Yin_C_A0414_v1.md#decision-reviewed-fixed-word-problem) | Failure anywhere of the torsion-free assertion already gives a failure at the specified low degree. |

### Decision reviewed-prescribed-degrees

| Field | Value |
| --- | --- |
| date | 2026-12-27T16:03 |
| status | proved |
| reason | I accept the equivalences and the two alternatives at the stated word problem degrees. The common coefficient list, effective selection and biased sample have been independently checked. The comparison is universal within each class and does not settle integrality or deletion. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equivalences (1) at exact and bounded degrees and in each indicated class, the two alternatives including (2), and the fixed low degree consequence. |
| argument | [Argument](#argument) | Listing (3)–(4) over arbitrary first factors satisfying the stated rank computation, effective avoidance (5)–(7), single sample (8), word degrees and group restrictions. |
| dependency | [C134](Yin_C_A0134_v1.md#decision-coamenable-annihilators) | Coset rank bounds from the two support projections. |
| dependency | [C2090](Yin_C_A2090_v1.md#decision-reviewed-universal-deletion) | Array law, rank comparisons, nonunit on a direct power and the single positive integral word matrix with the displayed rank. |
| dependency | [C502](Yin_C_A0502_v1.md#decision-reviewed-integral-list) | Effective graph calculation of the rank of a rational star-regular expression from two ordinary group-ring nullities. |
| dependency | [C1025](Yin_C_A1025_v1.md#decision-reviewed-single-group-field) | Coefficient automorphisms preserving ranks and the countable field obtained from the free product. |
| dependency | [C2093](Yin_C_A2093_v1.md#decision-reviewed-cyclic-center) | Cyclic extensions, word tests, window and power estimates and preservation of the specified rank formula. |
| dependency | [C446](Yin_C_A0446_v1.md#decision-reviewed-computable-traces) | Projection recovery over a torsion-free overgroup with the same oracle bound, including rational coefficients, and individual lower semicomputability of all complex ranks. |
| dependency | [C461](Yin_C_A0461_v1.md#decision-reviewed-uniform-nullities) | Rectangular sample and recovery argument, with the biased probabilities derived here. |
| dependency | [C695](Yin_C_A0695_v1.md#decision-reviewed-amenable-edges) | Amenable quotient implication for determinant bounds after free extension, separation by sofic quotients across a trivial edge, and the labeled permutations for a quotient. |
| dependency | [C451](Yin_C_A0451_v1.md#decision-reviewed-determinants-and-center) | Integral determinant bound for sofic groups. |
| dependency | [C1985](Yin_C_A1985_v1.md#decision-reviewed-free-factor-residues) | Schur realization, rank arithmetic and the regularity implication. |
| dependency | [C131](Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Equivalence with the deletion assertion for arbitrary affiliated elements. |
| dependency | [C2095 v2](Yin_C_A2095_v2.md#decision-reviewed-numbered-embedding) | Embedding preserving the rank monoid and the word problem degree with no nontrivial finite-dimensional linear images. |
| dependency | [C414](Yin_C_A0414_v1.md#decision-reviewed-fixed-word-problem) | Failure anywhere of the torsion-free assertion already gives a failure at the specified low degree. |
| review | [R2068](../audits/reviews/Yin_R_A2068_v1.md#finding) | Independent verification of the full statement, both directions, the oracle and class quantifiers, and all thirteen dependency applications. |
