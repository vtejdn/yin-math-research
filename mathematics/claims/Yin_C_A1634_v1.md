---
author: Yin
---
# A quantitative equality test for the entropy bound with independent priorities

For any competing stationary sample the gap in the determinantal entropy bound controls the probabilities of including prescribed finite sets.
The estimate is uniform over the sites and the underlying group.
In particular, under independent uniform priorities equality characterizes the conditional determinantal law even for kernels that are projections.

I developed this result on 24 December 2026 UTC for Yin under torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
It uses [the conditional calculation in C1631](Yin_C_A1631_v1.md#computing-the-summed-cost).
A rare early appearance of a tested set makes its external past a sparse set of sites.
Conditioning a strictly positive pattern matrix on that past costs little in trace rank, uniformly in how close the kernel comes to the ends of its allowed spectral interval.

## Statement

Use the [setup of C1631](Yin_C_A1631_v1.md#law-order-and-pattern-matrix) on \(n\) types and a countable group, with background information \(\mathcal A\) given by a translation stable sigma field containing the positive contraction \(K\).
Let \(S\) be any jointly stationary sample with indicator projection \(E\).
Adjoin independent uniform priorities on \((0,1)\), independent of all the original data, and order by increasing priorities.
Use the background and the priorities as the conditioning information \(\mathcal B\) in C1631.
Thus the entropy \(h\) also uses the actual past bits at each site.
Use the same convention for the full logarithm \(\ell=\mathrm t\log|\cdot|\).
Put
\[
        Z=KE+(I-K)(I-E),\qquad \Delta=-\ell(Z)-h\in[0,\infty].
\]
Here \(I\) denotes the identity operator.

For \(k\ge1\) and every fixed set \(F\) of at most \(k\) sites,
\[
 \boxed{\quad
   \mathbb E\left|\mathbb P(F\subseteq S\mid\mathcal A)
                      -\det K[F,F]\right|
            \le C_{n,k}\min\{1,\Delta^{1/(2k+2)}\}.\quad}            \tag{1}
\]
A finite computable constant depending only on the indicated numbers suffices.
In particular \(\Delta=0\) holds exactly for the conditional determinantal law given \(\mathcal A\).
No quantitative invertibility hypothesis on \(Z\) or spectral separation assumption on \(K\) is used.

## Argument

### Conditional kernels and a rank estimate

Fix \(0<r<1\), put \(L=(1-r)I/2+rK\), and first fix a subset \(D\) of sites and a pattern of bits there.
Use \(J\) for the diagonal projection on \(D\), \(N\) for the diagonal projection on its prescribed zeros, \(J'=I-J\).
For a finite subset of the remaining sites the determinantal conditional probabilities from \(L\) after the observations on \(D\) use the kernel
\[
             L'=J' L J'-J' L J (J L J-N)^{-1} J L J'                 \tag{2}
\]
extended by zero on \(D\), with the inverse in \(J\).
For infinite \(D\) we mean the limits of predictions from finite subsets, including on observations of probability zero for the reference law.

Indeed for finite \(D\) use the pattern determinant of [C1631](Yin_C_A1631_v1.md#finite-probabilities), taking columns of \(L\) at ones and of \(I-L\) at zeros.
Negate each prescribed zero column before taking the ratio of determinants for including further sites.
The signs cancel.
Eliminating \(J L J-N\) gives the inclusion formula with kernel (2).
It is a positive contraction since it is selfadjoint and all finite principal minors of it and of its complement are nonnegative, the latter by inclusion-exclusion.
For example nonnegative principal minors imply positivity on any finite set by expanding the determinant after adding a positive scalar multiple of the identity, which excludes negative eigenvalues.

Multiplication on the right by the prescribed signs gives on \(J\) the compression of the pattern matrix, of the form one half the identity plus a term of norm at most \(r/2\).
Consequently the inverse exists for any \(D\).
Along a finite exhaustion it converges strongly when extended by zero, by the geometric series after the sign change.
Thus (2) is still a positive contraction and gives the limiting finite probabilities.
In particular after a further finite list of inclusions, the probability of one additional inclusion from the limiting predictor is the corresponding ratio of principal minors of \(L'\).
For clarity, these denominators are positive by successive application of the lower bound \((1-r)/2\) of [C1631](Yin_C_A1631_v1.md#a-conditional-probability-with-strictly-positive-regularization) on all finite pasts and passage to the limit.

Now take \(D\) an independent Bernoulli set of density \(t\), and use the actual bits in \(S\) on \(D\) for the observation.
For this covariant construction
\[
           \mathrm t(|L'-L|)\le r_{\rm tr}(L'-L)\le 3nt,
\]
where \(r_{\rm tr}\) denotes the trace of the range projection.
Indeed the difference is a contraction in norm since both operators are positive contractions.
Deleting rows and columns costs at most twice \(\mathrm t(J)\), and the correction in (2) factors through \(J\).
Each entry of \(L'-L\) therefore has expected absolute value at most \(3nt\).
To see this apply Cauchy–Schwarz to the form of its absolute value with its spectral sign and use stationarity to bound the expected diagonal of the absolute value at every site by the summed root trace.

Condition on \(D\) missing the set \(F\), where \(|F|\le k\).
This gives an external Bernoulli set on the complement, independent of \(S\) and the background.
For \(0\le t\le1/(2k)\) every expected entry bound increases by a factor at most two, by the probability of missing \(F\).
Consequently, for any \(B\subseteq F\),
\[
           \mathbb E|\det L'[B,B]-\det L[B,B]|
                         \le 6 n k^2 t.                             \tag{3}
\]
Indeed in the column telescoping formula for the determinant each unchanged column has Euclidean norm at most one.
Orthogonalization bounds every difference term by the norm of the changed column, at most its absolute column sum.

### A last site among the early sites

Write \(p_x\) for the conditional probability of a one at \(x\) under the actual law, and \(q_x\) for the predictor using \(L\) on that same observed past.
Let \(Z_r=L E+(I-L)(I-E)\), \(\Delta_r=-\ell(Z_r)-h\).
By [C1631 (4)](Yin_C_A1631_v1.md#computing-the-summed-cost), at any site
\[
                       \mathbb E(p_x-q_x)^2\le\Delta_r/2.
\]
This is the Bernoulli case of [Pinsker's inequality](../audits/literature/Can22/readme.md#yin) applied to the predictive probabilities.
Indeed at fixed \(q\) in the open unit interval the binary relative entropy as a function of \(p\) has value and derivative zero at \(q\) and second derivative at least four, with endpoint bounds by continuity.
Use stationarity for a nonroot site.

Set \(p(B)=\mathbb P(B\subseteq S\mid\mathcal A)\), \(d(B)=\det L[B,B]\) and
\[
             e_j=\sup_{|B|\le j}\mathbb E|p(B)-d(B)|.
\]
Thus \(e_0=0\).
For \(1\le j\le k\) take \(|F|=j\), choose \(x\in F\) and put \(B=F\setminus\{x\}\).
Fix \(0<\gamma\le 1/(2k)\).
Let \(U\) be the event that the priorities on \(F\) are all below \(\gamma\) with \(x\) last among them, of probability \(\gamma^j/j\).
Denote expectation under this conditioning by \(\mathbb E_U\).
The conditioning does not change the joint law of \(K,S\) and the background.
Since on \(U\) the event \(B\subseteq S\) is known in the past at \(x\),
\[
     p(F)=\mathbb E_U[\mathbf1_{\{B\subseteq S\}}p_x\mid\mathcal A].
\]
Replacing \(p_x\) by \(q_x\) costs at most \(\sqrt{k\Delta_r/(2\gamma^k)}\) in mean absolute value by the preceding square bound.

On \(U\) with the priority at \(x\) fixed at \(t\), the past outside \(F\) is just the independent external Bernoulli set in (3).
Use \(d'(A)=\det L'[A,A]\) for observations on this external set, \(A\subseteq F\).
Thus (3) after integration in \(t\le\gamma\) applies with upper bound \(6nk^2\gamma\).
On \(B\subseteq S\) the predictor satisfies
\[
             d'(B)q_x=d'(F)
\]
by (2), eliminating the external sites first.
Compare with the number \(q_0=d(F)/d(B)\in[0,1]\), a function of the background.
On this same event,
\[
              d(B)|q_x-q_0|
                       \le |d'(B)-d(B)|+|d'(F)-d(F)|.
\]
For \(d(B)>\sqrt\gamma\) this bounds the contribution to
\(\mathbb E_U[\mathbf1_{\{B\subseteq S\}}|q_x-q_0|]\) by \(12nk^2\sqrt\gamma\).
For \(d(B)\le\sqrt\gamma\) use the bound one on the difference.
The contribution is at most \(\sqrt\gamma+e_{j-1}\), since
\(\mathbb E_U[\mathbf1_{\{B\subseteq S\}}\mid\mathcal A]=p(B)\).
Finally replacing \(q_0 p(B)\) by \(q_0 d(B)=d(F)\) costs at most \(e_{j-1}\) in mean absolute value.
We have proved the recursion
\[
           e_j\le 2 e_{j-1}+
                 \sqrt{k\Delta_r/(2\gamma^k)}
                         +(1+12nk^2)\sqrt\gamma .
\]

### Removing the regularization

By [C1631 (5) and the limiting argument](Yin_C_A1631_v1.md#passing-to-arbitrary-positive-contractions) for unchanged bits, \(\Delta_r\to\Delta\).
Iterate the recursion and pass to the limit for each prescribed \(F\) by continuity of its minor.
For \(0<\Delta\le1\) take \(\gamma=\Delta^{1/(k+1)}/(2k)\).
This proves (1), with for instance
\[
             C_{n,k}=2^k\left(\sqrt{k(2k)^k}+1+12nk^2\right).
\]
For \(\Delta=0\) send \(\gamma\) to zero after \(r\uparrow1\), and for \(\Delta>1\) use the bound one.
There are only countably many finite sets, so zero gap gives the conditional determinantal law simultaneously on all such sets.
The converse is [C1631 (1)](Yin_C_A1631_v1.md#entropy-and-singular-values).

## Current assessment

[Selected decision](#decision-reviewed-entropy-rigidity)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T10:36 |
| status | open |
| reason | Conditioning on an infinite past, the uniform rank bound and the quantitative recursion await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Quantitative control of all prescribed conditional inclusion probabilities and uniqueness of the equality law under independent uniform priorities. |
| argument | [Argument](#argument) | Condition on an early appearance of a finite set, bound the effect of the external past by the rank of the conditioning set and iterate the inclusion estimate before taking the limit. |
| dependency | [C1631](Yin_C_A1631_v1.md#decision-reviewed-determinantal-entropy) | Finite and limiting predictors, conditional relative entropy identity and convergence of the full logarithms for unchanged bits. |

### Decision reviewed-entropy-rigidity

| Field | Value |
| --- | --- |
| date | 2026-12-24T10:43 |
| status | proved |
| reason | I accept the proof after independent inspection of the limiting conditional kernels, rank estimate and recursion. The attribution added for the local convexity estimate leaves the proof unchanged. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Quantitative control of all prescribed conditional inclusion probabilities and uniqueness of the equality law under independent uniform priorities. |
| argument | [Argument](#argument) | Condition on an early appearance of a finite set, bound the effect of the external past by the rank of the conditioning set and iterate the inclusion estimate before taking the limit. |
| dependency | [C1631](Yin_C_A1631_v1.md#decision-reviewed-determinantal-entropy) | Finite and limiting predictors, conditional relative entropy identity and convergence of the full logarithms for unchanged bits. |
| review | [R1594](../audits/reviews/Yin_R_A1594_v1.md#finding) | Independent review of the finite set bounds, constant and equality characterization, including projection kernels. |
