---
author: Yin
---

# Removing the leading poles of rational functions on a torus

I obtained this project deduction for Yin on 29 December 2026 UTC for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
For the residual test of [C764](Yin_C_A0764_v1.md#exclusion-of-a-fixed-number-of-long-sums-in-the-integral-residual), products in several commuting directions can have intersecting sets of poles.
The number of denominators divided by the codimension at one intersection can exceed every individual pole order.
We need the critical integrability exponent with cancellations and a way to remove just one of the critical intersections by terms in fewer directions.

## Statement

Let \(B\) be a free abelian group of finite rank \(r\), written additively.
For \(z\) on the compact character torus \(\widehat B\) write \(z^b=z(b)\).
Let \(\mathcal L(B)\) be the Laurent polynomials with the inverses of \(1-z^b\) for \(0\ne b\in B\) adjoined.
Use complex coefficients, normalized Haar measure and functions up to equality almost everywhere.
Let \(\mathcal L_{<}(B)\) be the linear span of the functions
\[
            z^b f(z|_C),\qquad C\le B,\quad
          \operatorname{rank}C<r,\quad f\in\mathcal L(C),\quad b\in B .
\]
Thus \(\mathcal L_{<}(0)=0\).
Use the same notation with coefficients in a finite dimensional complex vector space \(V\), by taking entries.
Use any norm there.

### The critical exponent

Write \(F=P/D\) in \(\mathcal L(B)\otimes V\), with \(P\) a Laurent polynomial vector and \(D\) a product of the indicated differences, allowing repetitions.
For every translate \(Y\) of a connected subtorus of positive codimension \(s(Y)\), put
\[
       j_Y(F)=d_Y-\operatorname{ord}_Y P,\qquad
       M(F)=\max\left(0,\ \sup_Y\frac{j_Y(F)}{s(Y)}\right),           \tag{1}
\]
where \(d_Y\) counts the factors of \(D\) vanishing identically on \(Y\).
Use the least total degree in the Taylor expansion in normal angles with coefficient not identically zero along \(Y\), taking the minimum over entries and \(+\infty\) for zero.
The number \(j_Y\) is independent of the presentation.
One has \(M(F)=0\) exactly for Laurent polynomial vectors.

If \(M=M(F)>0\), only finitely many \(Y\) attain the maximum, and at least one does.
They are components of intersections of the indicated zero sets and each is a translate by a torsion point.
For \(0<p<\infty\),
\[
             \boxed{\quad F\in L^p
                            \quad\Longleftrightarrow\quad pM<1 .\quad}     \tag{2}
\]

### Removing one intersection

Let \(M>0\), take the largest codimension \(s\) among the maximizing \(Y\), and select one of this codimension.
Write
\[
       B=A\oplus W,\qquad Y=\{\omega\}\times\widehat W,\qquad
       z=(v,u)\in\widehat A\times\widehat W ,
\]
where \(A\) is the saturated subgroup of characters constant on \(Y\) and \(\omega\) has finite order.
One may use any complement \(W\).
Put \(m=Ms\), a positive integer.
For \(\theta\in\operatorname{Hom}(A,\mathbb R)\) off finitely many hyperplanes and \(u\) off finitely many proper translates of subtori,
\[
       \epsilon^m F(\omega\exp(i\epsilon\theta),u)
                  \longrightarrow R(\theta,u)
                            =\sum_{l=1}^h h_l(\theta)g_l(u).             \tag{3}
\]
The convergence is uniform on compact subsets of this domain.
Here \(h_l\) are linearly independent scalar homogeneous rational functions of degree \(-m\), and \(g_l\in\mathcal L(W)\otimes V\).
They satisfy \(M(g_l)<M\).

There exist \(H_l\in\mathcal L(A)\) with leading terms \(h_l\) in this same scaling such that
\[
                   F_0=F-\sum_l H_l(v)g_l(u)                           \tag{4}
\]
has \(M(F_0)\le M\).
If equality holds, all maximizing translates for \(F_0\) have codimension at most \(s\), and those of codimension \(s\) belong to the previous list with the selected \(Y\) deleted.
In particular, order the triples
\[
           (M,\ s,\ \text{number of maximizing translates of codimension }s)
\]
lexicographically, using \((0,0,0)\) at \(M=0\).
If \(R(\theta,\cdot)\) is in \(\mathcal L_{<}(W)\otimes V\) for almost every \(\theta\) in any nonempty open box of allowed angles, then \(F\) is a sum of a member of \(\mathcal L_{<}(B)\otimes V\) and a vector with strictly smaller triple.
This order permits no infinite strict descent at fixed \(r\).

## Argument

### Orders and local integrability

A character constant on a connected translate is trivial on its underlying connected subgroup.
The characters trivial on that subgroup form a saturated lattice, and one can choose lattice coordinates extending a basis for it.
For the intersections below this follows directly by integer row and column reduction of the defining characters.
In diagonal form the specified coordinates are roots of unity and the remaining coordinates are free.
Each component is a connected torus translate and has the claimed torsion representative.

Orders along a connected translate add under multiplication by a nonzero scalar Laurent polynomial.
Indeed the first nonzero homogeneous normal terms multiply, and an analytic coefficient nonzero somewhere is nonzero on a dense open part of the translate.
A difference vanishing identically on the translate has order one by its nonzero linear term.
This proves invariance in (1), and by using common denominators one gets
\[
                        j_Y(F+G)\le\max(j_Y(F),j_Y(G)).
\]
For \(j_Y(F)>0\) take the connected component through \(Y\) of the intersection of all the denominator zero sets containing \(Y\).
The denominator count stays the same and the numerator order cannot increase, since vanishing to any given order along the larger set implies it along \(Y\).
The ratio increases strictly if the component has larger dimension.
There are only finitely many components, giving the assertion on positive maxima.
If all hypersurface orders are nonpositive then each entry of \(P\) is divisible by \(D\).
Indeed factor a difference into linear differences in a primitive lattice direction, using powers of that coordinate and roots of unity.
Each factor is prime up to units by taking that direction as a coordinate, and the normal vanishing order is its divisibility order by univariate division.
Thus the factors with their multiplicities can all be cancelled.
This proves the assertion at \(M=0\), including rank zero.

For the upper implication from \(pM<1\) work in a small angular neighborhood of a point of the torus.
The vanishing factors there have absolute values comparable to the absolute values of nonzero real linear forms in the local angles, while the other factors are bounded away from zero after shrinking.
Here and below the vanishing factors in this description are those vanishing at the chosen point.
Ignore their zero sets, of measure zero.
Partition by increasing absolute values of the forms and on each part choose the independent ones greedily in this order.
Use these chosen forms \(x_1,\ldots,x_k\) as coordinates, completing them with transverse coordinates as needed, and take \(|x_k|\le1\) when \(k>0\).
Let \(d_j\) count all forms in the span of the first \(j\) choices with \(d_0=0\).
Each of the \(d_j-d_{j-1}\) forms first entering the span at step \(j\) has absolute value at least \(|x_j|\) by the greedy choice.
The connected translate through the point given locally by \(x_1=\cdots=x_j=0\) has codimension \(j\) and count \(d_j\).

In the normal Taylor series of \(P\) in \(x_1,\ldots,x_k\), every exponent \(a\) with nonzero coefficient thus satisfies
\[
                    \sum_{i\le j}a_i\ge d_j-Mj \qquad(1\le j\le k).
\]
Since \(0<|x_1|\le\cdots\le |x_k|\le1\), this gives
\[
   \prod_{j=1}^k |x_j|^{a_j-(d_j-d_{j-1})}
                             \le \prod_{j=1}^k|x_j|^{-M}.
\]
Indeed factor the ratio using \(|x_j|/|x_{j+1}|\), with \(|x_{k+1}|=1\), to the nonnegative prefix exponents.
The coefficients have summable uniform absolute bounds on the small neighborhood since a Laurent polynomial here is a finite sum of exponentials of linear forms.
It follows that \(\|F\|\le C\prod_j|x_j|^{-M}\) there on this part.
Integration in the independent coordinates and a finite cover prove the desired inclusion.

Conversely, at a maximizing \(Y\) use the normal coordinates in (3).
The lowest nonzero numerator term and the linear terms of the vanishing factors give a nonzero limit on some open product of normal angles and tangential coordinates.
The convergence there is uniform on compact subsets after avoiding all zeros of the leading denominator.
One can take normal angles in an annulus \(1<\|\theta\|<2\) by homogeneity.
On smaller boxes of positive measure the norm of \(F\) is at least \(c\epsilon^{-Ms}\) for small \(\epsilon\), on a set of measure at least \(c'\epsilon^s\).
The sets for successive dyadic \(\epsilon\) are disjoint by the annulus condition.
This proves divergence when \(pM\ge1\).

### Lifting the leading term

Factor \(D=D_1(v)D_2(v,u)\), with \(D_1\) containing precisely the \(d=d_Y\) factors vanishing identically on \(Y\).
Each is a function of \(v\) alone.
With \(a=d-m\), let \(P_a(\theta,u)\) be the term of degree \(a\) at \(v=\omega\), and let \(D_{1,d}(\theta)\) be the analogous leading polynomial for \(D_1\).
Then
\[
                 R(\theta,u)=
              \frac{P_a(\theta,u)}{D_{1,d}(\theta)D_2(\omega,u)}.       \tag{5}
\]
This proves the convergence assertion, with uniformity as stated by Taylor expansion.
All denominators depending on \(u\) at \(\omega\) are nonzero constants or differences with root of unity coefficients, allowed in \(\mathcal L(W)\) by multiplication up to a power.

Choose a basis \(h_l\) from among the scalar functions
\[
                     \varphi_l R(\theta,u_l)
\]
where the \(u_l\) avoid the excluded sets and \(\varphi_l\) are scalar linear functionals on \(V\).
This space of functions of \(\theta\) is finite dimensional by (5).
Evaluations at finitely many allowed \(\theta\) recover the coefficients of any function in this span, since a rational function zero on an open set is zero.
Thus (3) holds with \(g_l\) fixed linear combinations of \(R(\theta,\cdot)\) at such angles.
The evaluating angles can even be chosen in any subset of full measure in an allowed open box, by continuity.

For a connected translate \(Z\subset\widehat W\) of positive codimension \(h\) consider \(\{\omega\}\times Z\).
If \(e\) factors of \(D_2(\omega,u)\) vanish identically on \(Z\), the count on this product is \(d+e\).
Write \(b\) for the order of \(P\) there.
The order of \(P_a(\theta,\cdot)\) along \(Z\) is at least \(b-a\), by taking the terms of normal degree \(a\) in the joint expansion.
It follows that
\[
       j_Z(g_l)\le e-b+a
           =j_{\{\omega\}\times Z}(F)-m < M h .
\]
Strictness holds since \(s+h>s\).
The finite maximum assertion gives \(M(g_l)<M\).

To lift \(h_l\), first use
\[
               \widetilde H_l(v)=
                 \frac{\varphi_l P(v,u_l)}{D_1(v)D_2(\omega,u_l)}.
\]
At every positive-codimension connected translate \(Z\subset\widehat A\), its order \(j_Z\) is bounded by \(j_{Z\times\widehat W}(F)\).
Indeed the denominator count cannot increase and the numerator order cannot decrease under this evaluation in the tangential variable for the displayed formula.
Thus \(M(\widetilde H_l)\le M\).
Multiply it by a Laurent polynomial taking value one at \(\omega\) and vanishing at all other points of \(\widehat A\) attaining ratio \(M\) for this function.
There are only finitely many and a product of rescaled coordinate differences suffices.
The resulting \(H_l\) keeps the leading term \(h_l\) and has no other maximizing translate of codimension \(s\).

For a general connected translate in the product torus, its projections are connected translates in the two factors, with codimensions \(s_1,s_2\) summing to at most the original codimension.
The pole order of \(H_l(v)g_l(u)\) is at most the sum of the orders on the projections, counting zero for a full factor.
This follows by counting the two sets of denominator factors and using vanishing of the separate numerators along the product of the projections.
If \(s_2>0\) the resulting ratio is strictly below \(M\).
Equality at positive codimension requires \(s_2=0\) and codimension \(s_1\), hence the translate is the product of its projections.
Thus a maximizing translate for this product has codimension at most \(s\), and at codimension \(s\) it can only be \(Y\).
In (4) the order at \(Y\) drops since the whole leading term cancels, by (3) and (5).
This gives the claimed strict decrease of triples.

Under the last hypothesis the evaluation formula puts every \(g_l\) in \(\mathcal L_{<}(W)\otimes V\).
If \(W=0\) this hypothesis is impossible for the nonzero leading term.
Otherwise multiplying its lower rank representation by \(H_l\) still uses subgroups of rank strictly below \(r\), now with the \(A\) directions adjoined.
Finally the positive first coordinates of the triples are rational numbers with denominator at most \(r\), and the other coordinates are nonnegative integers.
This proves termination at fixed rank.

## Current assessment

[Selected decision](#decision-reviewed-critical-poles)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T12:44 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Critical exponent, leading functions of normal and tangential coordinates, and strict reduction modulo functions in fewer directions. |
| argument | [Argument](#argument) | Orders, ordered independent coordinates, dyadic regions, vanishing on product translates and polynomial interpolation. |

### Decision reviewed-critical-poles

| Field | Value |
| --- | --- |
| date | 2026-12-29T12:47 |
| status | proved |
| reason | The order at each connected translate controls all numerator Taylor monomials in the ordered coordinates. Maximal codimension gives strict improvement for the tangential coefficients and permits removal of a single leading term. R2298 verifies the full argument. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Critical exponent, leading functions of normal and tangential coordinates, and strict reduction modulo functions in fewer directions. |
| argument | [Argument](#argument) | Orders, ordered independent coordinates, dyadic regions, vanishing on product translates and polynomial interpolation. |
| review | [R2298](../audits/reviews/Yin_R_A2298_v1.md#finding) | Independent inspection of the critical exponent, leading functions and strict reduction. |
