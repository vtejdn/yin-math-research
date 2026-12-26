---
author: Yin
---

# Exponentials on abelian subgroups without relatively rigid elements

For the power series of \(\exp(h)\) at a group element \(h\) of infinite order, one can test rank against an event on an auxiliary probability space.
Use several exponentials with different scalar coefficients and the **same** event.
For suitable coefficients the rank of the resulting row is as large as possible on each invariant part of the action of \(h\).
This gives a transcendental extension of the [algebraic coefficient test of C1374](Yin_C_A1374_v1.md#statement).

I obtained the result for Yin on 26 December 2026 UTC for [A0003](../tasks/Yin_T_A0003_v3.md#contract) on [S13](../strategies/Yin_S_A0013.md#route).
In particular, on a cyclic subgroup where relative property (T) fails, the exponential parameter of [C2002](Yin_C_A2002_v1.md#two-choices-of-translates) has no nonzero real exceptions.
The proof does not give full descent of the rank closure on this subgroup.

## Statement

Let \(A\le G\) be an abelian subgroup of a discrete group satisfying
\[
           (G,\langle a\rangle)\ \text{does not have relative property (T)}
                              \quad(1\ne a\in A).                     \tag{1}
\]
In particular \(A\) is torsion-free.
Use left convolution, the canonical tracial state, the affiliated algebra \(U_G\) of the group von Neumann algebra and the rank closure \(E_G\) of the actual star-regular closure of \(\mathbb CG\).
Use \(U_A=L^0(\widehat A)\) with Haar probability measure, \(K=\operatorname{Frac}\mathbb CA\), and the ring \(\mathcal A_A\subset U_A\) of all measurable elements algebraic over \(K\), as in C1374.

For any nonscalar \(P\in\mathbb CA\), let \(y=\exp(P)\) by the ordinary exponential series.
Then no nonzero polynomial over the field \(E_G\cap U_A\) vanishes at \(y\) on a set of positive measure.
More precisely,
\[
   \boxed{\quad E_G\otimes_K \mathcal A_A[Y]\longrightarrow U_G,
                  \qquad X\otimes f\longmapsto X f(y)
                     \quad\text{is injective}.\quad}                \tag{2}
\]
Here \(Y\) is one polynomial indeterminate, and the map is linear with the indicated order of multiplication.
In particular the powers of \(y\) are linearly independent on the left over \(E_G\).
If \(h\in G\) satisfies (1) on its cyclic subgroup, one can take \(P=t(h+h^{-1})\) for **every** real \(t\ne0\) in the two range tests [C2000 (2)–(3)](Yin_C_A2000_v1.md#a-criterion-with-one-tuple) for any finite marking of \(G\).
The conclusion concerns exact detection of nonzero rows and does not require the quantitative rank fraction for every such \(t\).

Here is the rank calculation used in the proof.
Let a measure-preserving invertible transformation act on a probability space, let \(V\) be the implementing unitary of the tracial crossed product by \(\mathbb Z\), let \(D\) be an event projection and let \(d\) be its conditional probability given the invariant sigma algebra.
For complex numbers \(\lambda_1,\ldots,\lambda_l\) algebraically independent over \(\mathbb Q\), \(l\ge1\),
\[
 \operatorname{rk}\big[\,e^{\lambda_1 V}D\ \cdots\
                     e^{\lambda_l V}D\,\big]
                       =\int \min(1,l d).                            \tag{3}
\]
The crossed product trace is the integral of the identity coefficient, summed on matrix diagonals.
This holds also for actions with periodic orbits and for nonergodic actions.

## Argument

### Several columns on the same event

Rank in (3) is at most the right hand side.
Cut by the invariant event where \(ld\le1\) and its complement.
On the former use \(l\) times the input trace of \(D\), on the latter use the trace of the output space.

For the lower bound consider the row with each \(\lambda_j\) replaced by \(z\lambda_j\).
It is entire in the norm topology.
Its rank is constant on \(|z|=1\) by the trace-preserving character twists of the crossed product, which fix \(D\) and multiply \(V\) by any phase.
Therefore the rank at every complex parameter is at most this constant.
Here and below use [the analytic rank bound of C852](Yin_C_A0852_v1.md#nullities-and-the-potential-of-a-curve) in the form proved at [C1374 (5)](Yin_C_A1374_v1.md#transporting-an-algebraic-root).
A rank upper bound on a nontrivial circular arc or a real interval persists throughout a connected domain of norm holomorphy.
For an interval the same rectangle proof there uses the original coordinate.
For rectangular matrices pad by zeros and use the same summed trace.

Fix an integer \(L\ge1\).
Repeat the algebra in \(L\)-by-\(L\) matrices with \(D\) repeated diagonally and \(V\) replaced by \(V\) times the cyclic shift on \(0,\ldots,L-1\).
This preserves ranks with matrix trace divided by \(L\), since diagonalizing the shift gives a direct sum of character twists.
Conjugate by the diagonal with entries \(V^{-i}\) on the left and \(V^i\) on the right, with \(i\) starting at zero.
Now \(D\) is diagonal with entries \(D_i=V^{-i}DV^i\).
The shift has entries one on the steps \(i\mapsto i+1\) and \(V^L\) on returning to zero.
For \(z\ne0\) multiply row \(r\) on the left by \(z^{-r}\), and column \(i\) in each of the \(l\) blocks on the right by \(z^i\).
Rank is unchanged.
Every term from a power of the shift has a factor \(z^{kL}\) where \(k\) is the number of returns to zero along that path.
The resulting matrices tend in norm at zero to the following matrix over the probability space:
\[
         B_{r,(j,i)}=
          \begin{cases}
           \lambda_j^{r-i} D_i/(r-i)!,&r\ge i,\\
           0,&r<i .
          \end{cases}                                                \tag{4}
\]
Indeed the exponential series for the terms with \(k\ge1\) are dominated by their absolute series for \(|z|\le1\) and tend to zero.
Lower semicontinuity of rank gives the integral of the ordinary rank of (4), divided by \(L\), as a lower bound for the left hand side of (3).
One can see the semicontinuity by testing on a spectral space bounded below at a positive threshold and letting the threshold decrease to zero.
Pointwise rank gives rank over the probability space by spectral calculus.

### The nonzero minors

At a point of the probability space keep the columns with \(D_i=1\).
The rank of (4) is the largest number of these columns that can be assigned distinct rows \(r\ge i\).
The upper bound follows from the determinant expansion.
For the reverse choose any feasible square minor, with each chosen column assigned an allowed row.
For one block consider the matrix with entries \(t^{r-i}/(r-i)!\), with the same zeros as in (4).
For increasing row list \(R\) and increasing column list \(I\) its minor is nonnegative for \(t\ge0\), and positive for \(t>0\) whenever the respective rows are at least the respective columns.
At zero this follows for nonnegativity from the identity matrix.
The derivative of the minor is a sum of minors with one row index decreased by one, omitting a zero derivative at row zero and any duplicate rows.
The remaining indices stay in increasing order.
Induct on the sum of the row indices for nonnegativity.
For positivity the equal lists give a triangular matrix with diagonal one.
Otherwise decreasing the first row strictly larger than its corresponding column gives a feasible term with no duplicate row, so the derivative is positive at \(t>0\).
The empty minor equals one.

Expand the chosen minor of (4) by blocks of columns.
The exponent of \(\lambda_j\) is the sum of the assigned row indices in block \(j\) minus the sum of its column sites.
Among feasible partitions of the chosen rows into these blocks, a unique partition maximizes the vector of exponents in lexicographic order.
In fact assign to all columns after the first block, sorted together by their sites, the earliest available feasible rows successively.
Their increasing list is componentwise at most every other feasible list for these columns, by induction over that sorted order.
A pairing can always be sorted by uncrossing two inverted assignments.
The unused rows are therefore componentwise at least those for the first block of any feasible partition.
They are feasible for that block and uniquely maximize its sum.
Repeat on the remaining blocks.
For this exponent vector the coefficient is, up to sign, the product of the positive single-block minors at \(t=1\).
Hence the polynomial is nonzero and the assumed algebraic independence gives a nonzero value.

To perform a maximum assignment, at time \(i\) add \(lD_i\) columns to the waiting list, then assign row \(i\) to one waiting column whenever possible.
The number left after the last row is
\[
          M_L=\max_{0\le a\le L}\sum_{i=a}^{L-1}(l D_i-1),
\]
by iteration of the update \(m\mapsto\max(0,m+lD_i-1)\) starting from zero.
Each suffix gives this lower bound on the number necessarily left, so the assignment is optimal.
We have \(M_L/L\to(ld-1)_+\) in \(L^1\).
Indeed the suffixes of length \(\lfloor t L\rfloor\) for fixed \(0<t\le1\), divided by \(L\), converge in \(L^2\) to \(t(ld-1)\) by the mean ergodic argument in [C547](Yin_C_A0547_v1.md#asymptotically-invariant-functions-on-the-circle), since changing the start is an isometry fixing \(d\).
Take the maximum on a finite mesh including zero and one.
The error for a mesh of width \(1/b\) is at most \(l/b+2l/L\) by the bounded increments.
Let \(L\) and then \(b\) tend to infinity.
The total number of columns divided by \(L\) tends in \(L^1\) to \(ld\), giving the desired lower bound in (3).

### A bounded algebraic degree for an additive family

First suppose \(G\) countable.
Use [the field of C1374 (4)](Yin_C_A1374_v1.md#a-field-preserved-by-all-rotations) in \(U_A\), denoted by \(F\).
Recall its precise properties.
It contains \(E_G\cap U_A\) and is invariant under every rotation \(a\mapsto\chi(a)a\), \(\chi\in\widehat A\).
For each \(1\ne h\in A\) and rational \(0<\delta<1\), in the crossed products for the [events of C547 (8)–(9)](Yin_C_A0547_v1.md#commutators-in-rank) one has
\[
           d_j\longrightarrow\delta\quad\text{in }L^2,\qquad
           \operatorname{rk}[D_j,f]\longrightarrow0\quad(f\in F).   \tag{5}
\]
Here \(D_j\) is the event, \(d_j\) its conditional probability given the invariants of \(h\), and the ambient crossed products are by \(A\).
For rows involving \(D_j\) and \(h\) alone one can work in the crossed product by \(\langle h\rangle\), since the trace is preserved on inclusion.
All ring and rank statements about \(F\) use the whole collection of tests, including those at the other elements.

We prove the stronger assertion that no nonzero polynomial over \(F\) vanishes at \(y\) on a set of positive measure.
Suppose one of degree \(d_0\ge1\) vanishes on \(B\subset\widehat A\) of measure \(\beta>0\).
The same degree bound holds on the corresponding rotated set for any rotation of \(y\), with coefficients in \(F\).
This holds for the reciprocal too by reversing the polynomial.
A field in \(U_A\) with the same unit embeds upon restriction to any set of positive measure, since its nonzero elements are units in \(U_A\).
We can therefore use monic polynomials on the indicated sets.

### Rotations close to finitely many fixed characters

Ignore the constant term of \(P\), which only multiplies \(y\) by a scalar.
Choose an integer homomorphism on the finitely generated free abelian subgroup generated by its support which separates the union of the support, the inverse support and the identity.
In coordinates, successive integral powers of a sufficiently large number as coefficients of the homomorphism avoid the finitely many forbidden equations.
Extend it as a real homomorphism \(v\) on \(A\), adjoining one generator at a time.
If a positive multiple of a new generator is in the preceding subgroup, the smallest such multiple prescribes its real value by division, which respects all the relations.
Otherwise any value works.
Put \(\chi_t(a)=e^{\mathrm i t v(a)}\).
Let \(k\) be the largest absolute integer value on the support, reversing \(v\) if necessary so some \(h\) there has value \(k\).
At \(-k\) only \(h^{-1}\) is possible in the support.
Let \(a\ne0,b\) denote their respective coefficients, using \(b=0\) in the absence of the inverse.
Put
\[
             Y(w)=\exp(a w h+b\bar w h^{-1}),\qquad w\in\mathbb C .
\]

Fix any small \(\xi>0\).
The map
\[
 (t_1,\ldots,t_{2k})\longmapsto
           \left(\sum_{j=1}^{2k}e^{\mathrm i n t_j}\right)_{1\le n\le k}
\]
has invertible real derivative at some \(t^0\in(-\xi,\xi)^{2k}\).
Indeed its possible columns \((\mathrm i n e^{\mathrm i n t})_{n=1}^k\) span \(\mathbb C^k\) over the reals even on this interval, since a real functional vanishing on them gives a trigonometric polynomial zero on an interval and hence zero in all coefficients.
Choose \(2k\) independent columns there.
By [the real implicit function theorem](../audits/literature/dO14/Yin_U001.md#do14-u001), the difference from the value at \(t^0\) can be prescribed arbitrarily in a ball about zero while keeping all coordinates in that interval.
For any character \(\chi\), prescribe the difference zero in the first \(k-1\) slots and \(w/\chi(h)\) in the last.
Negative frequencies give the conjugates.
Thus for all \(w\) in a disk about zero of radius independent of \(\chi\), \(Y(w)\) is the product of the \(2k\) rotations of \(y\) at \(\chi\chi_{t_j}\) divided by those at \(\chi\chi_{t^0_j}\).
On the intersection of the corresponding \(4k\) rotated sets this gives algebraicity of degree at most \(D_0=d_0^{4k}\).
Indeed products of the powers below \(d_0\) of the \(4k\) factors span their algebra over \(F\), by their monic equations.
Only positive-measure intersections need to be considered.

Choose an integer \(m\ge1\), put \(D=m D_0\), \(l=D+1\), \(\delta=1/(2l)\), and take \(m\) large enough for \((1-\beta)^m<\delta/4\).
Take \(m\) fixed rotations of \(B\) whose union misses measure less than \(\delta/4\), using the average of the missed measure for \(m\) independent Haar rotations.
For any fixed finite count \(J\), one can now take a disk about zero such that for every list of at most \(J\) points \(w\) of the disk, **on one common set** of measure greater than \(1-\delta/2\) all the corresponding \(Y(w)\) are algebraic over \(F\) of degree at most \(D\).
In fact take \(\xi\) so small that rotation by each \(\chi_t\), \(|t|<\xi\), changes \(B\) by less than \(\delta/(16 k m J)\) in measure.
This is possible by continuity on finite character sums and their density in trace Hilbert space.
For each fixed rotation intersect all the sets needed for the \(J\) representations above, and then take the union over the \(m\) rotations.
The extra missed measure is less than \(\delta/4\) by summing the errors.
For each \(w\) multiply the at most \(m\) monic equations on the different intersections to obtain one equation on this union.
Null intersections can be discarded.
The disk may shrink with \(J\), and the common set may depend on the list.

### A finite list for the algebraic degree argument

Set \(R=D^l,\ q=(R^2)!\).
For \(l\) points \(w_i\), use the preceding assertion on the list
\[
     w_i,\qquad w_i/q,\qquad
                   \sum_{i=1}^{l} j_i w_i/q\quad(0\le j_i<R^2,\ j_i\in\mathbb Z).
\]
Its length is bounded by \(2l+(R^2)^l\).
Take all \(w_i\) in a sufficiently small common open disk so these finitely many combinations lie in the prescribed disk.
On the resulting set \(B_*\) of measure greater than \(1-\delta/2\) work in the ring of measurable functions restricted to \(B_*\).
There the algebra \(C=F[Y(w_i):1\le i\le l]\) has dimension \(r\le R\) and is reduced.
It is a finite product of finite field extensions of \(F\).
As in [the field argument of C1374](Yin_C_A1374_v1.md#relations-with-algebraic-coefficients-on-the-right), adjoining the generators successively gives this decomposition by factoring the square-free minimal polynomial over each preceding field component.
In characteristic zero the dimension \(r\) is the number of unital \(F\)-homomorphisms to an algebraic closure of \(F\), by extending over the distinct roots at each stage.
Each such map extends to the larger algebra generated by the \(Y(w_i/q)\), since it contains \(C\) and adjoining algebraic generators over each component again amounts to choosing roots.
Choose one extension for each of the \(r\) maps.
The images of the \(Y(w_i/q)\) are nonzero since the elements are units in the finite algebra by injective multiplication.

For each two different maps there is an \(i\) at which the ratio of these extended images has order greater than \(R^2\), allowing infinite order.
Otherwise the \(q\)-th powers would agree on all the generators of \(C\).
Choose independent uniform integers \(0\le j_i<R^2\).
The probability the maps agree on \(Y(\sum_i j_i w_i/q)\) is at most \(1/R^2\) by conditioning on the other integers, since \(Y\) takes addition to multiplication.
Summing over pairs leaves a choice with \(r\) distinct values.
The polynomial of degree at most \(D\) satisfied by this one element forces \(r\le D\).
Thus the \(l\) functions \(Y(w_i)\) are linearly dependent over \(F\) on \(B_*\).

### Passing from real parameters to a single direction

Use (5) at \(h\) and this \(\delta\).
For each list from the open disk, normalize one coefficient of the dependence to one.
The corresponding \(Y(w_i)\) is a sum of the others times coefficients \(f\in F\) on the right, with an error supported on the complement of \(B_*\) and hence of rank less than \(\delta/2\).
After multiplication on the right by \(D_j\), replace each \(fD_j\) by \(D_j f\).
The rank of this additional error tends to zero by (5), even when the \(f\) are unbounded.
All the remaining terms lie in the image over affiliated columns of the other \(l-1\) entries.
This gives
\[
        \limsup_j\operatorname{rk}
          [\,Y(w_1)D_j\ \cdots\ Y(w_l)D_j\,]\le(l-1)\delta+\delta/2 . \tag{6}
\]
There is no uniformity requirement on the relations as the tuple varies.

Write \(w_i=s_i+\mathrm i t_i\).
Replace \(w_i,\bar w_i\) in the exponential by \(s_i+\mathrm i t_i,s_i-\mathrm i t_i\), now treating \(s_i,t_i\) as complex variables.
The resulting rows are norm entire in each variable for each \(j\).
The upper bound (6) persists for all such complex choices.
Indeed start with a closed real box of positive side length inside the parameter region.
For one variable with all other arguments fixed, there is one point of the real interval at which each row attains its own supremal rank over the complex plane, simultaneously for all \(j\).
For each row and each positive integer \(m'\), the strict superlevel of the supremum minus \(1/m'\) is relatively open on that interval by lower semicontinuity.
It is dense there by the analytic rank bound used above.
One can choose a point in the countable intersection by nested closed subintervals with nonempty interior.
The bound at this point gives the upper bound on the limit superior everywhere.
Repeat one variable at a time.

In particular take \(s_i-\mathrm i t_i=0\), \(a(s_i+\mathrm i t_i)=\lambda_i\) with the \(\lambda_i\) algebraically independent over \(\mathbb Q\).
These choices exist since the algebraic closure in \(\mathbb C\) of each finitely generated field over \(\mathbb Q\) is countable.
Now (3) and \(d_j\to\delta\) give limit \(l\delta\), contradicting (6).
This proves that **every** nonzero polynomial in \(y\) with coefficients in \(F\) is nonzero almost everywhere.

### Coefficients from the whole ambient group

As in [the argument of C1374](Yin_C_A1374_v1.md#relations-with-algebraic-coefficients-on-the-right), take the countable amalgam \(\Omega=*_{A,j\ge1}G_j\) of copies of \(G\).
It still satisfies (1) by pulling back the representations along the fold homomorphism identical on \(A\).
Put \(F'=E_\Omega\cap U_A\).
By the result just proved applied on \(\Omega\), every nonzero polynomial over \(F'\) at \(y\) is nonzero on every set of positive measure in the sense of not vanishing almost everywhere there.
By C1374, \(K\) is relatively algebraically closed in \(F'\).

First the multiplication and evaluation map
\[
               F'\otimes_K\mathcal A_A[Y]\longrightarrow U_A
\]
is injective.
For any finite list of algebraic coefficients take the \(K\)-algebra they generate in \(U_A\).
It is a finite product of finite field extensions of \(K\).
The field argument of C1374 shows that tensoring it with \(F'\) keeps each factor a field and the multiplication map embeds the product in \(U_A\), with the original factor idempotents.
On each factor \(y\) restricted to its support cannot satisfy a nonzero polynomial over that field.
Otherwise the algebra generated by that restriction over the factor field would be finite-dimensional over \(F'\), forcing a polynomial over \(F'\) to vanish on the positive-measure support.
This gives injectivity including the indeterminate.

Now represent a tensor in (2) by an ambient row \(X\) over \(E_G\) paired with a column of elements linearly independent over \(K\) in \(\mathcal A_A[Y]\).
Call its evaluated column \(B\).
Suppose \(XB=0\).
The right support \(p\) of \(X\) is over \(E_G\) and \(pB=0\).
By [the expected support calculation of C545](Yin_C_A0545_v1.md#the-expected-support-over-an-abelian-subgroup), the join of all copies of \(p\) in \(\Omega\) is over \(F'\).
Indeed it belongs to the matrix ring over \(E_\Omega\) by the rank limit of finite joins and has Fourier support in \(A\) by permutation invariance.
Every copy kills \(B\), so the join kills it by orthogonality to its left support.
The scalar calculation over \(F'\) forces each row of this join to vanish.
Thus \(p=0\) and \(X=0\).

For arbitrary \(G\), any data in this argument use only countably many labels, by [the subgroup and rank operations of C417](Yin_C_A0417_v1.md#operations-and-limits) and the [countable reduction in C1374](Yin_C_A1374_v1.md#arbitrary-cardinalities-and-comparison).
Include the support of \(P\), the countable labels for the rank approximations, the Fourier supports of the bounded transforms of the measurable coefficients, and those needed in the polynomial equations for their algebraicity.
Use the resulting countable subgroup and its intersection with \(A\).
Property (1) persists by restricting the witnessing representations, and independence over \(K\) implies independence over the smaller fraction field.
This proves (2) in general.
Finally for a cyclic \(A\) the row argument of [C2000 (6)](Yin_C_A2000_v1.md#recovering-all-the-local-relations-at-once) needs only that no nonzero row over the regular closure annihilate the column of successive powers.
This follows from (2) for the stated exponential, which is positive and boundedly invertible.

## Current assessment

[Selected decision](#decision-reviewed-exponential-transcendence)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-26T20:42 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Absence of even a positive-measure polynomial relation, scalar extension with arbitrary algebraic coefficients, prescribed exponential on the cyclic subgroup and exact row rank for crossed products. |
| argument | [Argument](#argument) | All arguments (1)–(6), the minors and limiting count, rotations on sets of large joint measure, finite algebra dimension, complex parameters and amalgam passage. |
| dependency | [C1374](Yin_C_A1374_v1.md#decision-reviewed-algebraic-transport) | Field defined by the event tests, analytic continuation of rank bounds, relative algebraic closure, field extensions with measurable algebraic coefficients, row method and countable reduction. |
| dependency | [C547](Yin_C_A0547_v1.md#decision-reviewed-cyclic-gaussian) | Events and their conditional probabilities and commutator ranks in (8)–(9), mean ergodic argument and the cyclic subgroup in (1). |
| dependency | [C852](Yin_C_A0852_v1.md#decision-reviewed-analytic-count) | Part 1 for the exceptional set in a norm-holomorphic rank test. |
| dependency | [dO14](../audits/literature/dO14/Yin_U001.md#do14-u001) | Local continuous solutions for the real finite-dimensional system of frequency sums at an invertible derivative. |
| dependency | [C545](Yin_C_A0545_v1.md#decision-reviewed-cyclic-amalgam) | Join of copies of a matrix projection on an amalgam over the abelian subgroup. |
| dependency | [C417](Yin_C_A0417_v1.md#decision-reviewed-rank-filtrations) | Support operations, subgroup inclusion and countable rank limits. |
| dependency | [C2000](Yin_C_A2000_v1.md#decision-reviewed-two-ranges) | The two range tests using independence of the powers. |
| support | [C2002](Yin_C_A2002_v1.md#decision-reviewed-power-translates) | Comparison with the exponential criterion outside a countable exceptional set. |

### Decision reviewed-exponential-transcendence

| Field | Value |
| --- | --- |
| date | 2026-12-26T20:47 |
| status | proved |
| reason | I accept (1)–(3) and their proofs. The cyclic consequence uses \(h\ne1\) throughout, as required by the nonscalar \(P\) and the infinite-order convention of C2000. Condition (1) on the trivial subgroup alone is vacuous and gives no such consequence, as R1971 verifies. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Absence of even a positive-measure polynomial relation, scalar extension with arbitrary algebraic coefficients, prescribed exponential on the cyclic subgroup and exact row rank for crossed products. |
| argument | [Argument](#argument) | All arguments (1)–(6), the minors and limiting count, rotations on sets of large joint measure, finite algebra dimension, complex parameters and amalgam passage. |
| dependency | [C1374](Yin_C_A1374_v1.md#decision-reviewed-algebraic-transport) | Field defined by the event tests, analytic continuation of rank bounds, relative algebraic closure, field extensions with measurable algebraic coefficients, row method and countable reduction. |
| dependency | [C547](Yin_C_A0547_v1.md#decision-reviewed-cyclic-gaussian) | Events and their conditional probabilities and commutator ranks in (8)–(9), mean ergodic argument and the cyclic subgroup in (1). |
| dependency | [C852](Yin_C_A0852_v1.md#decision-reviewed-analytic-count) | Part 1 for the exceptional set in a norm-holomorphic rank test. |
| dependency | [dO14](../audits/literature/dO14/Yin_U001.md#do14-u001) | Local continuous solutions for the real finite-dimensional system of frequency sums at an invertible derivative. |
| dependency | [C545](Yin_C_A0545_v1.md#decision-reviewed-cyclic-amalgam) | Join of copies of a matrix projection on an amalgam over the abelian subgroup. |
| dependency | [C417](Yin_C_A0417_v1.md#decision-reviewed-rank-filtrations) | Support operations, subgroup inclusion and countable rank limits. |
| dependency | [C2000](Yin_C_A2000_v1.md#decision-reviewed-two-ranges) | The two range tests using independence of the powers. |
| support | [C2002](Yin_C_A2002_v1.md#decision-reviewed-power-translates) | Comparison with the exponential criterion outside a countable exceptional set. |
| review | [R1971](../audits/reviews/Yin_R_A1971_v1.md#finding) | Independent verification of the full statement and proof, including both tests at nonidentity elements, the counterexample if that requirement is dropped and the seven inputs. |
