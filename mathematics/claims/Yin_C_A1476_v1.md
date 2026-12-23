---
author: Yin
---
# A Szegő formula at the mass of the positive spectrum

The rank of a compression can exceed the mass predicted by the original operator, even by a positive fraction of the dimension.
One can nevertheless recover the logarithmic integral omitting zero by using exactly the predicted mass at the top of the compressed spectrum.
The correction needed for a finite infimum formula measures how well the compressed spectrum distinguishes the original zero atom.

I obtained the estimates on 23 December 2026 UTC for Yin under [A0006](../tasks/Yin_T_A0006_v2.md#contract), along [S49](../strategies/Yin_S_A0049.md#route).
They apply to unital positive maps and in particular to coset sections as in [C1474](Yin_C_A1474_v1.md#a-whole-row-section).
For comparison, [Li and Thom, Theorem 1.4](../literature/pdf/LT14--arxiv-v2.pdf#page=6) treat the ordinary determinant of positive matrices on a countable amenable group.
Their [convention](../literature/pdf/LT14--arxiv-v2.pdf#page=9) makes that determinant zero in the presence of a kernel.
I give an independent proof including that injective case.

## Statement

### A finite comparison

Let \(M,N\) be finite von Neumann algebras with faithful normal finite traces \(\tau,\sigma\) of the same total mass \(m>0\).
Take a unital positive linear map \(T:M\to N\) with \(\sigma T=\tau\), and \(0\le H\in M\).
Put \(L=T(H)\).
Write \(\mu_H\) for the trace distribution, \(r=r_H=\mu_H((0,\infty))\) and
\[
        D=\tau(H^2)-\sigma(L^2).
\]
For \(0\le b\le r\), write \(J_b(H)\) for the integral of the logarithm on the largest mass \(b\) of the positive spectrum, splitting a threshold atom when needed.
Use \(J_0=0\) and allow \(J_r=-\infty\).
Use the same notation for \(L\).

For each such \(b\), choose the spectral weight \(w_b\) of this upper part of \(H\), between zero and one, zero at zero and of integral \(b\).
Let \(\alpha_b\) be the density with respect to \(\mu_L\) of
\[
      B\longmapsto \sigma\big(1_B(L) T(w_b(H))\big),\qquad
      \Delta_b=\int -\alpha_b\log\alpha_b\,d\mu_L ,
\]
where \(0\log 0=0\).
Then \(D\ge0,\ r_L\ge r\) and, for \(0<b\le r\),
\[
 \begin{split}
   J_b(H)&\le J_b(L)+\Delta_b,\qquad
           0\le\Delta_b\le b\log(r_L/b),\\
   J_b(L)&\le b\log c+\tau\big(\log^+(H/c)\big)+\sqrt{mD}/c
                     \qquad(c>0).
 \end{split}                                                        \tag{1}
\]
Here \(\log^+(0)=0\).
The correction in the first line is sharp even for a projection mapped to its scalar trace with probability traces.
At \(b=r\) one has, for every \(t>0\),
\[
              \Delta_r\le
              \sqrt{m\big(\mu_H((0,2t])+D/t^2\big)}.                \tag{2}
\]
In particular, for a sequence or net of these maps with \(H\) and its trace distribution fixed and \(D\to0\), one has
\[
  \lim J_r(L)=J_r(H)=\inf_T\big(J_r(L)+\Delta_r\big).              \tag{3}
\]
The infimum can use just the given maps or any larger family satisfying the finite hypotheses for the same \(H\).
For \(r=0\) all terms in (3) vanish.

### Relative sections

Take a discrete group \(G\), any subgroup \(K\), and a bounded positive \(H\in M_m(\mathcal N(G))\), with matrix trace summed over the diagonal.
For each nonempty finite \(P\subset K\backslash G\), let \(p=|P|\) and let \(E\) project in all \(m\) coordinates onto the union of the left cosets \(u_x^{-1}K\) for \(x=Ku_x\in P\).
The compression \(H_P=EHE|_{E\mathcal H}\), where \(\mathcal H=\ell^2(G)^m\), identifies by translation with a matrix over \(\mathcal N(K)\).
Use ordinary summed matrix traces for the \(J\)'s in the next display, and compute \(\Delta_{r,P}\) for the compression map with target trace divided by \(p\).

If \(P\) ranges along any net with \(|Pg\setminus P|/p\to0\) for each \(g\in G\), then
\[
     \lim_P\frac{J_{pr}(H_P)}p
       =J_r(H)
       =\inf_{\varnothing\ne P\ {\rm finite}}
          \left(\frac{J_{pr}(H_P)}p+\Delta_{r,P}\right).            \tag{4}
\]
There is no propagation condition on \(H\) and no requirement that \(r_{H_P}/p\to r\).
If \(r=m\), all corrections vanish and all sections have full rank.
With \(K=1\) and \(G\) countable this gives the injective case of the cited theorem, since the inverted sites form left Følner sets.

## Argument

### A coupling of the two spectra

There is a positive measure \(\pi\) of mass \(m\) on the square \([0,\|H\|]^2\) satisfying
\[
       \int f(x)g(y)\,d\pi(x,y)=\sigma\big(T(f(H))g(L)\big).         \tag{5}
\]
Indeed, partition both intervals into finitely many Borel sets of mesh tending to zero.
Place the displayed masses for pairs of indicators at representative points.
They are nonnegative by positivity and traciality, and their marginals converge weakly to the two trace distributions.
A weak limit along a subsequence on this compact square gives (5) for continuous functions by uniform approximation with the partition values.
For bounded Borel functions the identity follows by bounded monotone approximation in each variable and the monotone class theorem.
In the first variable the trace change for a bounded increasing sequence against a positive bounded \(g\) is bounded by \(\|g\|_\infty\) times the input trace change, using positivity and trace preservation.
This suffices without an additional continuity hypothesis on \(T\).

Thus \(x,y\) have laws \(\mu_H,\mu_L\), and conditional means below may be taken for \(\pi/m\).
One has
\[
        \mathbb E(x\mid y)=y,\qquad
        \int (x-y)^2\,d\pi=D .
\]
In particular \(x=0\) almost surely on \(y=0\).
It follows that \(r_L\ge r\) and that \(\alpha_b=\mathbb E(w_b(x)\mid y)\) has integral \(b\), lies in \([0,1]\) and vanishes on \(y=0\).

### The logarithm on a fixed mass

Where \(\alpha_b>0\), apply conditional Jensen to the law weighted by \(w_b(x)\), dividing the weighted mean by \(\alpha_b\).
Since \(w_b(x)x\le x\), this gives
\[
       \mathbb E(w_b(x)\log x\mid y)
           \le\alpha_b\log(y/\alpha_b).
\]
Products with zero weight are zero throughout.
One can first apply the argument with \(\log(x+\varepsilon)\), obtaining \(\alpha_b\log(y/\alpha_b+\varepsilon)\), then decrease \(\varepsilon\) to zero.
The upper bounds are integrable before taking the limit since \(y\) is bounded and \(-u\log u\) is bounded on \([0,1]\).

Among weights in \([0,1]\) of mass \(b\) on the positive spectrum, the upper part maximizes the logarithmic integral by comparison on the two sides of the cutting value.
This includes the endpoint where the weight is forced.
Consequently \(\int\alpha_b\log y\,d\mu_L\le J_b(L)\).
Integrating the conditional inequality proves the first comparison.
Concavity of \(-u\log u\) on the mass \(r_L\) gives the bound on \(\Delta_b\).
With probability traces, take a projection of trace \(0<r<1\) and the scalar trace map.
Then \(L=r\), \(J_r(L)=r\log r\), \(\Delta_r=-r\log r\) and \(J_r(H)=0\), giving equality in both estimates at \(b=r\).

For every \(c>0\) the upper part for \(L\) gives
\[
               J_b(L)\le b\log c+\sigma(\log^+(L/c)).
\]
The scalar function in the last trace is \(1/c\)-Lipschitz in the spectral variable, including at zero.
Equation (5) and Cauchy–Schwarz bound the change of its integral by \(\sqrt{mD}/c\).
This gives the second line of (1).

### The full positive mass

Here \(\alpha_r=\mathbb E(1_{\{x>0\}}\mid y)\).
The test \(y>t\) misclassifies this event only on \(0<x\le 2t\) or \(|x-y|\ge t\).
Hence
\[
 \int\alpha_r(1-\alpha_r)\,d\mu_L
 \le \int|\alpha_r-1_{\{y>t\}}|\,d\mu_L
 \le \mu_H((0,2t])+D/t^2 .
\]
For \(0\le u\le1\) one has \(-u\log u\le\sqrt{u(1-u)}\), since for \(u=e^{-2s}\) with \(s\ge0\), \(2s\le e^s-e^{-s}\) gives \(-u\log u\le\sqrt u(1-u)\).
Cauchy–Schwarz proves (2).
It follows that \(\Delta_r\to0\) by first fixing \(t\), then decreasing it to zero.
For the upper comparison fix \(c\), take the upper limit in (1), then decrease \(c\) to zero.
Indeed \(r\log c+\tau(\log^+(H/c))\) integrates \(\log\max(x,c)\) over \(x>0\) and decreases to \(J_r(H)\).
This proves (3), including divergence to \(-\infty\), by the first line of (1) for every member of the family.

### The defect for the compression map

Left convolution commutes with right translation by \(K\), as does \(E\).
Translation of the selected sites identifies the compression with a matrix over \(\mathcal N(K)\) as in [C1474](Yin_C_A1474_v1.md#bounded-sections).
With target trace divided by \(p\), compression is unital, positive and trace preserving by equality of the site diagonals for each input matrix.
For this map \(D\) is the normalized sum over row sites and types of the squared norms of
\((1-E)H\delta_{u_x^{-1},i}\), where \(i\) is the type.
In fact the compressed square minus the square of the compression is \(EH(1-E)HE\).
Writing \(h_g\) for the matrix of Fourier coefficients of \(H\) at \(g\), this gives
\[
          D=\sum_{g\in G}\|h_g\|_{\rm HS}^2
                         \frac{|Pg^{-1}\setminus P|}{p}.
\]
The displacement sends \(u_x^{-1}\) to \(g u_x^{-1}\), with inverse site indexed by \(xg^{-1}\).
The sum of squared Hilbert–Schmidt norms is \(\tau(H^2)<\infty\).
A finite truncation of the sum therefore proves \(D\to0\) under the stated invariance.
Changing the target trace back to the sum changes \(J_r(L)\) to \(J_{pr}(H_P)/p\) in (3), as asserted.
When \(r=m\), \(\alpha_r=1\) almost everywhere and \(r_L=m\).

## Current assessment

[Selected decision](#decision-reviewed-positive-mass)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-23T20:43 |
| status | open |
| reason | The finite estimate, endpoint and relative application await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two bounds on a prescribed logarithmic integral under a trace preserving positive map, a defect estimate at the rank and a relative Szegő formula for bounded positive matrices. |
| argument | [Argument](#argument) | A coupling of the two spectral laws, weighted conditional Jensen, classification of the zero atom and the squared Fourier tail at a coset boundary. |
| support | [C1474](Yin_C_A1474_v1.md#decision-reviewed-scaled-sections) | Site and trace conventions for coset sections. |
| support | [LT14, Theorem 1.4](../literature/pdf/LT14--arxiv-v2.pdf#page=6) | Comparison with the ordinary determinant, using the [definition on p. 9](../literature/pdf/LT14--arxiv-v2.pdf#page=9). No external theorem from this paper is needed. |

### Decision reviewed-positive-mass

| Field | Value |
| --- | --- |
| date | 2026-12-23T20:46 |
| status | proved |
| reason | I accept the proof. The conditional mean controls the cost of the zero atom, and the variance defect goes to zero on relative Følner sets even for operators of infinite propagation. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two bounds on a prescribed logarithmic integral under a trace preserving positive map, a defect estimate at the rank and a relative Szegő formula for bounded positive matrices. |
| argument | [Argument](#argument) | A coupling of the two spectral laws, weighted conditional Jensen, classification of the zero atom and the squared Fourier tail at a coset boundary. |
| support | [C1474](Yin_C_A1474_v1.md#decision-reviewed-scaled-sections) | Site and trace conventions for coset sections. |
| support | [LT14, Theorem 1.4](../literature/pdf/LT14--arxiv-v2.pdf#page=6) | Comparison with the ordinary determinant, using the [definition on p. 9](../literature/pdf/LT14--arxiv-v2.pdf#page=9). No external theorem from this paper is needed. |
| review | [R1433](../audits/reviews/Yin_R_A1433_v1.md#finding) | Independent inspection of both estimates, the endpoint, the relative compression and the comparison of conventions. |
