---
author: Yin
---
# A variational Cauchy–Binet formula for invariant random submatrices

Use the logarithm of a square minor plus an entropy term to measure a choice of rows and columns.
For a bounded convolution operator on a countable group one can optimize this expression at every prescribed trace dimension through the whole rank.
The formula uses neither a sequence of finite groups nor a denominator for the rank.
An optimal choice below full rank has a linear bound on its small singular mass, with a constant depending on the scale of the optimization.

I developed this result for Yin on 24 December 2026 UTC for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [A0004](../tasks/Yin_T_A0004_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route) and [S3](../strategies/Yin_S_A0003.md#route).
It uses [C1631](Yin_C_A1631_v1.md#statement) and [the projection comparison in C1632](Yin_C_A1632_v1.md#projection-sampling) on the graph of the operator.
For comparison, [C1391](Yin_C_A1391_v1.md#coordinate-bases-of-a-subspace) describes the finite choice of a coordinate basis using squared absolute minors.

## Statement

### A prescribed dimension

Take any uniformly bounded stationary operator \(T\) over a countable group \(G\), with \(n\) input types and \(m\) output types, using simultaneous right translations of the indices.
Use the expected root sum trace \(\mathrm t\).
Allow an invariant background of which \(T\) is a measurable function.
Put \(r=r(T)\), the trace of the range projection, and
\[
          \Psi(x)=\mathrm t\log(I+e^x T^*T),\qquad
          d(x)=\mathrm t\,\frac{e^x T^*T}{I+e^x T^*T}
                                      \quad(x\in\mathbb R).
\]

Choose stationary diagonal projections \(E,F\) on the inputs and outputs, jointly with the background, allowing extensions of the probability space.
Call the pair admissible of dimension \(d\) if
\[
         \mathrm t(E)=\mathrm t(F)=d,\qquad
                      FTE:E\to F
               \text{ is injective with dense range}.
\]
As usual projections also denote their ranges.
Necessarily \(d\le r\).
Use the entropy \(h(E,F)\) of the joint field of bits, conditioning on the background and an independent invariant total order on the \(n+m\) types and all their translates.
Use the sum over root types of the conditional entropies given also the strict past, as in [C1631](Yin_C_A1631_v1.md#law-order-and-pattern-matrix).
Fix the distribution of this order throughout.
Let \(\mathcal P\) denote the logarithmic integral of positive singular values in summed trace, omitting zero.

For every \(0\le d\le r\),
\[
 \boxed{\quad
     L(d):=\max_{\text{admissible of dimension }d}
           \{2\mathcal P(FTE)+h(E,F)\}
                       =\inf_{x\in\mathbb R}\{\Psi(x)-dx\} .\quad}   \tag{1}
\]
In particular the optimum is independent of the order distribution.
The endpoints are
\[
                  L(0)=0,\qquad L(r)=2\mathcal P(T) .                \tag{2}
\]
The value at \(r\) may be \(-\infty\).
One maximizing pair there samples \(E,F\) conditionally independently given the background, by the determinantal laws of the supports of \(|T|\), \(|T^*|\) respectively.

### Finite scale

When \(r>0\), \(d(x)\) increases strictly from zero to \(r\).
For \(d=d(x)\), an optimizer in (1) is obtained by sampling
\[
                      (I-E)\oplus F
\]
from the conditional determinantal law of the projection onto the graph of \(e^{x/2}T\) in the sum of input and output spaces.
This gives
\[
 \begin{split}
      \Psi(x)&=\max_{E,F\ \mathrm{admissible}}
             \{x\mathrm t(E)+2\mathcal P(FTE)+h(E,F)\},\\
      \mathrm t\mathbf1_{(0,s]}(|FTE|)
                    &\le 2(n+m)e^{x/2}s/\log2
                                  \qquad(s>0)                       \tag{3}
 \end{split}
\]
with the count bound for the graph sample.
The two marginal processes of \(E,F\) for that sample have respective kernels
\[
                     \frac{e^xT^*T}{I+e^xT^*T},\qquad
                     \frac{e^xTT^*}{I+e^xTT^*}.
\]

As \(x\to\infty\), \(2\mathcal P(FTE)+h(E,F)\) of the graph sample tends to \(2\mathcal P(T)\), including divergence.
Thus for a family of fixed sizes and bounded norms, uniform lower bounds for the original omitted-zero logarithms are equivalent to uniform lower bounds on the graph samples at all \(x\ge0\).
For one operator it suffices to bound the logarithms of these samples along any unbounded sequence tending to infinity.
Although each sample at finite scale has finite logarithm, the coefficient of the mass bound in (3) grows with \(x\).

## Argument

### Restricting the graph

Let \(B=e^{x/2}T\) and write
\[
           V=\binom{I}{B},\qquad C=(I+B^*B)^{1/2},\qquad
                   U=VC^{-1},\qquad R=UU^*.
\]
Then \(U\) is an isometry onto the graph and \(R\) is its projection, of trace \(n\).
For \(D=(I-E)\oplus F\) with \(\mathrm t(E)=\mathrm t(F)\), also \(\mathrm t(D)=n\).
The entropy of \(D\) equals \(h(E,F)\), since complementing the input bits is an invertible recoding on each individual site and commutes with restriction to the past.
By [the comparison in C1632 (1)](Yin_C_A1632_v1.md#projection-sampling) on \(R,D\), using [C1631 (1)](Yin_C_A1631_v1.md#entropy-and-singular-values) for the chosen order in the same complementary corner calculation,
\[
                  h(E,F)\le -2\ell(DU),
\]
where \(\ell\) counts the whole input, and is \(-\infty\) for any kernel of positive trace.
Indeed the absolute values of \(DR\) on the graph and \(DU\) on the input have the same law, and \(DR\) and its adjoint have the same law on their specified spaces of equal trace.
There is equality and a finite logarithm for the graph sample.
That sample has \(\mathrm t(D)=n\) by the one-site probabilities, so it too satisfies the trace condition on \(E,F\).

The matrix \(DV\) takes the form
\[
               \begin{pmatrix}
                    I_{I-E}&0\\
                    FB(I-E)&FBE
               \end{pmatrix}
                    :(I-E)\oplus E\longrightarrow (I-E)\oplus F .
\]
An invertible left shear removes the bottom left block.
Therefore \(DV\), or equivalently \(DU\), is injective with dense range exactly for an admissible pair under this trace condition.
In particular the graph sample is admissible.
For admissible pairs,
\[
           \ell(DU)=\ell(DV)-\ell(C)
                 =\mathcal P(FTE)+\tfrac12 x\,\mathrm t(E)
                                          -\tfrac12\Psi(x).
\]
Here we used [multiplicativity between equivalent corners](Yin_C_A1632_v1.md#cost-of-an-injective-contraction) and [the unit determinant of the shear](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization).
The entropy inequality and equality give the first line of (3).

For the second line, (1) of C1632 bounds the low singular mass of \(DU\) by \(2(n+m)s/\log2\) at \(s\).
Multiplying on the right by \(C\ge I\) can only decrease this mass, since \((DV)(DV)^*\ge (DU)(DU)^*\) and both have full support on \(D\).
Restricting to \(E\) cannot increase the count either.
Indeed every low spectral space on the restricted input has the same norm bound for the full map, so its trace is bounded by the full low count by intersection with the high spectral space.
The restricted map is \(FBE\) with zero rows added.
Rescaling gives the assertion.

The two diagonal blocks of \(R\) are \((I+B^*B)^{-1}\) and \(B(I+B^*B)^{-1}B^*=BB^*(I+BB^*)^{-1}\).
Restricting the determinantal process to one set of indices uses the corresponding diagonal block by the inclusion formula.
Complementing uses its complement by the finite pattern formula.
This proves the two marginal identities and gives \(\mathrm t(E)=d(x)\).

### Optimizing the dimension and taking the limit

By differentiation under the finite trace \(\Psi'=d\) as functions of \(x\).
The integrand of \(d(x)\) increases strictly on the positive spectrum and takes limits zero and one there.
This proves the assertion on the range when \(r>0\).
The upper bound in (1) follows from (3) at every \(x\).
At \(d=d(x)\) the graph sample achieves it, proving equality for \(0<d<r\).
At zero use \(E=F=0\) and \(x\to-\infty\).

At the other endpoint \(\Psi(x)-rx\) decreases to \(2\mathcal P(T)\).
Indeed it integrates \(\log(t^2+e^{-x})\) on the positive singular values alone.
For the two independently sampled supports the entropy of the pair is the sum of the two marginal entropies.
Conditionally on the background and order the past of the other sample supplies no additional information, and the restrictions of the order give the same determinantal entropies as independent uniform orders by C1631.
Now [C1632 (2)](Yin_C_A1632_v1.md#a-submatrix-on-the-support-dimension) proves admissibility and equality in (1), including negative infinity.

For the graph sample and \(x\ge0\), \(L(d(x))=\Psi(x)-x d(x)\ge L(r)\).
For any fixed \(y\),
\[
                  \limsup_{x\to\infty}L(d(x))
                        \le\lim_{x\to\infty}(\Psi(y)-y d(x))
                        =\Psi(y)-yr .
\]
Taking the infimum in \(y\) proves the asserted limit, also for \(r=0\) by using the empty pair.
Since \(0\le h(E,F)\le(n+m)\log2\), the equivalence of lower bounds follows.

## Current assessment

[Selected decision](#decision-reviewed-variational-minors)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T10:32 |
| status | open |
| reason | The conditional entropy, graph compression, optimization and endpoint arguments await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Entropy variational formula for square submatrices of prescribed trace, both rank endpoints, optimization by graph sampling, projected laws and finite-scale bounds. |
| argument | [Argument](#argument) | Apply the pattern inequality on the graph, compute its coordinate restriction by a shear, and pass from a finite parameter to a prescribed dimension. |
| dependency | [C1631](Yin_C_A1631_v1.md#decision-reviewed-determinantal-entropy) | Conditional determinantal laws and the pattern inequality under an arbitrary invariant order. |
| dependency | [C1632](Yin_C_A1632_v1.md#decision-initial) | Complementary corners, restriction estimate and exact cost of full support sampling. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization) | A bounded shear has full logarithm zero. |
| support | [C1391](Yin_C_A1391_v1.md#decision-reviewed-sign-determinants) | The finite choice of a coordinate basis using squared absolute minors. |

### Decision reviewed-variational-minors

| Field | Value |
| --- | --- |
| date | 2026-12-24T10:35 |
| status | proved |
| reason | I accept the proof after checking the complementary corner calculation for arbitrary orders, the scaling in the graph and the limiting dimensions against the independent inspection. The projection comparison C1632 passed its separate review R1592. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Entropy variational formula for square submatrices of prescribed trace, both rank endpoints, optimization by graph sampling, projected laws and finite-scale bounds. |
| argument | [Argument](#argument) | Apply the pattern inequality on the graph, compute its coordinate restriction by a shear, and pass from a finite parameter to a prescribed dimension. |
| dependency | [C1631](Yin_C_A1631_v1.md#decision-reviewed-determinantal-entropy) | Conditional determinantal laws and the pattern inequality under an arbitrary invariant order. |
| dependency | [C1632](Yin_C_A1632_v1.md#decision-reviewed-exact-rank-sampling) | Complementary corners, restriction estimate and exact cost of full support sampling. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization) | A bounded shear has full logarithm zero. |
| support | [C1391](Yin_C_A1391_v1.md#decision-reviewed-sign-determinants) | The finite choice of a coordinate basis using squared absolute minors. |
| review | [R1593](../audits/reviews/Yin_R_A1593_v1.md#finding) | Independent inspection of graph sampling and the full variational proof, including both endpoints and the cited interfaces. The separate decision on C1632 supplies the invoked projection results. |
