---
author: Yin
---

# Sparse quotients in a central variable obstruct rational kernel projections on a direct product

A test on a single group \(P\) in [C2098](Yin_C_A2098_v1.md#statement) looks for an input and an output that see the same single power of a central variable.
Here one may have many powers on both sides of a fraction.
Even the numerator and denominator may change from one measurable piece to another.
A uniform bound on their **numbers of terms** is enough, provided the reduced degrees are unbounded.
We do not have to choose a rational inverse working on all successive images of one operator.

I obtained the result for Yin on 27 December 2026 UTC for [A0003 v3](../tasks/Yin_T_A0003_v3.md#contract) and [A0001](../tasks/Yin_T_A0001_v1.md#contract) along [S13](../strategies/Yin_S_A0013.md#next-discriminating-step-and-decision-conditions).
One part of the proof produces a matrix with a monomial on a simultaneous eigenspace by **rational operations on the samples**.
Another part leaves all auxiliary equations in the matrix on the complementary space.
This avoids any regularity assumption on the initial division closure.

## Statement

### A condition on the first group

Use any countable group \(P\), \(M=\mathcal N(P)\), \(U=L^0(M)\), and a central infinite cyclic factor with generator \(z\).
Use the regular trace summed on matrix diagonals.
A rational matrix has entries in the actual division closure \(D\) of the corresponding complex group algebra in the affiliated algebra.
Write \(R\) for the corresponding star-regular closure.
Fourier transformation of the cyclic factor represents rational matrices as measurable families \(A(z)\) on the unit circle, using the same letter for the scalar variable.
All equalities there are almost everywhere.

For a nonzero complex rational function \(f\), its degree is the maximum degree of the relatively prime ordinary numerator and denominator.
Say that \(f\) uses at most \(k\) terms if it is a quotient of two Laurent polynomials with at most \(k\) nonzero terms **in total**, allowing common factors.
This latter description need not be reduced.

Take one rational rectangular matrix \(A(z)\) over \(P\times\mathbb Z\).
Suppose there is a fixed \(k\) and for each integer \(n\ge1\) there are nonzero input and output projections \(e,f\) over \(M\), and a fixed affiliated isomorphism \(C:e\to f\) over \(U\), such that after fixed invertible changes of rows and columns over \(U\), say \(A'(z)=L A(z) R_0\),
\[
           A'(z)e=f A'(z)=C\,a(z),                                   \tag{1}
\]
where \(a(z)\) is affiliated to an abelian von Neumann algebra on \(e\), with the central variable adjoined.
Under its scalar realization, almost every \(a_\omega(z)\) is a rational function of degree at least \(n\) using at most \(k\) terms.
Assume the coefficients and integer exponents in these presentations are measurable functions of \(\omega\).
The changes of coordinates, projections, isomorphism, abelian algebra and functions can all depend on \(n\).
They need not be rational and the pieces for distinct \(n\) need not be orthogonal.
An isomorphism means here that the two supports of \(C\) are exactly \(e,f\).

Use the two-generator torsion-free solvable groups \(L_I\) of [C2090 (2)](Yin_C_A2090_v1.md#a-family-of-solvable-factors) with independent central coordinates, or their variants with a cyclic center as in [C2098](Yin_C_A2098_v1.md#choosing-the-cyclic-extension).
For either choice there is a single complex word matrix on \(P\) and the two new generators and an increasing family \(I_\xi\), \(0<\xi<1\), with the following property.
In the cyclic case choose the identifying powers once for this family.
For all but countably many \(\xi\), its rank \(r_\xi\) in \(P\times L_{I_\xi}\) has
\[
   \boxed{\quad [-b r_\xi]\notin\mathcal S_{P\times L_{I_\xi}}
                 \qquad(b=1,2,\ldots),\quad}                       \tag{2}
\]
writing \(L_{I_\xi}\) also for the cyclic variant when used.
Here \(\mathcal S\) is the monoid of complex group-ring matrix ranks modulo \(\mathbb Z\).
In particular \(D\ne R\) on these products.
If \(P\) is finitely generated and torsion-free, an entry of a kernel projection on the product satisfies the two fractions and the commutator equation of A0003 for that same entry, but lies outside the division closure.

The independent-center assertion on rank residues and regularity also holds with the first group ring replaced by a countably generated unital complex star algebra of bounded operators with a faithful finite normal trace on its von Neumann algebra, using the given trace and the regular trace on the other factor.
Here ranks modulo the integers use a tracial state, and word templates in the first factor use a fixed countable list of generators and their adjoints.
We apply this version to [the Pierce stalk example of C2110](Yin_C_A2110_v1.md#statement), where there is no common one-sided inverse for the powers.
That application uses its specified trace, which differs from the regular group trace.
No torsion-free group meeting (1) is asserted.

### A finite list of matrix expressions

We use the following scalar assertion, with no group hypothesis.
Fix \(k\ge2\) and take \(N=k^2\).
Let \(h(z)\in\mathbb C(z)\) have positive degree \(d\) and use at most \(k\) terms.
Choose \(\lambda\in\mathbb T\) of infinite order.
Require a presentation within the term bound with numerator and denominator nonzero at \(\lambda^l,\ 0\le l<N\).
Use the data
\[
              a_l=h(\lambda^l),\qquad b_l(z)=h(\lambda^l z)
                              \qquad(0\le l<N).
\]
There is a finite list depending only on \(k\) of square matrix expressions by rational operations with rational numerical constants on these two lists of data.
For one such expression all pivots are legal over \(\mathbb C(z)\), and a constant complex similarity puts its value into diagonal form with one diagonal entry
\[
                         c z^j,\qquad c\ne0,\quad |j|\ge d/2 .       \tag{3}
\]
In fact the chosen pivots are legal at \(z=1\).
The matrix size permits using algebraic conjugates without requiring a rational formula for picking an individual frequency.
We give an existence proof of the finite list, with no bound here on its computational cost.

## Argument

### What the scalar samples determine

The [graph of Grigoriev, Karpinski and Singer in Lemma 3](../literature/pdf/GKS94--author.pdf#page=6) connects terms of a minimal normalized quotient by coincidences in a cross product.
Compare [their Lemma 2](../audits/literature/GKS94/Yin_U001.md#gks94-u001) on the Vandermonde test.
We give both arguments for the finite sample problem, including possible simultaneous zeros in an interpolant and unknown bases in the whole complex multiplicative group.
We will not extract logarithms of any bases.

Write the given presentation as \(h=F/G\).
Consider all lists of nonzero complex bases \(u_i\) and nonzero coefficients \(c_i\) with \(r,s\ge1\), \(t=r+s\le k\), satisfying
\[
  \sum_{i=1}^{r} c_i u_i^l=a_l\sum_{i=r+1}^{t} c_i u_i^l
                  \qquad(0\le l<N),\qquad u_1=c_1=1.                 \tag{4}
\]
Require distinct bases within each side.
We impose no other conditions on the sums.
There is a solution from \(F,G\) by using powers of \(\lambda\), dividing all bases by the first numerator base and all coefficients by its coefficient.
Minimize \(t\), and fix \(r,s\) attaining this minimum.

Multiply (4) by \(G(\lambda^l)\) and move the right side to the left.
Each resulting base has form \(u_i\lambda^v\) for an exponent \(v\) occurring in \(G\) for \(i\le r\), or in \(F\) otherwise.
There are at most \(k^2\) terms.
After collection, every coefficient vanishes, by using the first as many rows as there are distinct bases in the Vandermonde matrix.
Join two indices \(i,i'\) if such a base occurs at both.
Each component separately satisfies (4) before normalization, since collection only uses indices within one component.
No component can be on just one side.
Indeed all \(a_l\ne0\), and a sum on one side cannot vanish for \(N\ge t\) consecutive samples by the same Vandermonde argument.
Thus a proper component could be renormalized to give a solution with fewer terms.
The graph is connected.

Along a simple path from the first vertex the successive ratios are powers of \(\lambda\) given by differences of two original exponents.
Consequently \(u_i=\lambda^{j_i}\) for integers \(j_i\), with \(j_1=0\).
For fixed original data there are at most \((\sum_{h'=0}^{k-1} k^{2h'})^k\) possibilities for the ordered list, a bound independent of \(F,G,\lambda\).
Since \(\lambda\) has infinite order, collection of equal bases in the cross product was precisely collection of equal integer exponents.
Hence
\[
                  h(z)=\frac{\sum_{i\le r} c_i z^{j_i}}
                                  {\sum_{i>r} c_i z^{j_i}}.          \tag{5}
\]
Clearing the smallest exponent and cancelling common factors gives \(d\le\max j_i-\min j_i\).
In particular some \(i\) has \(|j_i|\ge d/2\).

Let \(V(a,u)\) have rows indexed by \(0\le l<N\), with entries \(u_i^l\) for \(i\le r\) and \(-a_l u_i^l\) otherwise.
Its nullspace has dimension one.
Otherwise some nonzero kernel vector would have a zero coordinate, and deleting the zero terms and renormalizing would contradict minimality.
Again neither entire side can disappear.
The coefficients in (4) are therefore uniquely determined by the bases.
Choose \(t-1\) independent rows and let \(D_i(a,u)\) be their signed maximal minors, using sign \((-1)^{i+1}\) when column \(i\) is omitted.
All are nonzero.
Using the same rows with \(b(z)\) in place of \(a\), their rank remains \(t-1\) over the function field by specialization at \(1\).
By (5) with argument \(\lambda^l z\), the vector with entries \(c_i z^{j_i}\) is in the new kernel.
Expansion by minors gives
\[
                    \frac{D_i(b(z),u)}{D_1(b(z),u)}=c_i z^{j_i}.    \tag{6}
\]

### Why rational matrix operations suffice

It remains to replace the unknown \(u_i\) in (6) by matrices determined by the samples.
Enumerate all finite square matrix expressions by rational operations over \(\mathbb Q\) in \(a,b\), allowing matrix inversions.
This list is countable.
If no finite list works, take examples failing the first \(m\) expressions for \(m\) tending to infinity.
On each example choose the data above, including the index \(i\) for (3).
Pass to a subsequence so the two support sizes in the given presentation, \(r,s\) in (4), the rows used and the index \(i\) are fixed.

Keep a finite tuple of numbers at each example consisting of
* \(a\), the chosen \(u,c\) in (4),
* the coefficients of \(F,G\) and the corresponding powers \(\lambda^v\) at their individual integer exponents \(v\).

Pass to a further sequence along which each polynomial with rational coefficients in the tuple is either eventually zero or eventually nonzero.
Indeed enumerate the polynomials, choose nested infinite subsequences deciding their vanishing one by one, and take a diagonal subsequence.
The ideal of polynomials eventually zero is prime by the resulting dichotomy.
Let \(K\) be the fraction field of this quotient of the polynomial ring and use the same letters for the images of the coordinates.
Every finite set of identities and nonvanishings of rational expressions holding in \(K\) holds eventually on the sequence, including the nonvanishing of the denominators used.

In \(K\), let \(E=\mathbb Q(a_0,\ldots,a_{N-1})\).
The \(u_i\) are algebraic over \(E\).
In fact the equations (4), the distinctness and nonvanishing conditions there, and the rank \(t-1\) hold also in an algebraic closure \(\overline K\).
Every conjugate of this solution by an automorphism of \(\overline K\) fixing \(E\) satisfies these conditions.
For every such conjugate run the cross multiplication with the **original** coefficients and bases from \(F,G\) in \(K\).
The relations giving \(a_l\) from them hold since they use only powers \(l<N\).
The same Vandermonde argument gives a connected graph.
Indeed if there were two components they would give two independent kernel vectors, contradicting the rank.
Thus the path bound gives just finitely many possible lists of conjugate bases.
If one \(u_i\) were transcendental over \(E\), include it in a transcendence basis, translate it by arbitrary integers fixing the rest and \(E\), and extend to the algebraic closure as in the [field argument of C7 v10](Yin_C_A0007_v10.md#scalars-in-the-division-closure-on-a-sofic-group).
This would give an infinite orbit.

In an \(E\)-basis of the finite extension \(E(u_1,\ldots,u_t)\), use the matrices \(U_q\) of multiplication by \(u_q\), \(1\le q\le t\).
Their entries are rational functions of \(a\) over \(\mathbb Q\).
They commute and each satisfies a separable polynomial over \(E\), by characteristic zero.
The row of basis elements is a nonzero common left eigenvector with eigenvalues \(u_q\).
Also \(D_1(a,U)\) is invertible, being multiplication by \(D_1(a,u)\ne0\).
All these assertions specialize eventually along the sequence.
For separability, take monic polynomials and include polynomial Bézout identities with their derivatives among the finitely many equalities.
The basis elements in the row are given by fixed rational functions of \(u,a\) in \(K\).
We do not require the extension degree to be preserved after specialization.

Consequently, eventually the specialized complex matrices commute and are simultaneously diagonalizable, by splitting successively into invariant eigenspaces.
One joint diagonal position has the original chosen tuple of eigenvalues \(u_q\), by the nonzero common left eigenvector.
Now take just one expression from the enumeration,
\[
                 D_i(b,U)\,D_1(b,U)^{-1},                           \tag{7}
\]
using signed permutation sums in a fixed order for the minors and scalar entries times the identity.
Use the rational formulas in \(a\) for the \(U_q\).
Every denominator is legal at \(z=1\) eventually.
The constant joint basis puts (7) in diagonal form and (6) supplies (3) at that position, contradicting the choice of examples.
Only fixed scalar identities were specialized in this argument.
The variable exponents in (5) and (6) are used on each individual example.

### Selecting pieces of positive trace

Use the same infinite-order \(\lambda\) for every \(n\).
Fix a scalar \(\eta\) on the circle so that
\[
             A_*=A(\eta),\qquad A_l=A(\eta\lambda^l),\qquad
                   A_l(z)=A(\eta\lambda^l z)                         \tag{8}
\]
are defined by the original rational expression, the first two over \(D_P\).
The last expression is rational by rotation of the central variable.
For every chosen pair in (1), require the matching identities also at the constant samples, with nonzero numerator and denominator in the chosen presentation on almost every scalar fiber.
Such choices exist by [C132, fiberwise operations](Yin_C_A0132_v1.md#argument) and Fubini, since there are countably many requirements and each nonzero Laurent polynomial has only finitely many zeros on the circle.
In particular \(A'_*|_e:e\to f\) is invertible there in the affiliated sense, using the same changes of coordinates for all samples of (8) at this \(n\).
On this whole summand identify the target with the source by its inverse.
The restrictions of the transformed (8) become the identity and the two sample lists for
\[
                       h_\omega(z)=a_\omega(\eta z)/a_\omega(\eta).
\]
Its degree is unchanged by normalization.

For each of the finitely many expressions consider the fibers where the pivots are legal at \(1\), and denote its value there by \(B(z)\).
These are rational matrices in the scalar variable.
For each integer \(j\) take the constant orthogonal projections \(e_0,f_0\) onto the respective simultaneous kernels of
\[
             B(z)-z^j B(1),\qquad (B(z)-z^j B(1))^*                 \tag{9}
\]
over the circle wherever defined.
All these tests and projections are measurable.
One can use a fixed countable dense subset of the circle, omitting points where evaluation fails, since there are only finitely many such points on each legal fiber.
Intersect the finite lists of kernels successively and take their decreasing limits.
A nonzero rational entry cannot vanish on this remaining infinite subset, so the resulting projections give (9) identically wherever defined.
On a fiber as in (3) the corresponding \(f_0B(1)e_0\) is nonzero.
Indeed the right eigenvector and the row of the inverse similarity dual to it lie in the two kernel spaces, taking the adjoint of the row for the second space.
Their pairing with \(B(1)\) between them gives \(c\).

Consequently each \(n\) gives a nonzero subprojection \(g\le e\) in the abelian algebra on which one expression has legal pivots at \(1\) and
\[
           B(z)e_0=z^j B(1)e_0,\qquad f_0 B(z)=z^j f_0 B(1),
           \qquad \operatorname{rk}(f_0 B(1)e_0)>0                  \tag{10}
\]
for a fixed \(j\) with \(|j|\ge n/2\).
Indeed the countable union of these measurable sets has full measure, and the trace is faithful.
The projections in (10) act on several copies of \(g\).
Fix the same expression and the same sign of \(j\) on an infinite subsequence and reverse \(z\) throughout the variable samples if necessary.
We obtain infinitely many distinct positive indices \(j\).
Call them active, keep one choice of witnesses for each and denote the rank in (10) by \(\gamma_j\).
All pivots in this expression on \(g\) are units after adjoining the circle variable, by the nonzero determinants at \(1\) and fiberwise inversion.

### One word matrix, including the equations on the rest of the space

Write \(u,y\) for the generators of the second factor and \(Y=u^2 y u^{-2}\).
Formally apply the chosen expression to sample symbols and take
\[
           \begin{pmatrix}
              -y B(u)&B(u)\\
              -y B(u)Y&B(u)Y
           \end{pmatrix}.                                          \tag{11}
\]
At this stage \(u\) in \(B(u)\) just indicates the variable samples.
Use an affine Schur realization of (11) in the sample symbols and \(y,Y\), treating all symbols as noncommuting and fixing the order of every product in the expression.
The usual [linear pencil operations of C131 v2](Yin_C_A0131_v2.md#linear-pencils-for-scalar-rational-operations) give a block matrix with an auxiliary square pivot and (11) as its Schur complement whenever all the indicated inverses exist.
In detail, one can introduce intermediate columns for each instruction applied to a column.
Addition and multiplication use assignments and composition.
For an inverse instruction solve the equation with the given column on the right, using the same construction for the expression to be inverted.
Eliminating in the subexpressions first gives invertibility of the auxiliary system whenever the successive gates are invertible.
In particular no inverse involving \(y,Y\) is required.
Keep the entire block matrix.

In this affine matrix replace each scalar identity coefficient by \(A_*\), the sample symbols by (8) with \(z=u\) after the possible reversal, and \(y,Y\) by \(y A_*,Y A_*\).
These are rectangular blocks of a common shape.
The resulting matrix is globally defined over the actual division closure on each product.
Indeed (8) uses only scalar rotations, fixed legal specializations and inclusion of the infinite cyclic subgroup generated by \(u\).
Use one further Schur border for these rational blocks by [C1985](Yin_C_A1985_v1.md#linear-operations-and-rank-arithmetic).
This gives a single word matrix \(T\) over the original algebra and the two new generators.
The outer auxiliary rank is constant.
No global inverse of \(A_*\) or of a pivot of (7) has been taken.

Fix one active \(j\).
After removing the outer border, apply \(L,R_0\) on every row and column copy, respectively.
They commute with the second factor, so all blocks split by \(e,f\) in (1) and their complements.
On the first summand apply the identification by \((A'_*|_e)^{-1}\) to every output.
Only now split it by \(g\) and \(e-g\), using the abelian algebra.
On \(g\) the auxiliary pivot of the affine matrix is invertible, since the inverses just checked in the circle algebra stay invertible under the subgroup inclusion.
Elimination on this summand leaves (11) and contributes a constant rank.
Keep the original affine system on both other summands with no invertibility requirement there.

Use (10) in the [splitting in C2098](Yin_C_A2098_v1.md#splitting-a-single-coefficient) on (11).
Cut to the two support projections of \(a=f_0 B(1)e_0\), then clear the crossed blocks by triangular operations over \(U\).
The resulting block \(a u^j\) in place of \(B(u)\) contributes
\[
                     (1+\mathbf 1_I(j))\gamma_j                    \tag{12}
\]
to (11).
Indeed the remaining pivot after using the upper right block is
\(((u^jYu^{-j})y-y(u^jYu^{-j}))\,a u^j\).
The commutator is trivial for \(j\notin I\) and central of infinite order for \(j\in I\), for both choices of center.

The other summands together admit Schur borders in words in \(u,y\) with coefficients over \(U\), with widths and word lengths bounded **independently of \(j\)**.
To see this, the two uneliminated systems use the very same blocks (8), projections and constant changes of coordinates.
On the remaining part of (11) use the chosen expression on \(g\) again, with all its legal inverse operations, followed by the two triangular multipliers and the complementary cuts from the splitting.
All additional coefficients are over \(U\).
Realize a supported square inverse by adding the identity on the complementary copies, inverting and cutting back.
For rectangular constant identifications use their supported inverses directly as coefficients.
Thus the numbers of operations and copies are bounded, all zero paddings have fixed available sizes and the extra invertible pivots have ranks independent of \(I\) for each fixed \(j\).
There is no word \(u^j\) required in these borders.
Only the explicitly evaluated summand (12) used that word.

### Exclusion of complements

Put the rationals \(q_j\) in \((0,1)\) in bijection with the active indices, and set \(I_\xi=\{j\text{ active}:q_j<\xi\}\).
For independent centers the [comparison of C2098](Yin_C_A2098_v1.md#comparing-the-remainder) applies to each of the residual borders.
Their ranks are nondecreasing in \(\xi\).
This also holds for the represented coefficient algebra by the [tracial compression argument of C2109](Yin_C_A2109_v1.md#why-none-of-the-monomial-tests-can-work-here).
It uses the regular trace on the last group to bound the rank on a finite window of \(\mathbb Z\wr\mathbb Z\) between the global rank times the size of the window and the global rank times its enlarged size.
One clears the finitely many affiliated coefficients by a common right denominator, specializes any extra central variables to one and takes Følner limits.
Every other fixed word matrix has the same nondecrease.
Thus (12) gives strict increase of \(r_\xi\), using just one active index that changes between the two parameters.

For the cyclic center use [C2093 (13)](Yin_C_A2093_v1.md#choosing-the-powers-before-the-matrix) with
\[
  \epsilon_i=2^{-(i+1)^2}
       \min\big(\{1\}\cup\{\gamma_j:j\le i,\ j\text{ active}\}\big).
\]
Choose the powers once for this list.
At the first changed index \(l\) the rank of the residual borders can decrease by at most
\[
                      h\big(\epsilon_l+\sum_{i\ge l}\epsilon_i\big)
\]
for a constant width bound \(h\) as soon as \(l\) bounds their word lengths, by [C2098 (5)](Yin_C_A2098_v1.md#comparing-the-remainder).
This is \(o(\gamma_l)\) as \(l\) tends to infinity through active indices.
The same applies separately to any proposed word template \(W(w)\) with variable complex coefficients \(w\), uniformly in \(w\).

For each fixed template, positive integer \(b\) and integer target \(m\), partition by the finitely many initial comparisons needed so that
\[
                            b r_\xi+\operatorname{rk} W(w)
\]
is strictly increasing on each resulting interval for every \(w\), by (12) at the first changed index.
For independent centers no partition is needed.
The sublevels at \(m\) in \(w\) are Zariski closed by [C128](Yin_C_A0128_v1.md#statement).
If equality occurs for any \(w\), every later sublevel within the interval omits that point.
Hence equality occurs for only countably many parameters, by the [descending chain argument of C2090](Yin_C_A2090_v1.md#excluding-all-complex-complements).
Indeed there is no strictly increasing sequence of equality parameters, so each has an isolating interval on the left apart from possible endpoints.
Taking a countable union gives (2).

The projection onto the kernel of \(T\) has rank equal to the column number minus \(r_\xi\).
If all its entries were rational, their matrix would supply the missing opposite, by the constant pivot rank in a Schur realization.
This reasoning applies also to the represented algebra since it only uses finite expressions with actual inverses.
The projection has entries in the star-regular closure by [matrix regularity](Yin_C_A0158_v2.md#coordinate-projections-of-finite-systems).
In the finitely generated group case [C131 v1](Yin_C_A0131_v1.md#which-rationality-is-detected) now gives the assertion about the same entry in A0003.

### Two circles of eigenvalues

In [C2110 (5)](Yin_C_A2110_v1.md#two-sets-of-eigenvalues) use the algebra generated by \(H,H^*,p\) and the given tracial state.
For \(A(z)=p(I-zH/2)^{-1}p\) take as \(e=f\) the rank-one projection on the constant vector at just one size \(2m\), zero elsewhere.
Set \(x=(\xi_m z/2)^m\), \(\alpha=(1+\mathrm i)/2\).
Averaging the geometric series on the two sets of eigenvalues gives the scalar on that summand,
\[
           F(x)=\tfrac12\big((1-x)^{-1}+(1-\mathrm i x)^{-1}\big)
                 =\frac{1-\alpha x}{1-2\alpha x+\mathrm i x^2}.
\]
There is no cancellation since \(1/\alpha\) is neither \(1\) nor \(-\mathrm i\).
This gives degree \(2m\) using five terms in all.
The sizes are unbounded and each projection has positive trace.
Thus (2) holds there for independent centers even though \(H(I-p)\) lacks the all-order one-sided inverse of C2110 (2).

For this example the extraction itself takes only two evaluations on the odd sizes.
With \(F=F(x)\) and \(G=F(-x)\), substitution gives
\[
                      \frac{F-G}{\alpha(4FG-F-G)}=x.
\]
The denominator is nonzero at zero, and changing \(z\) to \(-z\) changes \(x\) to \(-x\) for odd \(m\).
The general argument requires no such common formula for a scalar root.

## Current assessment

[Selected decision](#decision-reviewed-sparse-quotients)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-27T18:29 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both choices of center in (2), its represented version for independent centers, the finite list (3), and the application to C2110. |
| argument | [Argument](#argument) | Finite interpolation, specialization in characteristic zero, measurable selection, keeping auxiliary equations, rank comparison, exclusion and the explicit calculation. |
| dependency | [C7 v10](Yin_C_A0007_v10.md#decision-boundary-field) | Extending automorphisms fixing the ground field in the transcendence basis argument. |
| dependency | [C132](Yin_C_A0132_v1.md#decision-maximal-fiber) | Evaluation of actual affiliated operations and pivots on the central circle. |
| dependency | [C131 v2](Yin_C_A0131_v2.md#decision-division-closure-criterion) | Realization of rational operations by linear systems. |
| dependency | [C1985](Yin_C_A1985_v1.md#decision-reviewed-free-factor-residues) | Schur borders and rank residues for matrices over the actual division closure. |
| dependency | [C2090](Yin_C_A2090_v1.md#decision-reviewed-universal-deletion) | The independent central extensions, their commutators and countable avoidance via descending chains. |
| dependency | [C2093](Yin_C_A2093_v1.md#decision-reviewed-cyclic-center) | Choice of the cyclic powers for a prescribed sequence of errors. |
| dependency | [C2098](Yin_C_A2098_v1.md#decision-reviewed-monomial-sections) | Splitting one two-sided power, residual comparison with affiliated coefficients and the uniform cyclic error bound. |
| dependency | [C2109](Yin_C_A2109_v1.md#decision-reviewed-compatible-inverses) | Compression and rank comparison for a represented tracial coefficient algebra and a regularly represented last group. |
| dependency | [C128](Yin_C_A0128_v1.md#decision-rank-strata-at-fixed-support) | Zariski closed sublevels with complex coefficient parameters. |
| dependency | [C158 v2](Yin_C_A0158_v2.md#decision-reviewed-exact-subgroup-supports) | Kernel projections in the matrix ring over the star-regular closure. |
| dependency | [C131](Yin_C_A0131_v1.md#decision-group-algebra-criterion) | The two fractions and the commutator equation on the finitely generated group. |
| dependency | [C2110](Yin_C_A2110_v1.md#decision-reviewed-pierce-stalks) | The two sets of eigenvalues, their moments and the failure of simultaneous one-sided power inverses. |
| support | [GKS94 U001](../audits/literature/GKS94/Yin_U001.md#gks94-u001) | Attribution of the graph in Lemma 3 and the Vandermonde method in Lemma 2. Both arguments for (4) are supplied here. |

### Decision reviewed-sparse-quotients

| Field | Value |
| --- | --- |
| date | 2026-12-27T18:35 |
| status | proved |
| reason | I accept (1)–(3) with the finite list and the selection on the transformed summands. The represented example uses its specified trace. Existence of a torsion-free input with (1) remains open. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both choices of center in (2), its represented version for independent centers, the finite list (3), and the application to C2110. |
| argument | [Argument](#argument) | Finite interpolation, specialization in characteristic zero, measurable selection, keeping auxiliary equations, rank comparison, exclusion and the explicit calculation. |
| dependency | [C7 v10](Yin_C_A0007_v10.md#decision-boundary-field) | Extending automorphisms fixing the ground field in the transcendence basis argument. |
| dependency | [C132](Yin_C_A0132_v1.md#decision-maximal-fiber) | Evaluation of actual affiliated operations and pivots on the central circle. |
| dependency | [C131 v2](Yin_C_A0131_v2.md#decision-division-closure-criterion) | Realization of rational operations by linear systems. |
| dependency | [C1985](Yin_C_A1985_v1.md#decision-reviewed-free-factor-residues) | Schur borders and rank residues for matrices over the actual division closure. |
| dependency | [C2090](Yin_C_A2090_v1.md#decision-reviewed-universal-deletion) | The independent central extensions, their commutators and countable avoidance via descending chains. |
| dependency | [C2093](Yin_C_A2093_v1.md#decision-reviewed-cyclic-center) | Choice of the cyclic powers for a prescribed sequence of errors. |
| dependency | [C2098](Yin_C_A2098_v1.md#decision-reviewed-monomial-sections) | Splitting one two-sided power, residual comparison with affiliated coefficients and the uniform cyclic error bound. |
| dependency | [C2109](Yin_C_A2109_v1.md#decision-reviewed-compatible-inverses) | Compression and rank comparison for a represented tracial coefficient algebra and a regularly represented last group. |
| dependency | [C128](Yin_C_A0128_v1.md#decision-rank-strata-at-fixed-support) | Zariski closed sublevels with complex coefficient parameters. |
| dependency | [C158 v2](Yin_C_A0158_v2.md#decision-reviewed-exact-subgroup-supports) | Kernel projections in the matrix ring over the star-regular closure. |
| dependency | [C131](Yin_C_A0131_v1.md#decision-group-algebra-criterion) | The two fractions and the commutator equation on the finitely generated group. |
| dependency | [C2110](Yin_C_A2110_v1.md#decision-reviewed-pierce-stalks) | The two sets of eigenvalues, their moments and the failure of simultaneous one-sided power inverses. |
| support | [GKS94 U001](../audits/literature/GKS94/Yin_U001.md#gks94-u001) | Attribution of the graph in Lemma 3 and the Vandermonde method in Lemma 2. Both arguments for (4) are supplied here. |
| review | [R2081](../audits/reviews/Yin_R_A2081_v1.md#finding) | Independent verification of the full statement and argument, including scalar specialization, uneliminated equations, uniform word bounds and the tracial application. |
