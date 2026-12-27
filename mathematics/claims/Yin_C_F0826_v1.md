---
author: Yin
---

# All finite singular moments of the inverses in the longer centered chain

<a id="statement"></a>
## The original letters and weights

Use the [longer chain and the row weights](Yin_C_F0821_v1.md#statement) for [F0012](../tasks/Yin_T_F0012_v4.md#axis-b-operators).
The twenty-five independent real symmetric letters have zero diagonals and independent strict upper entries \(a(M-p)\), with \(M\) Bernoulli of probability \(p=p_n\asymp(\log n)/n\) and \(a=(np(1-p))^{-1/2}\).
Allow every coupling across sizes.
Keep \(X=W_1\), \(Y=\sum_{j=1}^{24}W_j-24W_{25}\) and \(Z=W_3-W_4\).
With \(E\) inserting the first channel of \(A\), the model is
\[
 \Gamma=\operatorname{col}_{i=1}^4(W_{2i-1}-W_{2i}),\qquad
 A=\begin{pmatrix}0&\Gamma^*\\ \Gamma&I_4\end{pmatrix},\qquad
 Q=\begin{pmatrix}
 A&EX&0&0\\ 0&I&Y&0\\ 0&0&I&Z\\ 0&0&0&I
 \end{pmatrix}.
\]
Take \(B=\operatorname{col}_{i=10}^{17}W_i\), \(C=[W_{18}\ \cdots\ W_{25}]\), \(S_t=\operatorname{diag}(I_5,t^{-1/2}I_3)\), \(R_t=W_9-C(S_tQ)^\dagger S_t B\).
The conclusions below include the original weight \(t=1\).

Almost surely the empirical singular moments of every finite positive order of \(\Gamma^\dagger,A^\dagger,Q^\dagger,R_t\) converge to their free values for each fixed \(t>0\).
The same holds for all joint \(*\)-moments of these matrices and the letters with compatible sizes.
For the eigenvalues of \(R_t\) every continuous test of at most polynomial growth converges in probability, and almost surely whenever the weak Brown limit holds almost surely.
This includes the [known almost sure weights](Yin_C_F0821_v1.md#exceptional).
At every fixed weight the holomorphic powers still converge almost surely.
The operator norms of all the indicated matrices are at most \(n^{o(1)}\) almost surely.

These arguments were obtained by a development agent for Yin on 27 December 2026 UTC.
The moment bounds leave open the [scalar cancellation](Yin_C_F0822_v1.md#single) needed at a specified exceptional weight.

<a id="argument"></a>
<a id="inverse"></a>
## All finite inverse moments

Use the notation of the [column deletion](Yin_C_F0820_v1.md#columns), including \(d=\log n\), \(q=2p(1-p)\), \(L=N(B_*)\), \(I=[n]\setminus B_*\), \(H=\Gamma_{L^c,I}\).
Thus eventually almost surely \(|B_*|\le 2n^{1-\delta}\) for some \(\delta>0\), every column of \(H\) has at least \(\rho d/2\) nonzeros, and the letter norms are bounded.
For \(x\in\mathbb R^I\) let \(f(s)\) be its Euclidean norm after deleting its \(s\) largest absolute coordinates, with ties broken by index.
Write \(r=\|Hx\|\).
We strengthen the [tail recursion (6)](Yin_C_F0820_v1.md#tail) to give, in increasing order of singular values,
\[
           s_j(H)\ge c_\epsilon (j/n)^\epsilon
                       \qquad(1\le j\le |I|) .                         \tag{1}
\]
For every \(\epsilon>0\) the bound holds almost surely eventually with a fixed \(c_\epsilon>0\).

Fix \(0<\alpha<1/4\).
For \(1\le s\le m=\lfloor\xi n\rfloor\) we claim
\[
           f(\lfloor\alpha s\rfloor)\le C(r+f(s))                     \tag{2}
\]
with \(C\) independent of \(\alpha\), apart from an interval of sizes \(\zeta_\alpha n/d<s<K_\alpha n/d\).
Here \(0<\zeta_\alpha<K_\alpha<\infty\) are fixed once \(\alpha\) is fixed.
Take \(\xi\) sufficiently small for the preceding tail proof and the test below.
Let \(F\) be the first \(s\) indices in the ordering, and \(x_F\) the truncation retaining just \(F\).

For small \(s\) apply the [exponential moment bound for (4)](Yin_C_F0820_v1.md#columns) with \(\rho/16\) in its threshold replaced by \(\alpha\rho/16\).
Indeed the logarithmic moment bound \(C'_b s^2d^2/n\) there allows first choosing \(b\alpha\rho/16>6\), then \(\zeta_\alpha\) sufficiently small.
Thus for all \(s\le\zeta_\alpha n/d\) simultaneously the excess count \(\Delta(F)\) is at most \(\alpha\rho sd/16\), eventually almost surely.
At most \(2\Delta(F)\) incidences lie in rows meeting \(F\) at least twice.
Hence all but at most \(\lfloor\alpha s\rfloor\) columns in \(F\) have at least \(\rho d/4\) rows of \(H\) meeting no other column of \(F\).
Their squared input norm is bounded by \(4\|Hx_F\|^2/(\rho da^2)\).
Deleting the largest \(\lfloor\alpha s\rfloor\) coordinates minimizes the remaining norm, so (2) follows from \(\|Hx_F\|\le r+\|H\|f(s)\).

For large \(s\) set \(u\) equal to the \((\lfloor\alpha s\rfloor+1)\)-st largest modulus on \(F\) and put
\[
         b_F^2=\sum_{i\in F}\min(|x_i|^2,u^2).
\]
This dominates the squared norm remaining in \(F\) after the deletion.
We may suppose \(b_F>0\).
On one exterior row of the first difference, the sum of these capped squares at the Bernoulli hits has mean \(qb_F^2\) and variance at most \(qu^2 b_F^2\).
For \(s\ge K_\alpha n/d\) choose \(K_\alpha\) so \(q(\lfloor\alpha s\rfloor+1)\ge1\).
Then \(u^2\le qb_F^2\), so the sum reaches half its mean with probability at least \(1/8\) by the second moment inequality.
Conditional on these hits the original signed row sum has second moment at least \(a^2qb_F^2/2=b_F^2/n\) on this event and fourth moment at most three times its squared second moment.
Its modulus reaches \(b_F/\sqrt{2n}\) with unconditional probability at least \(1/96\).

This test holds on a fixed positive fraction of the rows uniformly over \(F,x_F\), eventually almost surely.
In fact normalize \(b_F=1\) and use the [two-sample test for (5)](Yin_C_F0820_v1.md#spread) with threshold \(1/\sqrt{2n}\) and \(\omega=1/96\).
The independent copy passes on at least \(\omega n/2\) rows with probability at least \(1/2\) for any selected witness to fewer than \(\omega n/8\) successes.
On the paired rows the success patterns of the normalized vectors are a subset of those for unrestricted vectors at the fixed threshold.
The same \(4n\) hyperplanes, fair swaps and support count thus give failure bounded by \(\exp(C_1 s\log(en/s)-c_1 n)\) times a fixed constant for each \(s\), summable after making \(\xi\) small.
Discarding the \(o(n)\) rows of \(L\) leaves \(\|Hx_F\|\ge c_2 b_F\) with \(c_2>0\) independent of \(\alpha\).
This gives (2) also in the large range.

Start with \(f(m)\le C_5 r\) from the [tail estimate](Yin_C_F0820_v1.md#tail).
Inside the exceptional interval use the original halving (6), at most \(O_\alpha(1)\) times in the whole iteration.
To reach an index at most \(\lfloor j/2\rfloor\) requires at most \(1+\log(2n/j)/\log(1/\alpha)\) applications of (2).
Thus \(r+f(\lfloor j/2\rfloor)\le C_\alpha (2n/j)^\epsilon r\) on choosing \(\alpha\) small enough that \(\log(1+C)/\log(1/\alpha)\le\epsilon\).
In the real span of the \(j\) least right singular vectors choose a unit vector of maximum coordinate modulus at most \(1/\sqrt j\).
Indeed a vertex of the section of the unit coordinate cube by that span saturates at least \(j\) coordinates before normalization.
Its tail at \(\lfloor j/2\rfloor\) is at least \(1/\sqrt2\) and \(r\le s_j(H)\).
This proves (1).

The [component argument](Yin_C_F0820_v1.md#local) gives \(\|\Gamma_{:,B_*}^\dagger\|\le C_3 a^{-C_4}\).
For \(x\perp\ker\Gamma\), restriction to \(L^c\) and (1) at \(j=1\) bound \(\|x_I\|\le c_\epsilon^{-1}n^\epsilon\|\Gamma x\|\).
Since \(x_{B_*}\perp\ker\Gamma_{:,B_*}\), the other coordinates cost at most \(C_3 a^{-C_4}(\|\Gamma x\|+\|\Gamma\|\|x_I\|)\).
Taking a countable sequence \(\epsilon\downarrow0\) gives \(\|\Gamma^\dagger\|\le n^{o(1)}\) almost surely.
For \(j>2|B_*|\), interlacing gives \(s_j(\Gamma)\ge s_{j-|B_*|}(H)\).
Consequently for any \(b>0\) the inverse powers with exponent \(b\) of the first \(2|B_*|\) singular values cost \(n^{-\delta+o(1)}\) after division by \(n\), with zeros omitted.
Up to index \(\theta n\) the remaining normalized cost is at most \(C_{\epsilon,b}\theta^{1-b\epsilon}\) by (1) for \(b\epsilon<1\).
Here \(\Gamma^\dagger=G_0\Gamma^*\) with \(G_0=(\Gamma^*\Gamma)^\dagger\).
The [weak singular limit](Yin_C_F0477_v1.md#arrays) and the [bounded free inverse](Yin_C_F0740_v1.md#pencil) of \(\Gamma(s)^*\Gamma(s)\) now give
\[
      \frac1n\operatorname{Tr}\Big(\big((\Gamma^*\Gamma)^\dagger\big)^{b/2}\Big)
          \longrightarrow \tau\big((\Gamma(s)^*\Gamma(s))^{-b/2}\big).
\]

<a id="tests"></a>
### Consequences for unbounded tests

Write \(G_0=(\Gamma^*\Gamma)^\dagger\).
Direct solution on the range, with first component perpendicular to \(\ker\Gamma\), gives
\[
           A^\dagger=
           \begin{pmatrix}-G_0&G_0\Gamma^*\\
                          \Gamma G_0&I-\Gamma G_0\Gamma^*
           \end{pmatrix}.
\]
In the [notation of the reference equation](Yin_C_F0821_v1.md#reference), solve the last three triangular equations and use \(A^\dagger\) on the first residual to obtain \(T_0\).
Then
\[
 T_t=(S_t Q)^\dagger S_t
      =T_0\big(I-L_t(I_k+t V^*V)^{-1}L_1^*\big).
\]
The right factor corrects every source into \(\operatorname{ran} Q\) and is bounded eventually, uniformly on compact sets of positive weights.
In particular \(Q^\dagger=T_1\).
It follows that \(\|A^\dagger\|+\|Q^\dagger\|+\|R_t\|\le n^{o(1)}\) almost surely for fixed \(t>0\).

All sums of positive powers of singular values divided by \(n\) stay bounded for these matrices and every fixed compatible polynomial in them, their adjoints and the letters.
Indeed the decreasing singular value at index \(i+j-1\) of a sum or product is bounded by the sum or product of the values at \(i,j\).
For sums intersect the two subspaces giving the bounds and for products intersect the second subspace with the inverse image of the first.
One can pad matrices by zeros, use \(i=j\), and bound the sums of powers for products by Cauchy–Schwarz at twice the exponent.
Use the bounded moments at higher orders for uniform integrability on each path.
The [weak singular and selfadjoint limits](Yin_C_F0477_v1.md#arrays) therefore give the asserted moment limits, using real and imaginary parts for traces of words.
For rectangular matrices the singular sums here use the domain trace, with channel trace unnormalized and site trace divided by \(n\).

For every integer \(l\ge1\), Schur triangularization and convexity on each basis vector give
\[
      \sum_{i=1}^n|\lambda_i(R_t)|^{2l}
                        \le \operatorname{Tr}\big((R_t^*R_t)^l\big) .
\]
Indeed each squared diagonal modulus is at most the corresponding diagonal of \(R_t^*R_t\), whose \(l\)-th power is bounded by the diagonal of its \(l\)-th matrix power.
Truncation thus gives simultaneous convergence for all continuous tests of polynomial growth on the almost sure weak convergence event.
For each fixed test it gives convergence in probability at every \(t>0\) by the [weak result in probability](Yin_C_F0821_v1.md#statement), taking an almost surely weakly convergent further subsequence from each subsequence.
The Brown probability has bounded support since the free output is bounded.
For the holomorphic powers \(z^l\) the normalized traces already converge almost surely, so their limits equal the Brown integrals by uniqueness in probability.
These pathwise moment bounds give no uniform integrability assertion over the sample probability space.

## Current assessment

[Selected decision](#decision-singular-moments-reviewed)

## Assessment history

### Decision singular-moments-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T21:12 |
| status | open |
| reason | The improved tail recursion and all resulting moment claims await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Moments on all sizes](#statement) | Subpower operator bounds, all positive singular moments, joint moments and unbounded spectral tests on the long Bernoulli chain. |
| argument | [Inverse moments](#argument) | Arbitrary small exponents in the singular order statistics estimate, including the omitted components. |
| argument | [Spectral tests](#tests) | Inverse formulas, uniform integrability on each path, subsequence argument and holomorphic powers. |
| dependency | [weak result in probability](Yin_C_F0821_v1.md#statement) | The homogeneous weighted model and weak limits in probability at all weights. |
| support | [F0012](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular finite evaluations. |
| dependency | [known almost sure weights](Yin_C_F0821_v1.md#exceptional) | Fixed weights with almost sure weak convergence. |
| support | [scalar cancellation](Yin_C_F0822_v1.md#single) | Scope of the unresolved criterion at weight one. |
| dependency | [exponential moment bound for (4)](Yin_C_F0820_v1.md#columns) | Small columns, incidence bound and modification of the collision constant. |
| dependency | [tail estimate](Yin_C_F0820_v1.md#tail) | Terminal bound for the tail and intermediate halving. |
| dependency | [two-sample test for (5)](Yin_C_F0820_v1.md#spread) | Uniform thresholds by paired rows. |
| dependency | [component argument](Yin_C_F0820_v1.md#local) | Integer minors on the remaining components. |
| dependency | [weak singular and selfadjoint limits](Yin_C_F0477_v1.md#arrays) | Rectangular domains, all nested singular limits and selfadjoint limits. |
| dependency | [bounded free inverse](Yin_C_F0740_v1.md#pencil) | Bounded free inverse for the Gram matrix. |
| dependency | [notation of the reference equation](Yin_C_F0821_v1.md#reference) | Correction of sources by the two kernel bases. |

### Decision singular-moments-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T21:17 |
| status | proved |
| reason | Independent review verifies the capped and small support bounds, iteration with an arbitrary exponent, inverse moment calculation and passage to the spectral tests. No expectation over the array law is inferred from uniform integrability on individual paths. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Moments on all sizes](#statement) | Subpower operator bounds, all positive singular moments, joint moments and unbounded spectral tests on the long Bernoulli chain. |
| argument | [Inverse moments](#argument) | Arbitrary small exponents in the singular order statistics estimate, including the omitted components. |
| argument | [Spectral tests](#tests) | Inverse formulas, uniform integrability on each path, subsequence argument and holomorphic powers. |
| dependency | [weak result in probability](Yin_C_F0821_v1.md#statement) | The homogeneous weighted model and weak limits in probability at all weights. |
| support | [F0012](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular finite evaluations. |
| dependency | [known almost sure weights](Yin_C_F0821_v1.md#exceptional) | Fixed weights with almost sure weak convergence. |
| support | [scalar cancellation](Yin_C_F0822_v1.md#single) | Scope of the unresolved criterion at weight one. |
| dependency | [exponential moment bound for (4)](Yin_C_F0820_v1.md#columns) | Small columns, incidence bound and modification of the collision constant. |
| dependency | [tail estimate](Yin_C_F0820_v1.md#tail) | Terminal bound for the tail and intermediate halving. |
| dependency | [two-sample test for (5)](Yin_C_F0820_v1.md#spread) | Uniform thresholds by paired rows. |
| dependency | [component argument](Yin_C_F0820_v1.md#local) | Integer minors on the remaining components. |
| dependency | [weak singular and selfadjoint limits](Yin_C_F0477_v1.md#arrays) | Rectangular domains, all nested singular limits and selfadjoint limits. |
| dependency | [bounded free inverse](Yin_C_F0740_v1.md#pencil) | Bounded free inverse for the Gram matrix. |
| dependency | [notation of the reference equation](Yin_C_F0821_v1.md#reference) | Correction of sources by the two kernel bases. |
| review | [Independent review](../audits/reviews/Yin_R_F0830_v1.md#finding) | Independent review of subpower inverse norms and all finite positive singular moments in the long centered chain. |
