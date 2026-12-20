---
author: Yin
---

# Detecting changes in central rank by tensor powers over the original ring

Adjoining a scalar can make a new eigenvalue visible in a matrix kernel.
Taking two independent copies detects all of these contributions at once.
If two central trace weights already agree on the old ranks, the square of the difference of the weights measures a sum of squares of all changes in the eigenvalue layers.
Iterating gives tests on powers of two, without any bound on denominators.

For the weighted identity and the transfer for rings of bounded coefficients see [C453, (1) and (7)](Yin_C_A0453_v1.md#a-central-pairing-under-extension-of-the-coefficient-field).
The present scope includes unbounded coefficients and the closed real linear span in (5).

## Statement

### A linear functional on ranks

Let \((M,\tau)\) be a von Neumann algebra with a faithful normal tracial state.
Let \(A\subseteq L^0(M)\) be a unital star subring, with no assumption that it contains the complex scalars.
Write \(A^{[m]}\) for the ring of finite sums of elementary tensors of its elements in \(L^0(M^{\bar\otimes m})\).
Use the product trace and the sum on matrix diagonals, denoted \({\rm t}\).
For \(h\in Z(M)\) selfadjoint define, for every matrix \(X\) in the \(m\)-fold algebra,
\[
                 \ell_m(X)={\rm t}(h^{\otimes m}\operatorname{lp}X).          \tag{1}
\]
Say this test vanishes on a ring if it vanishes on **every finite rectangular matrix** over that ring.
One can equivalently test all kernel projections, since the identity matrix tests the total mass and left and right supports have equal traces on every central cut.

Suppose \(r\ge1\) and
\[
           \ell_{2^j}\ \text{vanishes on } A^{[2^j]}
                                  \qquad(0\le j\le r).               \tag{2}
\]
For \(r\) complex numbers \(z_1,\ldots,z_r\), assume that each of the successive rings \(A[z_1,\ldots,z_i]\), \(i<r\), is closed under adjoints.
This holds for example with the first \(r-1\) scalars real, or purely imaginary.
Then
\[
                       \ell_1\ \text{vanishes on } A[z_1,\ldots,z_r].
                                                                      \tag{3}
\]
In particular (2) for every \(r\) implies vanishing on \(\mathbb C A\).
With a single complex scalar there is no condition on it.
Every matrix in \(\mathbb C A\) can be treated by a finite list, using real and imaginary parts and adjoining \(i\) if needed.

### One tensor square

Let \(E\) be the actual rank closure of the star-regular closure of \(A\), and take an endomorphism \(T=L T L\) over \(E\) on a matrix projection \(L\) over \(E\).
Write \(K_j(\lambda)\) for the kernel projection on \(L\) of \((T-\lambda L)^j\), with \(K_0(\lambda)=0\).
Let \(K\) be the kernel projection on \(L\otimes L\) of \(T\otimes L-L\otimes T\).
The identity behind the test is
\[
      {\rm t}((h\otimes h)K)
           =\sum_{\lambda\in\mathbb C}\sum_{j\ge1}
                \big({\rm t}(h(K_j(\lambda)-K_{j-1}(\lambda)))\big)^2 .       \tag{4}
\]
Only countably many terms can be nonzero.
The projection \(K\) belongs to the rank closure of the star-regular closure of \(A^{[2]}\), with no scalar parameters added.

### A closed span version

For a matrix \(X\) over \(M\) or affiliated to it write \(z(X)=E_{Z(M)}(\operatorname{Tr}(\operatorname{lp}X))\).
For \(m\ge1\) write \(z_m(X)\) similarly using conditional expectation onto \(Z(M)^{\bar\otimes m}\) in the tensor product.
Then each \(z(X)\) over the enlarged ring in (3) belongs to the closed real linear span in \(L^2(Z(M),\tau)_{\rm sa}\) of
\[
             ({\rm id}\otimes\omega)\,z_{2^j}(Y),\qquad
                  0\le j\le r,\qquad Y\text{ over } A^{[2^j]},      \tag{5}
\]
with \(\omega\) ranging over normal selfadjoint functionals on the remaining central tensor factors.
Use \(z(Y)\) itself when \(j=0\).
In particular, if all these original center-valued ranks are scalar then so are the enlarged ranks.
The vanishing criterion (2) itself tests just the tensor powers of the same weight.

## Argument

### Passing to the rank closure

For a central projection \(c\) the trace on that cut measures kernel dimensions and ranks by the ordinary tracial formulas with the trace restricted to \(c\).
Thus left and right support traces agree, also with a bounded selfadjoint central weight by uniform approximation with central step functions.

Suppose a test with such a weight vanishes on a unital star subring.
It vanishes on all projections over its star-regular closure.
Indeed every such projection is the image of a projected system over the original ring by [the graphs in C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns).
The argument takes place on affiliated columns, using the initial coefficients and their adjoints, identity, zero, signs, matrix operations and relative inverses.
It does not require the coefficient ring to contain all scalars.
For each central cut the image dimension is the difference of the full and witness kernel dimensions, by projection onto retained coordinates.
Thus the weighted dimension is the same linear combination of the initial weighted ranks and masses by first taking step functions and then approximating.
The weight of the identity is zero.
This proves the claim without any positivity assumption on the weight.

Range projections of all matrices over the closure also belong to it.
Thus every matrix rank test there vanishes.
The vanishing persists in rank limits since for matrices of the same size the difference of the weighted ranks is at most the norm of the weight times the rank of the difference.
This follows on each central cut from rank subadditivity, and hence by step approximation.
This argument applies at every tensor power.

Under each tensor embedding the original star-regular closure maps into the star-regular closure at the new power, by commutation of relative inverses with normal trace-preserving inclusion.
Thus \(E\) maps into the corresponding rank closure.
This holds separately on both coordinates for \(m=2\), so the latter ring contains the tensor matrices in (4), their supports and the corner kernel \(K\).
Here use the [rank continuity and regularity in C417](Yin_C_A0417_v1.md#operations-and-limits).

### The sum of squares

For two nonzero central projections \(e,f\in M\), apply [C992](Yin_C_A0992_v1.md#two-independent-tensor-factors) to the endomorphisms on the cuts \(eL,fL\), respectively.
If one of these corners is zero all terms vanish.
Multiply out the normalizing factors to use the original traces on the two cuts.
Then the left hand side in (4) with \(e\otimes f\) is the sum of products of the two increments weighted by \(e,f\) respectively.
Indeed kernel projections on cuts are their actual restrictions, since the central projections commute with every matrix involved.
This argument does not require the two projections to be disjoint.
By linearity it gives (4) for a central real step function \(h\).
For general \(h\) use uniform approximation.
The sum of unweighted increments is at most the dimension of \(L\) by C992.
For uniformly bounded weights each absolute weighted increment is bounded by the same constant times the unweighted increment.
This proves absolute convergence and passage to the limit.
The increments are real even when the entries of \(T\) are not selfadjoint.
All terms on the right in (4) are nonnegative.

### Adjoining one scalar

Assume vanishing at levels \(m=1,2\).
For \(A_1,B_1\) rectangular matrices over \(A\), use [C993](Yin_C_A0993_v1.md#a-corner-over-the-original-coefficients) for \(B_1+zA_1\).
Its projections \(P,Q,L\) and \(T\) are over \(E\).
The formula on every central cut gives
\[
          {\rm t}(h\pi_{\ker(B_1+zA_1)})
                    ={\rm t}(hP)-{\rm t}(hQ)+{\rm t}(hK_1(z)).      \tag{6}
\]
The first two terms vanish by the rank closure argument at level one.
At level two that argument kills the left hand side of (4), so every individual summand on the right vanishes, in particular the square for \(K_1(z)\).
This proves (6) is zero for every \(z\), with the same conclusion for the corresponding rank.

For any matrix polynomial \(\sum_{j=0}^l X_j z^j\) use variables \(x_0,\ldots,x_l\) and equations \(x_{j+1}=z x_j\) together with \(\sum_j X_j x_j=0\).
This is an affine pencil over \(A\) and its kernel projects bijectively to the original kernel in \(x_0\).
The isomorphism persists on every central cut, so the weighted kernel dimensions agree.
Thus (3) holds for a single scalar.

### Iteration and the span

Use the single-scalar result on \(A^{[2^j]}\) with weight \(h^{\otimes 2^j}\) for each \(j<r\).
Its tensor square is the next original ring under the natural identification.
The enlarged ring is exactly \((A[z_1])^{[2^j]}\) since a scalar factor may be put in one coordinate.
Continue inductively, using the adjoint hypothesis at each intermediate step, until level one gives (3).
Every matrix uses finitely many entries and finite sums, proving the assertion for complex span.

For (5) let \(h\) now be a selfadjoint element of \(L^2(Z(M),\tau)\) orthogonal to the indicated sections.
It determines a normal selfadjoint functional \(d\mapsto\tau(h d)\) on the center by Cauchy–Schwarz and truncation.
All preceding weighted comparisons remain valid for such \(h\).
In detail the product weight \(h^{\otimes m}\) is integrable.
Replace a central integrable weight by bounded truncations in (1), with error at most the matrix width times the trace norm error.
Consequently vanishing passes to regular projections by the same finite linear identities, and is preserved on rank limits by first fixing the truncation in the rank difference bound and then letting its cutoff increase.
For (4) the list of weighted increments converges in \(\ell^1\) under trace norm approximation, since on any central cut their unweighted sum is bounded by the cut dimension of \(L\), at most the width times the trace of the cut.
The same bound with absolute weights follows by step approximation and monotone truncation.
This gives (4) and (6) for the new weights as well.

Pair \(z_m(Y)\) in the other \(m-1\) coordinates with the tensor power of the functional defined by \(h\).
The resulting section is among (5).
Pairing it with \(h\) in the first coordinate therefore gives zero, exactly (2) by the trace pairing with the center.
Use (3) for these weights to get \(\tau(h z(X))=0\).
Taking the orthogonal complement twice in the real Hilbert space proves (5).

## Current assessment

[Selected decision](#decision-reviewed-weight-detection)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T17:17 |
| status | open |
| reason | Pass a signed central vanishing test from the original coefficients on tensor powers to every scalar extension, without requiring the rank group to be discrete. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Tensor powers of a single selfadjoint central weight, extension through each scalar, exact sum of squares of all layers and the closed span of sections in trace Hilbert space. |
| argument | [Argument](#argument) | Weighted projected equations over the original star subring, independent central cuts and tensor kernel, pencil quotient, iteration and the integrable weight argument for the closed span. |
| dependency | [C992](Yin_C_A0992_v1.md#decision-reviewed-tensor-eigenmodules) | Independent copies on arbitrary central cuts and the summability of generalized kernel increments. |
| dependency | [C993](Yin_C_A0993_v1.md#decision-reviewed-corner-pencil) | The corner and its two constant projections for any rectangle, over the smaller ring and on every central cut. |
| dependency | [C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Regular expression graphs, kernel and range supports and exact dimensions on cuts. |
| dependency | [C417](Yin_C_A0417_v1.md#operations-and-limits) | Rank continuity and matrix projections in the rank closure. |
| dependency | [C839](Yin_C_A0839_v1.md#gluing-the-tracial-data) | Center expectations and trace pairing. |

### Decision reviewed-weight-detection

| Field | Value |
| --- | --- |
| date | 2026-12-20T17:21 |
| status | proved |
| reason | The product of two independent cuts turns every change of an eigenmodule weight into a square. The corner pencil recovers arbitrary scalar equations. The projection in (4) uses precisely the two successive closures defined in the argument, now spelled out in the statement. R952 excludes the stronger reading with only the rank closure of the original ring. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Tensor powers of a single selfadjoint central weight, extension through each scalar, exact sum of squares of all layers and the closed span of sections in trace Hilbert space. |
| argument | [Argument](#argument) | Weighted projected equations over the original star subring, independent central cuts and tensor kernel, pencil quotient, iteration and the integrable weight argument for the closed span. |
| dependency | [C992](Yin_C_A0992_v1.md#decision-reviewed-tensor-eigenmodules) | Independent copies on arbitrary central cuts and the summability of generalized kernel increments. |
| dependency | [C993](Yin_C_A0993_v1.md#decision-reviewed-corner-pencil) | The corner and its two constant projections for any rectangle, over the smaller ring and on every central cut. |
| dependency | [C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Regular expression graphs, kernel and range supports and exact dimensions on cuts. |
| dependency | [C417](Yin_C_A0417_v1.md#operations-and-limits) | Rank continuity and matrix projections in the rank closure. |
| dependency | [C839](Yin_C_A0839_v1.md#gluing-the-tracial-data) | Center expectations and trace pairing. |
| review | [R952](../audits/reviews/Yin_R_A0952_v1.md#finding) | Signed tests at every tensor power, extension to arbitrary finite scalar lists with the stated order, both closures, the closed span and the explicit scope of (4). |
