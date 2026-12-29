---
author: Yin
---

# Sharp logarithmic loss for products free over a common algebra

On 29 December 2026 UTC I continued [S49](../strategies/Yin_S_A0049.md#route) for Yin on the torsion-free part of [A0006](../tasks/Yin_T_A0006_v2.md#contract).
How much can the leading logarithms increase if we replace free factors by another coupling with the same individual laws?
One change of metric between consecutive factors gives an upper bound for every coupling.
For the free product the loss from that bound is at most a binary entropy per interface, with sharp constant.
The metric can vary in an arbitrary tracial von Neumann algebra.

The proof uses [C1816 (3)](Yin_C_A1816_v1.md#statement) for a regularized determinant.
To avoid a second error when removing the regularization, we first choose a projection on just one side of the product.
The choice works simultaneously for every metric.
For the scalar case compare the [smoothing estimates of C1821](Yin_C_A1821_v1.md#statement).

## Statement

### Leading logarithms and metrics

Let the von Neumann algebra \(\mathcal M\) have a faithful normal finite trace \(\mathrm t\) of mass \(d>0\).
Let \(\mathcal B\) be a unital von Neumann subalgebra and \(X_1,\ldots,X_n\) bounded operators in von Neumann subalgebras containing \(\mathcal B\), free over \(\mathcal B\) for the trace-preserving expectation.
Use the decreasing singular function \(\mu_X\) and put
\[
 F_s(X)=\int_0^s\log\mu_X(v)\,dv,\qquad
 r(X)=\mathrm t(1_{(0,\infty)}(|X|)),\qquad 0\le s\le d .
\]
Thus \(F_0=0\), \(F_s=-\infty\) for \(s>r(X)\), and \(F_{r(X)}(X)=\mathcal P(X)\) omits zero.
Write \(h(t)=-t\log t-(1-t)\log(1-t)\), with \(0\log0=0\), and put \(b_d(s)=d\,h(s/d)/2\).
Use \(H>0\) for a positive boundedly invertible element.

For \(n\ge1\) set \(T=X_1\cdots X_n\) and
\[
  \Phi_s=\inf_{\substack{H_1,\ldots,H_{n-1}>0\\ H_i\in\mathcal B}}
       \sum_{i=1}^n F_s(H_{i-1}^{-1/2}X_i H_i^{1/2}),
             \qquad H_0=H_n=1 .
\]
Then
\[
       \boxed{\quad \Phi_s-(n-1)b_d(s)\ \le\ F_s(T)\ \le\ \Phi_s .\quad}        \tag{1}
\]
The upper bound holds for every tracial coupling preserving the joint star moments of each factor separately with \(\mathcal B\).
Both bounds are sharp for each \(d,s,n\).
In particular, at every \(s\), the largest possible improvement over the free product is \((n-1)b_d(s)\) when the individual laws and base can vary and the comparison is made at fixed laws and base.
An infinite negative value for the free product forces the same value for every coupling.

For \(n=2,\ R=X_1,\ C=X_2\), we have the following simultaneous choice.
One may extend the first algebra trace preservingly and take in it a projection \(p\) of trace \(s\) such that
\[
 \Phi_s=
     \inf_{H>0,\ H\in\mathcal B}
         \{F_s(p R H^{1/2})+F_s(H^{-1/2}C)\}.                       \tag{2}
\]
The two algebras can still be taken free over the given base in the extension.
Then \(F_s(pRC)\) satisfies the same bounds (1).

### Ranks and group coefficients

For projections \(e_i\in\mathcal B\) with \(e_0=0,\ e_n=1\), one has
\[
        r(T)=\min_{e_1,\ldots,e_{n-1}}
                 \sum_{i=1}^n r((1-e_{i-1})X_i e_i).                \tag{3}
\]
This rank is maximal over all the couplings above.
For two rectangular matrices \(R,C\) with compatible inner size \(m\), all the product and metric comparisons and the rank formula apply if \(R^*R,CC^*\) are free over a common base in that middle matrix algebra.
Use the trace summed on the \(m\) coordinates and \(d\) its mass.
In the comparison couplings preserve the two Gram laws separately with the base.
One may use a projection as in (2) for the positive representatives \(|R|,|C^*|\).

In particular for rectangular bounded group operators over one group \(G\), insert one free group letter \(u\) between \(R\) and \(C\), repeated on all \(m\) coordinates, in \(G*\mathbb Z\).
Take the numerical matrix algebra as base.
Then
\[
 r(RuC)=\min_{D\le\mathbb C^m}\{r(RP_D)+r(P_{D^\perp}C)\},\qquad
 F_s(RvC)\le F_s(RuC)+b_m(s)                                       \tag{4}
\]
for every scalar unitary \(v\) in any trace-preserving tracial extension.
For the rank comparison with a repeated lamp in small widths see [C2470](Yin_C_A2470_v1.md#intersection-and-product-formulas).
The free letter works also for groups with torsion.
For a torsion-free group both that free product and the regular wreath product used there remain torsion-free.

## Argument

### Metric paths

For bounded operators the [product inequality of Fack and Kosaki, Theorem 4.2(ii), p. 286](../literature/pdf/FK86.pdf#page=19), gives
\(F_s(YZ)\le F_s(Y)+F_s(Z)\), including the value \(-\infty\), as in [C565 (8)](Yin_C_A0565_v1.md#singular-values-and-brown-projections).
Bounded operators in a finite trace satisfy their condition (5).
Compression or multiplication on either side by a contraction cannot increase any singular value.
The upper bound in (1) follows immediately, since the metric factors cancel and each summand depends only on the indicated individual law.

We prove (2).
It suffices to treat \(s>0\) with \(\Phi_s\) finite.
Allow projections \(p\) of trace \(s\) in finite tracial extensions of the first factor algebra \(\mathcal A\), and set
\[
  f_p(H)= F_s(p R H^{1/2})
        =\tfrac12\mathrm t_p\log(p R H R^* p),\qquad
  g(H)=F_s(H^{-1/2}C).
\]
Here \(\mathrm t_p\) is the original trace restricted to the corner, and its logarithm counts zero at \(-\infty\).
For a fixed \(H\), the maximum of \(f_p(H)\) is \(F_s(R H^{1/2})\).
Use the top spectral projection of \(R H R^*\), splitting a level if necessary by tensoring the first algebra with an independent diffuse probability space.
This is the same splitting device as in [Fack and Kosaki, p. 286](../literature/pdf/FK86.pdf#page=19).
The reverse bound is compression.
All \(g(H)\) and these maxima are finite since \(\Phi_s\) is finite.
For any \(p\) with \(f_p\) finite at one metric it is finite at every metric by comparison in positive order.

Each such \(f_p\) and also \(g\) is convex along the paths
\[
        H(t)=H_0^{1/2}
          (H_0^{-1/2}H_1H_0^{-1/2})^t H_0^{1/2},
                     \qquad 0\le t\le1.                              \tag{5}
\]
Indeed inversion carries this path to the corresponding path of the inverses.
For a corner expression along (5) let \(A(t)=Y e^{tZ}Y^*\) with \(Z\) bounded selfadjoint.
For \(\epsilon>0\) write \(D=(A+\epsilon I)^{-1}\) and \(V=Y e^{tZ/2}\).
The second derivative of \(\mathrm t\log(A+\epsilon I)\) is
\[
   \mathrm t(D A''-D A' D A')
     =\mathrm t(D V Z(1-V^* D V) Z V^*)\ge0 .
\]
Use cyclic differentiation, justified by polynomial approximation of the logarithm and its first derivative on a compact positive interval, and \(V^*DV\le1\).
Let \(\epsilon\downarrow0\).
For \(g\), use the same argument with the inverse path and take the supremum over compressions of \(C^*H^{-1}C\) to trace \(s\), allowing extensions of the second factor.

### A projection valid at every metric

For any finite list \(H_1,\ldots,H_k\) of metrics and weights \(\lambda_i\ge0,\ \sum_i\lambda_i=1\), one metric \(K\) has
\[
      f_p(K)+g(K)\ \le\ \sum_i\lambda_i(f_p(H_i)+g(H_i))
\]
simultaneously for all the finite \(f_p\).
Combine the points in order using (5) with the relative weight of the last point at each step, skipping zero weights.
Choosing \(p\) maximizing at \(K\) proves
\[
      \sup_p\sum_i\lambda_i(f_p(H_i)+g(H_i))\ \ge\ \Phi_s .
\]
The finite vectors of these \(k\) values form a convex set.
For mixtures use the direct sum of two extensions with weighted trace, embed \(\mathcal A\) diagonally and take the direct sum of the projections.
Each has trace \(s\) before mixing, so the corner logarithms mix linearly.
For any \(\delta>0\) some vector has all coordinates above \(\Phi_s-\delta\).
Otherwise separation from that open upper orthant yields a nonzero separating normal with nonnegative coordinates and, after normalization, contradicts the preceding inequality.

For clarity, the possible joint tracial laws of \(\mathcal A\) and one projection of trace \(s\) form a compact space for convergence of all star moments.
Each word ranges in a compact disk bounded using the given norms and the trace mass.
For a limit in the product of those disks, use the limiting trace on polynomials to form the Hilbert completion modulo vectors of length zero.
Left and right multiplication by each generator are bounded with the same norm bounds by passing the squared norm inequalities to the limit.
The two actions commute.
The vector represented by the identity, of squared norm \(d\), is cyclic on each side, hence separating for the left von Neumann algebra.
Its vector functional there is normal, faithful and tracial, the trace identity extending by separate weak continuity from polynomials.
This realizes the limiting projection and a trace-preserving normal copy of \(\mathcal A\), by the [tracial Hilbert space argument in C1299](Yin_C_A1299_v1.md#free-amalgamation-and-subalgebras).
The product compactness argument uses no countability assumption.

At each \(H\), \(f_p(H)\) is upper semicontinuous in this law.
It is the infimum of the regularizations with \(\epsilon p\) added on the corner, continuous by polynomial approximation.
Thus the closed conditions \(f_p(H)+g(H)\ge\Phi_s-\delta\) for all \(H,\delta>0\) have a common solution by the finite list argument.
This proves (2).
When \(\Phi_s=-\infty\) any such \(p\) works by compression, and \(p=0\) works at \(s=0\).

Form the [tracial free product over the base as in C1299](Yin_C_A1299_v1.md#free-amalgamation-and-subalgebras) of this extended algebra with the second factor.
The trace-preserving expectations agree on the original first factor, since the base stays fixed.
Thus the original joint law is preserved by expansion of centered words.
This uses [GY19, Appendix A](../audits/literature/GY19/readme.md#the-two-factors-and-the-common-algebra) at the scope stated in C1299.

### Removing the regularization

Write
\[
  m(A)=\sup_{G>0,\ G\in\mathcal B}
     \left\{\mathrm t\log(I+G^{1/2}A G^{1/2})
                      -\tfrac12\mathrm t\log(I+G^2)\right\},\qquad A\ge0 .
\]
For \(v>0\) the trial \(G=vI\) gives
\[
       m(A)\ge 2 F_s(A^{1/2})+s\log v-\tfrac d2\log(1+v^2).
\]
Indeed use the first \(s\) units of the nonnegative logarithm and drop the identity there.
The supremum of the last two terms is \(-b_d(s)\), using \(v^2=s/(d-s)\) or a limit at the endpoints.

Let \(Z=pRC\).
Apply [C1816 (3)](Yin_C_A1816_v1.md#statement) to the positive elements \(e^{2t}R^*pR,\ CC^*\) of the two free algebras and use \(H\) for the inverse of its outer trial.
Interchanging the two Gram products preserves the nonzero singular data, so
\[
 \begin{split}
 \mathrm t\log(I+e^{2t}Z^*Z)
   &=\inf_H \big\{m(e^{2t}H^{1/2}R^*pR H^{1/2})
                       +m(H^{-1/2}CC^*H^{-1/2})\big\}\\
   &\ge 2s t+2\Phi_s-2 b_d(s)
 \end{split}
\]
by (2).
As \(r(Z)\le s\), subtracting \(2st\) on the left gives the integral of
\(\log(e^{-2t}+\mu_Z^2)\) on \((0,s)\).
Letting \(t\to\infty\) gives \(2F_s(Z)\) by monotone convergence from above.
Compression gives \(F_s(Z)\le F_s(RC)\).
This proves (1) for two factors.

For more factors apply the two-factor bound to the first factor and the remaining product.
For every trial at this interface the remaining product has first factor \(H_1^{-1/2}X_2\) in the second algebra and unchanged subsequent factors.
Applying the induction hypothesis there and taking the infimum over all trials gives the stated total loss.
The grouped algebras are free over the base by expansion of centered words.
Indeed the centered polynomials of the remaining factors are sums of nonempty reduced words with base coefficients, and alternating these with centered first factors keeps words reduced.
The statement extends to the generated von Neumann algebras by normality in one argument at a time.

### Sharpness

For equality at the upper end one can take identities.
For the lower end take scalar base and free projections \(p_1,\ldots,p_n\) each of trace \(s\).
The metric scalars cancel, giving \(\Phi_s=0\).
For a free pair the product has rank \(s\) and logarithm \(-b_d(s)\) by [C691 (1)–(3)](Yin_C_A0691_v1.md#projections).
Indeed one may realize the second projection as a free Haar conjugate of the first by using the scalar free product with a Haar unitary.
Alternating centered words then have zero trace by reduction.
All joint moments of this pair therefore agree with those of the given pair, and multiplying the product on the right by the unitary gives the compression in C691.
The normalized formula there is rescaled by \(d\).
Now the product is the composition of the \(n-1\) successive pair maps, each an affiliated isomorphism between the indicated supports with integrable logarithms.
The internal projections square to themselves, so the logarithms add by [multiplicativity between supports](Yin_C_A2452_v1.md#changing-a-logarithm-by-composition).
That argument uses only finite tracial corners and [HS07, Propositions 2.5–2.6](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms).
The endpoint cases follow directly.
Using one projection for all the factors instead gives zero logarithm at \(s\) with the same individual laws, proving sharpness also for the gain from changing the coupling.

### Rank calculation

For two factors take \(a\) the kernel projection of \(R\), \(b\) the final support of \(C\), \(k=a\wedge b\) and \(e\in\mathcal B\) the support of the expectation of \(k\).
Then \(k\le e\) by faithfulness.
The rank of \(RC\) is \(r(C)-\mathrm t(k)\), by taking the closed image under \(R\) of the dense range of \(C\) in \(b\).
For \(e\ne0\) the projections \(a\wedge e,b\wedge e\) in the \(e\) corner are free over \(e\mathcal B e\).
Indeed their respective corner algebras are free there since centering agrees with the original expectation on this corner.
Their meet \(k\) has expectation of full support \(e\).
Thus the [full expected support formula of C7 v13 (3)](Yin_C_A0007_v13.md#free-vertex-projections-with-a-common-kernel-of-full-expected-support) gives
\[
           \mathrm t(a\wedge e)+\mathrm t(b\wedge e)
                            =\mathrm t(e)+\mathrm t(k).
\]
The same equality holds at \(e=0\).
Consequently
\[
      r(Re)+r((1-e)C)
        =\mathrm t(e)-\mathrm t(a\wedge e)
                 +r(C)-\mathrm t(b\wedge e)=r(RC).
\]
Every other cut gives an upper bound by splitting the middle identity, also in any coupling.
Induction as for (1) proves (3), with minima attained first at the initial interface and then on the remaining product with first factor \((1-e_1)X_2\).

### Rectangles and the free letter

Polar decomposition identifies all nonzero singular data of \(RC\) with those of \(|R||C^*|\).
The same replacement preserves the individual metric terms and the two cut ranks.
This gives the assertion for rectangular operators.
If one outer dimension is smaller than the middle trace, pad the singular functions by zeros.

For the free letter the algebras of the original group and its conjugate by \(u\) are free for the canonical trace by the free product normal form.
Check first on centered finite sums and extend by normality.
Their matrix algebras are free over the numerical matrices by expanding each entry of a centered alternating product.
Apply the rectangular assertion to \(Ru,C\) with the conjugated first Gram operator.
Conjugation by any scalar unitary preserves all moments of that first Gram operator with numerical matrices.
This proves (4).
Torsion-freeness follows for the free product by cyclic reduction and for the wreath product by projection to the acting group with torsion-free kernel.

## Current assessment

[Selected decision](#decision-reviewed-free-products)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T22:36 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Sharp loss for all leading integrals, a single output compression, ranks and repeated free letters. |
| argument | [Argument](#argument) | Convexity, simultaneous metric tests, regularization, extremizers and cuts. |
| dependency | [C565](Yin_C_A0565_v1.md#singular-values-and-brown-projections) | The product and compression inequalities at (8). |
| dependency | [Fack and Kosaki](../literature/pdf/FK86.pdf#page=19) | Theorem 4.2(ii) and diffuse extension on p. 286 for bounded inputs. |
| dependency | [C1299](Yin_C_A1299_v1.md#free-amalgamation-and-subalgebras) | Normal realization from moments, tracial free product and preservation of the old joint law. |
| dependency | [GY19](../audits/literature/GY19/readme.md#the-two-factors-and-the-common-algebra) | Appendix A at the scope used by C1299, including arbitrary base algebras. |
| dependency | [C1816](Yin_C_A1816_v1.md#decision-reviewed-general-base) | Formulas (1) and (3) for the trace logarithm of the regularized product. |
| dependency | [C691](Yin_C_A0691_v1.md#projections) | Formulas (1)–(3) for two free projections of the same trace. |
| dependency | [C2452](Yin_C_A2452_v1.md#changing-a-logarithm-by-composition) | Additivity on matching supports with finite logarithms. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Propositions 2.5–2.6 in the finite corners. |
| dependency | [C7 v13](Yin_C_A0007_v13.md#free-vertex-projections-with-a-common-kernel-of-full-expected-support) | Formula (3) in the corner of the expectation support. |
| support | [C1821](Yin_C_A1821_v1.md#statement) | Smoothing estimates for the scalar free product. |
| support | [C2470](Yin_C_A2470_v1.md#decision-reviewed-one-phase) | Comparison with the repeated lamp. |

### Decision reviewed-free-products

| Field | Value |
| --- | --- |
| date | 2026-12-29T22:40 |
| status | proved |
| reason | The projection selected by metric convexity works before regularization is removed. R2443 confirms the entropy bound, sharpness and rank formulas after the statement made freeness of von Neumann subalgebras explicit. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Sharp loss for all leading integrals, a single output compression, ranks and repeated free letters. |
| argument | [Argument](#argument) | Convexity, simultaneous metric tests, regularization, extremizers and cuts. |
| dependency | [C565](Yin_C_A0565_v1.md#singular-values-and-brown-projections) | The product and compression inequalities at (8). |
| dependency | [Fack and Kosaki](../literature/pdf/FK86.pdf#page=19) | Theorem 4.2(ii) and diffuse extension on p. 286 for bounded inputs. |
| dependency | [C1299](Yin_C_A1299_v1.md#free-amalgamation-and-subalgebras) | Normal realization from moments, tracial free product and preservation of the old joint law. |
| dependency | [GY19](../audits/literature/GY19/readme.md#the-two-factors-and-the-common-algebra) | Appendix A at the scope used by C1299, including arbitrary base algebras. |
| dependency | [C1816](Yin_C_A1816_v1.md#decision-reviewed-general-base) | Formulas (1) and (3) for the trace logarithm of the regularized product. |
| dependency | [C691](Yin_C_A0691_v1.md#projections) | Formulas (1)–(3) for two free projections of the same trace. |
| dependency | [C2452](Yin_C_A2452_v1.md#changing-a-logarithm-by-composition) | Additivity on matching supports with finite logarithms. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Propositions 2.5–2.6 in the finite corners. |
| dependency | [C7 v13](Yin_C_A0007_v13.md#free-vertex-projections-with-a-common-kernel-of-full-expected-support) | Formula (3) in the corner of the expectation support. |
| support | [C1821](Yin_C_A1821_v1.md#statement) | Smoothing estimates for the scalar free product. |
| support | [C2470](Yin_C_A2470_v1.md#decision-reviewed-one-phase) | Comparison with the repeated lamp. |
| review | [R2443](../audits/reviews/Yin_R_A2443_v1.md#finding) | Independent review of the complete argument, its stated inputs and the clarified algebra convention, with a counterexample to the weaker purely algebraic reading. |
