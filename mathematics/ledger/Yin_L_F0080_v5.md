---
author: Yin
---

# Comparing relative errors and amplifying row observations

<a id="relative"></a>
## Why the eliminated set can be chosen twice

For [F0012](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg), [the obstruction on the whole ordinary square](../claims/Yin_C_F0418_v2.md#obstruction) makes an odd isotropic relation necessary for exponential loss of the last singular value.
The [signed minor comparison](../claims/Yin_C_F0422_v1.md#statement) bounds that singular value from above using only low orders, and bounds the signed ratio from above by the graph distance.
To close this comparison the distance must be controlled relative to the singular value itself, even if it is much smaller than any fixed exponential.

The lead agent proposes first using an ordinary set \(O\) from the original construction.
At an invertible full pencil \(M\), the inverse of its Schur complement \(L\) on \(O\) equals the compression of \(M^{-1}\).
Take a second construction with ordinary set \(O'\).
The common restriction to \(O\cap O'\) thus tests the same inverse.
If \(s_1(L)\) is exponentially small, the second-index estimate and the spread of both bottom vectors on \(O\) should preserve its reciprocal within subexponential factors on this restriction.
The same argument in the other direction would let the second construction use the **law** of the first singular scale without requiring the first set as an independent input.
The two constructions need not be nested.

The [two-site experiment](../claims/Yin_C_F0407_v2.md#statement) now keeps the precision of the old scalar and the extra probe direction.
The [bounded rational filter](../claims/Yin_C_F0409_v2.md#statement), [independent validation columns](../claims/Yin_C_F0414_v2.md#statement) and [connected channel indices](../claims/Yin_C_F0415_v2.md#statement) can retain this precision through the rank tests.
The pending transfer to the graph must respect the conditioning on sparse edge records.
In particular the achieved tolerance can depend on unfrozen edges.
A possible isotropic extension would cut the pairing operator at the smaller of a fixed exponential and half its largest singular value.
This uses just the recorded graph.
An excessive largest value would leave a spare direction and hence a choice of parity.

For a second level one only needs the lower bound for the signed ratio.
It may help to choose the channel normalization at the first level by a square subsystem of the approximate linear equations, fixing one scalar coordinate.
The same Cramer formulas can be used at a second level where the subsystem stays invertible.
The remaining issue is comparison in the level for algebraic channel coefficients.
On a finite cover one could normalize a family of functions by its polynomial coefficients in a field basis.
Inverting the matrix of conjugate branches gives a lower bound on one sheet.
Connected continuation and disk averages of the logarithm could then transfer the bound to compact sets on other sheets.
These are proposed uses of the relative estimates.

<a id="krylov"></a>
## An agent-S proposal for summability

For the distinct question of almost-sure convergence, a strategy agent proposed using actual changes of marked row positions and the successive powers of the removed principal matrix.
The proposal uses [the row quadratic formula](../claims/Yin_C_F0403_v1.md#row), [uniform injections](Yin_L_F0080_v3.md#fibers) and the [integral control for small compressions](../claims/Yin_C_F0398_v1.md#integral).
It has no established random observability estimate yet.

In a successful row fiber, suppose \(k\) labels each of two types \(A,B\) have disjoint position pools of linear size, and the successful fraction is at least \(n^{-D}\).
Here the labels can all be of the same active color and \(k>2D\) is fixed.
Counting common \(B\)'s by Cauchy--Schwarz over the degrees at \(B\) suggests taking distinct \(A,A'\) with at least \(c n^{k-2D}\) common successful \(B\)'s.
Indeed the diagonal pairs cost at most \(O(n^{2k})\) versus the lower bound of order \(n^{3k-2D}\) on all triples.
For \(\delta>2D/k\) one should then have at least a constant times \(n^{1-\delta}/k\) disjoint differences of \(B\)'s.
If the union \(U\) of previously used positions meets the support of every remaining pair difference, encoding each word by its positions in \(U\) and stars elsewhere is injective.
This gives at most \((|U|+1)^k\) words.
The pools and their successful fraction would have to be justified for the event used.

Write \(Y\) for the removed matrix and \(D_0=Y\oplus Y^{\mathsf T}\).
For increments \(a,b\) of the two batches, the mixed difference on four successful choices cancels the linear and the separate quadratic terms.
In a scalar affine pencil, up to the fixed squared color coefficient this gives the test
\[
              (b^{\mathsf T},\bar b^{\mathsf T})(D_0-z)^{-1}
                         \binom{\bar a}{a}
\]
after division by the principal determinant.
One wants exponential smallness on a fixed positive area where the latter determinant exceeds a common bound for the four determinants by an exponential factor.
This uses actual changes, which avoids inferring their effect just from a derivative at one allowed value.

Suppose the rows \(c_b D_0^l\), \(c_b=(b^{\mathsf T},\bar b^{\mathsf T})\), \(0\le l<h=o(n/\log n)\), see all but \(o(n)\) directions with subexponential inverse cost.
Put \(d_a=(\bar a,a)^{\mathsf T}\) in block column notation.
At polynomial norm the resolvent identity would approximate the visible part of \(x=(D_0-z)^{-1}d_a\) by a vector polynomial \(P(z)\) of degree below \(h\).
For the unseen space \(W\) with orthogonal projection \(\pi_W\) and compression \(D_W\) of \(D_0\), the proposed next step is to take
\[
 \begin{split}
     \chi(z)&=\det(D_W-z),\\
         R(z)&=\chi(z)P(z)+
             \operatorname{adj}(D_W-z)\pi_W(d_a-D_0P(z)),
 \end{split}
\]
embedding the second term on \(W\).
If the compression and adjugate cost \(e^{o(n)}\), then \((D_0-z)R-\chi d_a\) should remain exponentially small on the common area.
Control of polynomial coefficients from this area and backward substitution from the highest degree down to \(\dim W\) would isolate the leading coefficient of \(\chi\) times \(d_a\).
This entails only \(h+O(1)\) steps and would contradict an inverse-polynomial lower bound on \(\|d_a\|\).

<a id="limitations"></a>
## Which observation rows can be used

The agent pointed out two failures of unrestricted uniformity.

* Sparse independent real symmetric inputs with off-diagonal entries \(\pm1/\sqrt{\lambda_n}\) of total probability \(\lambda_n/n\), zero otherwise, can have many isolated vertices.
  At \(\lambda_n=\log\log n\) even the expected number of vertices isolated simultaneously in two such inputs is \(n^{1-o(1)}\).
  Concentrating all observation rows there would defeat the power test at zero diagonal.
* For a complex symmetric \(Y_0\) and \(Y=P Y_0P^{-1}\) with \(P\) diagonal, equal to one and \(i\) on two halves, the off-block terms between halves of \((Y-z)^{-1}+(Y-z)^{-\mathsf T}\) vanish.
  Thus real changes \(a,b\) on opposite halves give a zero mixed test.
  One needs compatible pools or a restriction to the relevant quotient of the doubled space.

A first proposed test uses the complex symmetric combination \((W_1+iW_2)/\sqrt2\) of the two sparse real colors and just one copy.
For blocks \(I\) of \(n^\beta\) sites, try choosing \(n-o(n)\) eligible positions using the independent principal matrix off \(I\) before exposing its edges to \(I\).
At depth \(h=n^\alpha\), \(\alpha+\beta<1\), returning the other rows in \(I\) should cost at most \(O(h|I|)\) dimensions by factoring the differences through a first visit to a returned site.
The difficult step is obtaining a high probability bound on the eligible positions that works for the many disjoint sparse observations with a common successful fiber.

For a fixed index \(j\ge2\) the agent suggested a separate linear test.
The norm of the \((n-j+1)\)-st exterior power of the full shifted matrix bounds below the product of the top \(n-j\) principal singular values times the norm of the added row on the remaining \(j-1\) principal right directions, by choosing those top singular vectors and one further input.
Thus a common upper bound for that exterior norm on successful rows and an exponential gain for the principal product give small linear observations.
The amplification would still need control of a common area of levels, the principal gains and growing indices.
The strategy has not supplied those estimates or summability.
