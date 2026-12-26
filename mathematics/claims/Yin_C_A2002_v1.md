---
author: Yin
---

# Testing rationality by powers of a single group element

One can use the two ranges of [C2000](Yin_C_A2000_v1.md#decision-reviewed-two-ranges) with no choice of an auxiliary function.
In the test on the adjoint range use the first few right translates of the denominator in steps of length \(N\) along one infinite cyclic subgroup.
For each fixed input the least required rank tends to the least rank in C2000 as \(N\to\infty\), allowing infinity.
All witnesses can vary with \(N\).

I obtained this criterion on 26 December 2026 UTC for Yin on [S13](../strategies/Yin_S_A0013.md#route) for [A0003](../tasks/Yin_T_A0003_v3.md#contract).
The reason for the quantifier over \(N\) is that a column of powers of a group element already has relations over the group ring.
The interpolation below bounds how often those relations can come from systems with boundedly many scalar parameters and a given loss of rank.
For a single test one can instead use the exponential of a selfadjoint group-ring element, with only countably many exceptional choices of one real parameter for the whole group.

## Statement

### Two choices of translates

Let \(G\) be a finitely generated group, \(g\in G\) of infinite order, \(M=\mathcal N(G)\) with group trace \(\tau\), \(H=L^2(M,\tau)\), \(U=L^0(M)\), and let \(D_G\) be the division closure of \(\mathbb CG\) in \(U\).
Choose any finite marking \(X_1,\ldots,X_d\), let \(\rho_j\) be right multiplication by \(X_j\) and use the minimum over ordinary finite ranks below.
Take any \(u\in U\).
Write \(r_*(u)\) for the least \(\dim_{\mathbb C} V-1\) among spaces in [C137, part 1](Yin_C_A0137_v1.md#statement) containing \(1,u\) with local uniqueness on this marking.
Set the minimum of an empty set to infinity throughout.
Thus \(r_*(u)<\infty\) exactly on \(D_G\).

For every integer \(N\ge1\) use the following witnesses.
Take a positive injective contraction \(c\in M\) and bounded finite-rank operators \(T_j\) on \(H\).
With \(\pi_c\) the orthogonal projection onto \(\mathbb C c\), set
\[
  B=(I-\pi_c)\sum_j[\rho_j,T_j],\qquad
  r=\operatorname{rank}_{\mathbb C} B,\qquad
  W=\mathbb C c+\operatorname{Ran}B .
\]
Require
\[
  cu\in W,\qquad \operatorname{Ran}T_j\subset W\quad(1\le j\le d),
  \qquad
  \operatorname{Ran}B^*=\operatorname{span}_{\mathbb C}
                 \{c g^{Nk}:0\le k<r\}.                             \tag{1}
\]
An empty span is zero.
Denote the minimum \(r\) by \(r_N(u)\).
Then
\[
  r_N(u)\le r_*(u),\qquad \lim_{N\to\infty}r_N(u)=r_*(u).            \tag{2}
\]
In particular, \(u\in D_G\) exactly when (1) is possible at bounded rank on some infinite set of \(N\).
At finite \(r_*(u)\) the minimum is eventually equal to \(r_*(u)\).
The threshold for a given accuracy can depend on the input.

A second version replaces \(g^{Nk}\) by
\[
                         \exp(kt(g+g^{-1})),\qquad
                         t\in\mathbb R\setminus\{0\}.               \tag{3}
\]
For a given \(u\), the minimum is at most \(r_*(u)\) for every such \(t\), and for every finite \(r<r_*(u)\) it is at most \(r\) at only finitely many \(t\).
Moreover outside a single countable exceptional set of real \(t\) for the group, the minimum equals \(r_*(u)\) **for all inputs, markings and choices of \(g\) simultaneously**.

All these statements hold also with \(W\subset M,\ uc\in M\) and \(\operatorname{Ran}T_j^*\subset M\) imposed.
They apply on every nontrivial group in the Task.
For the trivial group rank zero suffices directly.
These are different range requirements from the original equation and leave its question of complete deletion open.

### A finite bound for polynomial systems

We give the quantitative estimate used for both tests.
Now \(M\) can be any finite von Neumann algebra with a faithful normal tracial state, \(U=L^0(M)\), \({\rm t}\) is the summed trace on matrix diagonals and \(\operatorname{rk}\) is the corresponding rank.
Use either of the following families \(x_\lambda\).

* \(x_N=g^{-N}\), \(N=1,2,\ldots\), for a Haar unitary \(g\in M\).
* \(x_t=\exp(t h)\), \(t\) real, for a bounded selfadjoint \(h\) with nonatomic law.

Let \(K(p)\) have \(b\) rows and any fixed finite number of columns.
Its entries are polynomials of degree at most \(\ell\ge1\) in \(s\) commuting complex parameters \(p\) with coefficients in \(U\).
For \(1\le n\le b\) let \(P(p)\) be the projection describing the first \(n\) coordinates of the row kernel of \(K(p)\), so
\[
       U^{1\times n}P(p)=
       \{a:\exists a',\ (a,a')K(p)=0\}.
\]
Images, kernels and their dimensions here are the algebraic ones on affiliated rows, given by support projections and summed traces by [C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns), using adjoints to pass from columns to rows.
Put \(v_n(x)=(1,x,\ldots,x^{n-1})^{\mathrm t}\).
For \(0<\epsilon<1\) consider the exceptional parameters \(\lambda\) for which **some** \(p\) gives
\[
        \operatorname{rk}(P(p)v_n(x_\lambda))
                <{\rm t}(P(p))/n-\epsilon .                         \tag{4}
\]
There are none for \(n=1\).
Otherwise take any integer \(m\ge1\) such that
\[
      (1+\eta/b)^m>D=\binom{m\ell+s}{s},
      \qquad \eta=n\epsilon/4,\qquad L=nD^2 .
\]
Such \(m\) exist by polynomial growth.
The number of exceptions is at most
\[
          \big(1+\lfloor b/\eta\rfloor\big)^2
                  \,2(n-1)(2n-1)^{L-1}.                             \tag{5}
\]
The bound does not use a norm bound on the matrix coefficients, a rank denominator or a commutation relation between the coefficients and \(x_\lambda\).

In the exponential case fix also any countable tuple in \(U\).
Let \(E\) be the rank closure of the star-regular closure of the unital complex star algebra it generates.
Off a countable set of real \(t\),
\[
                \operatorname{rk}(A v_n(\exp(t h)))\ge
                          \operatorname{rk}(A)/n                     \tag{6}
\]
for every matrix \(A\) over \(E\) and every \(n\ge1\) equal to its number of columns.
The estimate is sharp by the identity.
This specifies a one-parameter family for [C2000 (1)](Yin_C_A2000_v1.md#preserving-a-fraction-of-the-rank-with-one-column).
For \(x_N=g^{-N}\) it would be false to impose (6) at one \(N\) on the entire regular closure containing \(g\), as seen by the row \((-g^{-N},1)\).

## Argument

### Interpolating on a finite set

For each exceptional parameter choose one offending point \(p\).
Write \(a(p)\) for the dimension of the full row kernel and \(a_0(p)\) for the dimension of its part with first \(n\) coordinates zero.
Thus \({\rm t}(P(p))=a(p)-a_0(p)\).
Use the two integer parts after division by \(\eta\) to group the chosen points so that in a group
\[
               A_0\le a(p)< A_0+\eta,\qquad
               B_0\le a_0(p)<B_0+\eta .
\]
This accounts for the first factor of (5).

Suppose a group has more parameters than the remaining factor.
Select \(L\) of them so that the sums \(\sum_i k_i\lambda_i\) for \(0\le k_i<n\) integral are all distinct.
At the next choice after \(j\) selections avoid
\[
        -\frac{\sum_{i=1}^{j}c_i\lambda_i}{c},
           \qquad |c_i|\le n-1,\qquad 0<|c|\le n-1
\]
with integral coefficients.
These forbid at most \(2(n-1)(2n-1)^j\) values including all earlier choices.
This proves the selection, with no bound on the selected numbers.

On the corresponding list of \(p_i\), take a basis of evaluations of scalar polynomials of degree at most \(m\ell\) for their span, remove its indices and repeat.
Each step uses at most \(D\) indices, so at least \(nD\) steps are possible.
The spans decrease by inclusion and their dimensions lie in \(1,\ldots,D\).
There are therefore \(n\) disjoint blocks giving bases of the same span.
Keep these blocks.
Each one already determines evaluation on their union for polynomials of every degree \(d\le m\ell\).
Use \(H_d\) for the vector space of degree at most \(d\) polynomials restricted to this union, and \(h_d=\dim H_d\).
Since \(h_0=1,\ h_{m\ell}\le D\), some \(d\in\{0,\ell,\ldots,(m-1)\ell\}\) satisfies
\[
                    h_{d+\ell}\le(1+\eta/b)h_d .                    \tag{7}
\]
In each of the \(n\) blocks select \(h_d\) indices giving a basis of evaluations on \(H_d\).
These choices need not be bases on \(H_{d+\ell}\).

Consider all rows \(f\) of length \(b\) with entries in \(H_d\otimes_{\mathbb C}U\) such that \(f K=0\) on the union of blocks.
This is a left \(U\)-module of dimension at least
\[
                   b h_d-(b-A_0)h_{d+\ell}.
\]
Indeed evaluations at a basis of \(h_{d+\ell}\) indices suffice to check the product by its degree.
At each index the image dimension is at most \(b-A_0\).
The part of the solution module with first \(n\) entries zero has dimension at most \((B_0+\eta)h_d\), by evaluating at just one basis for \(H_d\).
Hence its image \(V\) on the first \(n\) entries has
\[
            \dim_U V\ \ge\ (A_0-B_0-2\eta)h_d                       \tag{8}
\]
by (7).
The dimension subtractions follow by applying the support identity to the restricted maps, using bases of the scalar function spaces.

### An invertible evaluation matrix

On the \(n h_d\) selected indices use the map
\[
           w\longmapsto
             \big(w(p_i)v_n(x_{\lambda_i})\big)_i,\qquad
              w\in(H_d\otimes U)^{1\times n}.                        \tag{9}
\]
It is injective.
In a basis \(f_1,\ldots,f_{h_d}\) of \(H_d\), its matrix up to transpose has rows
\[
              \big(f_j(p_i)x_{\lambda_i}^k\big)_{k,j},
                    \qquad 0\le k<n,\quad 1\le j\le h_d .
\]
The entries commute since they are functions of one normal element.
First take the \(x_{\lambda_i}\) as independent indeterminates.
In the determinant, the monomial assigning power \(k\) to each row in the \((k+1)\)-st block has coefficient, up to sign, the product of the \(n\) nonzero evaluation determinants.
No other assignment gives that monomial.
Every power on any row is less than \(n\).

After substitution in the first case these monomials become distinct powers of the Haar unitary, so the determinant is a nonzero Laurent polynomial with zero kernel.
In the second case they become exponentials of \(h\) with distinct real exponents.
A nontrivial linear combination defines a nonzero entire function, by the Vandermonde matrix of the derivatives at zero.
It has at most finitely many zeros in the compact real spectral interval, all null for the law of \(h\).
In both cases the adjugate formula now gives an inverse over the commutative affiliated algebra.
Right multiplication by this matrix on rows is invertible even with entries in the larger \(U\).
This proves (9).

On \(V\) each coordinate of (9) has image dimension at most \(\operatorname{rk}(P(p_i)v_n(x_{\lambda_i}))\), since \(w(p_i)=w(p_i)P(p_i)\).
By (4) and the two bins, injectivity gives
\[
        \dim_U V < (A_0+\eta-B_0-n\epsilon)h_d
                    =(A_0-B_0-3\eta)h_d ,
\]
contradicting (8).
This proves (5).

For (6), the right supports of matrices in the indicated regular closure are covered by countably many templates of the form \(P(p)\).
Indeed use [the graph construction of C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns) for each finite list of letters and each expression in arithmetic, adjoints and relative inverses.
The projection itself is an expression, and its image consists exactly of the coordinate outputs in a homogeneous linear system.
Taking adjoints gives the asserted row system, with scalar coefficients and their conjugates allowed as separate parameters.
The argument on affiliated columns works with affiliated letters as in [C973](Yin_C_A0973_v1.md#projections-of-polynomial-systems).
Take the union of the exceptions from (5) with \(\epsilon=1/j\), \(j\ge2\), for all these templates.
Right support preserves the rank of the matrix and has the same rank effect on a column, by the relative inverse.
Approximation in rank then gives (6) on \(E\), since multiplication by a fixed column does not increase a rank error.

### The rank gap for a fixed input

We need a gap uniform over the possible witnesses in (1) at fixed \(r\).
Here \(n=r+1\), and we use the marking and the fixed input \(u\).
Use \(e_1\) for the first coordinate column, \(X_0=1\), and let \(K\) have first column \(e_1\) and \(n(d+1)\) further columns with entries arbitrary linear combinations of \(X_0,\ldots,X_d\).
Write \(\epsilon_0=(1,0,\ldots,0)\) for the row of the column width of \(K\).
Let \(\gamma\) be an arbitrary complex column of height \(n\).
All scalar coefficients of \(K,\gamma\) vary.

If \(r<r_*(u)\), there is a number \(\delta>0\) such that
\[
       a K=\epsilon_0,\quad a\gamma=u,\quad a\in U^{1\times n}
             \quad\Longrightarrow\quad
                    n-\operatorname{rk}K\ge\delta .                \tag{10}
\]
To see this consider the larger condition
\[
            \operatorname{rk}
            \begin{bmatrix} K&\gamma\\ \epsilon_0&u\end{bmatrix}
                              \le n .                               \tag{11}
\]
It is necessary since the last row is then a combination of the preceding rows.
It is Zariski closed in the scalar parameters.
Indeed multiply the last row on the left by the fixed affiliated unit \((1+uu^*)^{-1/2}\).
All coefficients are then bounded and the rank is unchanged, so [C128](Yin_C_A0128_v1.md#interpolation-on-the-coordinate-ring) applies.
If (11) has any solutions the rank of \(K\) attains its maximum there, by the same result on each of the finitely many irreducible components.

If the maximum were \(n\), (11) at a maximizer would put the last row in the left row span of \([K\ \gamma]\).
Indeed these rows already have rank \(n\), and equality of the two support traces gives equality of the row images over \(U\).
We obtain \(a\) as in (10), with \(a_1=1\).
The entries span a space of dimension at most \(n\) containing \(1,u\).
Every local map in C137 kills the first entry and transports each relation in the remaining columns of \(K\).
Its values on the entries therefore form a row killed by \(K\), hence zero by full row rank.
No independence of these entries is needed.
This contradicts \(r<r_*(u)\), proving (10).
The argument uses the one fixed input in (11).
It does not assert a gap for arbitrary deficient relation matrices on the marking.

### Application to the commutators

For \(x=g^{-N}\) in (1) or \(x\) given by (3) at \(k=1\), the adjoint range uses \(c(x^*)^k\).
The associated second tensor factors in the trace pairing are \(x^k c\).
They are linearly independent for \(0\le k<r\) by the infinite order of \(g\) or the nonatomic law of \(g+g^{-1}\) and \(t\ne0\).
The latter law is the image of normalized circle measure under \(z\mapsto z+\bar z\).
In particular the [construction from local uniqueness in C2000](Yin_C_A2000_v1.md#recovering-all-the-local-relations-at-once) works at every parameter on a space of dimension \(r_*(u)+1\) when finite, including the extra boundedness after simultaneous clearing.
It uses only independence of these factors in that direction.

For witnesses at any \(r\), put \(V=c^{-1}W\).
Its basis row \(a\) beginning with \(1\) can be taken from the first factors of the expansion of \(B\) against \(x^k c\) as in C2000 (6), after dividing by \(c\) on the left and adjoining \(1\).
Form \(K\) from a basis of all relations on \(a\) and its first translates, as in [C137](Yin_C_A0137_v1.md#testing-a-whole-space-or-a-single-vector), with the first column \(e_1\) and unused columns padded by zeros.
There are at most \(n(d+1)\) relation columns.
Then \(a K=\epsilon_0\) and \(a\gamma=u\) for some \(\gamma\), since \(cu\in W\).

Let \(P\) describe the row kernel of \(K\).
Its first row and column vanish by the first column of \(K\) and selfadjointness.
Dropping the first coordinate identifies the remaining projection \(P'\) with the projection for the row kernel of \(K\) with its first row deleted.
The calculation of [C2000 (6)](Yin_C_A2000_v1.md#recovering-all-the-local-relations-at-once) gives
\[
                             P'v_r(x)=0                             \tag{12}
\]
if \(r>0\).
Indeed the rows of \(P\) describe local maps on that basis.
After applying one to the first tensor factors and multiplying, every boundary and the discarded term along \(1\) vanish.
This calculation uses the displayed order of the second factors, so \(x\) need not be selfadjoint.

For \(0<r<r_*(u)\), (10) gives \({\rm t}(P')\ge\delta\).
Apply (4)–(5) to the matrix after deleting the first row with retained width \(r\) and any \(0<\epsilon<\min(1,\delta/r)\).
Only finitely many parameters allow (12), even though all entries of the relation matrix may change with the witnesses.
Rank zero in (1) or (3) requires \(u\) scalar.
This proves (2) and the finite exception assertion for each bound in (3), by taking the finite union over smaller ranks.
Finally, (6) applied to \(P'\) excludes (12) for every nonzero \(P'\) over the regular closure, simultaneously.
There are countably many \(g\) to consider and one may use the whole countable group as the generating tuple.
This proves the assertion for the group outside a single countable exceptional set.

## Current assessment

[Selected decision](#decision-reviewed-power-translates)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-26T20:19 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Minimum rank limit, fixed-input and simultaneous exceptional sets with all markings, finite count for polynomial systems and sharp rank bound on the rank closure. |
| argument | [Argument](#argument) | Complete proof of (1)–(12), including the arithmetic selection, dimension count on projected row kernels, rank attainment for the fixed input and both choices of adjoint range. |
| dependency | [C2000](Yin_C_A2000_v1.md#decision-reviewed-two-ranges) | The tensor expansion of the projected commutator sum, local maps, construction and boundedness on a space with local uniqueness. |
| dependency | [C137](Yin_C_A0137_v1.md#decision-two-vanishing-tests) | Whole-space criterion and the correspondence of local maps with the left kernel of the relation matrix. |
| dependency | [C837](Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Algebraic dimension and supports on affiliated modules and graph construction for the regular closure. |
| dependency | [C973](Yin_C_A0973_v1.md#decision-reviewed-compact-projections) | The extension of the construction of projected systems to arbitrary affiliated letters. |
| dependency | [C128](Yin_C_A0128_v1.md#decision-rank-strata-at-fixed-support) | Rank sublevels and attainment of maximum on an irreducible affine variety. |

### Decision reviewed-power-translates

| Field | Value |
| --- | --- |
| date | 2026-12-26T20:23 |
| status | proved |
| reason | I accept the proof, with the input fixed for the gap in (10). All witnesses may vary with the step of the translates, while the exceptional set in the exponential version can be taken simultaneously for the group. These criteria allow higher rank of the sum than the original equation. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Minimum rank limit, fixed-input and simultaneous exceptional sets with all markings, finite count for polynomial systems and sharp rank bound on the rank closure. |
| argument | [Argument](#argument) | Complete proof of (1)–(12), including the arithmetic selection, dimension count on projected row kernels, rank attainment for the fixed input and both choices of adjoint range. |
| dependency | [C2000](Yin_C_A2000_v1.md#decision-reviewed-two-ranges) | The tensor expansion of the projected commutator sum, local maps, construction and boundedness on a space with local uniqueness. |
| dependency | [C137](Yin_C_A0137_v1.md#decision-two-vanishing-tests) | Whole-space criterion and the correspondence of local maps with the left kernel of the relation matrix. |
| dependency | [C837](Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Algebraic dimension and supports on affiliated modules and graph construction for the regular closure. |
| dependency | [C973](Yin_C_A0973_v1.md#decision-reviewed-compact-projections) | The extension of the construction of projected systems to arbitrary affiliated letters. |
| dependency | [C128](Yin_C_A0128_v1.md#decision-rank-strata-at-fixed-support) | Rank sublevels and attainment of maximum on an irreducible affine variety. |
| review | [R1969](../audits/reviews/Yin_R_A1969_v1.md#finding) | Independent check of all conclusions, quantified estimates, both range tests, fixed-input and group-wide exceptional sets and the five direct dependencies. |
