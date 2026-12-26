---
author: Yin
---

# Long products of inverse blocks and the last-site Schur complement

For a [Moore–Penrose realization](../tasks/Yin_T_F0012_v4.md#axis-b-operators) one needs maximal minors on a prescribed final site, even when the determinant vanishes identically.
A difficulty with applying the [inverse-block estimate](Yin_C_F0396_v1.md#statement) directly is that a triangular pencil can have polynomial inverse blocks.
For instance the inverse of \(\left(\begin{smallmatrix}1&-x\\0&1\end{smallmatrix}\right)\) contains the block \(x\).
On sign inputs a sum of coordinates of that block can have only polynomially many values.
We separate directions needed to test the rank from directions on which a polynomial observation may survive.

<a id="statement"></a>
## The finite-dimensional conclusions

Use the [fixed independent Hermitian Wigner laws](Yin_C_F0604_v1.md#statement) and a fixed complex affine pencil \(P=P_0+\sum_j P_j X_j\) of order \(p\) with no shrunk subspace including the drift.
For algebraic substitutions take arbitrary Hermitian inputs whose strict upper entries in each color are in the real linear span of its upper law.
Allow real diagonals in colors with nonzero raw diagonal variance and zero diagonal entries in the others.
One may also allow all real diagonals in real-axis colors.
Write \(\gamma_j\) for the unit phase on a line and \(1,\mathrm i\) for the two directions of a plane.
In expressions involving directions, \(j\) denotes the color together with its chosen direction and \(P_j\) uses the same coefficient for either direction in one color.
The real coordinates within a planar edge may be dependent.
Call such substitutions admissible and an admissible inverse available where it exists.

Given the old tuple \(W\) with \(G=P(W)^{-1}\), write \(G_{ab}\) for its site blocks.
Set \(P_h=P_0+\sum_j h_j P_j\) using one normalized last diagonal per color.
For \(N=n+1\) and old size \(n\), with real raw upper coordinates \(x_{aj}\) to the last site, elimination gives the remaining matrix
\[
           S=P_h-N^{-1}\sum_{a,b,j,l}x_{aj}x_{bl}
                     \bar\gamma_j\gamma_l P_j G_{ab}P_l .              \tag{1}
\]
All old and new entries use \(N^{-1/2}\).
The following conclusions will be used together.

* There are fixed real spaces \(\mathcal T=U\oplus V\) of complex \(p\)-square matrices with \(U\perp V\) for the real Hilbert–Schmidt structure and \(S-P_h\in\mathcal T\).
  Suppose that some admissible last-site Schur complement at last diagonal zero has rank at least \(p-k\), with \(0\le k\le p\).
  Then the [sum of squared minors](#rank) of order \(p-k\) on \(P_h+u+V\) is a nonzero polynomial in real coordinates of \(V\) for every \(u\in U\) and all small \(h\) in the allowed diagonal space.
  For \(\|u\|\le n^a\), \(a>0\) fixed, its maximum coefficient modulus is at least \(n^{-C_a}\) for large \(n\), uniformly on a fixed closed ball of such \(h\).
* For a real functional \(\theta\) on \(\mathcal T\), the [paired kernels](#symbols) of the quadratic part admit one fixed affine representation by an observation \(c\), a system \(L\) and input columns \(b_{jl}(\theta)\).
  The coordinates of the inverse row are linearly independent on the formal alphabet defined below.
  On the [polynomial part](#polynomial) of \(L\) the inverse is polynomial with a common bound on the length of nonzero products of normalized noise matrices.
  On the quotient, the collective source norm bounds \(\|\theta|_V\|\) from below up to a fixed factor.
* For actual inputs with \(N^{-1/2}=\delta\), the [scaled system](#gscale) resolves the equality of imaginary-axis letters and their signed reflections at zero diagonal.
  The source bound on the quotient loses at most a factor of order \(\delta\).
  The simultaneous kernel of both orientations there is the fixed space \(K_H\) described below for small positive \(\delta\), with a uniform lower bound on its complement.
  The projections off its site images have a uniform positive lower bound in expectation as in (13).
  These are algebraic and one-site assertions, without a singular-value probability assertion for the full inverse row.

<a id="argument"></a>
<a id="paths"></a>
## Products of arbitrary lengths

Write \(G(T)=P(T)^{-1}\) for the available inverses.
They exist at every sufficiently large even size even with zero diagonals, by the [fixed-law affine theorem](Yin_C_F0385_v17.md#statement) with the diagonal laws set to zero.
For \(d\ge2\) take products
\[
    (\delta_1P_{j_1})G(T_1)_{a_1 b_1}(\delta_2P_{j_2})
       \cdots G(T_{d-1})_{a_{d-1}b_{d-1}}(\delta_d P_{j_d}),
        \qquad
    \delta_1=\bar\gamma_{j_1},\quad \delta_d=\gamma_{j_d},               \tag{2}
\]
with independently chosen available inverses and intermediate phases either \(\gamma_j\) or \(\bar\gamma_j\) in the corresponding color.
Pair each product with its reverse by **adding** the two.
In the reverse, reverse the order of factors, conjugate the phases, exchange \(a_i,b_i\) in each block and keep the channel matrices themselves unchanged.
Write \(\mathcal T_l\) for the real span of all pairs of length at least \(l\), \(l\ge2\).
Set
\[
             \mathcal T=\mathcal T_2,\qquad
             V=\bigcap_{l\ge2}\mathcal T_l,\qquad U=\mathcal T\ominus V .
\]
The spaces stabilize by finite dimension.
Interchanging \((a,j)\) and \((b,l)\) in (1) gives \(S-P_h\in\mathcal T\).

<a id="rank"></a>
### The ranks on an affine translate

Choose an available substitution with all diagonals zero and change its last diagonal to \(h\).
It remains available for all sufficiently small \(h\).
Write \(G_0=G(T)_{ii}\) at its last site \(i\).
For \(X\in\mathcal T_d\) use the real-linear operator
\[
                  D_X Z=XG_0 Z+ ZG_0 X .
\]
Concatenating two pairs in both orders gives \(D_X\mathcal T_l\subset\mathcal T_{d+l}\).
Indeed reversal keeps \(G_0\) fixed.
Also
\[
                       D_X P_h-2X\in\mathcal T_{d+1}.                       \tag{3}
\]
For this use \(P_hG_0=I-\sum_{j,b\ne i}P_j T_{j,ib}G(T)_{bi}\) and \(G_0P_h=I-\sum_{j,b\ne i}G(T)_{ib}P_j T_{j,bi}\).
The two sums extend the pair at opposite ends with conjugate phases.
The sums use colors, with the first phase conjugated and the last phase unaltered since \(i\) is the last site.
Consequently the invertible map
\[
             e^{D_X/2}Z=e^{XG_0/2}Z e^{G_0 X/2}                     \tag{4}
\]
preserves rank, takes \(V\) onto \(V\), and sends \(P_h+Z\) to \(P_h+Z+X\) modulo \(\mathcal T_{d+1}\) for \(Z\in\mathcal T\).
Starting at any two translates \(P_h+u+V,\ P_h+u'+V\), first correct the difference modulo \(\mathcal T_3\), then the remaining difference modulo \(\mathcal T_4\) and continue until the spaces stabilize.
This identifies their rank sets for all \(u,u'\in U\).

Use the witness in the statement, keeping its old block fixed.
Its rank is still at least \(p-k\) after changing the last diagonal from zero to any \(h\) in a sufficiently small fixed closed ball in the allowed space.
Write
\[
         F(Y)=\sum_{|I|=|J|=p-k}|\det Y_{I,J}|^2 .                        \tag{5}
\]
It follows that \(F(P_h+u+v)\) is a nonzero polynomial in real coordinates of \(v\in V\) for **every** \(u\in U\).
For each fixed \(a>0\) and all \(\|u\|\le n^a\) the largest absolute coefficient is at least \(n^{-C_a}\).
Indeed its minimum over that closed ball of \(h\) and the closed ball of \(u\) of radius \(R\) is positive by compactness, and its graph is semialgebraic by the [real elimination argument](Yin_C_F0195_v2.md#argument).
A graph has empty interior, so the product of the nonzero polynomials in a finite sign description vanishes on the graph.
Remove the largest common power of the second variable from this polynomial.
The constant term in that variable is now a nonzero polynomial in \(R\), bounded away from zero for all sufficiently large \(R\).
The other coefficients grow at most polynomially, giving the asserted lower bound whenever the minimum is less than one.
The case \(V=0\) uses the constant polynomial on a zero-dimensional space.

<a id="symbols"></a>
## Detecting the variables outside the polynomial part

For \(\theta\) a real linear functional on \(\mathcal T\), extended by orthogonal projection, put
\[
      f_{\theta,jl}(W)_{ab}
           =\theta\big(\bar\gamma_j\gamma_l P_jG_{ab}P_l
                         +\bar\gamma_l\gamma_j P_lG_{ba}P_j\big).
                                                                            \tag{6}
\]
These are real site matrices, and are evaluations of scalar noncommutative rational expressions linear in the real parameter \(\theta\).
Use the four affine symbols for the full matrices \(P(W),P(W)^*,\overline{P(W)},P(W)^{\mathsf T}\), the adjoint acting on both channel and site factors.
The original and adjoint symbols use the letters \(W_j\), and the conjugate and transpose symbols use \(\bar W_j\).
In fact every real-linear functional is the real part of a complex-linear one, and (6) thus uses precisely combinations of the channel blocks of the four inverses.
When calling such an expression polynomial we mean equality with a fixed complex noncommutative polynomial at every finite complex matrix substitution where the displayed inverses exist.

<a id="gsymbols"></a>
### The two families of formal variables

Separate the colors as follows.

* The first group consists of the real colors and the purely imaginary colors with zero diagonal.
  The two families share a letter \(X_j=W_j\) there, using the sign \(\epsilon_j=1\) for real and \(-1\) for imaginary colors in the reflected symbol.
* The second group consists of oblique and planar colors.
  Use distinct letters \(X_j=W_j,\ Y_j=\bar W_j\).
* The third group consists of the purely imaginary colors with nonzero diagonal variance.
  Use distinct letters \(X_j=W_j,\ Y_j=-\bar W_j=W_j-2\delta H_j\), with the negative sign absorbed into the reflected symbol.
  Here \(H_j\) is the independent raw diagonal matrix.

The first family uses \(X\) throughout, the second the shared letters and \(Y\) elsewhere.
Call the substitution identifying \(Y_j=X_j\) in the third group the specialization.
Here \(\delta=N^{-1/2}\), independently of the symbols for phases in (2).
Before specialization all distinct letters are formally independent.
After specialization the two families still have different letters in the second group.
All formal assertions below mean identities at regular finite complex matrix substitutions for the indicated symbols.
Regular bases, also after specialization, exist by using even actual substitutions with the third-group diagonals set to zero.
The inverse rows and their coefficients have no formal dependence on \(\delta\) at this point.

If **all** (6) are polynomial for a given \(\theta\), then \(\theta|_V=0\).
To see this take (2) with \(d-2\) larger than all the degrees, and the block diagonal sum of its \(d-1\) available tuples.
Perturb the edge from \(b_i\) in summand \(i\) to \(a_{i+1}\) in summand \(i+1\) by a real variable times \(\delta_{i+1}\) in color \(j_{i+1}\), reflecting below.
To realize the prescribed orientations of the interior links in the path test, put the disjoint summands in an order satisfying the prescribed earlier and later relations for each adjacent pair.
These constraints orient the edges of a path and are acyclic.
The internal site order of each summand is preserved.
Read in (6) the entry between \(a_1\) of the first summand and \(b_{d-1}\) of the last, with the two exterior colors of (2).
The mixed coefficient of all these distinct variables is zero by the degree bound.
By expansion of the inverse the only walk of length \(d-2\) between those summands crosses each link once in order.
The coefficient is therefore \((-1)^{d-2}\) times \(\theta\) of the pair (2), proving the claim.

We need a simultaneous representation with explicit control of polynomial outputs.
Take \(p\) copies of each of the four symbols, forming an affine direct sum \(\mathcal M\).
With one fixed scalar row \(c\) summing the \(i\)-th observation in the \(i\)-th copy, all the expressions (6) take the form \(c\mathcal M^{-1}b_{jl}(\theta)\) with constant columns real-linear in \(\theta\).
Channel maps here and below are amplified by identity on sites.
Before reducing this representation, append polynomial observations as follows.
Let \(\mathcal R_0\) be the span of the original inverse row functions before reduction.
For the subspace in \(\mathcal R_0\) whose specialization is polynomial there is a uniform finite degree bound \(d\) by taking a finite basis.
Each such specialized polynomial is a sum of two polynomials in the two separate families.
Indeed a mixed word using a letter private to each family is impossible.
Taking the alternating difference under replacement of the two private alphabets by two disjoint copies gives zero for the sum of family functions, while every mixed word survives in the original letters with its own coefficient.
This polynomial test is valid at finite sizes by the simultaneous regular open sets in multiples of a common base size and by word shifts.
Here and below a finite list of regularity conditions which use different copies can be met simultaneously whenever each is regular somewhere, by the same polynomial open set argument.
Lift the two pure polynomials back to their respective alphabets.
Append to the direct sum the triangular word realizations of all monomials of degree at most \(d\) in each separate family, including the constant.
For a word of length \(l\) one may use identity on the diagonal and negatives of its successive letters on the first superdiagonal of a matrix of size \(l+1\), observing the first coordinate of the inverse.
All the added coordinates are polynomial.
Extend \(c\) by those indicated observations.
Use zero input in the added summands for the \(b_{jl}\)'s and keep \(\mathcal M\) for the enlarged direct sum.

<a id="independence"></a>
### A minimal row representation

Choose a pair of complex row spaces \(W_0,V_0'\) of smallest equal dimension with \(c\in V_0'\) and \(W_0\mathcal M_j\subset V_0'\) for **every** coefficient including the drift.
For their row bases \(W_*,V_*\), write \(W_*\mathcal M=L V_*,\ c=c'V_*\).
The square \(L\) is invertible wherever \(\mathcal M\) is, by the row ranks in the first identity.
The pencil \(L\) has no shrunk subspace by this finite invertible substitution.
We have \(c\mathcal M^{-1}=c'L^{-1} W_*\), so use the reduced symbols \(c'L^{-1}(W_*b_{jl})\), renaming the row and columns \(c,b_{jl}\).
There is now no proper row pair of the indicated kind for \(L\).

The coordinates of \(R=cL^{-1}\) are linearly independent over \(\mathbb C\) as rational functions.
Here are details permitting a singular scalar drift.
At a regular base \(T\) of size \(a\), formally expand \(R\) in independent noncommuting increments \(y_{j,uv}\) inserted with matrix units \(E_{uv}\) in each letter.
Every relation on regular finite substitutions gives the same relation on these coefficients by evaluating the increments on [nilpotent word shifts](Yin_C_F0396_v1.md#visibility).
Let \(\mathscr W\) span the rows of all coefficients and let \(W'\) span all channel slices of these rows.
Reading the last letter in the inverse series gives
\[
  \mathscr W L(T)=
       \left(\mathbb C c+\sum_{j>0} W'L_j\right)\otimes\mathbb C^{1\times a}
                       =V'\otimes\mathbb C^{1\times a}.                    \tag{7}
\]
Indeed multiplication on the right by the last coefficient \(L_j\otimes E_{uv}\) places any selected slice times \(L_j\) at any selected site.
Subtracting the noise of \(L(T)\) also gives \(W'L_0\subset V'\).
The invertible substitution implies \(\dim W'\le\dim V'\), while (7) gives \(a\dim V'=\dim\mathscr W\le a\dim W'\).
By minimality \(W',V'\) are full and so is \(\mathscr W\).
This proves independence.
The identity of rows before and after reduction is \(c_{\rm old}\mathcal M^{-1}=R W_*\), and \(W_*\) has a right inverse, so the two lists of rational functions have the same span.
This is also an identity on the common regular set after specialization.

<a id="polynomial"></a>
### The polynomial block

Define channel column spaces
\[
    E=\{e: R e\text{ is polynomial}\},\qquad
    K=\{v: L_j v\in E\ \text{for all }j>0\}.
\]
The identity \(RL=c\) implies \(L_0 K\subset E\).
Thus invertibility at a regular base yields \(\dim K\le\dim E\).
We prove the reverse inequality.
In the preceding expansion the series of \(R\) times a column \(w\) is polynomial exactly for \(w\in E\otimes\mathbb C^a\).
One direction follows by substitution or nilpotent word shifts.
For the other direction substitute the increments \(I_a\otimes X_j-T_j\otimes I\) in matrix form at arbitrary finite size for \(X\).
The formal polynomial equality holds at each size first near zero by the convergent expansion, then at every regular evaluation by clearing scalar determinants.
After this substitution the original total letters are \(I_a\otimes X_j\).
Each site slice therefore expresses \(R(X)\) times the corresponding slice of \(w\) as a fixed polynomial in \(X\), proving the assertion.
For \(w\in E\otimes\mathbb C^a\) put \(v=L(T)^{-1}w\).
The product of the series by \(w=L(T)v\) is the constant \((c\otimes I_a)v\) minus
\[
             \sum_{j,u,l}
                   R(T+y)(L_j\otimes E_{ul})v\,y_{j,ul}.
\]
The distinct last letters force each preceding series to be polynomial.
Thus \(v\in K\otimes\mathbb C^a\), giving the missing dimension inequality by invertibility.

Use orthonormal bases with \(K,E\) first in the domain and codomain respectively and write
\[
                 L=\begin{pmatrix} B&D\\0&L'\end{pmatrix}.              \tag{8}
\]
Let \(\Pi,\Pi_o\) project to the second domain and second codomain in this notation.
The joint noise kernel of \(L'\) is zero by the definition of \(K\).
The first part \(c_B B^{-1}\) of the row \(R\) is polynomial and its coordinates are linearly independent.
Its coefficient rows span the whole first row space.
Multiplication of this polynomial row by \(B\) gives the constant \(c_B\) as a polynomial identity, since it holds on a nonempty open set in every multiple of the regular base size and testing matrix words detects polynomials.
Reading each word ending with \(j\) shows that the row space times \(B_j\) is contained in the row space times \(B_0\).
Thus \(B_0\) is invertible by the trivial common kernel of all coefficients.
Expanding \(c_B B^{-1}\) at zero shows that multiplying any of its coefficient rows by a sufficiently long product of \(B_j B_0^{-1}\) gives zero.
Hence every product of \(r_*\) matrices \(B_0^{-1}B_j,\ j>0\), is zero for some fixed \(r_*\ge1\).
The same conclusion holds vacuously for an empty first part.
In particular \(B^{-1}\) is polynomial and products of \(r_*\) factors \(B(T)^{-1}\sum_{j>0}B_j\otimes Z_j\) vanish for arbitrary site matrices, also when the \(Z_j\)'s vary between factors.

By (6) and the path test the kernel of \(\theta\mapsto(\Pi_o b_{jl}(\theta))_{j,l}\) annihilates \(V\).
Finite-dimensional linear algebra gives
\[
          \left(\sum_{j,l}\|\Pi_o b_{jl}(\theta)\|^2\right)^{1/2}
                                    \ge c_0\|\theta|_V\| .                \tag{9}
\]
When \(V\ne0\) we therefore have a nonempty \(L'\).

Write \(E_d\) for the columns \(e\) on which the row \(R\) specializes to zero, and retain \(E\) for the polynomial columns before specialization.
By the polynomial enlargement,
\[
        \{e:(R e)_{\rm sp}\text{ is polynomial}\}=E_d+E .               \tag{10}
\]
In fact subtract the added polynomial part first, then use the two lifted polynomials for the original part.
The subscript on \(E_d\) here denotes the space killed by specialization.
Formula (9) holds for the full, unspecialized reduction.

<a id="gscale"></a>
### Resolving a diagonal difference

There is a state space \(K_d\) of dimension \(\dim E_d\) annihilated by \(c\), mapped into \(E_d\) by every coefficient of \(L_{\rm sp}\), including the drift.
For a proof apply the series calculation (7) to \(L_{\rm sp}\).
It gives an equal-dimensional row pair \(W',V'\), and \(W'\) annihilates \(E_d\).
Conversely \(e\) annihilated by \(W'\) gives the zero series at the regular base and thus a zero rational function by substituting \(I\otimes X_j-T_j\otimes I\) in the increments as before.
Hence \(W'\) is the annihilator of \(E_d\), and take \(K_d\) to be the annihilator of \(V'\).
The quotient pencil for the spaces modulo \(K_d,E_d\) has independent inverse row coordinates with the induced observation \(c\) by the definition of \(E_d\).

Choose fixed bases simultaneously adapted to \(K,K_d\) in the domain and to \(E,E_d\) in the target.
These bases need not be orthogonal, but use the Euclidean norms and coordinate projections in the resulting fixed coordinates.
To see compatibility of the dimensions, evaluate \(L_{\rm sp}\) at one regular finite base.
It maps the amplifications of \(K\) and \(K_d\) onto those of \(E\) and \(E_d\) respectively, and similarly for the intersections and sums.
The polynomial subspace in the specialized quotient has target \((E+E_d)/E_d\) by (10).
Its corresponding domain from the argument before (8) is \((K+K_d)/K_d\), by the coefficient inclusions and equal dimensions.
In particular, after both quotients the noise maps of the specialized pencil have trivial joint kernel over the distinct remaining letters.

For the actual system apply a column scaling by \(\delta^{-1}\) on \(K_d\) and a row scaling by \(\delta\) on \(E_d\), using identity on their chosen complements.
Call the two maps \(T_\delta,S_\delta\) respectively and put
\[
       M_\delta=S_\delta L_{\rm actual}T_\delta,\qquad
       b^\delta_{jl}=S_\delta b_{jl} .
\]
The observation \(c\) is unchanged because it kills \(K_d\), so \(cM_\delta^{-1}b^\delta_{jl}\) represents (6) at the actual inputs.
The off-diagonal entry matrices are bounded and continuous at \(\delta=0\), since the specialized coefficients have zero lower left block in these splittings.
More precisely in the order \(d,\text{complement}\), a specialized coefficient
\(\left(\begin{smallmatrix}B&D\\0&F\end{smallmatrix}\right)\) becomes
\(\left(\begin{smallmatrix}B&\delta D\\0&F\end{smallmatrix}\right)\).
The additional terms \(-2\delta L_{Y_j}\otimes H_j\) of the third group have bounded channel coefficients after scaling, with only the lower left blocks surviving at \(\delta=0\).
The ordinary normalized diagonal entries are retained in the actual letters.
All systems remain block triangular in the polynomial splitting (8).
Denote the quotient modulo \(K,E\) of \(M_\delta\) by \(M'_\delta\), and keep \(\Pi,\Pi_o\) for these projections.
The coordinate change preserves (9) after decreasing the fixed constant if needed, since the finite-dimensional quotient norms are equivalent.
Since row scaling on that quotient decreases norms by at most the factor \(\delta\),
\[
      \Big(\sum_{j,l}\|\Pi_o b^\delta_{jl}(\theta)\|^2\Big)^{1/2}
                                 \ge c_0\delta\|\theta|_V\| .           \tag{11}
\]

Write \(A^\pm_{j\nu}(\delta)\) for the two oriented matrices of \(M_\delta\) on the supported raw coordinates, and \(A^{\prime\pm}_{j\nu}(\delta)\) for those of \(M'_\delta\).
Thus each includes the physical phase, with the common factor \(N^{-1/2}\) left outside.
In the second group the two orientations together span both formal letter coefficients, since the phase and its conjugate have nonreal ratio on an oblique line, and two independent directions are available in the planar case.
In the first and third groups they see the single specialized letter coefficient per color.
The following describes the remaining possible joint noise kernel.

At \(\delta=0\) the off-diagonal coefficients are block diagonal for the \(d\) splitting.
In \(M'_0\) the complementary block has trivial joint kernel by the specialized quotient argument following (10).
Call the joint kernel in the \(d\) block \(K_H\).
It is a common kernel for all \(\delta\), since the lower left off-diagonal coefficients vanish and the \(d\) block is unchanged.
On the coordinate orthogonal complement of \(K_H\) the combined map for both orientations has a uniform positive lower bound for small \(\delta\), by continuity and compactness.
Write \(P_H\) for the projection onto this complement.

At the limit the site shift of \(M'_\delta\) on \(K_H\), with raw diagonal vector \(h'\) in the third group, has form
\[
       J(h')z=\binom{J_0 z}{-2\sum_{j} h'_j J_j z}
                                \qquad(z\in K_H).                       \tag{12}
\]
Here \(J_0\) is injective by the regular specialized substitution on the \(d\) block, since the specialized noises kill \(K_H\).
The \(J_j\) also have trivial joint kernel on \(K_H\).
Indeed a lift \(v\in K_d\) of a vector killed by every \(J_j\) in that kernel would have \(L_{Y_j}v\in E+E_d\) in every third-group color.
But \(R L_{Y_j} v\) uses only the second family.
To check this choose a lift \(\hat v\) with \(V_*\hat v=v\) in the row reduction, so the expression equals \(c_{\rm old}\mathcal M^{-1}\mathcal M_{Y_j}\hat v\).
Every summand with this letter is in that family.
Specialization merely renames letters within this expression.
Its polynomiality by (10) therefore implies \(L_{Y_j}v\in E\) before specialization.
For clarity, equality on the regular sets for the extra symbols suffices here by clearing determinants in common multiples of the base size, then using direct sums of any given substitution with itself.
If the specialized polynomial involves extra letters, replace them by zero in the polynomial after clearing denominators of the second family alone, since the expression itself uses no such letters.
Since the combined third-group coefficients and the other separate noise coefficients already map \(v\) into \(E\), the definition of \(K\) gives \(v\in K\).
This proves the assertion.
Consequently the subspaces \(\operatorname{ran}J(h')\) have almost-sure common intersection zero, by injectivity of \(J_0\) and the positive definite covariance of the independent noisy diagonals.
In the absence of the third group \(K_H=0\).

At each site restrict for this test to raw diagonals in a large fixed ball and let \(Q_i\) be the projection off the image of \(K_H\) under the **actual** site shift of \(M'_\delta\), putting \(Q_i=0\) outside that ball.
Choose the ball large enough that
\[
                            \mathbb E Q_i\ \ge c_1 I                      \tag{13}
\]
with \(c_1>0\) uniformly for sufficiently small \(\delta\).
Indeed at the limit the uncut expectation is positive definite by (12), truncation converges in norm, and on the fixed ball the actual projections converge uniformly by the lower bound on \(J_0\).
The \(Q_i\)'s are independent across sites and of the off-diagonal entries.
There is no assertion of a uniform bound on the largest raw diagonal.

## Current assessment

[Selected decision](#decision-paths-reviewed)

## Assessment history

### Decision paths-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T13:27 |
| status | open |
| reason | The rank on translates is tested with arbitrarily long paired products. Independent examination of the inverse row reduction, polynomial directions and the diagonal scaling is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Schur systems](#statement) | Last-site complement, uniform rank test, polynomial directions, scaled source floor and simultaneous noise kernel. |
| argument | [Paired products](#argument) | Whole proof starting from lengths and reversal with either internal orientation. |
| support | [Translations](#rank) | Rank-preserving maps and the uniform polynomial coefficient bound. |
| support | [Paired kernels](#symbols) | Four inverse symbols and the real linear observation. |
| support | [Alphabets](#gsymbols) | Three kinds of letters, path order, specialization and polynomial enlargement. |
| support | [Row spaces](#independence) | Regular matrix base and inverse row independence. |
| support | [Polynomial block](#polynomial) | Quotient, nilpotence and the unspecialized source estimate. |
| support | [Scaled coefficients](#gscale) | Simultaneous invariant pairs, diagonal scaling, quotient kernel and one-site projections. |
| support | [Moore–Penrose realization](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular dimensions of a fixed rational realization. |
| dependency | [inverse-block estimate](Yin_C_F0396_v1.md#statement) | Motivation concerning strict pencils and polynomial outputs. |
| dependency | [fixed independent Hermitian Wigner laws](Yin_C_F0604_v1.md#statement) | Fixed entry model with a genuine reflected border. |
| dependency | [fixed-law affine theorem](Yin_C_F0385_v17.md#statement) | Regular even substitutions also after setting diagonals to zero. |
| dependency | [real elimination argument](Yin_C_F0195_v2.md#argument) | Semialgebraic projection at a real minimum and finite growth powers. |
| dependency | [nilpotent word shifts](Yin_C_F0396_v1.md#visibility) | Matrix base evaluation with independent word coordinates. |

### Decision paths-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T13:39 |
| status | proved |
| reason | The independent review verifies the ordering of both orientations, the uniform rank test with its zero-last-diagonal witness, the polynomial subspaces and nilpotence and the scaled observation including the site projections. The latter are one-site expectation bounds. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Schur systems](#statement) | Last-site complement, uniform rank test, polynomial directions, scaled source floor and simultaneous noise kernel. |
| argument | [Paired products](#argument) | Whole proof starting from lengths and reversal with either internal orientation. |
| support | [Translations](#rank) | Rank-preserving maps and the uniform polynomial coefficient bound. |
| support | [Paired kernels](#symbols) | Four inverse symbols and the real linear observation. |
| support | [Alphabets](#gsymbols) | Three kinds of letters, path order, specialization and polynomial enlargement. |
| support | [Row spaces](#independence) | Regular matrix base and inverse row independence. |
| support | [Polynomial block](#polynomial) | Quotient, nilpotence and the unspecialized source estimate. |
| support | [Scaled coefficients](#gscale) | Simultaneous invariant pairs, diagonal scaling, quotient kernel and one-site projections. |
| support | [Moore–Penrose realization](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular dimensions of a fixed rational realization. |
| dependency | [inverse-block estimate](Yin_C_F0396_v1.md#statement) | Motivation concerning strict pencils and polynomial outputs. |
| dependency | [fixed independent Hermitian Wigner laws](Yin_C_F0604_v1.md#statement) | Fixed entry model with a genuine reflected border. |
| dependency | [fixed-law affine theorem](Yin_C_F0385_v17.md#statement) | Regular even substitutions also after setting diagonals to zero. |
| dependency | [real elimination argument](Yin_C_F0195_v2.md#argument) | Semialgebraic projection at a real minimum and finite growth powers. |
| dependency | [nilpotent word shifts](Yin_C_F0396_v1.md#visibility) | Matrix base evaluation with independent word coordinates. |
| review | [Independent review](../audits/reviews/Yin_R_F0611_v1.md#finding) | Paired products at the last site, polynomial and specialized row reductions and the scaled quotient observation. |
