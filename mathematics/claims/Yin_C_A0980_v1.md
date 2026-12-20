---
author: Yin
---

# A compactly supported random perturbation for all diffuse representations

The probability law can be chosen from a generating tuple alone.
For each fixed diffuse representation, each shift and each countable list of coefficients, almost every perturbation maximizes all the polynomial matrix ranks over the corresponding rank closure.
There is an order of quantifiers here.
The exceptional null set may depend on the representation, the shift and the list, but it does not depend on the subsequent choices of matrices and coefficients.

## Statement

Let \(\mathcal A=C^*(J,X)\) be a separable unital C*-algebra with a given finite tuple \(X\) of \(g\ge1\) selfadjoints or \(g\) unitaries, as in [C978](Yin_C_A0978_v1.md#statement).
For every \(\epsilon>0\) there is a Borel probability law of a tuple \(T\) on a norm compact subset of \(\mathcal A_{\rm sa}^g\) such that throughout this compact set
\[
          \|T\|<\epsilon,\quad \|X'-X\|<\epsilon,\quad
                       C^*(J,X')=\mathcal A ,
\]
where tuple norms are maximum norms, and we take respectively
\[
                         X'=X+T,\qquad
                         X'=\operatorname{cay}(T)X .
\]
Products of tuples and the Cayley transform are coordinatewise as in [C978](Yin_C_A0978_v1.md#perturbations-that-can-be-inverted-inside-the-c-algebra).

**After** the law is fixed choose the following data.

- Any weakly dense unital representation \(\pi\) in a von Neumann algebra \(\mathcal M\) with faithful normal tracial state and no nonzero minimal projection.
- Any countable list in \(U=L^0(\mathcal M)\), with \(E\) the rank closure of its complex unital star-regular closure.
- Any finite number \(m\ge1\) of independent samples \(T^{(j)}\) and fixed shifts \(Z^{(j)}\in U_{\rm sa}^g\).

Then almost surely the combined selfadjoint tuple
\[
                 \left(Z^{(j)}+\pi(T^{(j)})\right)_{1\le j\le m}       \tag{1}
\]
maximizes simultaneously every polynomial matrix rank over \(E\) among all \(mg\) selfadjoint affiliated letters.
For arbitrary **fixed** unitary tuples \(V^{(j)},W^{(j)}\) in \(\mathcal M\), almost surely
\[
            \left(V^{(j)}\operatorname{cay}\big(
                   Z^{(j)}+\pi(T^{(j)})\big)W^{(j)}\right)_{1\le j\le m}  \tag{2}
\]
does the same among all \(mg\) unitaries.
In particular the represented new generators have the joint maxima, and in a factor the corresponding joint free ranks, for every fixed number of independent copies.

In the selfadjoint conclusion no common probability-one set can in general be used for every possible shift, even with one fixed diffuse representation and scalar coefficients.
The assertion applies to every prescribed countable family of choices by intersection.

## Argument

### A countable supply of directions

Take a countable dense subset of \(C^*(J)\).
Use selfadjoint real parts of all star polynomials in the generators, coefficients from this subset, and rational complex constants, as a countable collection of functions.
Their values at \(X\) are norm dense in the selfadjoint part of \(\mathcal A\).
Form a countable list of all \(g\)-tuples \(D_l\) of these functions.
For every \(\pi\) as in the statement, \(\pi(D_l(X))\) is dense in \(U_{\rm sa}^g\) in measure by truncation, [Kaplansky density](../audits/literature/AP18/Yin_U001.md#ap18-u001) and norm approximation.

For each \(l\) include in a single countable collection all the following finite families of directions, with their indices kept separate even if values repeat.
Use any selfadjoint function \(H\) from the same polynomial list and any positive integer \(h\) bounding its norm on the appropriate tuple ball of radius one about \(X\).
Take any finite rational open interval cover of \([-h,h]\) by intervals of length \(1/4\).
The positive-part squares of [C978](Yin_C_A0978_v1.md#small-supports-from-functions-of-the-old-generators) give a partition \(e_a(Y)\) of the identity on the ball by norm Lipschitz functions of \(H(Y)\).
For this family take
\[
             B_{ka}(Y)_k=(D_l(Y)_k e_a(Y)+e_a(Y)D_l(Y)_k)/2
\]
with other coordinates zero.
Each family sums to \(D_l\) on the ball.
For **each** representation \(\pi\), index \(l\) and tolerance \(\delta>0\), at least one family for \(l\) has every direction of total represented rank at \(X\) at most \(\delta\).
Indeed approximate the integer-valued operator of the cutoff argument of C978 to the required strict trace Hilbert space accuracy by one of the represented \(H(X)\).
An integer bound \(h\) exists for the polynomial on the ball, and one can cover this interval using rational endpoints.
All its cutoff ranks are then bounded by \(\delta/2\), exactly as there.

### A norm compact set preserving generation

Flatten all the families to a sequence \(B_i\) without identifying repetitions.
Let \(L_i\ge1\) bound both the norm and the norm Lipschitz constant of \(B_i\) on the ball.
Take independent uniform real \(t_i\in[-c_i,c_i]\) with \(c_i>0\) and \(\sum_i c_i L_i<\min(1,\epsilon)/8\).
Set
\[
                     F(t,Y)=\sum_i t_i B_i(Y),\qquad T=F(t,X).
\]
The series converges uniformly in norm on the compact parameter product times the tuple ball.
The product is compact by diagonal subsequence selection, and the continuous image at \(X\) is norm compact.
Throughout this image the desired norm bounds hold since
\(\|\operatorname{cay}(T)-I\|\le2\|T\|\).
Every value \(F(t,Y)\) lies in \(C^*(J,Y)^g\) and has Lipschitz constant in \(Y\) less than \(1/8\).
The iteration of C978 for the old coordinates therefore applies, since the Cayley map has norm Lipschitz constant at most two on selfadjoints by its expression \(2(I-iT)^{-1}-I\).
All iterates and their limit belong to \(C^*(J,X')^g\).
This gives generation on the entire image, using neither a representation nor the shifts.

### Conditional rank comparison

Fix now all the data in (1).
Use a polynomial matrix template over the initial list with scalar slots \(\alpha\) as in [C975](Yin_C_A0975_v1.md#a-finite-family-of-small-perturbation-directions).
Write \(P\) for the matrix and \(C,p\) for its occurrence bound and number of slots.
Let \(S\) be the random tuple (1).

Fix one index \(l_j\) for each block, put
\[
                 D=\big(\pi(D_{l_j}(X))\big)_{j=1}^m
\]
and take \(\delta=1/k\) for a positive integer \(k\).
In each copy select a finite family for that index with represented ranks at most \(\delta\).
Vary just those finitely many real coordinates \(u\) across the copies, fixing all remaining random parameters \(v\).
Then \(S(u,v)\) has the affine form of C975 with a base point that can depend on \(v\).
The sum of these directions is \(D\).
In particular \(S(u+\mathbf 1,v)=S(u,v)+D\), allowing the affine formula to extend outside the random parameter box.
By the finite direction bound there, for each fixed \(v\) and almost all \(u\),
\[
        \operatorname{rk}P(S(u,v);\alpha)
               \ \ge\ \operatorname{rk}P(S(u,v)+D;\alpha)-2Cp/k     \tag{3}
\]
simultaneously for all \(\alpha\).
Here the conditional law is a product of uniform interval laws, and the exceptional polynomial zero sets have Lebesgue measure zero.

For the use of Fubini, failure for some \(\alpha\) is a Borel event.
Both ranks are lower semicontinuous jointly in the random parameters and \(\alpha\), since the series is norm continuous in the parameters and the matrix operations are continuous in measure by [FK86](../audits/literature/FK86/Yin_U001.md#measure-topology-interface), with rank lower semicontinuous by [C973](Yin_C_A0973_v1.md#the-rank-closure-as-a-borel-set).
For failure take a rational \(q\) such that the first rank is at most \(q\) and the second is greater than \(q+2Cp/k\).
On any closed coefficient ball the two conditions intersect a closed set with an open one in a compact metric product.
This intersection is a countable union of compact sets, and so is its projection.
Increasing the coefficient balls and taking all \(q\) proves the measurability.
Thus (3) holds almost surely with the stated simultaneous quantifier.

Intersect over \(k\), all the index choices and the countably many templates.
At any resulting point pass to \(k\to\infty\), giving domination of every translated value with the listed \(D\).
For this fixed \(S\) the points \(S+D\) are dense in \(U_{\rm sa}^{mg}\) in measure.
Lower semicontinuity then gives the full supremum, still for every scalar choice.
Use [the coefficient extension of C975](Yin_C_A0975_v1.md#from-polynomial-to-regular-coefficients) to obtain the assertion for \(E\).

### Unitaries and the quantifiers

Enlarge the countable coefficient list by all \(V^{(j)},W^{(j)}\) before applying (1).
For (2) substitute the Cayley transformations and use [the inverse equations of C975](Yin_C_A0975_v1.md#unitary-tuples).
The pivots \(I\pm iS_i\) are invertible in \(U\) even for affiliated selfadjoints by the scalar functional calculus.
Thus the rank comparison reduces to (1) with a constant difference in ranks.
The Cayley image of bounded selfadjoints is norm dense in the unitary domain, as is its translate by the fixed unitaries on either side.
Lower semicontinuity gives the claimed full unitary suprema.

For the new generators choose the shifts \(\pi(X)\) in (1) or the shifts zero and factors \(I,\pi(X)\) in (2), respectively.
The conclusions for factors follow by applying [C976](Yin_C_A0976_v1.md#decision-reviewed-free-factor-rank) to the pencil maxima and [C977](Yin_C_A0977_v1.md#reduction-over-the-coproduct) to the linearizations.
On the other hand for any given sample \(T\) the particular shift \(-\pi(T)\) in (1) makes its first coordinate zero, below the maximum rank of one.
This disproves the simultaneous conclusion over all shifts.

## Current assessment

[Selected decision](#decision-reviewed-random-generators)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T15:56 |
| status | open |
| reason | Construct a probability law independently of the diffuse representation, shifts and coefficient list, with preservation of generation throughout its compact support. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Compact perturbations for a prescribed generating tuple, almost sure joint maximal ranks for fixed later choices, both domains and the limit on the quantifiers. |
| argument | [Argument](#argument) | Countable partitions with small rank for any representation, Lipschitz series and inverse iteration, finite conditional estimates, Borel projection of failures, and Cayley reduction. |
| dependency | [C978](Yin_C_A0978_v1.md#decision-reviewed-preserved-generation) | The cutoff construction adapted to rational covers, and inversion inside the generated algebra. |
| dependency | [AP18](../audits/literature/AP18/Yin_U001.md#ap18-u001) | Approximation of selfadjoints in measure after truncation. |
| dependency | [C975](Yin_C_A0975_v1.md#decision-reviewed-simultaneous-maxima) | Finite real direction rank bound with arbitrary scalar slots, coefficient extension and Cayley substitutions. |
| dependency | [FK86](../audits/literature/FK86/Yin_U001.md#measure-topology-interface) | Continuity of matrix operations in measure. |
| dependency | [C973](Yin_C_A0973_v1.md#the-rank-closure-as-a-borel-set) | Lower semicontinuity of rank. |
| dependency | [C976](Yin_C_A0976_v1.md#decision-reviewed-free-factor-rank) | Factor suprema. |
| dependency | [C977](Yin_C_A0977_v1.md#reduction-over-the-coproduct) | Free linearizations. |

### Decision reviewed-random-generators

| Field | Value |
| --- | --- |
| date | 2026-12-20T16:01 |
| status | proved |
| reason | One compact law has sufficiently many finite families of directions for every later diffuse representation. For fixed data the comparison failures are Borel and null by sections. Norm inversion works throughout the support. The two probability inputs identified in review have been checked at the indicated statements and applications. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Compact perturbations for a prescribed generating tuple, almost sure joint maximal ranks for fixed later choices, both domains and the limit on the quantifiers. |
| argument | [Argument](#argument) | Countable partitions with small rank for any representation, Lipschitz series and inverse iteration, finite conditional estimates, Borel projection of failures, and Cayley reduction. |
| dependency | [C978](Yin_C_A0978_v1.md#decision-reviewed-preserved-generation) | The cutoff construction adapted to rational covers, and inversion inside the generated algebra. |
| dependency | [AP18](../audits/literature/AP18/Yin_U001.md#ap18-u001) | Approximation of selfadjoints in measure after truncation. |
| dependency | [C975](Yin_C_A0975_v1.md#decision-reviewed-simultaneous-maxima) | Finite real direction rank bound with arbitrary scalar slots, coefficient extension and Cayley substitutions. |
| dependency | [FK86](../audits/literature/FK86/Yin_U001.md#measure-topology-interface) | Continuity of matrix operations in measure. |
| dependency | [C973](Yin_C_A0973_v1.md#the-rank-closure-as-a-borel-set) | Lower semicontinuity of rank. |
| dependency | [C976](Yin_C_A0976_v1.md#decision-reviewed-free-factor-rank) | Factor suprema. |
| dependency | [C977](Yin_C_A0977_v1.md#reduction-over-the-coproduct) | Free linearizations. |
| dependency | [Tao11, Theorem 2.4.4](../literature/pdf/Tao11--author-preliminary.pdf#page=256) | Existence and uniqueness of the independent product on compact real intervals, printed p. 240. |
| dependency | [Tao11, Theorem 1.7.15](../literature/pdf/Tao11--author-preliminary.pdf#page=216) | Tonelli on the Borel product of the selected and remaining intervals for the indicator of failure, printed pp. 200–201. |
| review | [R938](../audits/reviews/Yin_R_A0938_v1.md#finding) | The countable supply of directions, the support and preservation of generation, conditional probabilities and joint suprema for both kinds of letters, with the quantifier limits. |
