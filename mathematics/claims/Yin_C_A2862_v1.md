---
author: Yin
---

# Detecting negative logarithms on an orbit relation by coding independent symbols

A random matrix on a Bernoulli shift can depend on the input environment in a complicated way.
A negative omitted-zero logarithm already occurs with finite coefficient tables, where a local encoder and decoder can use the entire relevant part of that environment.
For arbitrary actions the same argument gives a relative entropy obstruction.

I obtained the estimates on 1 January 2027 UTC for Yin on S49 for [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract).
I use the coding argument in [C2860](Yin_C_A2860_v1.md#statement) conditionally on the environment.

## Statement

Take a countably infinite group \(G\) acting essentially freely by probability preserving transformations on a standard probability space \(X\).
Use the integral orbit relation ring, trace and measured determinant condition in [C2535](Yin_C_A2535_v1.md#definition-of-the-measured-determinant-condition).
In particular use expected diagonal sums on matrix coordinates and omit the kernel when integrating the logarithm.
Use natural logarithms for entropy.

Suppose a finite matrix over that ring has strictly negative logarithm.
There is a finite Bernoulli alphabet \(A\) with full-support law \(\lambda\), independent of \(X\), and a finite-valued encoding of the \(A\)-field with the following properties.

* The encoder and decoder at the identity are measurable in the whole given \(x\in X\) and use only fixed finite windows of the input and encoded fields, respectively.
  The rules at \(g\) use the environment \(gx\) and the windows translated on the right by \(g\).
  For almost every \(x\) the decoder recovers **every** input.
* For the output \(Q\), with entropy under the product law, one has
  \[
                          H(Q_1)<H(\lambda).                             \tag{1}
  \]
  The left side need not condition on the environment.
  In particular for an ergodic action the relative Rokhlin entropy of this Bernoulli extension over \(X\) is strictly below \(H(\lambda)\).
* For a Bernoulli environment of independent uniform \([0,1]\) labels one needs only fixed finite windows and finitely many bits per site of the environment.
  Thus in this case there is a finite Bernoulli shift of \(G\) itself with a finite code having an exact local inverse on its image of strictly smaller one-site entropy, without any given environment.

Consequently, if the supremum of finite Rokhlin entropies of free ergodic actions of **any countable overgroup** is infinite, the Bernoulli measured determinant bound \(\mathsf B(G)\) holds.
The same conclusion holds if every finite Bernoulli alphabet of \(G\) has no finite-window code with a finite-window decoder and a strict decrease of one-site entropy.
This implies a zero lower bound for all integral matrices on \(G\).
The assertion about \(\mathsf B(G)\) only uses the specified Bernoulli action.

## Argument

### Obtaining finite windows

By [C2535](Yin_C_A2535_v1.md#action-rings-and-moments) it suffices to find a code for a square matrix \(B\) of strictly negative logarithm of the form
\[
           (B(x)f)_g=\sum_{a\in L} b_a(gx) f_{a^{-1}g},
                \qquad b_a:X\longrightarrow M_n(\mathbb Z)
\]
for a finite set \(L\) and bounded measurable functions.
Indeed padding by zeros preserves the logarithm, and the truncations of the kernels have uniformly bounded norm with convergence of all the traced moments.
Strict negativity persists by the continuous majorants of the logarithm with value zero at zero used there.
For the Bernoulli case the [finite table reduction](Yin_C_A2535_v1.md#the-enumerable-tests) gives the same conclusion with integer coefficient tables on finitely many fair bits.
Pass to an invariant conull set for all formulas.
On the input let \((g f)_h=f_{hg}\), so after the action by \(g\) the translated window at \(h\) is the original one at \(hg\).
This gives a left action since \((g_1(g_2 f))_h=f_{hg_1g_2}\).
Inversion of the site labels identifies it with the usual Bernoulli convention.
In these coordinates the random operators have joint right translation invariance.

### Conditional prediction and unconditional output costs

Suppose \(T\) is a finite integer observation of the independent finite-alphabet input with finitely many output types, using fixed finite windows and measurable rules depending on \(x\).
When the environment itself is given by finite tables, suppose \(T\) uses only finite environment tables too.
Define \(h_X(T)\) by averaging [C2859, (1)](Yin_C_A2859_v1.md#statement) over the background, using the law at each fixed \(x\) inside the conditional entropy.
Take the independent continuous priorities independent also of \(x\).
The observation can be transmitted, with recovery from its code and the given environment, at unconditional one-site entropy at most \(h_X(T)+\epsilon\) for any \(\epsilon>0\).

Here are the changes in the proof of C2859.
First exhaust the past in the integral over \(x\) and priorities, using bounded convergence.
At each finite test there are only finitely many possible tables of the observation on the input symbols, even as \(x\) varies.
The smallest positive probability of an input pattern on the union of the test windows is a uniform positive lower bound for each realized conditional probability.
Take the earlier-stage conditional probabilities at fixed \(x\), hence with a common bound on the negative logarithmic costs.
The rare marks used to determine stages and assignments are made from the independent input.
The independence on any specified finite list of sites is unchanged after fixing \(x\).
All the finite probability vectors, and thus the codebooks, are measurable in the environment, using finite tables when available.
The decoder knows them without a message.
Recovery of the observations in a bounded number of stages still works for every input since every finite input pattern has positive probability.

For the length bound send the marks, the exceptions and the strings themselves, exactly as there.
The expected cost received at the identity equals the expected assigned cost sent from the identity by translation invariance of the joint process.
The string entropy bound uses only their unconditional expected lengths and the overhead of sending lengths at rare sites.
The latter tends to zero by the uniform bound on realized costs.
Thus the unconditional message entropy has the asserted bound.
This step would not follow just by providing a bound for entropy conditional on \(x\).

Write \(R_T(x)\) for the covariance at fixed \(x\), subtracting the mean at that same environment.
It has finite propagation because disjoint input windows are conditionally independent.
Uniform boundedness of the symbols and finite propagation give a uniform operator bound.
The matrices are covariant and measurable.
For \(n\) types,
\[
                 h_X(T)\le \tfrac n2\log(2\pi e)
                      +\tfrac12\mathrm t\log(R_T+I/12).                \tag{2}
\]
Indeed use the predictor argument of [C2860, (3)](Yin_C_A2860_v1.md#a-covariance-estimate) at each fixed background and order.
The distance calculation is now [C1630, (2)](Yin_C_A1630_v1.md#logarithmic-identity-and-comparison) applied to \((R_T+I/12)^{1/2}\).
This is a uniformly bounded random operator with independent priorities, bounded below by \(1/\sqrt{12}\).
Hence its support projection is the identity with all projection distances one, giving exactly the expected log distances in (2).
No finite propagation is needed for this square root.

### Recovering the part in the kernel

Take the independent symbols to consist of \(n\) independent copies of a bounded centered integer variable \(f_0\) with variance \(\sigma^2\ge1\).
Set \(Y=B f\), and let \(P\) denote the kernel projection of \(B\) with trace \(\nu\).
Use \(S\) of finite propagation with real bounded coefficients such that
\(\|I-SB-P\|_{2,\mathrm t}\) is arbitrarily small.
Here \(\|\cdot\|_{2,\mathrm t}\) uses the expected summed trace.
The approximation by real polynomials in \(B^*B\) times \(B^*\) in C2860 applies directly.
Finite sums and products keep finite windows, and keep finite environment tables in the Bernoulli case.
Take
\[
                        Z=f-\lfloor S Y+1/2\rfloor .
\]
This choice uses no extra shift for rounding.
For fixed \(S\) the ranges of \(Y,Z\) are finite by uniform bounds and each symbol has a fixed input window.
The pair recovers every input exactly using \(S\).
Coding the two observations separately as above gives the upper bound \(h_X(Y)+h_X(Z)+2\epsilon\) on the one-site message entropy.

Let \(s=1/(12\sigma^2)\).
The covariant algebra has a faithful finite trace by the root calculation in [C1414](Yin_C_A1414_v1.md#diagonal-traces-of-closed-paths).
The covariance of \(Y\) is \(\sigma^2 BB^*\), so (2) gives
\[
   h_X(Y)\le n\log(\sigma\sqrt{2\pi e})+
                 J_s^\circ(B)-\nu\log\sigma-\tfrac{\nu}2\log12 ,
\]
where \(J_s^\circ\) is the half trace of \(\log(B^*B+sI)\) on the complement of the kernel.
For \(Z\) let \(V_Z(x)\delta_y\) be its symbol at \(y\) centered in \(L^2\) of the independent field at fixed \(x\).
These maps are uniformly bounded for fixed \(S\), since \(V_Z^*V_Z=R_Z\).
The corresponding map \(V_f\) is \(\sigma\) times an isometry.
For a covariant family of such maps put \(\|V\|_2^2=\mathrm t(V^*V)\).
This squared norm is the sum of the mean squares at the roots, and right multiplication by a contraction does not increase it.
The covariance calculation in [C2860, (6)](Yin_C_A2860_v1.md#an-integer-residual-with-a-local-decoder) gives
\[
      V_Z=V_f P+W,\qquad
      \|W\|_2\le \sigma\|I-SB-P\|_{2,\mathrm t}+\sqrt n/2 .
\]
Indeed the linear part has operator \(V_f(I-SB)^*\) with real matrices, and the rounding error has absolute value at most \(1/2\) before centering.

For \(H=\sigma^2P+I-P\), take \(S\) close enough to give \(\|W\|_2\le\sqrt n\).
Then \(\|V_Z H^{-1/2}\|_2\le\sqrt\nu+\sqrt n\) and
\[
    \mathrm t\log(R_Z+I/12)
       \le \mathrm t\log H+
                \mathrm t(H^{-1}(R_Z+I/12))-n
       \le 2\nu\log\sigma+4n .
\]
The first inequality is the bounded determinant and scalar logarithm estimate of [C2860](Yin_C_A2860_v1.md#bounding-the-price-of-the-residual).
For the second, the trace product with \(R_Z\) is at most \(4n\), and that with \(I/12\) is at most \(n/12\).
Thus (2) for the residual cancels the leading kernel term.
It follows that the one-site entropy of the message can be bounded above by
\[
          n\log(\sigma\sqrt{2\pi e})+J_s^\circ(B)
                          +n\big(2+\tfrac12\log(2\pi e)\big)+2\epsilon .  \tag{3}
\]

### From (3) to the Bernoulli test

First replace \(B\) by a fixed positive integer power of \(B^*B\) so its omitted-zero logarithm is strictly below \(-n(3+\tfrac12\log(2\pi e))\).
The kernel is unchanged, and the original logarithm is multiplied by twice the power.
This choice preserves finite propagation and any finite tables.
Then take the finite discrete Gaussian inputs of [C2860](Yin_C_A2860_v1.md#strict-entropy-saving).
As \(\sigma\to\infty\) along that sequence, \(H(f_0)-\log(\sigma\sqrt{2\pi e})\to0\) and \(J_s^\circ\) tends to the chosen negative logarithm.
Take the scale sufficiently large and \(\epsilon\) small in (3).
This proves (1) with \(A\) the support of the \(n\)-tuple and \(H(\lambda)=n H(f_0)\).

The output partition together with the whole background generates by the decoding property.
Conditioning it on the background can only lower its entropy.
This gives the assertion about [relative Rokhlin entropy](../literature/pdf/Sew19--arxiv-v4.pdf#page=8).
For ergodic \(X\) the product action with the Bernoulli field is ergodic.
Indeed the component of a square integrable function orthogonal to the background is approximated by finite sums of products of a background function and a centered cylinder function of the independent field.
Such products have correlations tending to zero under translation outside finite sets, by disjoint windows.
An invariant vector therefore belongs to the background, where it is constant.

In the Bernoulli case the encoder and decoder read only finitely many environment bits at finitely many offsets.
Include a fixed finite set of bit positions covering these uses in the input alphabet at every group site.
Send those bits also in the output.
The whole needed bit environment is then available through finite windows, and its one-site entropy cost is at most its addition to the base entropy by independence.
All operations hold on every input in this finite product because the recovery uses finite tables and the product has full support.
We obtain a strictly cheaper finite code on the combined base.
On each countable overgroup run it on the right cosets with the same encoder and decoder.
The [finite Bernoulli formula of Seward](../audits/literature/Sew19/readme.md#finite-bernoulli-bases) bounds the supremum of finite Rokhlin entropies there by the same output cost, as in C2860.
This proves both sufficient conditions for \(\mathsf B(G)\).
Ordinary integral group-ring matrices have their regular singular laws as constant-coefficient matrices of this action by C2535.

## Current assessment

[Selected decision](#decision-reviewed-orbit-code)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-01T01:02 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A strict loss of one-site entropy over a given free action and, for Bernoulli environments, a finite code without a background and a sufficient condition for the measured determinant bound. |
| argument | [Argument](#argument) | Table approximation, conditional prediction and unconditional length bounds, covariant residuals, and sending the finite Bernoulli background. |
| dependency | [C2535](Yin_C_A2535_v1.md#decision-reviewed-bernoulli-tests) | Measured determinant conventions and reduction of a negative logarithm to finite labels and coefficient tables. |
| dependency | [C2859](Yin_C_A2859_v1.md#decision-reviewed-local-decoder) | Construction with rare marks and conditional cost tables. |
| dependency | [C2860](Yin_C_A2860_v1.md#decision-reviewed-negative-compression) | Integer prediction, the covariance comparison, kernel residual argument and the finite discrete Gaussian inputs. |
| dependency | [C1630](Yin_C_A1630_v1.md#decision-reviewed-support-ratio) | Random distance formula (2) in the injective case for a positive invertible covariant matrix. |
| dependency | [C1414](Yin_C_A1414_v1.md#decision-reviewed-random-past) | Trace and equivariance for jointly stationary fields. |
| dependency | [Sew19](../audits/literature/Sew19/readme.md#finite-bernoulli-bases) | Theorem 6.6 in the finite-base case for the last implication. |
| support | [Sew19, p. 8](../literature/pdf/Sew19--arxiv-v4.pdf#page=8) | Relative generating partition convention. |

### Decision reviewed-orbit-code

| Field | Value |
| --- | --- |
| date | 2027-01-01T01:07 |
| status | proved |
| reason | After fixing the environment, the rare marks give the same conditional predictions and the message lengths bound the unconditional cost. The random covariance calculation applies on the orbit relation. Finite Bernoulli tables allow the environment bits themselves to be transmitted. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A strict loss of one-site entropy over a given free action and, for Bernoulli environments, a finite code without a background and a sufficient condition for the measured determinant bound. |
| argument | [Argument](#argument) | Table approximation, conditional prediction and unconditional length bounds, covariant residuals, and sending the finite Bernoulli background. |
| dependency | [C2535](Yin_C_A2535_v1.md#decision-reviewed-bernoulli-tests) | Measured determinant conventions and reduction of a negative logarithm to finite labels and coefficient tables. |
| dependency | [C2859](Yin_C_A2859_v1.md#decision-reviewed-local-decoder) | Construction with rare marks and conditional cost tables. |
| dependency | [C2860](Yin_C_A2860_v1.md#decision-reviewed-negative-compression) | Integer prediction, the covariance comparison, kernel residual argument and the finite discrete Gaussian inputs. |
| dependency | [C1630](Yin_C_A1630_v1.md#decision-reviewed-support-ratio) | Random distance formula (2) in the injective case for a positive invertible covariant matrix. |
| dependency | [C1414](Yin_C_A1414_v1.md#decision-reviewed-random-past) | Trace and equivariance for jointly stationary fields. |
| dependency | [Sew19](../audits/literature/Sew19/readme.md#finite-bernoulli-bases) | Theorem 6.6 in the finite-base case for the last implication. |
| support | [Sew19, p. 8](../literature/pdf/Sew19--arxiv-v4.pdf#page=8) | Relative generating partition convention. |
| review | [R2851](../audits/reviews/Yin_R_A2851_v1.md#finding) | Independent review of the measured determinant implication, exact decoding, covariance and cancellation, and both uses of entropy. |
