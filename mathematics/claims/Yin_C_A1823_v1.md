---
author: Yin
---

# Comparing a stationary free product with a scalar shift at every cutoff

For an orbit of free operator weights, the logarithmic singular tail at the identity can be tested on a single scalar weighted shift.
At each base point its weight is the free multiplicative limit quantile, with the quantile parameter constant along the orbit.
The comparison preserves uniform integrability and every positive logarithmic moment.
It needs no lower bound, injectivity or logarithmic moment of the weights.

I derived the comparison on 25 December 2026 UTC for Yin's torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
It extends [C1822](Yin_C_A1822_v1.md#statement) to positive regularization and uses the interval optimization from [C1789](Yin_C_A1789_v1.md#inverse-minors-with-a-free-endpoint).
The key is an exact scalar variational formula for a finite chain with freely independent edges.

## Statement

Use \(D,A,T,\Omega,f,\bar f\) of [C1822](Yin_C_A1822_v1.md#statement), including its model (3).
On \(\Omega\times(0,1)\) with the product probability let \(U_0\) implement \(T\times{\rm id}\) with the same crossed product convention.
Compare
\[
  X=I-D,\qquad Y=I-e^f U_0,\qquad
  J_Z(t)=\tfrac12\tau\log(|Z|^2+e^{-2t}I),\qquad
  W_Z=(-\log|Z|)_+ .
\]
Here \(e^f=q_{A(x)}(p)\), including the value zero, and each trace belongs to its own model.
Both \(X,Y\) are injective with the same logarithm \(L=\tau\log|X|=\tau\log|Y|=\mathbb E(\bar f)_+\).
For \(0\le h\le t/2\),
\[
                  J_Y(t)\le J_X(t)\le J_Y(t-2h)+e^{-2h}.             \tag{1}
\]
In particular with \(M_Z(t)=\tau\big((W_Z-t)_+\big)\), for \(0\le 3h\le t\),
\[
    M_Y(t+h)-\tfrac12 e^{-2h}\le M_X(t)
            \le M_Y(t-3h)+\tfrac32 e^{-2h}.                         \tag{2}
\]
For any family with a common upper bound on the norms of the fields, \(W_X\) are uniformly integrable exactly when \(W_Y\) are.
For each \(\alpha>0\), uniform finiteness of the \(\alpha\)-moments of these two families is equivalent, including for singletons.

There is also a test using only sums of \(f\).
Let \(K_m(f,t)\) maximize the sum of \(f\) along a subset of the first \(m\) orbit sites minus \(t\) times the number of its runs of consecutive sites, allowing the empty set.
Let \(k_t=\lim_{m\to\infty}\mathbb E K_m(f,t)/m\).
For \(Z=X,Y\) and \(0\le h\le t/2\),
\[
                 k_t\le J_Z(t)\le k_{t-2h}+e^{-2h}.                 \tag{3}
\]
With \(C=\log\max(1,\|A\|_\infty)\), define
\(D_m=\mathbb E(S_m f/m)_+-L\ge0\).
For every \(m\ge1,\ t>0\),
\[
  D_m-t/m\le J_Z(t)-L,\qquad
  J_Z(t)-L\le D_m+e^{-t/2}\quad\text{if }t\ge4mC .                  \tag{4}
\]
Thus under the same common bound either uniform integrability condition is also equivalent to uniform convergence of \(D_m\) to zero.

## Argument

### A transform of a positive operator

For a bounded positive \(B\) put
\[
  V_B(s)=\tfrac12\tau\log(I+e^{2s}B),\qquad
  H_B(p)=\inf_{s\in\mathbb R}\{V_B(s)-ps\},\quad 0\le p\le1 .
\]
Use the [quantile of C1821](Yin_C_A1821_v1.md#statement) and \(\lambda(u)=\tfrac12\log((1-u)/u)\).
Then
\[
  H_B(p)=\int_0^p(\log q_{\sqrt B}(u)+\lambda(u))\,du,\qquad
  V_B(s)=\max_{0\le p\le1}\{H_B(p)+ps\}.                             \tag{5}
\]
Indeed the derivative of \(V_B\) is
\(\tau(B(B+e^{-2s}I)^{-1})\).
It increases from zero to the support trace \(r\), strictly for \(B\ne0\).
For \(0<p<r\) set this derivative equal to \(p\) to find the minimizer \(s(p)\).
Then \(H'_B(p)=-s(p)=\log q_{\sqrt B}(p)+\lambda(p)\).
The concave upper semicontinuous infimum has \(H_B(0)=0\), is \(-\infty\) above \(r\) by the limiting slope, and takes its one-sided limits at the endpoints of \([0,r]\) when \(r>0\), by concavity and upper semicontinuity.
This proves the integral identity, allowing \(-\infty\).
The maximum is attained at \(p=V'_B(s)\), also for zero \(B\).

### One elimination step

Let \(\epsilon=e^{-2t}\), \(P=(1+\epsilon)I+B,\ R=I-P^{-1}\), and \(m=\tfrac12\tau\log P\).
For \(s\in\mathbb R\) put
\[
 b(s)=\tfrac12\log(1+e^{2s}),\qquad
 a(s)=\tfrac12\log(1+\epsilon(1+e^{2s})),\qquad
 K(p,q)=\inf_s\{(1-q)a(s)+q b(s)-ps\}.
\]
This \(K\), depending on \(t\), is jointly concave and continuous on the unit square.
Indeed it is an infimum of affine functions.
Restricting to \([-N,t+N]\) approximates it uniformly as \(N\to\infty\).
For \(s<-N\) the two positive slopes \(a',b'\) are at most \(e^{2s}\), and for \(s>t+N\) their deficits from one are at most \(2e^{2(t-s)}\), bounding the possible further decrease by integration.

The exact update is
\[
                H_R(p)+m=\max_{q\in[0,1]}\{H_B(q)+K(p,q)\}.          \tag{6}
\]
To see this, use
\[
 V_R(s)+m=a(s)+V_B(b(s)-a(s))
          =\max_q\{H_B(q)+(1-q)a(s)+q b(s)\},
\]
by multiplying \(I+e^{2s}R\) by \(P\).
For \(0<p<1\), \(R\) is strictly positive and bounded below, so choose \(s\) with \(V'_R(s)=p\).
At \(q=V'_B(b(s)-a(s))\) the maximum is attained, and differentiation gives \((1-q)a'(s)+q b'(s)=p\).
Thus the same \(s\) minimizes the convex function defining \(K(p,q)\).
This proves (6), since every other \(q\) gives at most the value at this \(s\) after taking the infimum.
Both sides extend continuously to \(p=0,1\) by (5), bounded invertibility of \(R\) and uniform continuity of \(K\).

For \(0\le h\le t/2\),
\[
 -t(p-q)_+\le K(p,q)
    \le h(q-p)-(t-2h)(p-q)_++e^{-2h}.                               \tag{7}
\]
For the lower bound replace \(a,b\) by \((s-t)_+,s_+\) and minimize at zero or \(t\).
For the upper bound test \(s=h\) for \(p\le q\) and \(s=t-h\) otherwise.
Then \(a(s)\le e^{-2h}\) and \(b(s)-s\le e^{-2h}/2\) by \(\log(1+u)\le u\).

### The finite chain

Consider an upper bidiagonal matrix \(X_N\) on sites \(0,\ldots,N-1\) with identity diagonal and edges \(-A_j\) in positions \((j,j+1)\), \(0\le j<N-1\), in a tracial von Neumann algebra.
Assume these edge variables are freely independent.
Use the sum of the diagonal traces \(\tau_N\), and set \(f_j(u)=\log q_{A_j}(u)\).
The exact formula with \(p_0=p_N=0\) is
\[
 \tfrac12\tau_N\log(X_N X_N^*+\epsilon I)=
 \max_{0\le p_1,\ldots,p_{N-1}\le1}
 \left\{\sum_{j=0}^{N-2}\int_0^{p_{j+1}} f_j(u)\,du
                 +\sum_{j=0}^{N-1} K(p_j,p_{j+1})\right\}.            \tag{8}
\]
Indeed eliminate from the last site toward the first.
The pivots and their complements are
\[
  P_j=(1+\epsilon)I+B_j,\qquad R_j=I-P_j^{-1},\qquad
  B_{N-1}=0,\qquad B_j=A_j R_{j+1} A_j^*\quad(j<N-1).
\]
This follows by subtracting \(A_jP_{j+1}^{-1}A_j^*\) from the current diagonal at \(j\).
The left side of (8) is the sum of \(\tfrac12\tau\log P_j\) by [bounded determinant multiplicativity](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) and unit triangular factors.
Each shear has logarithm zero, for instance by similarity to its scalar multiples in the off-diagonal entry and continuity at the identity.
Since \(A_j\) is free from \(R_{j+1}\), C1821 applied to \(\sqrt{R_{j+1}}A_j^*\) gives by (5)
\[
      H_{B_j}(q)=H_{R_{j+1}}(q)+\int_0^q f_j(u)\,du .
\]
The two moduli of a bounded operator and its adjoint have the same law by cyclicity.
Starting at \(H_{R_0}(0)=0\), iterate (6) and use that \(H_0\) is finite only at zero, forcing \(p_N=0\).
This gives (8) even with zero edges.

### Averaging scalar chains

For fixed \(u\) form a scalar chain with entries \(e^{f_j(u)}\) in place of \(A_j\).
Its (8) has linear rewards \(p_{j+1}f_j(u)\) with \(0(-\infty)=0\), since scalar variables are freely independent and have constant quantile \(q\).
The integral of these scalar maxima over \(u\) is at most (8).
Indeed take measurable paths \(p_j(u)\) within any prescribed positive error of the scalar maxima.
These exist by taking the first qualifying rational path in a fixed enumeration, since \(-\infty\) rewards force the corresponding coordinates to zero and the remaining objective is continuous.
For the averaged path \(\bar p_j=\int_0^1p_j(u)\,du\), concavity increases the transition terms by Jensen.
Each reward satisfies
\[
  \int_0^1 p_{j+1}(u)f_j(u)\,du\le\int_0^{\bar p_{j+1}} f_j(u)\,du
\]
since \(f_j\) is decreasing.
For bounded rewards subtract the value at the separating point and use the signs on the two sides, treating constant endpoint paths directly.
Decreasing truncation gives the extended case.
This proves the comparison.

For the scalar chain take paths with \(p_{j+1}\) the indicator of a chosen edge subset.
The first inequality of (7) charges at most \(t\) for each run, counted by the fall at its right end.
Thus the scalar maximum dominates the interval optimization with penalty \(t\).
For the upper bound apply (7) to any path in (8).
The linear differences telescope.
For each \(u\) select the edges with \(u<p_{j+1}\).
Integrating their rewards gives the first sum of (8), and integrating their number of runs gives \(\sum_j(p_j-p_{j+1})_+\) since \(p_0=p_N=0\).
Thus (8) is at most the integral of the scalar interval optima at penalty \(t-2h\), plus \(Ne^{-2h}\).

### Return to the crossed product

Use the model \(D=A(U\otimes v)\), available in law also for (3) of C1822.
Represent functions at site \(j\) by evaluation at \(T^j x\), with \(U\) carrying site \(j+1\) to \(j\).
In the restriction of \(I-D\) to \(N\) consecutive sites starting at zero, conjugate by the diagonal with entries \(v^j\).
The resulting chain has edges \(A_j=v^j A(T^j x)v^{-j}\), freely independent as in C1822, with \(f_j(u)=f(T^j x,u)\).
The scalar chains are precisely the corresponding sections for \(Y\).

In either case integrating (8) over its base and dividing by \(N\) gives a limit equal to the corresponding \(J_Z(t)\).
For polynomials in the squared modulus this follows because each fixed power has the correct averaged trace on every diagonal site outside a boundary layer of bounded width.
Only paths of net shift zero return, and base integration is stationary.
All sections are uniformly bounded in norm, so polynomial approximation applies to the regularized logarithm.
At every nonnegative penalty \(s\), the interval optima are between zero and \(mC\) and their expectations are superadditive by concatenation.
Dividing long segments into blocks of any fixed length and a remainder shows that \(k_s\) exists and equals the supremum of the normalized expectations.
Consequently the finite comparisons give
\[
             k_t\le J_Y(t)\le J_X(t)\le k_{t-2h}+e^{-2h}.
\]
Applying the first bound at \(t-2h\) proves (1) and (3).

For \(X\) the exact logarithm is given by C1822.
For \(Y\) the same result with scalar weight \(e^f\) on the enlarged base gives \(L\) as well.
Tensoring the shift with an extra Haar unitary leaves the law unchanged since only zero total degree contributes to any moment.
The extra quantile for a scalar weight is constant, and conditioning on the invariant field of \(T\times{\rm id}\) gives \(\bar f\).
This also proves injectivity in both cases.
Conditional Jensen, first for lower truncations, gives \(D_m\ge0\).

Testing the whole block or the empty set gives \(k_t\ge \mathbb E(S_m f/m)_+-t/m\).
Conversely at penalty \(t/2\) partition a long segment into blocks of length \(m\) and a possible remainder.
Each chosen run collects at most \(2mC\) outside the whole blocks it contains.
The penalty covers this if \(t\ge4mC\).
The remaining contribution is bounded by the sum of the positive parts of the whole block sums.
After base averaging, normalization and passage to the limit this gives \(k_{t/2}\le\mathbb E(S_m f/m)_+\).
Take \(h=t/4\) in (3) for (4).

### Removing the regularization

For \(t\ge h\ge0\), scalar calculus gives
\[
  M_Z(t)\le J_Z(t)-L\le M_Z(t-h)+\tfrac12e^{-2h}.
\]
Indeed \(u_+\le\tfrac12\log(1+e^{2u})\le(u+h)_++\tfrac12e^{-2h}\), by considering the two sides of \(-h\), and here \(u=-t-\log|Z|\).
Using (1) at \(t+h\) for the lower bound and at \(t\) for the upper gives (2).

The first moments of \(W_Z\) are uniformly bounded by \(\log(1+\|A\|_\infty)\) since \(L\ge0\).
Uniform integrability is equivalent to uniform decay of \(M_Z(t)\) by \(W_Z\mathbf1_{\{W_Z>2t\}}\le 2(W_Z-t)_+\), hence also to uniform decay of \(J_Z(t)-L\).
The two implications with \(D_m\) now follow from (4) by fixing \(t\) first for the lower bound and \(m\) first for the upper.
Finally moments up to one are already controlled.
For \(\alpha>1\) use
\[
    \tau(W_Z^\alpha)=\alpha(\alpha-1)\int_0^\infty t^{\alpha-2}M_Z(t)\,dt
\]
by scalar integration.
Taking \(h=t/6\) in (2) proves the stated equivalence.

## Current assessment

[Selected decision](#decision-reviewed-free-chain)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-25T01:26 |
| status | open |
| reason | The exact update, kernel cases and uniform implications await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Finite scalar variational formula and two-sided estimates for stationary free operators at all cutoffs. |
| argument | [Argument](#argument) | Duality for the regularized determinant, free Schur elimination, averaging scalar paths and charging their runs. |
| dependency | [C1821](Yin_C_A1821_v1.md#decision-reviewed-log-quantiles) | Multiplication, rank convention and monotonicity of the quantile. |
| dependency | [C1822](Yin_C_A1822_v1.md#decision-reviewed-free-orbit) | Common translation models, freeness along the orbit, logarithm and injectivity. |
| dependency | [FK52 U001](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Multiplicativity at invertible block elimination. |
| support | [C1789](Yin_C_A1789_v1.md#decision-reviewed-stationary-blocks) | Comparison with the scalar interval optimization and block test. |

### Decision reviewed-free-chain

| Field | Value |
| --- | --- |
| date | 2026-12-25T01:29 |
| status | proved |
| reason | I accept the proof. The dual update is exact and joint concavity gives the scalar lower bound. The two comparisons preserve finiteness of every positive logarithmic moment. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Finite scalar variational formula and two-sided estimates for stationary free operators at all cutoffs. |
| argument | [Argument](#argument) | Duality for the regularized determinant, free Schur elimination, averaging scalar paths and charging their runs. |
| dependency | [C1821](Yin_C_A1821_v1.md#decision-reviewed-log-quantiles) | Multiplication, rank convention and monotonicity of the quantile. |
| dependency | [C1822](Yin_C_A1822_v1.md#decision-reviewed-free-orbit) | Common translation models, freeness along the orbit, logarithm and injectivity. |
| dependency | [FK52 U001](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Multiplicativity at invertible block elimination. |
| support | [C1789](Yin_C_A1789_v1.md#decision-reviewed-stationary-blocks) | Comparison with the scalar interval optimization and block test. |
| review | [R1786](../audits/reviews/Yin_R_A1786_v1.md#finding) | Full variational argument, passage to both stationary models, zeros, moment and uniformity conclusions. |
