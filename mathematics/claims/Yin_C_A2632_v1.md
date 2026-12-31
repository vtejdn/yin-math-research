---
author: Yin
---

# An extra neighbor and a disappearing atom in a spectral comparison

On 30 December 2026 UTC I followed the geometric lead in [C2538](Yin_C_A2538_v1.md#remaining-issue-and-search-scope) for [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md#route).
A criterion for the continuous part of a measure has to treat what happens to the atoms of the smaller operator.
In this example even a missing atom of the larger operator can be accompanied by arbitrarily slow decay of interval masses.

## Statement

Both conclusions of [Bordenave, Theorem 3, arXiv:2606.03006v2, p. 7](../literature/pdf/Bor26--arxiv-v2.pdf#page=7) fail as stated.
Use the [height, column condition and action in Bor26](../audits/literature/Bor26/Yin_U001.md#height-and-the-block-condition) and the [summed measures and log Hölder convention there](../audits/literature/Bor26/Yin_U001.md#interval-mass-and-atoms).
In particular \(\phi:\Gamma\to\mathbb Z\) has unique maximizer \(a\) of positive height on the finite symmetric set \(S\).
With the coordinates split into \(V_0,V_1\), the \(V_0\)-square coefficient at \(a\) is uniformly invertible, and the columns in \(V_1\) vanish at every positive height.
Write \(P\) for the bounded selfadjoint array operator and \(P_1\) for its \(V_1\) compression.
Let \(\mu,\mu_1\) denote their expected spectral measures, summing over the coordinates at the identity.
Use \(\mu_c,(\mu_1)_c\) for their parts with all point masses deleted.

1. With **deterministic integral** coefficients on the integer line, \(\mu(\{0\})=1\) and \(\mu_1(\{0\})=0\) are possible at order two.
   Adding one coordinate also contradicts the interval statement of [Theorem 3 in v1, p. 7](../literature/pdf/Bor26--arxiv-v1.pdf#page=7) using nondegenerate intervals in the spectrum.
2. With both off-diagonal blocks zero at every nonzero height, one can have \((\mu_1)_c=0\), \(\mu_c=\mu\), and \(\mu\) failing every positive log Hölder exponent.
   This occurs for a bounded array on the integer line with independent identically distributed on-site coefficients and constant other coefficients.
   It also occurs with deterministic complex group-ring entries on \(((\mathbb Z/2)\wr\mathbb Z)\times\mathbb Z\).
   In both cases \(P\) is injective almost surely and \(\int\log|t|\,d\mu(t)=-\infty\).

The first assertion concerns the comparison of atoms even when the determinant logarithm omitting zero is finite.
The other examples do not give an integral group-ring counterexample on a torsion-free group.

## Argument

### The extra neighbor

Take the integer line with generator \(u=a\) of height one, \(S=\{1,u,u^{-1}\}\) and one coordinate of each kind, \(V_0\) first.
Use left convolution and put
\[
  P=\begin{pmatrix}
          2+u+u^{-1}&1+u^{-1}\\
          1+u&1
     \end{pmatrix}
   =[\,1+u\ \ 1\,]^*[\,1+u\ \ 1\,].
\]
The coefficient of \(u\) is
\(\left(\begin{smallmatrix}1&0\\1&0\end{smallmatrix}\right)\), as permitted by the positive-height condition.
The coefficient of \(u^{-1}\) is its adjoint.
The array is deterministic, right invariant and selfadjoint, with \(\|P\|\le5\) and \(p_*=1\).
Every Fourier fiber has eigenvalues \(0,3+2\cos\theta\).
But \(P_1=1\).
This gives the first two masses and an omitted logarithm between zero and \(\log5\).
For the earlier version add \(u+u^{-1}\) on a new \(V_0\) coordinate.
The leading \(V_0\) block is now the identity.
The spectrum includes \([-2,2]\), and on \([-\epsilon,\epsilon]\) for \(0<\epsilon<1\) the total mass is at least one, whereas the subsystem contributes zero.
The other term in the v1 estimate tends to zero as \(\epsilon\downarrow0\).

In [§4.2 of v2, p. 21](../literature/pdf/Bor26--arxiv-v2.pdf#page=21), the proposed witness for the first block at \(x\) is the first block at \(u^{-1}x\).
Here it also has the second block at \(x\) as a neighbor since the lower left coefficient at \(u\) is one.
Both blocks at \(x\) have exactly the same label, contradicting the strict inequality required of the other neighbors in [Definition 3, p. 19](../literature/pdf/Bor26--arxiv-v2.pdf#page=19).
The deterministic example is independent of the issue about the reverse site in the array notation.

### Independent on-site coefficients

On the integer line keep the same \(S,a,V_0,V_1\) and take
\[
                   P=\begin{pmatrix}3+u+u^{-1}&D\\D&0\end{pmatrix} . \tag{1}
\]
Here \(D\) is diagonal with entries
\[
                  D_j=\exp(-\exp(1/s_j)),\qquad
                  s_j\text{ independent uniform on }(0,1).
\]
The only random coefficients occur at height zero.
Right invariance follows from the product law.
The matrices at \(u,u^{-1}\) both equal \(\operatorname{diag}(1,0)\), and \(P\) is selfadjoint of norm at most six.
Both the printed symmetry condition and the adjoint requirement for the actual operator hold.
We can again use \(p_*=1\).
Here \(P_1=0\) has all its mass at zero.

For every realization the second equation for a vector in the kernel of \(P\) forces the first component to vanish and then the first equation forces the second component to vanish.
For any fixed real \(\lambda\ne0\) an eigenvector \((f,g)\) must satisfy
\[
      g_j=D_j f_j/\lambda,\qquad
      f_{j+1}=(\lambda-3-D_j^2/\lambda)f_j-f_{j-1} .
\]
Thus the full eigenspace has ordinary dimension at most two.
The expected sum of the two diagonal entries of its projection is constant in \(j\) by stationarity.
Its sum over \(j\) is at most two, so this constant vanishes.
This proves atomlessness of the expected measure, with no assertion about the spectral type of individual realizations.

The inputs in the second coordinate supported where \(D_j\le e^{-T}\) span a stationary subspace of dimension \(1/\log T\) for \(T>e\).
On it the norm ratio is at most \(e^{-T}\).
Consequently
\[
                   \mu([-e^{-T},e^{-T}])\ge 1/\log T.                 \tag{2}
\]
Indeed projection to this spectral interval is injective on the subspace since every nonzero vector in its orthogonal spectral complement has strictly larger norm ratio.
Polar decomposition compares the dimensions.
This uses the stationary trace in [C1625](Yin_C_A1625_v1.md#statement), summing both coordinates.
Equivalently cyclicity follows by summing paired matrix entries and moving the second site to the root by stationarity, with absolute convergence in expectation by Cauchy–Schwarz.
Since \(\mu\) has no atoms, (2) contradicts the continuous-part conclusion for every positive exponent, although the continuous part of \(\mu_1\) vanishes.
The negative logarithmic integral diverges by the same estimate, since \(T/\log T\to\infty\).

### Constant group coefficients and one real parameter

Let \(H=(\mathbb Z/2)\wr\mathbb Z\) with origin lamp \(c\) and shift \(v\).
On \(H\) take
\[
         L=\big(1-(1+c)/2\big)v,\qquad B=L+L^* .
\]
Use the independent-bit interval calculation [C1228 (8)](Yin_C_A1228_v1.md#intervals-with-independent-bits) with start probability \(1/2\) and a single row of lamps.
That row and its shift have the same law here, since each specified finite bit pattern has trace \(2^{-m}\) for \(m\) specified bits by expansion at the identity.
On intervals of \(n\) vertices \(L\) is the forward shift killed at the last site.
The group trace for \(B\) is the sum of the ordinary spectral traces of the corresponding path adjacencies with weights \(2^{-n-1}\), \(n\ge1\).
In particular the weights multiplied by \(n\) sum to one.
The path eigenvalues are
\[
                2\cos\frac{l\pi}{n+1},\qquad 1\le l\le n ,
\]
as is seen on the vectors with entries \(\sin(jl\pi/(n+1))\), \(1\le j\le n\).
Thus the measure is purely atomic on a countable dense subset \(E\) of \([-2,2]\).

Choose \(\alpha\in(-2,2)\setminus E\) and a sequence of such eigenvalues \(\lambda_n\) along strictly increasing lengths \(n\) so that
\[
                  0<|\alpha-\lambda_n|\le \exp(-\exp(n^2)).
\]
To do so enumerate \(E\).
Starting with a nondegenerate closed interval contained in \((-2,2)\), at step \(i\) choose a path eigenvalue in the preceding interior, avoiding the first \(i\) points of \(E\).
One can use arbitrarily large lengths by the displayed cosine formula.
Take a closed interval of positive radius at most the indicated error about that eigenvalue inside the preceding interior, still avoiding these points.
The common point has the required property.

Use (1) on \(\Gamma=H\times\langle u\rangle\) with \(D=B-\alpha\) and height the exponent of \(u\).
Take the union of the supports as \(S\).
The only terms off height zero remain the two diagonal displacements \(u,u^{-1}\) with coefficient \(\operatorname{diag}(1,0)\).
This is a deterministic bounded symmetric array with \(p_*=1\), \(\|P\|\le9\), and again \(P_1=0\).

By the product trace and spectral calculus the measure is a mixture over the nonzero atoms \(d\) of \(D\) of the summed eigenvalue measures of
\[
                       \begin{pmatrix}3+2\cos t&d\\d&0\end{pmatrix}
\]
at uniform \(t\) modulo \(2\pi\).
The determinant is \(-d^2\), and for each fixed nonzero eigenvalue the characteristic equation determines \(\cos t\).
Hence there is no atom, and \(P\) is injective.
The positive eigenvalue is at least one, so the negative one has modulus at most \(d^2\).
For \(d=\lambda_n-\alpha\) this gives mass at least \(2^{-n-1}\) inside the interval with endpoints \(\pm\exp(-2\exp(n^2))\).
As \(n\) tends to infinity on this subsequence, this mass times any positive power of the logarithm of the reciprocal length tends to infinity.
This proves the remaining assertions.

The [source comparison](../audits/literature/Bor26/Yin_U001.md#checks-of-the-proof-and-versions) separates these failures from the other theorems and records the version check.
The argument uses no spectral estimate from Bor26.

## Current assessment

[Selected decision](#decision-reviewed-block-counterexamples)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T23:55 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Failure of the two conclusions of Theorem 3 in Bor26 v2, the positive-length interval test in v1, and injectivity and divergent logarithms of the continuous examples. |
| argument | [Argument](#argument) | A rank-one Gram matrix, a stationary scalar recurrence and shifted path eigenvalues with independent Fourier parameter. |
| support | [Bor26 U001](../audits/literature/Bor26/Yin_U001.md#height-and-the-block-condition) | Theorem 3 and the conventions on pp. 3, 6–7, 19 and 21 of arXiv v2 and the version comparison. These are the assertions under test. |
| support | [C1625](Yin_C_A1625_v1.md#decision-reviewed-single-site-cost) | Stationary trace for comparing spectral and coordinate projections. |
| dependency | [C1228](Yin_C_A1228_v1.md#decision-reviewed-prescribed-tails) | One row of independent lamps and the summed trace interval weights of (8). |
| support | [C2538](Yin_C_A2538_v1.md#decision-reviewed-local-solutions) | The earlier abstract-level geometric lead. |

### Decision reviewed-block-counterexamples

| Field | Value |
| --- | --- |
| date | 2026-12-31T00:03 |
| status | proved |
| reason | The printed vanishing condition leaves an edge to a second target at the same height. The integral Gram row disproves the atom comparison and the independent continuous examples violate every positive logarithmic exponent. The isolated check covered both source versions and the two mechanisms for divergence. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Failure of the two conclusions of Theorem 3 in Bor26 v2, the positive-length interval test in v1, and injectivity and divergent logarithms of the continuous examples. |
| argument | [Argument](#argument) | A rank-one Gram matrix, a stationary scalar recurrence and shifted path eigenvalues with independent Fourier parameter. |
| support | [Bor26 U001](../audits/literature/Bor26/Yin_U001.md#height-and-the-block-condition) | Theorem 3 and the conventions on pp. 3, 6–7, 19 and 21 of arXiv v2 and the version comparison. These are the assertions under test. |
| support | [C1625](Yin_C_A1625_v1.md#decision-reviewed-single-site-cost) | Stationary trace for comparing spectral and coordinate projections. |
| dependency | [C1228](Yin_C_A1228_v1.md#decision-reviewed-prescribed-tails) | One row of independent lamps and the summed trace interval weights of (8). |
| support | [C2538](Yin_C_A2538_v1.md#decision-reviewed-local-solutions) | The earlier abstract-level geometric lead. |
| review | [R2614](../audits/reviews/Yin_R_A2614_v1.md#finding) | Entire statement, hypotheses of both versions, failed witness, summed traces, continuous examples and scope for A0006 v2. |
