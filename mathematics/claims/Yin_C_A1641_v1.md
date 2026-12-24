---
author: Yin
---
# Conditional entropy bounds from the probabilities of disagreements

If two fields of bits are coupled invariantly and the first is determinantal, the second can have at most the entropy of the first plus the sum of the binary entropies of their individual error probabilities.
When both laws are determinantal the bound works in both directions.
In particular it gives a sharp modulus in trace norm on every countable group.

I developed this comparison for Yin on 24 December 2026 UTC along [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract).
It will be used to compare the [submatrix logarithms of C1633](Yin_C_A1633_v1.md#statement).
The issue with comparing pasts directly is that the two conditional probabilities use different pasts.
The [logarithm formula of C1631](Yin_C_A1631_v1.md#computing-the-summed-cost) lets us order the disagreements last for the comparison of two costs.

## Statement

Use the stationary setting and the conditional entropy \(h\) of [C1631](Yin_C_A1631_v1.md#law-order-and-pattern-matrix) on \(n\) types over a countable group.
Let \(X,Y\) be jointly stationary binary fields.
Let \(X\) have conditional determinantal law \(\mu_K\) given the background \(\mathcal A\), including \(K\).
For the entropies adjoin an independent invariant order and include it in the conditioning.
Put \(d_i=\mathbb P(X_i\ne Y_i\mid\mathcal A)\) at each site \(i\) and let \(H\) be binary entropy using natural logarithms.
Then
\[
                 h(Y)-h(X)\le
                          \sum_{i\text{ root}}\mathbb E H(d_i).     \tag{1}
\]
No assumption about the conditional law of \(Y\) is required.

If \(Y\) too has a conditional determinantal law \(\mu_L\), (1) holds with an absolute value on the left.
Then for the two marginal entropies one has
\[
 \begin{split}
      |h(\mu_L)-h(\mu_K)|
      &\le \sum_{i\text{ root}}\mathbb E
                H\left(\min\left\{\tfrac12,(|K-L|)_{ii}\right\}\right)\\
      &\le n H\left(\min\left\{\tfrac12,
                         \mathrm t(|K-L|)/n\right\}\right).          \tag{2}
 \end{split}
\]
Here \(\mathrm t\) is the expected root sum trace.
The last bound is attained for \(K=0\), \(L=p\,1\) with any \(0\le p\le1/2\), where \(1\) is the identity operator.

## Argument

### A site-dependent noise level

For any field \(U\) write \(E_U\) for its diagonal indicator and
\[
    Z_K(U)=K E_U+(1-K)(1-E_U),
    \qquad c_K(U)=-\ell(Z_K(U))
\]
with the full logarithm of C1631.
Take a diagonal operator \(D\) in the background, covariant with \(\alpha\,1\le D\le(1/2-\alpha)1\) for some \(0<\alpha<1/4\).
Set
\[
            R=1-2D,\qquad J=D+\sqrt R K\sqrt R,\qquad
            \Gamma=R^{-1}D .
\]
This is a positive contraction \(J\) with margins at least \(\alpha\).

We claim
\[
                    c_J(X)\le c_K(X)-\mathrm t\log(1-D).           \tag{3}
\]
First suppose \(K\) has positive margins.
Put \(Z=Z_K(X)\).
Then \(Z\) is invertible by the signed geometric series in [C1631](Yin_C_A1631_v1.md#a-conditional-probability-with-strictly-positive-regularization).
Since \(2Z-1\) is a contraction, \(\operatorname{Re} Z\ge Z^*Z\) and hence \(\operatorname{Re} Z^{-1}\ge1\).
Consequently
\[
         C=1+\Gamma^{1/2}Z^{-1}\Gamma^{1/2}
                        \quad\text{satisfies}\quad
               \operatorname{Re} C\ge1+\Gamma .
\]
The operator \((1+\Gamma)^{-1/2}C(1+\Gamma)^{-1/2}\) has real part at least the identity.
It and its adjoint are bounded below by one in norm on unit vectors, so it is invertible with nonnegative full logarithm.
By [multiplicativity](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms), \(\ell(C)\ge\mathrm t\log(1+\Gamma)\).
Since \(1+Z^{-1}\Gamma\) is similar to \(C\) by a bounded invertible and \(Z_J(X)=\sqrt R\,(Z+\Gamma)\sqrt R\),
\[
           \ell(Z_J(X))\ge\ell(Z)+\mathrm t\log R+
                              \mathrm t\log(1+\Gamma)
                        =\ell(Z)+\mathrm t\log(1-D).
\]
For arbitrary \(K\), use \((1-r)1/2+rK\) with unchanged bits and \(r\uparrow1\).
The logarithm on the right converges by [C1631 (5)](Yin_C_A1631_v1.md#passing-to-arbitrary-positive-contractions), and on the left the uniform margin for the modified kernels gives norm continuity of the logarithm of the absolute value.
This proves (3).

### Ordering the differences for the two costs

By flipping the \(Y\)-bit wherever \(d_i>1/2\) we can suppose \(0\le d_i\le1/2\).
Indeed the flip set is given in the background, so the entropy of \(Y\) with its own past is unchanged and \(H(1-d_i)=H(d_i)\).
Only the first field needs its original determinantal law.

For a determinantal process with kernel \(J\), the predicted probability of either bit at \(i\) after any finite list of other observations lies in \([D_{ii},1-D_{ii}]\).
Indeed \(J\) is the kernel for the law obtained by flipping the bits of a sample from \(K\) independently at the indicated probabilities \(D_{ii}\) given the background.
The inclusion probability on a finite set is the expectation of the product of \(D_{ii}+R_{ii}X_i\) over that set.
Expansion in principal minors gives precisely the determinant for \(J\).
The independent flip at the current site gives the claimed bounds for every observed pattern since all finite patterns have positive probability.
The limiting predictors of C1631 therefore have the same bounds on any past.

Use a new order placing all sites of agreement first and all sites of disagreement last, breaking ties by the original order.
It is stationary.
[C1631 (3)](Yin_C_A1631_v1.md#computing-the-summed-cost) calculates \(c_J(X)\) and \(c_J(Y)\) using this order as the sum of the expected negative logarithms of the observed-bit predictors for \(J\).
Indeed the computation of the logarithm for a given pattern is valid with any jointly invariant order and strict margins, by writing \(J=\alpha\,1+(1-2\alpha)J_0\) for a positive contraction \(J_0\).
For this calculation one can include the order and both fields in the background.
The predictors here evaluate a fixed reference law on the two observed pasts.
We use this changed order only to compare costs.

At a site of agreement all earlier bits coincide, and the two terms agree.
At a disagreement their difference is bounded by \(\log((1-D_{ii})/D_{ii})\).
Returning to the original order for both entropies, apply [C1631 (1)](Yin_C_A1631_v1.md#entropy-and-singular-values) to \(Y\) using \(J\), and to \(X\) using \(K\).
Thus
\[
 \begin{split}
            h(Y)-h(X)&\le c_J(Y)-c_K(X)\\
                   &\le \sum_{i\text{ root}}\mathbb E
                   \left[-\log(1-D_{ii})
                       +d_i\log\frac{1-D_{ii}}{D_{ii}}\right]
 \end{split}
\]
by (3).
Choose \(D_{ii}\) to be \(d_i\) clipped to \([\alpha,1/2-\alpha]\), then send \(\alpha\) to zero.
The integrands converge to \(H(d_i)\) and are uniformly bounded for small \(\alpha\), since at the lower cutoff \(d_i|\log\alpha|\le\alpha|\log\alpha|\).
This proves (1).

If both laws are determinantal, apply (1) in each direction to the original coupling.
For (2) use [C1638 (1)](Yin_C_A1638_v1.md#statement) and the increasing concave function \(t\mapsto H(\min\{1/2,t\})\) on the nonnegative reals.
Jensen's inequality gives the second line.
In the example the first field is empty and the second consists of independent Bernoulli bits of parameter \(p\).
Their entropies are zero and \(nH(p)\) respectively, and the trace distance is \(np\).

## Current assessment

[Selected decision](#decision-reviewed-entropy-modulus)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T11:22 |
| status | open |
| reason | The noncommuting logarithm estimate and the separate uses of the two orders await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | One-sided bound against any stationary bit field, two-sided bound for determinantal laws, sitewise and summed trace norm estimates and the scalar equality example. |
| argument | [Argument](#argument) | Use site-dependent flips to regularize a reference kernel, compare the two costs by ordering disagreements last and optimize the flip probabilities. |
| dependency | [C1631](Yin_C_A1631_v1.md#decision-reviewed-determinantal-entropy) | Fixed-pattern calculation with any jointly stationary order, regularization and the entropy bound and equality in the original order. |
| dependency | [C1638](Yin_C_A1638_v1.md#decision-reviewed-invariant-coupling) | The conditional probability of disagreement is bounded by the diagonal of the absolute difference. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Full logarithm of an invertible product. |

### Decision reviewed-entropy-modulus

| Field | Value |
| --- | --- |
| date | 2026-12-24T11:25 |
| status | proved |
| reason | I accept the proof after checking the factorization with site-dependent noise, the comparison with all disagreements last and the original conditioning of both entropies against the independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | One-sided bound against any stationary bit field, two-sided bound for determinantal laws, sitewise and summed trace norm estimates and the scalar equality example. |
| argument | [Argument](#argument) | Use site-dependent flips to regularize a reference kernel, compare the two costs by ordering disagreements last and optimize the flip probabilities. |
| dependency | [C1631](Yin_C_A1631_v1.md#decision-reviewed-determinantal-entropy) | Fixed-pattern calculation with any jointly stationary order, regularization and the entropy bound and equality in the original order. |
| dependency | [C1638](Yin_C_A1638_v1.md#decision-reviewed-invariant-coupling) | The conditional probability of disagreement is bounded by the diagonal of the absolute difference. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Full logarithm of an invertible product. |
| review | [R1601](../audits/reviews/Yin_R_A1601_v1.md#finding) | Independent inspection of all operator identities, both order uses, the trace norm bound and the sharpness example. |
