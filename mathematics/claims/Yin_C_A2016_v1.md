---
author: Yin
---

# Real derivations nonnegative on the matrix ranks of a universal torsion-free group

A delegated researcher for Yin developed this argument on 27 December 2026 UTC for [A0003 v3](../tasks/Yin_T_A0003_v3.md#contract) along [S13](../strategies/Yin_S_A0013.md#next-discriminating-step-and-decision-conditions).
The proof uses [C429](../claims/Yin_C_A0429_v1.md#halving-an-unknown-nullity) repeatedly before using the independent fair bits of [C1093](../claims/Yin_C_A1093_v1.md#a-half-projection-and-two-ways-of-combining-matrices).
The auxiliary nullity for such a bit can have arbitrarily small derivative relative to any specified nonintegral rank.
This gives a real-valued test even at infinite transcendence degree, a field of real numbers over which algebraic ranks have their opposite residues, and a summation identity for every nonnegative real derivation.
The existence of a nonzero such derivation is undecided here.

## Statement

Let \(U\) be a finitely presented torsion-free group containing every countably generated recursively presented torsion-free group as in [C413](../claims/Yin_C_A0413_v1.md#two-elements-of-a-finitely-presented-group).
Use left convolution, group trace summed on matrix diagonals, closed image rank and kernel dimension \(\nu\).
Use \(D_U,R_U\) for the complex division and star-regular closures in the affiliated algebra.
As in [C2011](../claims/Yin_C_A2011_v1.md#a-derivation-on-all-ranks), set
\[
  \mathcal R=\{\operatorname{rk}X:X\text{ a finite matrix over }\mathbb CU\},
  \qquad \mathcal S=\{[r]:r\in\mathcal R\}\subseteq\mathbb R/\mathbb Z,
  \qquad F=\mathbb Q(\mathcal R).
\]
Call a derivation on \(F\) admissible if it is nonnegative on \(\mathcal R\) and takes values in a linearly ordered \(F\)-vector space.
Real values use the given embedding of \(F\).
Put
\[
  E=\mathbb Q\left(\sum_{j\in I}2^{-j-1}:
          I\subseteq\mathbb N_0\text{ computably enumerable}\right),
  \qquad F_0=\mathbb Q\big(\{r\in\mathcal R:[-r]\in\mathcal S\}\big).
\]

1. Every \(r\in\mathcal R\) algebraic over the compositum \(E F_0\) satisfies \([-r]\in\mathcal S\).
   This includes computable ranks and ranks algebraic over any finite list of reals with computably enumerable binary digits.
2. The monoid \(\mathcal S\) fails to be a subgroup if and only if there is a nonzero **real-valued** admissible derivation, with no bound on the transcendence degree of \(F\).
3. Suppose some rank is nonintegral.
   Then \(E\subseteq F\), and every real-valued admissible derivation kills \(E\).
   For the following number \(g\in F\), every nonzero admissible derivation is strictly positive at \(g\).
   Fix a finite marking and an alphabet of size \(2^\ell\) including zero, both signs of the identity, the generators and their inverses, padded with zeros and closed under adjoints with multiplicity.
   Write \(X_\omega\) for the matrix of an \(m\)-by-\(n\) pattern of letter indices.
   Put
   \[
        w_{mn}=2^{-m-n-2-\ell mn},\qquad
        g=\sum_{m,n\ge1} w_{mn}\sum_\omega\operatorname{rk}X_\omega .
                                                                    \tag{1}
   \]
   For every **real-valued** admissible \(\partial\) one has
   \[
          \partial g=\sum_{m,n\ge1} w_{mn}
                                  \sum_\omega\partial(\operatorname{rk}X_\omega).
                                                                    \tag{2}
   \]
   In particular the real test can be normalized by \(\partial g=1\).
   In that case the weighted derivatives are a probability distribution on the patterns.
   Termwise differentiation in (2) requires proof because no continuity of a field derivation on numerical limits is assumed.
4. In the nonintegral case there is one positive integral Gram matrix \(Z\) over \(U\) such that
   \[
       \mathcal S\text{ is a subgroup}
          \quad\Longleftrightarrow\quad [-\operatorname{rk}Z]\in\mathcal S
          \quad\Longleftrightarrow\quad
                 \pi_{\ker Z}\text{ has entries in }D_{U*\mathbb Z}.
                                                                    \tag{3}
   \]
   Its choice uses one integral matrix of nonintegral rank and finitely many group embeddings.
   Formula (1) needs neither choice.
   If \(g\) is algebraic over \(E\), the subgroup condition follows.

By [C1985 (3) and (4)](../claims/Yin_C_A1985_v1.md#the-intersection), the subgroup condition decides full deletion on \(U*\mathbb Z\).
One can also choose \(U\) itself to be a free product of the original universal group with \(\mathbb Z\), so that the test applies directly to \(D_U=R_U\).
For a general choice of \(U\), the integer-rank kernel condition of C1985 is still needed on \(U\).
A nonzero real admissible derivation would already refute universal deletion on the finitely presented torsion-free group \(U*\mathbb Z\).
No descent to arbitrary subgroups is used.

The proof gives the tail bound (11), the finite linear feasibility test and the computability comparisons below.
The computability condition necessary for the subgroup assertion concerns one real number relative to the word problem.
Being algebraic over \(E\) is a stronger condition on real numbers, and no equivalence between the two conditions for \(g\) is asserted.

## Argument

### The auxiliary nullity for a fair bit

The groups used below are recursively presented and torsion-free.
Finite direct products, free cyclic extensions and restricted wreath products by \(\mathbb Z\) preserve these properties by normal forms, the shift quotient and the enumeration of the lamp relations and commutations at distinct sites.
The arrays with shifts and the groups for prescribed distances are the recursively presented constructions of [C1093](../claims/Yin_C_A1093_v1.md#intervals-with-prescribed-markings).
Each resulting group embeds in \(U\).
All rank assertions use the actual subgroup embeddings and right cosets, without any requirement that an old copy of \(U\) be fixed by an embedding back into \(U\).
In particular [C2011 (3)](../claims/Yin_C_A2011_v1.md#examples-of-3) applies.
An admissible derivation is nonnegative on the rank of any matrix over the division closure of any such group by the Schur realization of [C1985](../claims/Yin_C_A1985_v1.md#linear-operations-and-rank-arithmetic).

Fix any nonintegral \(r\in\mathcal R\).
We first construct bounded scalar inputs \(x_j\) in division closures whose nullities satisfy
\[
      1/3\le s_j=\nu(x_j)\le1/2,\qquad
      \partial s_j=-\eta_j\partial r,\qquad
      \eta_j\in F_{>0},\quad \eta_j\longrightarrow0.                \tag{4}
\]
The same identities hold for every admissible derivation, including ordered ones.
Starting with a matrix of rank \(r\), remove the integer part of its nullity by free rows and compress to a positive scalar by [C248 v2 (8) and (9)](../claims/Yin_C_A0248_v2.md#removing-one-dimension-and-passing-to-a-scalar).
The argument uses only actual inverses and also applies over \(\mathbb C\).
The resulting nullity is \(a=\lceil r\rceil-r\).
The sum of \(k\) independent commuting copies has nullity \(t_0=a^k\) by positivity and the product trace.
Fix \(k\) so \(t_0\le1/4\).

Given a bounded scalar of nullity \(t_j\), apply [C429 (1) and (2)](../claims/Yin_C_A0429_v1.md#halving-an-unknown-nullity) to obtain nullity \(t_j/2\).
The product of two copies on different direct factors has rank \((1-t_j/2)^2\) by the tensor product of range projections.
Thus its nullity is
\[
               t_{j+1}=t_j-t_j^2/4 .
\]
These numbers decrease to zero.
Write \(b_j\) for the ordinary derivative of this finite polynomial iterate with respect to \(t_0\).
Since \(1-t_j/2\le(1-t_j/4)^2\), multiplication of the derivative factors gives \(0<b_j\le(t_j/t_0)^2\).
Let \(h_j\) be the least positive integer with \(s_j=1-(1-t_j)^{h_j}\ge1/3\).
A product of \(h_j\) independent copies realizes this nullity.
Minimality gives \(s_j\le1/3+2t_j/3\le1/2\), and \(h_j\le1+\log(3/2)/t_j\).
This proves (4) with
\[
          \eta_j=k a^{k-1}h_j(1-t_j)^{h_j-1}b_j .
\]
All integers are fixed before differentiating.
The number of operations to construct \(x_j\) may grow without bound.

Let \(e_j=\pi_{\ker x_j}\).
In two independent tensor copies, the four products choosing \(e_j\) or its complement at each site partition the identity and have trace at most \(4/9\).
As in [C1093](../claims/Yin_C_A1093_v1.md#producing-the-half-projection), apply C429 to the complement of each product and form the diagonal sum to obtain nullity \(1/2\).
Compress by C248 v2 (9) to a positive scalar \(x\) of this nullity.
With a free conjugate \(y\) of \(x\), [C248 v2 (10)](../claims/Yin_C_A0248_v2.md#exact-projections-and-matrix-units) gives the projection
\[
                         p=1-x(x^2+y)^{-1}x
\]
of trace \(1/2\).
Apart from the occurrences of \(e_j\), the formula for \(p\) uses only actual inverses.
The bound \(4/9\) keeps the number of occurrences independent of \(j\).

Consider a fixed matrix formula \(T\) using copies of these fair bits, group letters and actual inverses, whose numerical rank \(b\) is independent of \(j\) and of the choice of \(r\).
This will follow in each use from the independent bit laws.
Then \(b\in F\), and for a fixed integer \(c\ge0\),
\[
                       \partial b\ \ge\ -c\eta_j\partial r.          \tag{5}
\]
To see this, push adjoints into the expression and use a separate graph for each occurrence of \(e_j\).
On affiliated columns \(y=e_j u\) is given by
\[
                      x_j y=0,\qquad u-y=x_j^*z .
\]
The second equation puts \(u-y\) in the initial support of \(x_j\), the orthogonal complement of its kernel.
Thus \(y\) is uniquely prescribed and the free choices of \(z\) have dimension \(\nu(x_j^*)=s_j\).
For an actual inverse \(y=L^{-1}u\), the equation \(Ly=u\) determines a unique \(y\) for each \(u\).
All internal values are consequently determined by the input, apart from the independent choices of the hidden \(z\)'s.
Imposing zero output yields a matrix \(A\) over the division closure with
\[
                \nu(A)=\nu(T)+c s_j,\qquad
                \operatorname{rk} A=\text{integer}+b-c s_j.         \tag{6}
\]
Here \(c\) counts scalar occurrences after expanding the fixed formula down to the \(e_j\)'s, each using its own hidden variable.
It does not count the actual inversions inside \(x_j\).
This is the graph dimension calculation of [C1093 (1)](../claims/Yin_C_A1093_v1.md#from-a-regular-expression-to-an-integral-matrix) with its entire auxiliary kernel specified.
The rank on the left belongs to \(F\) and has nonnegative derivative, proving (5).
For a real-valued derivation (5) gives \(\partial b\ge0\).
In an ordered space we use only finite comparisons with (5).

### Real constants from recursive presentations

Suppose there is a nonintegral rank and write \(z_I=\sum_{i\in I}2^{-i-1}\) for a generator of \(E\).
Use [C1093 (2)](../claims/Yin_C_A1093_v1.md#intervals-with-prescribed-markings) before the graph is formed.
Its fair-bit matrix \(T\) has nullity \(\sum_i2^{-i-2}\nu(Y_i)\), with \(Y_i\) one fixed word matrix evaluated on uniformly recursively presented torsion-free markings.
We need both signs of the dependence on \(z_I\).

* On generator \(a\), impose \(a=1\) if \(i\) enters \(I\).
  The word matrix \(1-a\) has nullity \(\mathbf1_I(i)\).
* Start instead with the two-generator Promislow presentation in [C465 (4)](../claims/Yin_C_A0465_v1.md#a-rank-one-matrix-with-augmentation-four-times-the-identity) and kill both generators if \(i\) enters \(I\).
  The two-square matrix \(W\) there has regular rank one in the Promislow group and becomes \(4I_2\) in the trivial group.
  Its nullity is \(1-\mathbf1_I(i)\).

Both presentations enumerate relators in the same direction.
The second construction requires no enumeration of the complement.
In the two cases the respective nullities of \(T\) are \(z_I/2\) and \((1-z_I)/2\).
Consequently \(z_I\in F\), and (5) gives, with a fixed constant \(C_I\) and for the chosen nonintegral \(r\),
\[
                       |\partial z_I|\le C_I\eta_j\partial r .      \tag{7}
\]
Every real admissible derivation therefore kills \(E\).

For a rank \(r\) algebraic over \(E F_0\) the integer case is immediate.
Otherwise take this very rank in (4).
An admissible ordered derivation vanishes on \(F_0\) because opposite ranks sum to integers.
Differentiating a minimal polynomial, whose derivative is nonzero in characteristic zero, expresses \(\partial r=\sum_{i=1}^h a_i\partial z_{I_i}\) for finitely many \(a_i\in F\).
Use (7) for this same \(r\), choosing one finite \(j\) with \(\eta_j\sum_i |a_i| C_{I_i}<1\).
It follows that \(\partial r=0\) even in the ordered space.
Now [C2011 (4)](../claims/Yin_C_A2011_v1.md#a-derivation-on-all-ranks) gives \([-r]\in\mathcal S\).
The binary digits of a computable irrational in the unit interval are computable by comparison with dyadic rationals.
Adding integers and including the rationals covers all computable reals.
The field \(E\) also contains noncomputable numbers.
For a nondecidable computably enumerable set \(I\) one can use \(z_{\{2i:i\in I\}}\), whose separated digits recover membership in \(I\).

### A common bound for all derivatives

Suppose some rank is nonintegral.
For \(u,v\in\{1/2,3/4\}\) put
\[
  P_u(n)=(1-u)^2u^{n-1},\qquad
  g(u,v)=\sum_{m,n\ge1}P_u(n)P_v(m)\,2^{-\ell mn}
                                \sum_\omega\operatorname{rk}X_\omega .
                                                                    \tag{8}
\]
Thus \(g=g(1/2,1/2)\).
Use the [rectangles of C1093](../claims/Yin_C_A1093_v1.md#rectangles-for-all-matrix-sizes), replacing the probabilities of open horizontal and vertical edges by \(u,v\).
Fair bits give either probability by one bit or the union of two independent bits.
The plane letters are independent uniform indices and the coefficient group is a separate copy of \(U\).
Write \(c_i,d_j\) for the open indicators on the two lines and \(\alpha_{ij}\) for the chosen letter.
The three outputs on variables \(a_{ij},b_{ij}\) are
\[
   d_j(a_{i,j+1}-a_{ij}),\qquad
   b_{ij}-c_{i-1}b_{i-1,j}-\alpha_{ij}a_{ij},\qquad
   (1-c_i)b_{ij}.
\]
On a rectangle of width \(n\), height \(m\), the first two equations prescribe the entire input from the \(n\) values in one row of \(a\).
The last equations on the right edge impose the matrix \(X_\omega\).
Deleting those equations on that whole edge leaves nullity \(n\) instead of \(n-\operatorname{rk}X_\omega\).
We may therefore activate the last equations only on selected rectangles.
Whenever this selection is by a fixed formula in the bits and shifts using actual inverses, (5) applies to the resulting rank.

In detail, if \(b_{\rm sel}\) denotes the sum in (8) restricted to active rectangles, including conditional activation probabilities, the rank of the modified three-by-two matrix is
\[
                       2-(1-v)+b_{\rm sel}.                         \tag{9}
\]
Indeed the corner probabilities are \(P_u(n)P_v(m)\) for these lengths.
Summing the origin trace over the possible positions of the corner counts the entire block nullity once, by [the stationary trace calculation of C1093](../claims/Yin_C_A1093_v1.md#the-random-operators-and-their-traces).
The contribution of \(n\) to that sum is \(1-v\), since \(\sum_n nP_u(n)=1\) and \(\sum_m P_v(m)=1-v\).
All sums of ranks or nullities here converge by the bound \(n\) for the corresponding terms.
In particular \(g(u,v)\in F\), and every real admissible derivation is nonnegative on \(b_{\rm sel}\).

Return to fair edges.
Omit just one specified pattern \(\omega\) of one specified shape.
At an edge position this is a finite cylinder test, using the union over the \(m\) possible rows of that position of the prescribed boundary, interior and letter tests.
Equation (9) gives \(b_{\rm sel}=g-w_{mn}\operatorname{rk}X_\omega\).
Use (5) with \(r=\operatorname{rk}X_\omega\) when nonintegral and take \(j\) so large that \(c\eta_j<w_{mn}/2\).
Then
\[
                \partial g\ge (w_{mn}/2)\partial(\operatorname{rk}X_\omega).
                                                                    \tag{10}
\]
If there is any nonintegral rank then an integral matrix on \(U\) also has nonintegral rank by [C1093](../claims/Yin_C_A1093_v1.md#producing-the-half-projection).
Every integral matrix has a letter expansion preserving nullity by C1093, so at least one such pattern is nonintegral.
Thus (10) also holds for integral numerical ranks, whose derivatives vanish.
The same expansion gives (10) with the weight of the expanded pattern for every integral matrix.

By [C502 (1)](../claims/Yin_C_A0502_v1.md#statement), every complex matrix rank is a finite rational combination of integral matrix nullities on finite products and free cyclic extensions.
All these groups again embed in \(U\).
Hence every nonzero admissible derivation has \(\partial g>0\), and each value \(\partial x\) for \(x\in F\) is bounded in absolute value by some integer multiple of \(\partial g\).
For ranks this follows from (10) and the finite combinations, and for field expressions it follows by the derivation rules and the Archimedean order of the scalar field \(F\).

If \(\mathcal S\) fails to be a subgroup, take a nonzero admissible ordered derivation by C2011 and put \(h=\partial g\).
On values bounded by a multiple of \(h\) define
\[
           L(z)=\sup\{q\in\mathbb Q:q h\le z\}.
\]
It is nonnegative on nonnegative values, additive and \(F\)-linear.
Indeed enclose each input between rational multiples of \(h\) of arbitrarily small coefficient difference.
The bounds add for sums.
For multiplication by a fixed positive scalar in \(F\), multiply the bounds and enclose the two scalar products by rationals of arbitrarily small extra error.
Negation follows from additivity.
Consequently \(L\circ\partial\) is a real admissible derivation taking \(g\) to one.
The converse follows by annihilation of all ranks when every opposite exists.
If every rank is integral then \(F=\mathbb Q\) and the same equivalence is immediate.

For (3) fix an integral matrix of nonintegral numerical rank as the input in (4).
For any one \(j\) use the full fair rectangle matrix in (6).
Its graph matrix \(A\) is over the division closure with rational coefficients since the starting matrix is integral and all formulas preserve those coefficients.
Schur realization followed by clearing denominators gives an integral matrix with the same rank up to an integer, and taking its Gram matrix \(Z\) preserves the rank.
For every nonzero admissible ordered derivation, (6), (9) and (10) give
\[
                  \partial(\operatorname{rk}Z)
                          =\partial g+c\eta_j\partial r>0 .
\]
This proves (3) by C2011 and [C1985 (4)](../claims/Yin_C_A1985_v1.md#matrices-on-the-whole-group).
If \(g\) is algebraic over \(E\), (7) and the real test exclude any nonzero admissible derivation.

### Differentiating the rectangle average

We prove (2) for real-valued admissible \(\partial\).
For \(N\ge1\) put \(a_N\) equal to the part of (1) with \(n>N\).
A finite test at the right boundary of the rectangle checks this width.
Thus \(a_N\in F\) and \(\partial a_N\ge0\) by (9) and (5).
To bound it from above we need a second law of the horizontal intervals.

Use horizontal probability \(u=3/4\) and vertical probability \(v=1/2\).
Code each horizontal edge by two bits, with one closed symbol, two good open symbols and one other open symbol.
Select a rectangle when its horizontal interval has at least \(N\) open edges and all open edges after the first \(N\) are good.
The selected corner probability for width \(n>N\) contains the horizontal factor
\[
           (1-3/4)^2(3/4)^N(1/2)^{n-1-N}
                   =\tfrac14(3/2)^N P_{1/2}(n).
\]
The condition depends on an unbounded interval, so we verify the required realization of its indicator at the right boundary.

Take states \(0,\ldots,N\).
On any open symbol increment the state up to \(N\), then remain at \(N\) on good symbols and kill the state on the remaining open symbol.
Let \(M_a\) be these transition matrices on state columns, with a killed column zero.
Write \(Q_a\) for the corresponding horizontal symbol projection, \(Q_0\) for the closed symbol projection and \(S\) for the shift \((Sx)_i=x_{i-1}\).
Let \(e_i\) denote a state basis vector.
The matrices
\[
    V=\sum_{a\text{ open}} M_a Q_a S,\qquad
    B=Q_0 e_N^* S(1-V)^{-1}e_0 Q_0
\]
use only an actual affiliated inverse.
In the independent sequence representation each closed site resets \(V\) to zero in its output there.
A solution of \(x=Vx\) vanishes by propagation from the last closed site, which exists almost surely at every position.
Injectivity on a square matrix in the finite algebra gives an affiliated unit.
More explicitly, on each interval from a closed site up to but excluding the next closed site, \(V\) is a finite nilpotent matrix.
The inverse acts by the corresponding finite sums on these blocks, possibly unbounded over all blocks.
On an impulse at a closed site the displayed \(B\) sends it to the next closed site if the intervening word is accepted, and to zero otherwise.
It kills the other input sites.
The nonzero images are distinct orthonormal basis vectors, so \(B\) is bounded and \(BB^*\) is precisely the selected terminal projection.
Replacing \(1-c_i\) in the last equation by this projection or by \(Q_0-BB^*\) therefore selects the desired rectangles or their complement, respectively.
The projection is constant along the vertical coordinate.

The complement has selected sum \(g(3/4,1/2)-\tfrac14(3/2)^N a_N\).
For each fixed \(N\) apply (5) with \(j\) tending to infinity before varying \(N\).
We obtain
\[
              0\le\partial a_N\le4(2/3)^N\,\partial g(3/4,1/2).
                                                                    \tag{11}
\]
The part with \(m>N\) equals \(a_N\) numerically by adjoint symmetry of the letter law.
The part with both \(m,n>N\) has nonnegative derivative, as does the union of the two tail events.
Indeed both length tests are finite cylinder tests at each position for fixed \(N\).
In the vertical direction one can test all intervals of length at most \(N\) containing the current row.
Subtracting the finite square of terms from (1) now leaves a number whose derivative lies between zero and \(2\partial a_N\).
This proves (2) by (11), including convergence as a nonnegative real series.

The probability distributions in (2) with \(\partial g=1\) even have a common exponential bound on this tail.
The fixed \(g(3/4,1/2)\in F\) is a rational expression in finitely many ranks.
The proof of (10) bounds the derivative of each such rank by a fixed multiple of \(\partial g\) independently of \(\partial\).
This bound concerns pattern sizes and gives no bound on arbitrary normalized numerical ranks solely in terms of their size as real numbers.

### A test by finite systems

Still assuming some rank is nonintegral, fix the values \(r_\omega=\operatorname{rk}X_\omega\).
By C502 and the letter expansion, every \(x\in F\) is a rational expression over \(\mathbb Q\) in finitely many \(r_\omega\), with nonzero denominator.
Fix one such expression per \(x\).
Use variables \(d_\omega\in[0,w_{mn}^{-1}]\) and let \(L_x\) be the linear form given by differentiating the chosen expression at the actual numerical inputs in the direction \(d\).
Impose
\[
 L_{r_\omega}=d_\omega,\qquad L_g=1,\qquad
 L_{x+y}=L_x+L_y,\qquad L_{xy}=xL_y+yL_x,\qquad
 L_r\ge0\quad(r\in\mathcal R),
\]
for all patterns and all \(x,y\in F\).
One may add \(L_z=0\) for \(z\in E\) and, by (11), the inequalities
\[
     0\le 1-\sum_{1\le m,n\le N}w_{mn}\sum_\omega d_\omega
          \le 8(2/3)^N L_{g(3/4,1/2)}.
\]
The monoid fails to be a subgroup precisely when every finite subsystem is feasible.
Necessity follows from (2) and the real test.
Conversely there are countably many patterns and field elements.
Successive finite solutions, extended by zeros on unused variables, have a coordinatewise convergent subsequence by the diagonal argument on bounded intervals.
Use increasing finite subsystems exhausting all the conditions.
Every fixed condition survives because it is closed in finitely many coordinates, so \(x\mapsto L_x\) is the required nonzero admissible derivation.
This tests actual field relations and inequalities.
It supplies no algorithm for recognizing all relations among the numerical ranks or for listing the complex rank subset of \(F\).

### Computability and the remaining test

Assume some rank is nonintegral.
Then \(g\) is computable in the word problem of \(U\) if and only if all integral matrix ranks on \(U\) are uniformly computable in that word problem.
Indeed the summands in (1) have uniform increasing rational lower approximations by [the moment argument of C1093](../claims/Yin_C_A1093_v1.md#recovering-all-nullities-from-one).
Given \(g\), subtracting lower approximations for all other terms yields upper approximations for any chosen pattern after division by its weight.
Conversely use the effective tail obtained by replacing every rank by \(n\).
The letter expansion preserves nullity.
If \(\mathcal S\) is a subgroup, [C446, part 2](../claims/Yin_C_A0446_v1.md#statement) gives individual word-problem computability for every rank by lower approximations of that rank and one actual opposite adding to an integer.
This gives uniform computability of the integral ranks by [C1093](../claims/Yin_C_A1093_v1.md#a-half-projection-and-two-ways-of-combining-matrices).
Thus failure of word-problem computability of \(g\) suffices for a nonzero real admissible derivation.

There is a genuine distinction between the numerical sufficient and necessary conditions here.
The word problem of \(U\) has degree \(0'\).
Finite presentation gives the upper bound.
For the reverse use the prescribed-distance construction in C1093 on the first family in the proof of (7), with \(I\) the halting set.
The resulting finitely generated recursively presented torsion-free group embeds in \(U\).
After fixing the images of its generators, a computable sequence of words tests membership in \(I\).

Some \(0'\)-computable reals are transcendental over \(E\).
Here is a direct check.
Every real algebraic over \(E\) admits a computable rational approximation in stages at precision \(2^{-n}\), with at most \(C(n+1)\) changes at each \(n\), whose last value has the required precision.
Indeed clear denominators of a polynomial over finitely many \(z_I\)'s having the real as a simple root.
Choose a rational isolating interval with opposite endpoint signs and derivative bounded away from zero throughout.
These properties persist for sufficiently close coefficient parameters.
Approximating the finitely many \(z_I\)'s within \(2^{-n-d}\) for a fixed sufficiently large \(d\) moves that root by at most \(2^{-n-1}\), by the mean value theorem and the polynomial coefficient bounds on the interval.
At each stage use positions \(0,\ldots,n+d-1\), setting a digit to one exactly when its membership has been seen so far.
Use rational bisection to error \(2^{-n-1}\) if the endpoint signs are opposite, and zero otherwise.
The digit vectors change only \(O(n+1)\) times.

Enumerate programs outputting successive rationals for each input \(n\), paired with positive integers \(C\).
Start their approximations at zero and ignore changes after \(C(n+1)\) changes.
The oracle \(0'\) finds the final output at a chosen precision by testing successively whether a later change occurs.
Starting in \([0,1]\), for the \(i\)-th pair with \(i\ge0\) take \(n=2i+4\).
Of the two extreme closed quarters of the current interval of length \(4^{-i}\), at least one avoids the closed \(2^{-n}\)-neighborhood of that output.
Choose one such quarter and continue.
The unique resulting point is \(0'\)-computable and has none of the stated approximations.
This does not exhibit such a value as \(g\) or as a rank.

The remaining problem on the universal group is to rule out or realize a real derivation with (2) and \(\partial g=1\), respecting all rank inequalities and field relations.
The powers in [C2011](../claims/Yin_C_A2011_v1.md#a-finite-construction) alone give no control of a derivative across the infinite average.
The word problem bounds in [C429](../claims/Yin_C_A0429_v1.md#the-criterion-for-an-individual-matrix), [C446](../claims/Yin_C_A0446_v1.md#statement) and [C503](../claims/Yin_C_A0503_v1.md#statement) do not by themselves imply an embedding back into \(U\).
For example, the torsion-free array group \(L_I\) of [C248 v2 (3) and (4)](../claims/Yin_C_A0248_v2.md#a-group-recording-a-set-of-lengths) with \(I\) the halting set has a word problem decidable in \(0'\).
For \(i\ge0\), the displayed commutator there is trivial precisely when \(i\notin I\).
An embedding in a finitely presented group would make that complement computably enumerable by enumerating consequences of its relators.
For a group satisfying just C2011 (3), the independent shifts, recursive auxiliary groups and embeddings used in (4) through (11) have not been supplied.

## Current assessment

[Selected decision](#decision-reviewed-real-derivations)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-27T04:02 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Real derivation criterion, field of constants, equivalence (3), identities (1)–(2), derivative tail bound, finite feasibility criterion and precise computability consequences. |
| argument | [Argument](#argument) | Attenuating derivative costs (4)–(7), opposite encodings, averaging over patterns (8)–(10), ordered to real comparison, interval automaton and (11), finite systems and computability including the separation example. |
| dependency | [C413](Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | Existence of a finitely presented torsion-free group containing all countably generated recursively presented torsion-free groups. |
| dependency | [C2011](Yin_C_A2011_v1.md#decision-reviewed-opposite-derivatives) | Powers hypothesis, ordered derivation criterion including (4) there and its use for each fixed rank. |
| dependency | [C1985](Yin_C_A1985_v1.md#decision-reviewed-free-factor-residues) | Schur realization, rank arithmetic, subgroup equivalence on free products and the additional obstruction on a factor. |
| dependency | [C429](Yin_C_A0429_v1.md#decision-reviewed-recovery-in-overgroups) | Halving a scalar nullity up to one half by actual inverses and shifts. |
| dependency | [C248 v2](Yin_C_A0248_v2.md#decision-reviewed-all-real-nullities) | Integer removal, compression, half projection identity and the final example coding a set of lengths. |
| dependency | [C1093](Yin_C_A1093_v1.md#decision-reviewed-universal-tails) | Integral nonintegral witness, graph calculation, torsion-free interval and rectangle constructions, letter encoding, uniform computability implication and the moment bound. |
| dependency | [C465](Yin_C_A0465_v1.md#decision-reviewed-rational-eigenvalue) | Promislow presentation with the rank-one integral matrix whose augmentation is four times the identity, without the later construction. |
| dependency | [C502](Yin_C_A0502_v1.md#decision-reviewed-integral-list) | Exact finite rational combinations of integral nullities for complex group-ring ranks. |
| dependency | [C446](Yin_C_A0446_v1.md#decision-reviewed-computable-traces) | Lower semicomputability of individual complex ranks relative to the word problem. |
| support | [C503](Yin_C_A0503_v1.md#statement) | Comparison with overgroups at the prescribed word problem degree. |

### Decision reviewed-real-derivations

| Field | Value |
| --- | --- |
| date | 2026-12-27T04:07 |
| status | proved |
| reason | I accept the real criterion and (1)–(11). Small auxiliary costs suffice for each finite comparison in the ordered space. For the real derivations the second interval law controls the derivative of the omitted tail. The computability separation concerns real numbers in general and gives no instance of failure for a group. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Real derivation criterion, field of constants, equivalence (3), identities (1)–(2), derivative tail bound, finite feasibility criterion and precise computability consequences. |
| argument | [Argument](#argument) | Attenuating derivative costs (4)–(7), opposite encodings, averaging over patterns (8)–(10), ordered to real comparison, interval automaton and (11), finite systems and computability including the separation example. |
| dependency | [C413](Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | Existence of a finitely presented torsion-free group containing all countably generated recursively presented torsion-free groups. |
| dependency | [C2011](Yin_C_A2011_v1.md#decision-reviewed-opposite-derivatives) | Powers hypothesis, ordered derivation criterion including (4) there and its use for each fixed rank. |
| dependency | [C1985](Yin_C_A1985_v1.md#decision-reviewed-free-factor-residues) | Schur realization, rank arithmetic, subgroup equivalence on free products and the additional obstruction on a factor. |
| dependency | [C429](Yin_C_A0429_v1.md#decision-reviewed-recovery-in-overgroups) | Halving a scalar nullity up to one half by actual inverses and shifts. |
| dependency | [C248 v2](Yin_C_A0248_v2.md#decision-reviewed-all-real-nullities) | Integer removal, compression, half projection identity and the final example coding a set of lengths. |
| dependency | [C1093](Yin_C_A1093_v1.md#decision-reviewed-universal-tails) | Integral nonintegral witness, graph calculation, torsion-free interval and rectangle constructions, letter encoding, uniform computability implication and the moment bound. |
| dependency | [C465](Yin_C_A0465_v1.md#decision-reviewed-rational-eigenvalue) | Promislow presentation with the rank-one integral matrix whose augmentation is four times the identity, without the later construction. |
| dependency | [C502](Yin_C_A0502_v1.md#decision-reviewed-integral-list) | Exact finite rational combinations of integral nullities for complex group-ring ranks. |
| dependency | [C446](Yin_C_A0446_v1.md#decision-reviewed-computable-traces) | Lower semicomputability of individual complex ranks relative to the word problem. |
| support | [C503](Yin_C_A0503_v1.md#statement) | Comparison with overgroups at the prescribed word problem degree. |
| review | [R1983](../audits/reviews/Yin_R_A1983_v1.md#finding) | Isolated verification of both derivation settings, the coding and bound on tails, the finite systems, the oracle claims, the single integral test and all nine dependencies. |
