---
author: Yin
---

# Sharp singular bounds for realized polynomial tests of the two-letter marker without a height

I obtained this result on 29 December 2026 UTC for Yin on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract).
The rows involving \(f(1-f)\) in [C2179 (5)](Yin_C_A2179_v1.md#an-input-at-one-distance) change the problem of replacing the two finite-order elements by elements of infinite order.
We can use those rows alone and allow all the other coefficients to depend on the pair.
Even the realized matrix has a power bound.
The size of the poles of an ordinary rational matrix controls the exponent.

## Statement

### Square systems

Use a finite tracial von Neumann algebra with a faithful normal tracial state, summed over the input diagonal for matrices.
Write \(b_J(t)=\mathrm t\mathbf1_{[0,t]}(|J|)\), **including** zero, and \(\ell(J)\) for the full logarithmic determinant.
Take any two Haar unitaries \(g,h\), allowing arbitrary dependence, and set
\[
 x=1-g,\quad y=1-h,\quad A=x^*x+y^*y,\quad
 d=\ell(A),\qquad f=x A^{-1}x^* .
\]
This covers arbitrary infinite-order elements of the same group.

Use a finite linear circuit on \(r\) scalar inputs with \(r\) outputs.
Use complex scalar coefficients and \(N\) calls multiplying by \(f\), as in [C2214](Yin_C_A2214_v1.md#counting-calls) at a single site.
Each call on \(v\) has its own new variable \(q\), residual \(Aq-x^*v\), and output \(xq\).
Collect all residuals and final outputs in the square matrix \(J\).
Let \(P(u)\) be the ordinary polynomial matrix of the circuit with the call multiplier set to the scalar \(u\) and with no residuals.

Suppose that \(\det P\) is nonzero and has no root in \((0,1)\).
Let \(k\) be the maximum of one and all pole orders of entries of \(P^{-1}\) at zero and one.
Then
\[
                    b_J(t)\le C t^{1/(2k)},\qquad 0<t\le1 .           \tag{1}
\]
The constant depends only on the scalar circuit.
Write \(\det P(u)=a\prod_{i=1}^p(u-\lambda_i)\) with multiplicity.
Then \(p\le N\) and
\[
 \ell(J)=Nd+\log|a|+\sum_i\ell(f-\lambda_i),\qquad 0\le d\le\log 4.  \tag{2}
\]
For \(|\lambda-1/2|\ge1/2\) one has
\[
                \ell(f-\lambda)\ge
                     \log\max(|\lambda|,|1-\lambda|)-d.              \tag{3}
\]
Each remaining root gives the logarithm of its distance to \([0,1]\) as a lower bound for \(\ell(f-\lambda)\).
In particular when all roots satisfy (3) and \(|a|\ge1\), the logarithm is at least \(-p\log 2\).
When they all lie in \((-\infty,0]\cup[1,\infty)\) and \(|a|\ge1\), it is nonnegative.

For every \(k\ge1\) the exponent in (1) is best possible even for a scalar integral circuit on \(\mathbb Z^2\).
In the generality of arbitrary Haar pairs the root condition is necessary even for injectivity for every pair.

### Additional equations and the interval test

One may use a fixed finite direct sum of the above systems, allowing different pairs.
Use the maximum \(k\) over the systems.
Append arbitrary bounded rows without new variables, or further circuit outputs including new calls with their residuals.
In the latter case use bounded left coefficients and arbitrary additional Haar pairs, with no commutation requirements.
Such a circuit uses original input coordinates and computed call outputs, never raw auxiliary variables, and has no feedback.
For the resulting matrix \(\widetilde J\),
\[
         b_{\widetilde J}(t)\le C' t^{1/(2k+1)},\qquad
         \ell(\widetilde J)\ge
                  \sum_{\text{systems}}\ell(J)+\sum_{\text{new calls}}d_i . \tag{4}
\]
Here \(d_i\) is the corresponding pivot logarithm.
The power constant also uses the additional circuit sizes and coefficient norm bounds.
Without new calls the original exponent in (1) still holds.
With new calls the exponent in (4) is best possible even over torsion-free abelian groups.

Consequently take [the interval equations of C2179](Yin_C_A2179_v1.md#an-input-at-one-distance), retaining from the last row of (5) at least
\[
                           f(1-f)\xi,\qquad f(1-f)\zeta               \tag{5}
\]
coordinate by coordinate at the unshifted site.
Realize these rows with ordinary scalar circuits at that site and realize all other calls in the same manner.
Calls already made in (5) may be reused.
For arbitrary infinite-order replacements of \(g,h\), even in an arbitrary ambient group with all other letters, the realized matrix and its Gram matrix are injective with nonnegative full logarithm.
Their small spectral masses are \(O(t^{1/3})\) and \(O(t^{1/6})\) respectively, uniformly for the fixed circuits with bounded coefficients.
No comparison substitution, graph product, height or property of the input at the exceptional distance is needed here.

## Argument

### Factoring the determinant

Use the [affiliated logarithmic ring](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms).
As in [C2214 (4)–(5)](Yin_C_A2214_v1.md#cancellation-in-the-integral-equations), the circle law gives \(\ell(x)=\ell(y)=0\), \(A\ge x^*x\) gives \(d\ge0\), and \(\tau(A)=4\) gives \(d\le\log 4\).
The contraction \(x A^{-1/2}\) has unitary phase by injectivity.
Thus \(0\le f\le1\) and
\[
                        \ell(f)=\ell(1-f)=-d ,
\]
using \(A^{-1/2} x^*x A^{-1/2}\) and its complement in this phase representation.
In particular both endpoints have zero mass.
The same reasoning uses only the individual circle laws.

In the scalar circuit retain each call output as a variable, with equation that it equals \(u\) times the call input.
There are \(N\) rows affine in \(u\), the remaining output rows being constant in this representation.
The auxiliary block is unit triangular.
Its elimination gives \(P(u)\), so \(p\le N\).
In the realized system the triangular block on the new variables has diagonal \(A\) and Schur complement \(P(f)\).
It is invertible in the logarithmic ring and the triangular factors with identity diagonal have logarithm zero by scaling and conjugation as in C2214.
In the spectral representation of \(f\), the summed logarithm of \(P(f)\) is the integral of the logarithm of the ordinary absolute determinant.
This proves (2).
For (3) write
\[
       u-\lambda=u(1-\lambda)+(1-u)(-\lambda),\qquad 0\le u\le1 .
\]
Under its hypothesis the real inner product of \(1-\lambda\) and \(-\lambda\) is nonnegative, so the modulus dominates that of either summand.
Use the endpoint logarithms.
The other roots have positive distance to the interval and the stated consequences follow.

For necessity with general Haar pairs, if the determinant vanishes identically the square system is singular by elimination.
For a root \(\lambda\in(0,1)\), use commuting circle variables and couple
\(X=|1-g|^2,\ Y=|1-h|^2\) so \(Y=(1-\lambda)X/\lambda\) on a set of positive mass.
Indeed both required marginals have strictly positive continuous density inside \((0,4)\).
Take a small submeasure of constant density on a compact nontrivial interval there whose dilate is still inside \((0,4)\).
Choose the density small enough that both this submeasure and its dilate fit under the respective marginals.
Couple the remainders independently after normalization.
Choosing either inverse angle with equal probability at each coordinate gives Haar variables with this joint law of \(X,Y\).
On the indicated set \(f=\lambda\) and the matrix is singular.
This construction uses general tracial laws and says nothing about necessity among regular group traces.

### Inverting with a power estimate

For an affiliated matrix \(T\) use the bound
\[
             \mathrm t\mathbf1_{(C s^{-j},\infty)}(|T|)\le C s
                                 \qquad(0<s<1)                        \tag{6}
\]
with a constant independent of the pair.
We refer to \(j\ge0\) as an upper bound on the exponent of \(T\) in (6).
A bounded matrix with a uniform norm bound has exponent at most zero.
A fixed sum takes the maximum of the exponents and a product takes their sum as upper bounds.
Indeed intersect the good input subspaces for a sum.
For a product \(T_1T_2\), restrict first to the good spectral subspace for \(T_2\), then require its image to lie in the good subspace for \(T_1\).
The trace cost of this second condition is at most the trace of the excluded projection by polar decomposition.
The products are defined on these subspaces, and the bound there gives (6) by dimension comparison as in [C448 (4)](Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold).
Adjoints have the same positive tails by polar decomposition.
These rules also apply to fixed matrices of entries using constant inclusions and projections.

The circle laws show that \(x^{-1},y^{-1}\) have exponent at most one, since the measure where \(|1-g|\le s\) is \(O(s)\).
The same bound for \(A^{-1/2}\) follows by \(A\ge x^*x\).
Hence \(A^{-1}\) has exponent at most two and \(U=A^{-1}x^*\) has exponent at most one by the contraction \(A^{-1/2}x^*\).
For \(H\) equal to \(f\) or \(1-f\), **all four**
\[
                       H^{-1},\quad U H^{-1},\quad
                       H^{-1}U^*,\quad U H^{-1}U^*
\]
have exponent at most two.
In fact with \(Y=y^*y\) the identities in the affiliated algebra are
\[
 \begin{array}{lll}
 f^{-1}=(x^*)^{-1}A x^{-1},&
 U f^{-1}=x^{-1},& U f^{-1} U^*=A^{-1},\\
 (1-f)^{-1}=1+x Y^{-1}x^*,&
 U (1-f)^{-1}=Y^{-1}x^*,&
 U (1-f)^{-1}U^*=Y^{-1}-A^{-1}.
 \end{array}
\]
The second line follows by multiplying out with \(A=Y+x^*x\).

Consequently for a fixed scalar rational function \(R\) with poles on \([0,1]\) only at the endpoints and of orders at most \(k\) there, the matrices
\[
                      R(f),\quad UR(f),\quad R(f)U^*,\quad UR(f)U^*
\]
have exponent at most \(2k\).
Subtract the principal parts at both endpoints.
The bounded remainder uses at most two.
For \(H^{-j}\) with \(j\ge2\), absorb the outer \(U,U^*\) when present into the adjacent inverse factors and use the identities, also using them directly when \(j=1\).

Write the residual of each call as \(e=Aq-x^*v\).
Then
\[
                     q=Uv+A^{-1}e,\qquad xq=fv+U^*e .
\]
Thus all call inputs and computed outputs are polynomial matrices in \(f\) applied to the original input \(\xi\) and to the coordinates \(U^*e\).
The vector of final outputs has form \(P(f)\xi+D(f)U^*e\) for a polynomial matrix \(D\), using \(U^*\) diagonally.
Solving for \(\xi\), then for every call input and auxiliary, gives an affiliated inverse of \(J\).
Its entries are sums of the four types just estimated and entries \(A^{-1}\), since multiplication by scalar polynomials does not increase pole orders.
This proves (6) for the inverse with \(j=2k\).
The polar decomposition of \(J\) identifies the upper tail of \(|J^{-1}|\) with the lower tail of \(|J|\) by reciprocals.
Taking \(C s^{-2k}=1/(2t)\) for small \(t\) proves (1).

### Extra calls and sharpness

Keep the square systems and just the additional residuals.
Their new block is triangular with pivots \(A_i\).
This gives the logarithm on the right of (4) by elimination.
For the inverse, every original input and computed output has exponent at most \(2k\) as a function of the prescribed rows.
Each new computed output still has this bound, using \(x_i q_i=f_i v_i+U_i^*e_i\) and induction with bounded coefficients.
The new variables \(q_i\) themselves use one further \(U_i\) or the direct residual term \(A_i^{-1}e_i\), giving the bound \(2k+1\).
This proves (4) since adding rows increases the Gram matrix and hence can only decrease the small singular mass by dimension comparison.
For (5) take \(P(u)=u(1-u)\) on each coordinate.
Both poles are simple, the logarithm in (2) is \((N-2)d\ge0\), and every additional pivot has nonnegative logarithm.
Squaring singular values gives the Gram conclusion.

Finally take \(g,h\) independent generators of \(\mathbb Z^2\), and realize \(P(u)=u^k\) by successive calls on one input \(\xi\).
Over the torus where \(0<|x|\le s\) and \(|y|\ge1\), set \(\xi=1\) and solve all residuals exactly at each point.
The output is at most \(s^{2k}\) in modulus and the input including the auxiliaries has norm at least one.
The region has measure at least \(c s\) for \(0<s<1\).
This proves sharpness of (1) by the smallest singular value in each fiber.
For (4) use one additional call on \(\xi\) with pair \(g,g\) and output row \(2xq-\xi\).
Its variable with zero residual has modulus \(1/(2|x|)\), and this extra output vanishes.
The smallest singular value is now at most \(2s^{2k+1}\) on the same region.
This proves the other sharpness claim.

The estimate for the interval equations leaves open the case of dropping the guard rows when neither the target substitutions nor a separate argument gives a lower bound.

## Current assessment

[Selected decision](#decision-reviewed-realized-tests)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T04:12 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform realized singular estimates, lower logarithms, necessity for general Haar pairs and sharpness. |
| argument | [Argument](#argument) | Endpoint cancellation, inverse tail bounds, auxiliary variables and examples. |
| dependency | [C2214](Yin_C_A2214_v1.md#decision-reviewed-marker-cost) | The single marker formula and triangular realization before using any height. |
| dependency | [HS07 U001](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Affiliated logarithmic ring, inversion and multiplicativity. |
| dependency | [C448](Yin_C_A0448_v1.md#decision-reviewed-injective-determinants) | Dimension comparison at a singular threshold. |
| dependency | [C2179](Yin_C_A2179_v1.md#decision-reviewed-prime-intervals) | Guard slots of (5) and the form of its integral realization. |

### Decision reviewed-realized-tests

| Field | Value |
| --- | --- |
| date | 2026-12-29T04:15 |
| status | proved |
| reason | The two endpoint identities bound inverse tails even with both outer factors, and R2208 verifies the full computation and both sharp examples. The necessity direction uses unrestricted Haar couplings. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform realized singular estimates, lower logarithms, necessity for general Haar pairs and sharpness. |
| argument | [Argument](#argument) | Endpoint cancellation, inverse tail bounds, auxiliary variables and examples. |
| dependency | [C2214](Yin_C_A2214_v1.md#decision-reviewed-marker-cost) | The single marker formula and triangular realization before using any height. |
| dependency | [HS07 U001](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Affiliated logarithmic ring, inversion and multiplicativity. |
| dependency | [C448](Yin_C_A0448_v1.md#decision-reviewed-injective-determinants) | Dimension comparison at a singular threshold. |
| dependency | [C2179](Yin_C_A2179_v1.md#decision-reviewed-prime-intervals) | Guard slots of (5) and the form of its integral realization. |
| review | [R2208](../audits/reviews/Yin_R_A2208_v1.md#finding) | Independent inspection of (1)–(5), affiliated domains, inverse tail costs, all extra calls, the interval application and sharpness. |
