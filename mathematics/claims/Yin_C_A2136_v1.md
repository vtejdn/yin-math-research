---
author: Yin
---

# Algebraic singular laws from finitely many discrepancies in a lifted inverse equation

In the [test on one regularized inverse](Yin_C_A2132_v1.md#statement) every collision of contributions to an output must be preserved.
Here we allow finitely many output sites to violate that requirement.
Each may have any pattern of identifications.
The conclusion changes from exact equality with one free law to **algebraicity** of the Gram moment series.
The degree in the unknown function is bounded in terms of the free matrix alone, even if the number of discrepancies grows.
In particular the exponent in a power estimate for small positive singular values need not deteriorate with that number.

I obtained the proof for Yin on 27 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract), [A0001](../tasks/Yin_T_A0001_v1.md#contract) and [A0003](../tasks/Yin_T_A0003_v3.md#contract), along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions), [S99](../strategies/Yin_S_A0099.md#next-discriminating-step-and-decision-conditions) and [S13](../strategies/Yin_S_A0013.md#next-discriminating-step-and-decision-conditions).
The additional system has one coordinate for each extra site above an output.
At zero parameter its coefficient matrix is the identity.
This makes one parameter transcendental over the coefficient field sufficient, even when the remaining support restrictions give infinitely many linear conditions.

## Statement

Take a free group \(F\) of finite rank with specified basis, a quotient \(\pi:F\to G\), a finite \(a\)-by-\(b\) matrix \(A_F\) over \(\mathbb CF\) and its image \(A_G\).
Write
\[
     X_H=A_H^*A_H,\qquad R_H(t)=(I+t X_H)^{-1}
                        \quad(t\ge0,\ H=F,G).
\]
Use left convolution, regular traces summed on matrix diagonals, and \(K\subset\mathbb R\) generated over the rationals by the real and imaginary parts of the coefficients in \(A_F\).
As in [C2132](Yin_C_A2132_v1.md#the-test-downstairs), fix a term list upstairs for \(X_F\), use \(D_{ij}\) for its labels in position \(ij\), and include \(e\) in each \(D_{ii}\).
Use all the listed labels even if their projected contributions cancel.

For one positive \(t_0\) transcendental over \(K\), in each column \(\alpha\) of \(R_G(t_0)\) take the nonzero input sites \((j,x)\).
Choose one lift \((j,v_{j,x})\) per site with \(\pi v_{j,x}=x\), using \(v_{\alpha,e}=e\).
These choices can depend on \(\alpha\).
In this column make the set of possible output sites upstairs
\[
                       (i,w v_{j,x}),\qquad w\in D_{ij}.             \tag{1}
\]
Suppose only finitely many distinct projected output sites \((i,y)\) have more than one preimage in (1).
Every such fiber is finite, since a fixed row, term and projected output prescribe the input site downstairs.
Use the following two parameters across the \(b\) separate lists.

* Let \(p\) count the total number of **extra** sites, one less than the cardinality of each nonempty fiber summed over all columns.
* Let \(R\ge1\) bound the free lengths of all sites in fibers having more than one member, using length of their group coordinate.

Then all Fourier coefficients of \(R_G(t)\) as functions of \(t\) belong to one finite extension of \(K(\mathrm i)(t)\) depending only on \(F,A_F\), interpreted as germs at zero.
There are constants \(d,C\ge1\) depending only on the free matrix and its marking such that the Gram moment series
\[
             q_G(z)=\mathrm t\big((I-z X_G)^{-1}\big)
\]
satisfies a nonzero polynomial equation over \(\mathbb C\) of degrees
\[
                 \deg_Y\le d,\qquad
                   \deg_z\le C(1+pR) .                              \tag{2}
\]
No lengths of sites outside the multiple fibers enter the bound.
Consequently we have the following conclusions.

1. For an arbitrary quotient satisfying the test, the positive singular mass through \(u\) is \(O(u^{2/d})\) as \(u\downarrow0\).
   The constant in this estimate can depend on the quotient.
   The omitted-zero logarithm \(\mathcal P_G(A_G)\) is finite.
   If \(A_F\) is integral then
   \[
                   \mathcal P_G(A_G)\ge-C'(1+pR)^2                  \tag{3}
   \]
   for a constant \(C'\) depending only on the free matrix and its marking.
2. On torsion-free quotients, and more generally under [C2134 (1)](Yin_C_A2134_v1.md#statement), all atoms have rational masses.
   The rank and nullity are rational numbers.
   If the matrix coefficients are algebraic numbers then the exponentiated omitted-zero logarithm is a positive algebraic number.
   The kernel projection and relative inverse belong to the division closure on adjoining a free generator, and on \(G\) itself under the integer-rank kernel hypothesis of C2134.
3. For a fixed **integral** lift and the original matching law on its free basis, if \(pR\) is bounded by a fixed constant in the test, then with probability tending to one every passing sample has integer rank, kernel projection and relative inverse over its own division closure and nonnegative omitted-zero logarithm.

Here the final statement is a simultaneous implication on events of probability tending to one.
It does not assume a positive probability that the test passes.
We do not assert the equality of C2132 or the sign in general under this weakened test.

## Argument

### A single field for all free coefficients

Work with analytic functions of \(t\) near the nonnegative axis, using meromorphic germs at zero for field operations.
For a matrix position and a free word, both real coordinates of the coefficient of \(R_F(t)\) are real analytic and semialgebraic over \(K\) on the positive ray by [C2132 (4)–(5)](Yin_C_A2132_v1.md#zeros-of-the-free-coefficients).
Each therefore satisfies a nonzero polynomial over \(K[t]\).
Indeed take a description of its graph by Boolean combinations of polynomial signs.
At every graph point some nonzero polynomial in the description must vanish, since otherwise the graph would contain a neighborhood.
Multiply these finitely many polynomials.
This argument applies to the graph also when the function is constant.
Consequently each complex coefficient is algebraic over \(K(\mathrm i)(t)\).
We will also use the zero-set argument of C2132 for sums and products of such functions.
A nonzero analytic function algebraic over \(K(\mathrm i)(t)\) can vanish at positive real arguments only at roots of a nonzero polynomial over \(K(\mathrm i)\), by taking the constant coefficient in the function variable of an irreducible equation.
Here analytic continuation is used along the positive ray for functions without poles there.

In the ordinary tree of \(F\) use edges given by left multiplication by letters, with distance between \(x,y\) equal to \(|xy^{-1}|\).
Let \(r\ge1\) bound the word lengths for \(X_F\).
Use whole \(b\)-dimensional blocks at each vertex.
For two vertices \(x,y\) at distance \(m\ge2r+2\), let \(U\) be the ball of radius \(r\) about a middle vertex on their path.
Suppress the parameter in \(R_F(t)\) and write \(\mathcal R\) for its matrix on these blocks.
Then
\[
             \mathcal R_{xy}
                 =\mathcal R_{xU}(\mathcal R_{UU})^{-1}
                                            \mathcal R_{Uy}.       \tag{4}
\]
Indeed \(I+tX_F\) restricted by compression to the complement \(J\) of \(U\) is block diagonal between the different directions out of the middle vertex, since it has propagation at most \(r\).
The inverse of that compression is
\[
          \mathcal R_{JJ}-\mathcal R_{JU}
                             (\mathcal R_{UU})^{-1}\mathcal R_{UJ}
\]
by block elimination of \(\mathcal R\).
All inversions are valid for \(t\ge0\) by strict positivity.
Its \(xy\)-block is zero, proving (4).

The entries of \(\mathcal R_{xy}\) are Fourier coefficients at \(xy^{-1}\).
In (4) the distances from either end to vertices of \(U\) are at most \(\lceil m/2\rceil+r<m\), and the distances inside \(U\) are at most \(2r\).
Thus the field \(\mathcal L\) generated over \(K(\mathrm i)(t)\) by all coefficients at lengths at most \(2r+1\) suffices for every entry.
There are finitely many of the generators and each is algebraic, proving finiteness of the extension.
This includes the case of the trivial free group without using (4).

### Restoring the inverse equation

Fix a column \(\alpha\) and its chosen lifts.
Write \(S\) for the set of lifted input sites and \(e_\alpha\) for the vector at \((\alpha,e)\).
The identity moves ensure \(S\) is contained in (1).
In each multiple fiber of (1) choose a representative.
If a site of \(S\) is in that fiber, use that site as representative, which is unambiguous by projection on \(S\).
List the other sites of all multiple fibers as \(u_1,\ldots,u_h\) and denote the corresponding representatives by \(v_1,\ldots,v_h\), allowing repetition among the latter.
Put
\[
      B e_j=\delta_{u_j}-\delta_{v_j},\qquad
           W f=(f(u_j))_{j=1}^h,\qquad WB=I_h ,
\]
where \(B\) maps \(\mathbb C^h\) to the free column Hilbert space.
In particular \(W\) kills all columns supported on \(S\).

Lift the actual column \(R_G(t_0)e_\alpha\) to \(Y_0\) on \(S\).
In \((I+t_0 X_F)Y_0-e_\alpha\) the coefficients sum to zero in each fiber of (1).
This follows by the same finite summation at each output as in [C2132](Yin_C_A2132_v1.md#at-one-value-of-the-parameter), now summing over the different preimages as well.
There are no other possible positions, and \(e_\alpha\) occurs corresponding to its designated lift.
Thus for some \(\xi_0\in\mathbb C^h\),
\[
             Y_0=R_F(t_0)(e_\alpha+B\xi_0),\qquad WY_0=0 .
\]
Define
\[
     M(t)=W R_F(t)B,\quad a(t)=W R_F(t)e_\alpha,\quad
                       D(t)=\det M(t) .
\]
We have \(M(0)=I_h\).
Hence \(D\) is nonzero as an element of \(\mathcal L\).
It is analytic on the positive ray, so cannot vanish at the transcendental \(t_0\).
It follows that \(\xi_0=-M(t_0)^{-1}a(t_0)\).

Consider the column
\[
        Z(t)=D(t)R_F(t)e_\alpha
                   -R_F(t)B\,\operatorname{adj}(M(t))a(t) .         \tag{5}
\]
For \(h=0\) use \(D=1\) and omit the second term.
All coordinates belong to \(\mathcal L\) and are analytic on the nonnegative ray.
At \(t_0\) this is \(D(t_0)Y_0\).
Every coordinate outside \(S\) vanishes there, hence vanishes identically by transcendence and the polynomial zero test.
Thus (5) is supported on \(S\) for **every** \(t\ge0\), even at a zero of \(D\).

Project \(Z(t)\) on these sites by the isometry of coefficient spaces induced from the site choices.
The equation upstairs has right side \(D(t)e_\alpha-B\operatorname{adj}(M(t))a(t)\).
After summation in each projected output fiber, the second term vanishes.
The projected column solves the equation downstairs with right side \(D(t)e_\alpha\).
This gives, wherever \(D(t)\ne0\), the actual column of \(R_G(t)\) by projecting \(Z(t)/D(t)\).
Near zero this proves the claimed field inclusion for all coefficients of that column, including the zero coordinates.
No projection on unrestricted square summable functions along the quotient map was used.
In particular \(q_G(-t)\) is a sum of the distinguished entries of these columns and belongs to \(\mathcal L\).

### Bounding the degrees

Let \(d=[\mathcal L:K(\mathrm i)(t)]\).
We detail the bound on the other degree so that no cost for a long unexceptional path is needed.
Use a finite list \(\mathcal B\) of elements of \(\mathcal L\) consisting of the short generators above, the unit, and the entries of the inverse of \(\mathcal R_{UU}\) for one ball of radius \(r\).
Right translations give the same entries for all balls of this radius.
Call the length of a product the number of these factors, allowing scalar multipliers in \(K(\mathrm i)\).
An entry at distance \(m\) is a finite sum of products of length at most
\[
                        2\max(1,m-2r)-1 .
\]
This holds by construction for \(m\le2r+1\).
Otherwise the two shorter distances in (4) are bounded by \(\lfloor m/2\rfloor+r\) and \(\lceil m/2\rceil+r\) in some order.
Subtracting \(2r\) from these two bounds gives positive integers of sum \(m-2r\).
The one extra inverse entry in (4) proves the asserted induction.

Every free resolvent entry in \(D(t)\) and in the distinguished coordinate of (5) has distance at most \(2R\), since its two sites come from the specified fibers or the identity position.
When \(h=0\) the only such entry used has distance zero.
Thus the denominator for column \(\alpha\) uses sums of products of length at most \(4hR\).
The numerator uses length at most \(4(h+1)R\) for \(h>0\), and at most one for \(h=0\).
Adding over \(\alpha\) using the product of the denominators gives
\[
                          q_G(-t)=N(t)/Q(t)
\]
where \(N,Q\in\mathcal L\) are sums of products of length at most \(8pR+1\), and \(Q\ne0\).

Represent multiplication by elements of \(\mathcal L\) in a fixed basis over \(K(\mathrm i)(t)\).
For the finite set \(\mathcal B\), choose a common nonzero polynomial denominator and an integer \(c\ge1\) bounding its degree and the numerator degrees of all these matrices.
Because the unit is included we can pad all products to the same length \(8pR+1\).
The matrices for multiplication by \(N,Q\) therefore have a common denominator and after clearing it have polynomial entries of degree at most \(c(8pR+1)\).
Write \(N_*,Q_*\) for the cleared matrices.
Then \(\det(N_*-YQ_*)\) is a nonzero polynomial, since multiplication by \(Q\) is invertible.
It vanishes at \(N/Q\), since the row listing the basis elements is a nonzero common left eigenvector with eigenvalues \(N,Q\) before clearing denominators.
Its degree in \(Y\) is \(d\), and the degree in \(t\) is at most \(dc(8pR+1)\).
Replacing \(t\) by \(-z\) proves (2).

### Consequences

Apply [C2134 (3)](Yin_C_A2134_v1.md#statement) to (2), using an irreducible equation of no greater degrees.
This gives the power exponent and finiteness.
Parts 1–4 of that result also give all the claimed arithmetic and division closure conclusions with their respective hypotheses.

When \(A_F\) is integral the projected coefficient sum is bounded by the fixed sum upstairs.
In [C2135 (2)–(3)](Yin_C_A2135_v1.md#statement) use \(l=\lceil dc(8pR+1)\rceil\) and fixed \(b,d\).
The two sizes \(N,M\) there are \(O(1+pR)\), and \(\log B=O(1+pR)\) at the fixed coefficient budget.
Consequently \(\log(M! B^M)=O((1+pR)^2)\), proving (3).
At bounded \(pR\), (2) supplies a common pair of degree bounds for the whole family.
The fixed input upstairs also bounds the number of terms and the choices of the integral coefficients downstairs.
Thus part 3 of C2135 gives the final assertion on the matching groups.
The only probability used in this application is the event for those fixed bounds.
For integrality and deletion alone the torsion-free hyperbolic samples already have the stronger conclusion of [C1165 (1)](Yin_C_A1165_v1.md#statement) on the ordinary Cayley graph.
The degree bound is used here for the singular law and sign.

In particular even if a lift has infinitely many projected output collisions counted with multiplicity across the whole operator, this test only uses the nonzero positions in the columns of one regularized inverse.
There is no bound required on the size of the rest of that support.

## Current assessment

[Selected decision](#decision-reviewed-finite-discrepancies)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-27T20:55 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Test (1) with finitely many multiple output fibers, the common field, bidegrees (2), and all three consequences including (3). |
| argument | [Argument](#argument) | The tree block separator, finite extra coordinates, analytic continuation on the lifted support, degree bounds by regular representation of the field and the quantitative applications. |
| dependency | [C2132](Yin_C_A2132_v1.md#decision-reviewed-resolvent-support) | The lifted inverse equation, semialgebraic Fourier coefficients and their zero test. |
| dependency | [C2134](Yin_C_A2134_v1.md#decision-reviewed-rational-atoms) | Arithmetic of atoms, logarithm and division closure conclusions with their respective hypotheses, and the positive singular exponent. |
| dependency | [C2135](Yin_C_A2135_v1.md#decision-reviewed-degree-bounds) | Explicit estimates (2)–(3) and part 3 at bounded bidegrees. |
| support | [C1165](Yin_C_A1165_v1.md#statement) | Separate integrality result on torsion-free groups acting freely on the vertices of bounded-valence hyperbolic graphs. |

### Decision reviewed-finite-discrepancies

| Field | Value |
| --- | --- |
| date | 2026-12-27T20:59 |
| status | proved |
| reason | I accept the transfer with a finite set of exceptional output fibers, the common field, both bidegrees and all stated consequences. As R2105 records, the separate comparison on hyperbolic samples uses C1165 for integrality and C131 for the deletion implication. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Test (1) with finitely many multiple output fibers, the common field, bidegrees (2), and all three consequences including (3). |
| argument | [Argument](#argument) | The tree block separator, finite extra coordinates, analytic continuation on the lifted support, degree bounds by regular representation of the field and the quantitative applications. |
| dependency | [C2132](Yin_C_A2132_v1.md#decision-reviewed-resolvent-support) | The lifted inverse equation, semialgebraic Fourier coefficients and their zero test. |
| dependency | [C2134](Yin_C_A2134_v1.md#decision-reviewed-rational-atoms) | Arithmetic of atoms, logarithm and division closure conclusions with their respective hypotheses, and the positive singular exponent. |
| dependency | [C2135](Yin_C_A2135_v1.md#decision-reviewed-degree-bounds) | Explicit estimates (2)–(3) and part 3 at bounded bidegrees. |
| support | [C1165](Yin_C_A1165_v1.md#statement) | Separate integrality result on torsion-free groups acting freely on the vertices of bounded-valence hyperbolic graphs. |
| support | [C131](Yin_C_A0131_v1.md#decision-group-algebra-criterion) | For the comparison only, group-wide integer ranks imply deletion in combination with C1165. |
| review | [R2105](../audits/reviews/Yin_R_A2105_v1.md#finding) | Independent review of the lifted column formula, analytic and algebraic continuation, field and degree bounds, and the precise matrix consequences. |
