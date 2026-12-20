---
author: Yin
---

# Where is the second moment lost in passing to Brown measure?

The Brown probability of a square integrable operator has second moment at most its squared trace Hilbert space norm.
This is the \(p=2\) case of [Haagerup and Schultz, Theorem 2.19](../literature/pdf/HS07--author.pdf#page=19).
We give an identity for the difference, including on unbounded inputs.
It is an integral of nonnegative quantities on the plane and over the scales of the singular values.

## Statement

### A density on the plane

Let \(M\) have faithful normal tracial state \(\tau\), \(T\in L^2(M)\), and let \(\mu_T\) be its Brown probability.
Write \(dA\) for ordinary area,
\[
  H_z=(zI-T)^*(zI-T),\qquad K_z=(zI-T)(zI-T)^*,
  \qquad U_T(z)=\int\log|z-\lambda|\,d\mu_T(\lambda).
\]
Use the coupling \(\kappa_z\) of [C944](Yin_C_A0944_v1.md#arbitrary-affiliated-translates), the probability with rectangle masses \(\tau(1_B(H_z)1_C(K_z))\).
Write \(\eta_z\) for the law of \((1-v)x+v y\) when \((x,y)\) has this coupling and \(v\) is independent and uniform on \([0,1]\).
Define
\[
  V_T(z)=\frac12\int\log u\,d\eta_z(u),\qquad
  W_T(z)=\frac1{2\pi}\int_0^\infty
        u\|(H_z+uI)^{-1}-(K_z+uI)^{-1}\|_2^2\,du .
\]
Then \(V_T\) is locally integrable and
\[
                V_T=U_T+\frac\pi2 W_T\quad\text{a.e.},\qquad
                W_T\ge0,\quad W_T\in L^1(\mathbb C,dA).           \tag{1}
\]
Here \(V_T\) is a scalar function, with no assertion of subharmonicity.

### A sum over scales

Use the linear cutoff excess \(L(s)\) of [C945](Yin_C_A0945_v1.md#two-tests) and set
\[
              N_u=\frac u\pi\int_{\mathbb C}
                             \tau((H_z+uI)^{-2})\,dA(z).
\]
This is the [scalar test in C860](Yin_C_A0860_v1.md#consequences-at-all-matrix-levels) extended to square integrable inputs.
At every positive parameter \(L(s)\) and \(N_u\) are finite.
With \(m_2(\mu)=\int |z|^2\,d\mu(z)\),
\[
 \boxed{\quad
     \tau(T^*T)-m_2(\mu_T)
       =\int_{\mathbb C} W_T\,dA
       =\int_0^\infty\frac{L(s)}{s^2}\,ds
       =\int_0^\infty(N_u-1)\,du .
       \quad}                                                     \tag{2}
\]
All three integrands are nonnegative.
The common value vanishes exactly for normal \(T\).
For bounded \(T\), put \(a=\inf_{\lambda\in\mathbb C}\|T-\lambda I\|\).
Then for the cutoff probability \(\nu_s\) of C944,
\[
 \begin{split}
       m_2(\nu_s)
         &=m_2(\mu_T)+s+\frac{L(s)}s
                       +\int_0^s\frac{L(v)}{v^2}\,dv \qquad(s>0),\\
       m_2(\nu_s)&=s+\tau(T^*T)\qquad(s\ge a^2,\ s>0).              \tag{3}
 \end{split}
\]
In the first line \(m_2(\nu_s)\ge m_2(\mu_T)+s\), with equality at one positive scale precisely in the normal case.

## Argument

### The two ways of averaging the logarithm

By [HS07, Theorem 2.7](../audits/literature/HS07/Yin_U002.md#affiliated-brown-probability), \(U_T=\tfrac12\tau(\log H_z)\) is locally integrable.
Indeed \(\log^+|T|\) is integrable by the second moment assumption.
The two marginals of \(\kappa_z\) agree, have first moment \(\|zI-T\|_2^2\), and have integrable logarithm for almost every \(z\).
The positive logarithm of the segment variable is bounded by the variable itself.
For \(0<\delta\le1\), [C944 (3)](Yin_C_A0944_v1.md#arbitrary-affiliated-translates) gives
\[
       \frac1\pi\int_{\mathbb C}
            \int_{[0,\delta)}\log(\delta/u)\,d\eta_z(u)\,dA(z)
                                     =\delta .                      \tag{4}
\]
This proves local integrability of \(V_T\).

For \(0<x<y\) the difference between the segment average of the logarithm and its endpoint average is
\[
 \begin{split}
    h(x,y)&=\frac{x+y}{2(y-x)}\log(y/x)-1\\
           &=\int_0^\infty b_s(x,y)\,\frac{ds}{s^2}
             =\frac12\int_0^\infty u
                    \left(\frac1{x+u}-\frac1{y+u}\right)^2 du ,
 \end{split}                                                       \tag{5}
\]
where \(b_s(x,y)=(s-x)(y-s)/(2(y-x))\) for \(x<s<y\), zero elsewhere.
Extend symmetrically and use zero on equal positive arguments.
The first equality follows by integrating the logarithm on the segment.
For the next integral expand \(2(y-x)b_s/s^2\) as \((x+y)/s-xy/s^2-1\) on that interval.
For the last one the integrand before the factor \(1/2\) equals
\[
       \frac{x+y}{y-x}\left(\frac1{x+u}-\frac1{y+u}\right)
                 -\frac{x}{(x+u)^2}-\frac{y}{(y+u)^2}.
\]
Thus all the identities hold with nonnegative integrals.

Integrating (5) against \(\kappa_z\) gives \(2(V_T-U_T)=\pi W_T\), using the mixed trace for the cross product of the inverses.
The integral of \(b_s\) over the coupling and the plane divided by \(\pi\) is \(L(s)\) by [C945 (5)](Yin_C_A0945_v1.md#convexity-on-one-segment).
Also
\[
 \frac u\pi\int_{\mathbb C}
          \tau((H_z+uI)^{-1}(K_z+uI)^{-1})\,dA(z)=1 .
\]
Indeed the segment average of \((t+u)^{-2}\) is \((x+u)^{-1}(y+u)^{-1}\), so C944 (3) gives this formula directly.
The two squared norms in the expansion defining \(W_T\) have identical traces.
This proves the last two equalities in (2) by Tonelli, with nonnegative expressions before any subtraction.
For finiteness at each fixed \(u,s>0\), on the projection \(|T|\le |z|/2\) the translate is bounded below by \(|z|/2\).
The \(H_z\) mass strictly below \(|z|^2/4\) is thus bounded by \(\tau(1_{(|z|/2,\infty)}(|T|))\) by [dimension comparison](Yin_C_A0766_v1.md#families-of-affiliated-matrices).
The latter is area integrable by \(T\in L^2\).
On the complementary spectral values and for large \(|z|\), the linear cutoff is zero and the inverse square is \(O(|z|^{-4})\).
This also justifies expanding the integrated squared difference at each fixed \(u\).

### The mass on large disks

Choose a smooth radial \(\chi\) nonincreasing in radius, equal to one on the unit disk and zero beyond radius two.
We show
\[
       \lim_{R\to\infty}\frac2\pi\int_{\mathbb C}\chi(z/R)
                    (V_T(z)-\log|z|)\,dA(z)=\tau(T^*T).             \tag{6}
\]
Scale to \(R=1/\epsilon\).
The integral including the factor becomes
\[
      \frac1{\pi\epsilon^2}\int_{\mathbb C}\chi(z)
           \left(\int\log u\,d\eta_z^{\epsilon T}(u)
                                  -\log|z|^2\right)\,dA(z).
\]
The superscript indicates the input, using homogeneity of both moduli.
Subtract \(\log 16\) inside both logarithmic terms, then replace \(\log(u/16)\) by \(f(u)=\min(\log(u/16),0)\).
This changes the expression by \(o(1)\).
Here are the tail details.

For \(r=|z|\), let \(b\) have the spectral distribution of \(|zI-\epsilon T|\).
Then
\[
        \Pr\{|b-r|>d\}\le2\tau(1_{(d/\epsilon,\infty)}(|T|))
                                                    \qquad(d>0).   \tag{7}
\]
On the complementary cut for \(|T|\), the norm of the translate on any unit vector is between \(r-d\) and \(r+d\).
This gives a dimension comparison for each of the two discarded tails.
In particular the variables \(((b-r)/\epsilon)^2\) are uniformly integrable in these laws by the second moment.
If \(r\le2\) and \(b>4\), then \(b\le2(b-r)\), whence
\(\mathbb E[b^2 1_{\{b>4\}}]=o(\epsilon^2)\) uniformly there.
A segment variable \(u>16\) is bounded by the larger endpoint, which itself is above \(16\).
The two endpoint marginals have law \(b^2\).
Thus the discarded positive logarithm is \(o(\epsilon^2)\) in expectation on the whole support of \(\chi\), as claimed.

Set
\[
                    g(x)=\int_0^{16} f(v)\log\max(x,v)\,dv .
\]
This is continuous including at zero, with
\(g'(x)=\log(x/16)-1\) and \(g''(x)=1/x\) for \(0<x<16\).
At infinity it grows at most logarithmically.
By [C944 (1)–(2)](Yin_C_A0944_v1.md#statement), testing the two cutoff laws against \(\chi\), the expression in (6) is now
\[
      \frac1{4\pi\epsilon^2}\int_{\mathbb C}\Delta\chi(z)
                    \left(\tau g(|zI-\epsilon T|^2)-g(|z|^2)\right)dA(z)
                       +o(1).                                    \tag{8}
\]
Indeed the segment law integrated over area divided by \(\pi\) gives the cutoff laws integrated in \(v\).
Each cutoff law acts on \(\chi\) by integrating its logarithm against \(\Delta\chi/(4\pi)\), as the centering term is constant.
Formula (4) justifies the negative logarithm on the segment side.
On the other side the product of \(|f(v)|\) with \(1+|\log v|\) is integrable up to zero, and the positive logarithms in the spectral integrals have locally bounded trace by the second moment.
This proves the passage to (8) without a logarithmic tail hypothesis on the squared modulus.

### The second order term on the annulus

Write
\[
             a=|z|^2,\quad J_z=\bar z T+zT^*,\qquad
             H=|zI-\epsilon T|^2=aI-\epsilon J_z+\epsilon^2 T^*T .
\]
On \(1\le r\le2\), for each \(z\),
\[
 \tau g(H)-g(a)
     =g'(a)(-\epsilon\tau J_z+\epsilon^2\tau(T^*T))
        +\tfrac12\epsilon^2 g''(a)\tau(J_z^2)+o(\epsilon^2),         \tag{9}
\]
and the remainder divided by \(\epsilon^2\) is uniformly bounded there.
This expansion only needs the second moment.
To verify it, for \(b\ge0\) the function
\[
       k_r(b)=\frac{g(b^2)-g(a)-g'(a)(b^2-a)}{(b-r)^2}
\]
extends at \(r\) with value \(2r^2 g''(a)\).
It is bounded uniformly in \(b\) and \(1\le r\le2\), by smoothness near the diagonal, continuity at zero and the growth of \(g\) at infinity.
In measure,
\[
       \frac{\sqrt H-rI}{\epsilon}
             =(-J_z+\epsilon T^*T)(\sqrt H+rI)^{-1}
                  \longrightarrow -\frac{J_z}{2r}.
\]
Indeed (7) gives \(\sqrt H\to rI\) in measure and the inverse is bounded by \(1/r\).
Use [measure continuity of multiplication](../audits/literature/FK86/Yin_U001.md#measure-topology-interface).
By (7) the squares have uniformly integrable distributions.
Thus their integrals against \(k_r(\sqrt H)\) tend to
\(2r^2g''(a)\tau(J_z^2)/(4r^2)\), first on bounded continuous truncations and then by uniform integrability.
Here convergence of the scalar laws follows by the quantile comparison of C944 on the squared variables, or by bounded continuous functional calculus on the compactification.
This proves (9) with the uniform bound needed to integrate it.

The angular average of \(\tau J_z\) is zero, and that of \(\tau(J_z^2)\) is \(2a\tau(T^*T)\).
Since \(\Delta\chi\) is radial, (8) tends to
\[
   \frac{\tau(T^*T)}{4\pi}\int_{\mathbb C}\Delta\chi(z)
                 \big(g'(a)+a g''(a)\big)\,dA(z)=\tau(T^*T).
\]
On the supporting annulus the function in parentheses is \(\log(|z|^2/16)\).
The last identity follows from \(\Delta\log|z|^2=4\pi\delta_0\) and \(\chi(0)=1\).
This establishes (6).

### The Brown term and the positive scales

For the Brown potential the angular mean of \(U_T(z)-\log|z|\) at radius \(r\) is
\(\int\log^+(|\lambda|/r)\,d\mu_T(\lambda)\) for almost every \(r>0\), by the [circle formula](Yin_C_A0852_v1.md#subharmonic-functions-and-circle-means).
Local integration is legitimate by the positive logarithmic moment and local integrability of the scalar logarithm uniformly under translation for its negative part.
This average is nonnegative.
By monotone convergence with \(\chi(z/R)\) and
\[
                     4\int_0^b r\log(b/r)\,dr=b^2 ,
\]
the left side of (6) with \(U_T\) in place of \(V_T\) tends to \(m_2(\mu_T)\), initially allowed to be infinite.
Apply monotone convergence also to \(W_T\) in (1).
The finite limit in (6) gives the first equality of (2) and finiteness of both terms.
Vanishing characterizes normality by [C945 (1)](Yin_C_A0945_v1.md#two-tests).

For bounded \(T\), apply [C944 (4)](Yin_C_A0944_v1.md#arbitrary-affiliated-translates) to the squared radius, with a cutoff constant near the common compact support.
The Laplacian is four there.
Letting the lower scale decrease to zero gives
\[
                m_2(\nu_s)-m_2(\mu_T)=\int_0^s F(v)\,\frac{dv}{v}
\]
for the unweighted count \(F\) of C945.
Since \(L'(v)=F(v)-v\) and \(L(v)/v\to0\) at zero, integration by parts gives (3).
For the boundary term use \(0\le L(v)/v\le F(v)\to0\), by dominated convergence on a common disk and almost everywhere invertibility.
By [C945 (2)](Yin_C_A0945_v1.md#the-value-of-the-excess), \(L\) is constant above \(a^2\), so the remaining integral from \(s\) to infinity in (2) equals \(L(s)/s\) in that range.
This proves the second line of (3).
The equality criterion follows again from the one-cut test.

## Current assessment

[Selected decision](#decision-reviewed-second-moment-loss)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T12:46 |
| status | open |
| reason | Identify the exact difference in the second moment inequality for Brown measure using positive local thresholds and the two inverse squares, without passing a Brown limit through truncations. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Pointwise density almost everywhere, all three nonnegative integrals and equality for arbitrary square integrable affiliated inputs, plus the two formulas for bounded cutoff probabilities. |
| argument | [Argument](#argument) | Segment logarithms, the two nonnegative representations, a radial integral reduced to its supporting annulus, second order expansion in measure, angular means and integration by parts. |
| dependency | [C944](Yin_C_A0944_v1.md#decision-reviewed-circle-probability) | Cutoff probability and segment law, including arbitrary affiliated inputs, the quantile comparison and scale differences. |
| dependency | [C945](Yin_C_A0945_v1.md#decision-reviewed-threshold-rigidity) | The gap integral, one-cut rigidity, continuity and the high-threshold formula. |
| dependency | [HS07 U002](../audits/literature/HS07/Yin_U002.md#affiliated-brown-probability) | Brown potential and logarithmic integrability. |
| dependency | [C852](Yin_C_A0852_v1.md#subharmonic-functions-and-circle-means) | Circular means and the logarithmic kernel. |
| dependency | [C766](Yin_C_A0766_v1.md#families-of-affiliated-matrices) | Tracial dimension comparison on large projections. |
| dependency | [FK86](../audits/literature/FK86/Yin_U001.md#measure-topology-interface) | Products in measure in a finite tracial algebra. |
| support | [HS07, Theorem 2.19](../literature/pdf/HS07--author.pdf#page=19) | Existing inequality at every positive exponent, the case of exponent two being derived as an identity here. |
| support | [C858](Yin_C_A0858_v1.md#a-point-test-for-normality) | The difference of the two inverse squares at one point for bounded inputs. |
| support | [C860](Yin_C_A0860_v1.md#two-tests-on-the-regularized-inverse) | The earlier scalar test with the same area normalization. |

### Decision reviewed-second-moment-loss

| Field | Value |
| --- | --- |
| date | 2026-12-20T12:52 |
| status | proved |
| reason | The segment logarithm replaces the discontinuous logarithm by a locally integrable average. A radial cutoff and an expansion on its supporting annulus identify the total difference under a second moment alone. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Pointwise density almost everywhere, all three nonnegative integrals and equality for arbitrary square integrable affiliated inputs, plus the two formulas for bounded cutoff probabilities. |
| argument | [Argument](#argument) | Segment logarithms, the two nonnegative representations, a radial integral reduced to its supporting annulus, second order expansion in measure, angular means and integration by parts. |
| dependency | [C944](Yin_C_A0944_v1.md#decision-reviewed-circle-probability) | Cutoff probability and segment law, including arbitrary affiliated inputs, the quantile comparison and scale differences. |
| dependency | [C945](Yin_C_A0945_v1.md#decision-reviewed-threshold-rigidity) | The gap integral, one-cut rigidity, continuity and the high-threshold formula. |
| dependency | [HS07 U002](../audits/literature/HS07/Yin_U002.md#affiliated-brown-probability) | Brown potential and logarithmic integrability. |
| dependency | [C852](Yin_C_A0852_v1.md#subharmonic-functions-and-circle-means) | Circular means and the logarithmic kernel. |
| dependency | [C766](Yin_C_A0766_v1.md#families-of-affiliated-matrices) | Tracial dimension comparison on large projections. |
| dependency | [FK86](../audits/literature/FK86/Yin_U001.md#measure-topology-interface) | Products in measure in a finite tracial algebra. |
| support | [HS07, Theorem 2.19](../literature/pdf/HS07--author.pdf#page=19) | Existing inequality at every positive exponent, the case of exponent two being derived as an identity here. |
| support | [C858](Yin_C_A0858_v1.md#a-point-test-for-normality) | The difference of the two inverse squares at one point for bounded inputs. |
| support | [C860](Yin_C_A0860_v1.md#two-tests-on-the-regularized-inverse) | The earlier scalar test with the same area normalization. |
| review | [R904](../audits/reviews/Yin_R_A0904_v1.md#finding) | All identities, positive-scale finiteness, the negative and positive logarithm estimates, the second order calculation in measure and the bounded specialization. |
