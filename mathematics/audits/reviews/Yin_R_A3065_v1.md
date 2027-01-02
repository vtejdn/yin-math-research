---
author: Yin
---
# A single smooth scalar over a finite cyclic extension

## Finding

At 2027-01-02T10:27 UTC an isolated agent for Yin independently checked the full statement and argument of C3070 v1, including the examples.
The reviewer had no part in development and received the fixed claim, the A0006 v2 contract and the mathematical inputs below without development discussions, assessments or earlier findings.
The proof is valid at the stated scope, with the finiteness of \(J_q\) understood throughout (2).

### The division ring and the moment

In the left coset representation the \(m\) diagonal traces of a spectral projection agree by right translation.
Thus one divides the integrated fiber rank and each summed singular value integral by \(m\) to obtain the group quantities, also for rectangular matrices using the input projection.
On the subgroup alone all diagonal translates have the same law, cancelling this factor.

The first column reads off the right coefficients in \(\sum_{j=0}^{m-1} s^j F\), and conjugation preserves \(F\).
A common right denominator therefore produces a nonzero group-ring element from every nonzero sum.
Coprimality makes multiplication by \(\lambda(s^m)\) a permutation modulo \(m\), so C3069 applies to every nonempty off-identity support at once.
The squarefree assertion follows from its choice of a single functional detecting the coordinate gcd in the projected lattice.
With only the identity coset, the diagonal translates already have nonzero product as a Laurent polynomial.
In both cases the nonzero determinant is nonflat at every zero by analyticity, so the compact sublevel estimate in C3065 gives almost everywhere invertibility.
The kernel and cokernel projections thus vanish, giving an affiliated inverse.
Left multiplication is injective and right \(F\)-linear on this finite-dimensional ring, hence surjective.
This proves division closure in both directions since the closure contains the group and all Laurent fractions.
Eliminating over it leaves one unit of group rank per pivot.

A power bound for small denominators gives an exponential tail in the negative logarithm, integrable to every positive power.
Bounded numerators, including the smooth one, give the corresponding positive logarithmic norm bound for all entries and hence for finite sums and products.
Applying the rank-\((j-1)\) truncation estimate to a change of basis and to the inverse change compares the same ordered positive singular values in each fiber.
Their negative logarithms differ by at most the sum of the four positive logarithmic norm costs, with the zero multiplicities unchanged.
Bounding a finite sum by its length times the maximum works even for \(0<q<1\).
This verifies the changes of basis and triangular operations also with unbounded coefficients.
At \(q=1\) the positive logarithm is integrable, so failure of (2) under its nonrationality and divergence hypotheses forces the omitted-zero logarithm to be \(-\infty\).

### Scalar reduction and matrix cases

The weight inequalities \(M_iM_j\le M_{i+j}\) and \(M_n\ge (M_1)^n\) allow products and Laurent factors in C3065 (1), including after clearing the coefficients of a polynomial.
Right multiplication by \(d_0\) in (3) preserves rank and moment finiteness and leaves the smooth identity term \(f(d_0/h)+y_0d_0\), where \(y_0\) is the identity coefficient of \(Y\).
With another coset present C3069 gives injectivity for precisely this moment and series.
Otherwise a cleared scalar vanishing almost everywhere would give \(g=-y_0\) as measurable functions, contrary to \(g\notin F\).
The cleared scalar is then nonzero on an open set and C3065 forces rank one almost everywhere.

For \(g\in F\) elimination suffices.
Otherwise the two augmented ranks after reducing \(P\) are \(j+\mathbf1_{b_2\ne0}\) and \(j+\mathbf1_{c_2\ne0}\).
The lower row and right column operations fixing \(P\) isolate \(g\) when both increments occur, so (3) applies with \(Y=0\).
With only one increment, the surviving identity and the absence of other nonzero columns or rows give rank \(j\).
With neither increment, writing \(B=b_1g\) and \(C=c_1\), eliminating the bottom pivot gives \(I_j+BC\), while eliminating the top identity gives \(1+CB\).
The two diagonal forms have equal rank and simultaneous moment finiteness.
If \(Cb_1\ne0\), the latter scalar factors on the left by \(Cb_1\), leaving \(g+(Cb_1)^{-1}\) to which (3) applies.
Otherwise it equals the unit.
The rank comparison gives \(j\), including \(j=0\), without interchanging noncommuting factors.

### Sharpness and source scope

Convergence implies summability of \(a_n=M_{n-1}/M_n\).
For the arc product in C3065 the exterior volume is \(w/\pi\) for small \(w\), giving the required finite moment by (5) and (6) there and rank strictly between zero and one.
Vanishing on the interior excludes a nonzero Laurent fraction.
For the Klein bottle group take the functional sending \(u=s^2\) to one and \(v\) to zero.
C3066 supplies the positive smooth unit, arithmetic and commuting bounds, and an intermediate rank by a proper arc of positive length.
A rational coefficient would contradict its commuting polynomial test after clearing denominators.
With summable \(a_n\) and divergent weighted series, C3066 (5) supplies the one-occurrence failure without moment finiteness.
C3068 instead supplies two allowed terms \(F_0+sG_0\), with rank \(1/2\) and positive count \(O(\sqrt x)\), giving all positive orders.
These failures involve coefficients outside the integral group ring.

The cited fixed inputs suffice for the uses checked here.
The review uses the weight convention of C3065 and checks upstream applicability only, without reauditing the upstream proofs or their original literature.
C3045 (2) supplies the comparison of rank formulas only.
C3070 assumes an output moment and gives no general lower bound or completion of A0006 v2.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C3070 v1 statement](../../claims/Yin_C_A3070_v1.md#statement) | All hypotheses, rank and moment conclusions, and sharpness. |
| [Finding](#finding) | [C3070 v1 argument](../../claims/Yin_C_A3070_v1.md#argument) | Entire proof, including division closure, singular value costs, scalar reduction, rectangular elimination and examples. |
| [Finding](#finding) | [C399 v4](../../claims/Yin_C_A0399_v4.md#coset-matrices-and-finite-index) | Affiliated representation, first column and trace multiplier. |
| [Finding](#finding) | [C3069 v1](../../claims/Yin_C_A3069_v1.md#statement) | Squarefree choice, simultaneous residue separation, open invertibility and moment implication for the finite quotient. |
| [Finding](#finding) | [C3065 v1](../../claims/Yin_C_A3065_v1.md#statement) | Weight bounds, constant rank criterion and prescribed arc example. |
| [Finding](#finding) | [C3065 v1 estimates](../../claims/Yin_C_A3065_v1.md#maximal-minors-and-the-integral-criterion) | Product, nonflat sublevels and moment test. |
| [Finding](#finding) | [C3066 v1](../../claims/Yin_C_A3066_v1.md#prescribing-the-rank-and-the-positive-count) | Klein bottle rank, moments, arithmetic and commuting tests. |
| [Finding](#finding) | [C3068 v1](../../claims/Yin_C_A3068_v1.md#statement) | Two smooth terms, rank and count. |
| [Finding](#finding) | [C3045 v1](../../claims/Yin_C_A3045_v1.md#exact-cases) | Comparison with the single occurrence formula. |
| [Finding](#finding) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) | Trace and omitted-zero convention and limits of the implication for the Task. |
