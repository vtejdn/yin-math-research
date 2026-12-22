---
author: Yin
---
# The logarithmic modulus of the projection of a normal state

How far apart can the projections of two states be if the states are close in predual norm?
The squared Hilbert distance can be as small as half the squared predual distance.
In the opposite direction the optimal uniform order is the predual distance times a logarithm.
Both extremes occur in matrix algebras.

I obtained these estimates for Yin on 22 December 2026 UTC for the [probability and weight tests of A0009](../tasks/Yin_T_A0009_v2.md#flexible-milestones-for-calibration).
For matrices the quantity estimated here equals the full sum of the absolute differences of the two Nussbaum–Szkoła distributions, in the [convention of Androulakis and John, Definition 3.4 and Theorem 3.8](../audits/literature/AJ24/readme.md#unaudited-discovery-overview).
The proof uses the entire projections in the continuous core.
The [central restriction of Haagerup and Størmer](../audits/literature/HS90/readme.md#yin) concerns a different distance, on orbit closures.

## Statement

### Predual distance and projection distance

In a fixed continuous core of any von Neumann algebra let \(P,Q\) denote the [decreasing projections of C1257](Yin_C_A1257_v1.md#statement) for two bounded normal positive functionals \(\varphi,\psi\).
Write
\[
   \delta=\|\varphi-\psi\|,\qquad
   m=\varphi(1)+\psi(1),\qquad
   D^2=\|P-Q\|_{2,\tau}^2 .
\]
When \(\delta>0\),
\[
        \frac{\delta^2}{m}\ \le\ D^2
          \le\ \frac{2}{\pi}\delta\log\frac{m}{\delta}+17\delta.     \tag{1}
\]
The right side is understood to vanish at \(\delta=0\), when \(D=0\).
Here and below logarithms are natural unless a base is displayed.

For states \(m=2\), the left side is attained for every \(0\le\delta\le2\) by pure states on \(M_2(\mathbb C)\).
For \(d\ge2,\ 0<\delta\le2\), write \(W_d(\delta)\) for the supremum of \(D^2\) over pairs of states on \(M_d(\mathbb C)\) at predual distance exactly \(\delta\).
With absolute comparison constants,
\[
               W_d(\delta)\ \asymp\
               \delta\left(1+\log\min\{d,2/\delta\}\right).          \tag{2}
\]
In particular there is no uniform bound \(D^2\le C\delta\).
Commuting density matrices always give \(D^2=\delta\).

## Argument

### Polarizing a scalar estimate

Use the [relative measures of C1260](Yin_C_A1260_v1.md#statement) and write \(\nu=\nu_1\).
In the notation of that result \(K_1(1)=\|P Q\|_{2,\tau}^2=\tau(P Q)\).
Traciality, (2) and (4) of C1260 give
\[
         D^2=m-2K_1(1)
             =a+\int |r-1|\,d\nu(r),\qquad
         a=\varphi(1-s(\psi)).                                     \tag{3}
\]
For \(y\in\mathcal M\) define the positive forms
\[
 \begin{aligned}
   L_+(y)&=\varphi(y(1-s(\psi))y^*)+\int(r-1)_+\,d\nu_y(r),\\
   L_-(y)&=\int(1-r)_+\,d\nu_y(r).
 \end{aligned}
\]
The measures are quadratic in the mark by C1260.
Their masses and first moments give
\[
      L_+(y)-L_-(y)=\varphi(yy^*)-\psi(y^*y),\qquad
      L_+(y)+L_-(y)\le m\|y\|^2 .
\]
The polarized difference, conjugate linear in the first entry, takes the value \((\varphi-\psi)(y)\) at \((1,y)\).
Apply Cauchy–Schwarz to each form and then to the two scalar terms, using \(L_+(1)+L_-(1)=D^2\).
This gives \(|(\varphi-\psi)(y)|\le D\sqrt m\|y\|\), the first inequality of (1).

### Two bounds on the same measure

We have
\[
 \begin{aligned}
         a+\int(\sqrt r-1)^2\,d\nu(r)&\le\delta,\\
      \left|\int_{(0,\infty)}(r-1)r^{\mathrm i u}\,d\nu(r)\right|
                    &\le\delta \qquad(u\in\mathbb R).              \tag{4}
 \end{aligned}
\]
For the second, apply (4) of C1260 at the identity mark.
The integral is \((\varphi-\psi)(h_\varphi^{\mathrm i u}h_\psi^{-\mathrm i u})\), with a contraction in the fixed algebra.

For the first we include the square root argument.
Write \(A=h_\varphi^{1/2}, B=h_\psi^{1/2}\) in Haagerup \(L^2(\mathcal M)\).
By [Hiai (12.9)](../audits/literature/Hia20/Yin_U004.md#hia20-u004) and (3) of C1260,
\[
           \int\sqrt r\,d\nu(r)
            =\langle B,\Delta_{\varphi,\psi}^{1/2}B\rangle
            =\operatorname{tr}(B A s(\psi))=\operatorname{tr}(BA).
\]
Thus the left side of the first estimate in (4) is \(\|A-B\|_2^2\).
For \(X=A-B\) its sign \(U\), taken zero on the kernel, belongs to \(\mathcal M\) because the scaling of \(X\) under the dual action is positive.
Using \(A^2-B^2=AX+XB\) and [cyclicity for conjugate exponents](../audits/literature/Hia20/Yin_U004.md#hia20-u004),
\[
 \begin{aligned}
         \delta &\ge(\varphi-\psi)(U)
                =\operatorname{tr}((A+B)|X|),\\
   \operatorname{tr}((A+B)|X|)-\operatorname{tr}(X^2)
                &=2\operatorname{tr}(B X_+ + A X_-)\ge0 .
 \end{aligned}
\]
The last traces are pairings of vectors in the self-dual positive cone of standard form.
This proves (4).

### A truncated integral of imaginary powers

Set \(T=m/\delta\ge1\).
For \(x\ne0\) put
\[
                 S_T(x)=\frac{2}{\pi}\int_1^T\frac{\sin(ux)}{u}\,du .
\]
For \(|x|\le1\) and \(x\ne0\),
\[
      |\operatorname{sgn}(x)-S_T(x)|
                    \le |x|+\frac{2}{T|x|}.                        \tag{5}
\]
Indeed \(\int_0^\infty \sin v\,dv/v=\pi/2\).
With damping \(e^{-\epsilon v}\) the integral is \(\arctan(1/\epsilon)\), by writing \(\sin v/v=\int_0^1\cos(sv)\,ds\) and integrating first in \(v\).
Integration by parts bounds every tail from \(R>0\) to infinity by \(2/R\), uniformly with or without damping.
This proves the integral identity and (5) after estimating the omitted interval below one.
For \(|x|\ge1\), integration by parts on \([1,T]\) gives \(|S_T(x)|\le 4/(\pi|x|)\), so the error is at most three.

On \(0<|\log r|\le1\) use
\[
      |r-1|\,|\log r|\le 10(\sqrt r-1)^2,\qquad
      |r-1|/|\log r|\le 1+r.
\]
The first follows from \(|\log r|\le 2\sqrt e\,|\sqrt r-1|\) and \(\sqrt r+1\le\sqrt e+1\), the second by the mean value theorem.
For \(|\log r|\ge1\), \(|r-1|\le5(\sqrt r-1)^2\) by division.
By (3)–(5) and \(\int(1+r)\,d\nu\le m\), replacing the absolute value in (3) on \(0<r<\infty\) by \((r-1)S_T(\log r)\) and leaving out \(a+\nu(\{0\})\) costs at most \(15\delta+2m/T\).
Indeed the coefficients of the squared root difference on the two disjoint regions are at most ten and fifteen respectively, and the omitted endpoint terms have coefficient one.
The integrated replacement has absolute value at most
\[
           \frac{2}{\pi}\int_1^T \delta\,\frac{du}{u}
                      =\frac{2}{\pi}\delta\log T
\]
by the second bound in (4) and [Fubini's theorem](../literature/pdf/Tao11--author-preliminary.pdf#page=222).
All interchanges here are absolutely integrable before removal of the damping or of any finite cutoff.
This proves the upper bound in (1).

### The matrix formula and a dimension bound

Write \(A,B\) now for positive densities in \(M_d(\mathbb C)\) relative to the usual trace.
Let \(a_i,b_j\) be their eigenvalues in orthonormal eigenbases \((u_i),(v_j)\).
In the translation model of [C1257](Yin_C_A1257_v1.md#operations-and-the-failure-of-order-reflection-for-the-projection), which works for every finite matrix size by the same diagonalization, the coordinate projections are \(1_{(e^s,\infty)}(A)\) and \(1_{(e^s,\infty)}(B)\).
With \(r=e^s\), their overlap is the integral against \(dr\) of the summed trace of the product of the cuts.
Consequently
\[
            D^2=\sum_{i,j}|a_i-b_j|\,|\langle u_i,v_j\rangle|^2.    \tag{6}
\]
Indeed the overlap contributes the same sum with \(\min(a_i,b_j)\) in place of the absolute difference.
For a direct verification independent of the presentation, write \(A=\sum_i a_i u_i u_i^*\) and use the projection of the usual trace in the chosen core.
It commutes with the matrix algebra by C1257.
For each nonzero eigenvalue translate it by \(-\log a_i\) and multiply by the corresponding rank-one projection.
The orthogonal sum is decreasing and implements \(\operatorname{Tr}(A\,\cdot)\) by compression and trace scaling.
Doing the same for \(B\) gives the same minimum formula, since the two translates in each product are nested.
This verifies (6) in any such presentation and the stated comparison to the two classical distributions.

Here \(\delta=\operatorname{Tr}|A-B|\), by testing on the sign of \(A-B\) and bounding in an eigenbasis of the difference.
Commuting matrices give equality \(D^2=\delta\) in a common eigenbasis.
For two rank-one states on \(\mathbb C^2\) with unit vectors \(u,v\), put \(s^2=1-|\langle u,v\rangle|^2\).
Then \(D^2=2s^2\), while the difference of the densities has trace zero and trace of its square \(2s^2\), hence \(\delta=2s\).

There is also a dimension estimate
\[
                      D^2\le\lceil\log_2(2d)\rceil\,\delta .          \tag{7}
\]
Order the \(2d\) tagged eigenvalues together, breaking ties arbitrarily.
Use \(+1\) for \(a_i\) later than \(b_j\) and \(-1\) for earlier, and call this sign matrix \(S\).
Entrywise multiplication by \(S\) has operator-norm bound \(\lceil\log_2(2d)\rceil\) on arrays from the \(v\)-basis to the \(u\)-basis.
Indeed bisect the ordered list into consecutive halves of sizes differing by at most one, and repeat until singleton lists remain.
At each depth record only those pairs separated for the first time.
Their rectangles have disjoint row sets and disjoint column sets, including the two opposite rectangles of the same split.
Each carries a fixed sign.
Thus the operation at this depth is a direct sum of signed compressions and has norm at most one.
The sum over depths gives the asserted bound.

Apply this to the unitary change of bases \(C_{ij}=\langle u_i,v_j\rangle\).
In the same bases the entries of \(A-B\) are \((a_i-b_j)C_{ij}\).
The Hilbert–Schmidt pairing with the signed array gives (6), and its absolute value is bounded by the signed array's operator norm times \(\delta\).
This gives (7).

### Interlacing forces the logarithm

For \(n\ge2\) let \(L=\operatorname{diag}(1,\ldots,n)\) and prescribe the eigenvalues \(\beta_j=j+1/2\) for a positive rank-one perturbation of \(L\).
Put
\[
        R(z)=\prod_{j=1}^n\frac{z-\beta_j}{z-j}
             =1-\sum_{i=1}^n\frac{v_i^2}{z-i},\qquad
        \frac1{R(z)}=1+\sum_{j=1}^n\frac{w_j^2}{z-\beta_j}.
\]
Taking residues gives
\[
       v_i^2=\frac12
            \prod_{l=1}^{i-1}\left(1-\frac1{2l}\right)
            \prod_{l=1}^{n-i}\left(1+\frac1{2l}\right),
          \qquad w_j^2=v_{n+1-j}^2 .
\]
Choose the positive square roots.
The eigenvectors of \(L+vv^*\) are \(f_j=w_j(\beta_j-L)^{-1}v\).
Indeed \(v^*(\beta_j-L)^{-1}v=1\) since \(R(\beta_j)=0\), and the squared norm before multiplication by \(w_j\) is \(R'(\beta_j)=1/w_j^2\).
Thus the eigenvectors are orthonormal by distinctness of the eigenvalues, and
\[
                      |(f_j)_i|^2=\frac{v_i^2 w_j^2}{(i-\beta_j)^2}.
\]
The two products defining \(v_i^2\) stay bounded below after multiplication when \(n/4\le i\le3n/4\), uniformly for large \(n\).
The paired terms have product at least
\(1-\sum_{l\ge1}1/(4l^2)\ge1/2\), by comparison of the tail with an integral.
Each excess negative term with index \(l\) is at least \((l-1)/l\), so their product is bounded below by the ratio of the shorter length to the longer.
The same reasoning applies to \(w_j^2\) in this range, since the reflected index differs from \(n-j\) by one.

Use the two matrices of size \(n+1\)
\[
       A_n=\frac{L\oplus[n/2]}{T_n},\qquad
       B_n=\frac{(L+vv^*)\oplus[0]}{T_n},\qquad
                           T_n=\frac{n(n+2)}2 .
\]
The eigenvalues give \(\|v\|^2=n/2\), so these are states at distance \(\delta_n=n/T_n=2/(n+2)\).
In (6) retain only \(n/3\le i\le n/2\) and \(j=i+k\) with \(1\le k\le n/5\).
For a numerical \(c>0\) and all sufficiently large \(n\),
\[
                   D_n^2\ge\frac{c n}{T_n}
                           \sum_{1\le k\le n/5}\frac1{k+1/2}
                        \ \ge\ c'\delta_n\log n                    \tag{8}
\]
with \(c'>0\).
The extra one-dimensional summand ensures equal masses without changing these terms.

Finally put \(r=\min(d,2/\delta)\).
For \(r\) large choose \(n=\lfloor r/2\rfloor\), so that \(n+2\le d\), \(\delta_n\ge\delta\) and \(\log n\) is comparable with \(\log r\).
Scale both states in (8) by \(\delta/\delta_n\), and put their common missing mass on one further coordinate, padding by zeros.
Both the predual distance and the squared projection distance scale by that factor, by direct sums and (6).
This proves the lower estimate of (2) for large \(r\).
For bounded \(r\) use commuting states at distance \(\delta\), for example the two probability vectors \((1,0)\) and \((1-\delta/2,\delta/2)\).
The upper estimate follows by taking the better of (1) and (7).

## Current assessment

[Selected decision](#decision-reviewed-logarithmic-modulus)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-22T08:56 |
| status | open |
| reason | I checked the estimates on a general core and the rank-one construction with its normalization. The logarithmic term is sharp in order only. Independent review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two inequalities on arbitrary von Neumann algebras and sharp dependence up to constants on dimension and distance for states. |
| argument | [Argument](#argument) | Polarization, square roots, Fourier estimate, matrix formula, dyadic bound, pure states and rank-one perturbations. |
| dependency | [C1260](Yin_C_A1260_v1.md#decision-reviewed-overlap-formula) | Overlap, relative modular measure, quadratic dependence on the mark, mass, first moment and both complex powers. |
| dependency | [C1257](Yin_C_A1257_v1.md#decision-reviewed-decreasing-projection) | State projections, trace compression and the translation formula. |
| dependency | [Hia20 U004](../audits/literature/Hia20/Yin_U004.md#hia20-u004) | Standard form, (12.9), positivity of pairings, predual and cyclicity. |
| dependency | [Tao, Corollary 1.7.23](../literature/pdf/Tao11--author-preliminary.pdf#page=222) | Interchange of absolutely integrable scalar integrals on completed measure spaces. |

### Decision reviewed-logarithmic-modulus

| Field | Value |
| --- | --- |
| date | 2026-12-22T09:01 |
| status | proved |
| reason | I accept R1212 on both inequalities, the sharp order in distance and matrix size, and the [identification of the matrix expression](../audits/reviews/Yin_R_A1212_v1.md#sources-and-comparisons). This determines the order of the upper modulus, without claiming an optimal leading constant. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two inequalities on arbitrary von Neumann algebras and sharp dependence up to constants on dimension and distance for states. |
| argument | [Argument](#argument) | Polarization, square roots, Fourier estimate, matrix formula, dyadic bound, pure states and rank-one perturbations. |
| dependency | [C1260](Yin_C_A1260_v1.md#decision-reviewed-overlap-formula) | Overlap, relative modular measure, quadratic dependence on the mark, mass, first moment and both complex powers. |
| dependency | [C1257](Yin_C_A1257_v1.md#decision-reviewed-decreasing-projection) | State projections, trace compression and the translation formula. |
| dependency | [Hia20 U004](../audits/literature/Hia20/Yin_U004.md#hia20-u004) | Standard form, (12.9), positivity of pairings, predual and cyclicity. |
| dependency | [Tao, Corollary 1.7.23](../literature/pdf/Tao11--author-preliminary.pdf#page=222) | Interchange of absolutely integrable scalar integrals on completed measure spaces. |
| review | [R1212](../audits/reviews/Yin_R_A1212_v1.md#finding) | Full statement and proof, including the singular terms, truncation and the interlacing examples at prescribed distances, all four declared inputs and both comparisons. |
