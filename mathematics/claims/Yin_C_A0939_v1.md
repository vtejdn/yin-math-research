---
author: Yin
---

# An arbitrarily slow loss at the critical resolvent exponent

Place two free normal operators with uniform area laws on the diagonal of an upper triangular matrix.
The entry above the diagonal is determined by a bounded function of the distance between the two spectral coordinates.
One integral decides whether the matrix is similar to a normal operator, even if the similarity is allowed to be unbounded.
The same integral truncated at scale \(1/t\) gives the factor by which the area tail of the inverse at height \(t\) can exceed a constant times \(t^{-2}\).

## Statement

### A family on the square

Write \(K=[0,1]+i[0,1]\) with Lebesgue area \(\mu\), a probability measure.
Let \(A,B\) be the coordinate functions in two free copies of \(L^\infty(K,\mu)\) in their tracial free product \((M,\tau)\).
Use the linear isometry
\[
           V:L^2(K\times K)\to L^2(M),\qquad
                  f(x)g(y)\longmapsto f(A)g(B)
\]
where the displayed order matters.
For any bounded measurable \(w:[0,\sqrt2]\to\mathbb C\), define
\[
       W=V(w(|x-y|)),\qquad
       T=\begin{pmatrix}A&W\\0&B\end{pmatrix},\qquad
       H(t)=1+\int_{1/t}^1 |w(r)|^2\,\frac{dr}{r}\quad(t\ge1).
\]
Then \(W\) is bounded.
The following are equivalent.

1. \(T\) is similar to a normal affiliated operator by a unit of \(M_2(L^0(M))\).
2. \(T\) is similar to \(\operatorname{diag}(A,B)\) by a bounded upper triangular matrix with identity diagonal and bounded inverse.
3. \(H\) is bounded on \([1,\infty)\).

The Brown probability of \(T\) is \(\mu\) for every \(w\).

### Tails and their sharpness

Use the normalized trace \(\sigma\) on \(M_2(M)\).
For every \(z\in\mathbb C\) the affiliated resolvent \(R(z)=(zI-T)^{-1}\) exists.
There are constants \(c,C>0\) and \(t_0\ge1\) depending at most on \(w\) such that for \(t\ge t_0\),
\[
 \begin{split}
       \sigma(1_{(t,\infty)}(|R(z)|))&\le C\,H(t)/t^2
                                       &&(z\in\mathbb C),\\
       \sigma(1_{(t,\infty)}(|R(z)|))&\ge c\,H(t)/t^2
                                       &&(z\in [1/4,3/4]+i[1/4,3/4]).
 \end{split}                                                       \tag{1}
\]
The same two-sided order holds for the integral of the tail over the plane.
In particular the \(p\)-th trace moments are locally area integrable for every \(0<p<2\), even in the nonsimilar case.
With \(w=1\) the matrix has the identity above the diagonal and \(H(t)=1+\log t\).

For every prescribed \(m(t)\to+\infty\), there is an example failing condition 1 with \(H(t)\to\infty\) and \(H(t)\le m(t)\) for all sufficiently large \(t\).
Thus the critical bound in the [area test of C938](Yin_C_A0938_v1.md#two-charts) cannot in general be replaced by \(O(m(t)/t^2)\), even for a bounded input, one fixed disk containing the ordinary spectrum and identity weights.
This conclusion concerns a single resolvent in the finite plane as in (3) there.
For these examples its integrated positive-part tail has order \(H(t)/t\).

## Argument

### A norm bound for the kernel

The \(L^2\) isometry on finite sums follows by cyclicity and freeness of the two factors, since \(\tau(f(A)g(B))=\tau(f(A))\tau(g(B))\).
For a kernel \(k\) put
\[
      c(k)^2=\operatorname*{ess\,sup}_{y}\int |k(x,y)|^2\,d\mu(x),
      \qquad
      r(k)^2=\operatorname*{ess\,sup}_{x}\int |k(x,y)|^2\,d\mu(y).
\]
Then
\[
                         \|V(k)\|\le c(k)+r(k).                     \tag{2}
\]
To see this first let \(k\) be a rectangle step function with coefficients \(k_{ij}\) on \(E_i\times F_j\) for two finite partitions.
Put \(e_i=1_{E_i}(A), f_j=1_{F_j}(B)\).
Use the [free product Hilbert space](Yin_C_A0839_v1.md#gluing-the-tracial-data) over the scalars and let \(P\) be the projection onto reduced words beginning with the second factor.
Then
\[
       \|e_i P\xi\|^2=\mu(E_i)\|P\xi\|^2,\qquad
       \|f_j(I-P)\xi\|^2=\mu(F_j)\|(I-P)\xi\|^2 .
\]
Indeed the respective left actions start on the vacuum coordinate of the indicated factor, including the empty word for the second equality.
In \(V(k)=\sum_{ij}k_{ij}e_i f_j\) insert \(P+(I-P)\) between the projections.
For the first term, the output spaces \(e_i H_{\rm tr}\) in the tracial representation \(H_{\rm tr}=L^2(M)\) are orthogonal.
Its squared norm on \(\xi\) is therefore
\[
  \sum_i\mu(E_i)\left\|P\sum_j k_{ij} f_j\xi\right\|^2
      \le\sum_j\left(\sum_i\mu(E_i)|k_{ij}|^2\right)\|f_j\xi\|^2
      \le c(k)^2\|\xi\|^2 .
\]
For the adjoint of the second term interchange the roles and use \(I-P\), obtaining \(r(k)\).
Approximating \(k\) in square norm by averages on refining dyadic rectangle partitions proves (2).
Indeed the two bounds cannot increase under these averages by Cauchy–Schwarz, and uniform operator bounds pass to the square norm limit by the singular tail test.
The same approximation gives
\[
        f(A)V(k)g(B)=V(f(x)k(x,y)g(y))
\]
for all bounded scalar functions \(f,g\).
This proves boundedness of \(W\).
The Brown formula follows from the [invariant corner identity](../audits/literature/HS07/Yin_U002.md#invariant-corners) with the two equal corner weights.

### Separating the two spectra on small sets

If condition 3 holds, the kernel
\[
                       k(x,y)=\frac{w(|x-y|)}{x-y}
\]
has both bounds in (2) finite by polar integration around either variable.
Then \(Y=V(k)\) is bounded and \(A Y-YB=W\).
Conjugating \(T\) on the left by \(\left(\begin{smallmatrix}I&Y\\0&I\end{smallmatrix}\right)\) and on the right by its inverse gives the diagonal matrix.
This proves condition 2, which implies condition 1.

Suppose condition 1 holds.
The affiliated normal representative is bounded by [C870](Yin_C_A0870_v1.md#an-affiliated-normal-image-of-a-bounded-element-is-bounded).
The invariant first coordinate has an invariant complement in affiliated columns.
Indeed its image by the similarity is a summand by [C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns).
The projection onto this summand is invariant for the bounded normal representative and hence reduces it in finite trace.
To check the last step, for an invariant projection \(p\) and bounded normal \(N\), compare \(\|Np\|_2^2=\|pN\|_2^2\) with \(\|pNp\|_2^2\).
Thus the orthogonal projection commutes with the representative.
Pulling it back gives an idempotent commuting with \(T\) with image exactly the first summand.
It has the form \(\left(\begin{smallmatrix}I&Y\\0&0\end{smallmatrix}\right)\).
Consequently there is an affiliated solution of \(A Y-Y B=W\).

For Borel sets \(E,F\subset K\) at positive distance this forces
\[
             1_E(A)\,Y\,1_F(B)
                    =V\!\left(1_E(x)1_F(y)\frac{w(|x-y|)}{x-y}\right).
                                                                      \tag{3}
\]
Indeed the right side is a bounded solution of the cut equation.
The difference \(D\) is supported on those two corners and satisfies \(A D=D B\).
By the [intertwining identity of C869](Yin_C_A0869_v1.md#intertwiners-and-corners), applied to the two bounded normal operators, \(1_E(A)D=D1_E(B)=0\).
Equivalently, on pieces separated by a disk use powers of the distance to its center and take a measure limit.
In particular the right sides in (3) must be bounded in measure uniformly over all such pairs by truncating \(Y\) once.

### Why the integral must converge

Assume \(H(n)\to\infty\).
For \(n\ge4\) divide the unit square into \(n^2\) equal subsquares and remove a strip of width \(\delta/n\) along the inside of each small boundary, leaving closed squares.
Here \(0<\delta<1/4\) will be chosen independently of \(n\).
Color the retained squares independently in two colors with probability one half each, and let \(E,F\) be the respective unions.
Each retained pair at distance at least \(2/n\) belongs to distinct small squares.
The discarded area is at most \(4\delta\), and the probability of such a pair belonging to \(E\times F\) in that order is \(1/4\).
The integral of \(|w(|x-y|)|^2/|x-y|^2\) on all of \(K^2\) with this last distance restriction is bounded below by \(c_0 H(n)-C_0\) with \(c_0>0\) absolute.
Indeed take \(x\) in the middle half square and integrate in circles from \(2/n\) to \(1/4\) for large \(n\).
The missing intervals in the definition of \(H\) cost only a constant depending on \(\|w\|_\infty\).
Each row and column integral with distance at least \(2/n\) is at most \(C_1 H(n)\) by polar integration.
Removing the two sets of strips therefore costs at most \(8\delta C_1 H(n)\).
Choose \(\delta\) so small that this is at most \(c_0 H(n)/2\).

Some choice of the colors gives the kernel \(k_n\) in (3) with \(\|V(k_n)\|_2^2\ge c_2 H(n)\) for all sufficiently large \(n\), by the isometry and the average just computed.
The actual separation is at least \(2\delta/n\), so its row and column integrals of the squared modulus are at most \(C_2 H(n)\), with a new constant for the extra fixed ratio of distances.
Hence (2) gives \(\|V(k_n)\|^2\le4C_2 H(n)\).
Splitting the squared trace below and above \(c_2 H(n)/2\) for the squared modulus shows that at least \(c_2/(8C_2)\) of the trace lies above that level.
This violates the uniform measure bound following (3).
Thus condition 1 forces condition 3.

### An upper bound for every parameter

The normal diagonal resolvents exist as affiliated operators for every \(z\), since the input probability has no atoms.
The inverse of the triangular matrix has these diagonal resolvents and upper entry
\[
                        (zI-A)^{-1}W(zI-B)^{-1}.
\]
In each corner keep only the spectral points at distance at least \(1/u\) from \(z\), for \(u\ge2\).
Use the corresponding two-by-two diagonal projection on both sides of \(R(z)\).
Its complement has normalized trace at most \(\pi/u^2\), so the compression costs at most \(2\pi/u^2\) in rank.
The diagonal norms after compression are at most \(u\), and the upper entry is \(V(k_{z,u})\) with
\[
        k_{z,u}(x,y)=
      \frac{1_{\{|z-x|\ge1/u,\ |z-y|\ge1/u\}}\,w(|x-y|)}
                {(z-x)(z-y)} .
\]
We claim the bound
\[
         r(k_{z,u})^2,\ c(k_{z,u})^2\le C_3 u^2 H(u) .             \tag{4}
\]
Fix a retained \(x\) and put \(a=|z-x|\).
For \(|z-y|>2a\), \(|x-y|\) lies between \(|z-y|/2\) and \(3|z-y|/2\), and is greater than \(a\).
Integration around \(x\) gives a bound \(C H(u)\) for the integral in \(y\) before the factor \(1/a^2\).
For \(1/u\le |z-y|\le2a\) it gives at most \(2\pi\|w\|_\infty^2\log(2ua)\) by integration around \(z\).
Since \(ua\ge1\), dividing by \(a^2\) gives (4).
The other bound follows by exchanging the two variables.

Thus the compressed matrix has norm at most \(C_4 u\sqrt{H(u)}\) by (2), where \(C_4\ge1\).
Set \(u=t/(C_4\sqrt{H(t)})\), which tends to infinity since \(H(t)=O(1+\log t)\).
As \(u\le t\), the norm bound is at most \(t\).
The rank cost proves the first inequality of (1) by [the singular tail estimate](Yin_C_A0766_v1.md#families-of-affiliated-matrices).

### Lower bound and examples

If \(H\) is bounded, the compression to the first diagonal entry gives the lower bound in (1) by the area of a disk of radius \(1/t\).
For \(H\) unbounded and \(z\) in the middle half square compress the upper entry on the left further to
\[
                          1/u\le|z-x|\le2/u .
\]
Call this compressed entry \(D\).
For each such \(x\) and large \(u\), the annulus \(6/u\le |x-y|\le1/8\) lies in the square, is retained by the right compression and has \(|z-y|\le(4/3)|x-y|\).
Its integral in the squared kernel gives at least \(c_3 u^2 H(u)\) after increasing the lower bound on \(u\), because the omitted intervals in \(H(u)\) cost a constant.
Integration over \(x\), (2) and (4) yield
\[
       \|D\|_2^2\ge c_4 H(u),\qquad \|D\|^2\le C_5 u^2 H(u),
                      \qquad \operatorname{rk}D\le3\pi/u^2 .
\]
Here the entry uses \(\tau\).
Choose \(c_5>0\) so small that \(3\pi c_5^2<c_4/2\).
The squared trace up to height \(c_5 u\sqrt{H(u)}\) for the modulus is at most \(c_4 H(u)/2\).
The trace of the upper tail is therefore at least \(c_4/(2 C_5 u^2)\).
The full matrix has at least half that much normalized tail there since multiplying on both sides by projections cannot increase singular tails in the same ambient trace.

Take \(u=2t/(c_5\sqrt{H(t)})\).
For all sufficiently large \(t\) one has \(u\le t\) and
\[
        H(t)-H(u)\le\|w\|_\infty^2\log(t/u)=o(H(t)).
\]
Thus the preceding height is at least \(t\), and the lower bound in (1) follows.
Outside a fixed large disk the ordinary resolvent is uniformly bounded, so the area assertion follows too.
Integrating the tails with \(p t^{p-1}\) proves the moment assertion.
For the positive-part tail integrate (1) over heights from \(t\) to infinity, using \(H(s)\le H(t)+\|w\|_\infty^2\log(s/t)\) for \(s\ge t\), and just \([t,2t]\) for the lower bound.

For arbitrarily slow divergence choose increasing \(L_j\to\infty\), \(j\ge1\), separated by at least two and with \(L_1\ge1\), so that \(m(t)\ge j+1\) for all \(t\ge\exp L_j\).
Let \(w\) be the indicator of the union of the radial intervals
\([e^{-L_j-1},e^{-L_j}]\).
Once \(t\ge\exp L_1\), if exactly \(j\) intervals have been reached, \(H(t)\le j+1\le m(t)\).
Each completed interval adds one, proving divergence and the claimed sharpness.

## Current assessment

[Selected decision](#decision-reviewed-free-area-tail)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T12:01 |
| status | open |
| reason | Test the critical planar exponent on a bounded triangular operator with diffuse normal entries and a free product coefficient whose radial singularity can be chosen. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All bounded measurable radial profiles, equivalence for bounded and affiliated similarities, Brown probability, uniform and integrated tail estimates, moment tests and arbitrarily slow losses. |
| argument | [Argument](#argument) | Free product norm estimate, intertwining on separated spectral sets, random colored squares, estimates on the retained shell, both directions in the tail bound and the sparse annulus construction. |
| dependency | [C839](Yin_C_A0839_v1.md#gluing-the-tracial-data) | Two tracial free factors over scalars, reduced words and their tracial Hilbert space. |
| dependency | [C870](Yin_C_A0870_v1.md#an-affiliated-normal-image-of-a-bounded-element-is-bounded) | A normal affiliated representative of a bounded input is bounded. |
| dependency | [C869](Yin_C_A0869_v1.md#intertwiners-and-corners) | Intertwining of spectral projections by affiliated solutions for the two bounded normal entries. |
| dependency | [C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Invariant summands and transport by an affiliated unit. |
| dependency | [C766](Yin_C_A0766_v1.md#families-of-affiliated-matrices) | Rank cuts and tail comparison. |
| dependency | [HS07 U002](../audits/literature/HS07/Yin_U002.md#invariant-corners) | Brown probability of a triangular matrix under the normalized trace. |
| support | [C938](Yin_C_A0938_v1.md#two-charts) | Comparison with the single-disk area test. |

### Decision reviewed-free-area-tail

| Field | Value |
| --- | --- |
| date | 2026-12-20T12:05 |
| status | proved |
| reason | One truncated radial integral governs the upper and lower bounds. If it diverges, compressions of a putative affiliated solution on separated sets fail uniform boundedness in measure. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All bounded measurable radial profiles, equivalence for bounded and affiliated similarities, Brown probability, uniform and integrated tail estimates, moment tests and arbitrarily slow losses. |
| argument | [Argument](#argument) | Free product norm estimate, intertwining on separated spectral sets, random colored squares, estimates on the retained shell, both directions in the tail bound and the sparse annulus construction. |
| dependency | [C839](Yin_C_A0839_v1.md#gluing-the-tracial-data) | Two tracial free factors over scalars, reduced words and their tracial Hilbert space. |
| dependency | [C870](Yin_C_A0870_v1.md#an-affiliated-normal-image-of-a-bounded-element-is-bounded) | A normal affiliated representative of a bounded input is bounded. |
| dependency | [C869](Yin_C_A0869_v1.md#intertwiners-and-corners) | Intertwining of spectral projections by affiliated solutions for the two bounded normal entries. |
| dependency | [C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Invariant summands and transport by an affiliated unit. |
| dependency | [C766](Yin_C_A0766_v1.md#families-of-affiliated-matrices) | Rank cuts and tail comparison. |
| dependency | [HS07 U002](../audits/literature/HS07/Yin_U002.md#invariant-corners) | Brown probability of a triangular matrix under the normalized trace. |
| support | [C938](Yin_C_A0938_v1.md#two-charts) | Comparison with the single-disk area test. |
| review | [R897](../audits/reviews/Yin_R_A0897_v1.md#finding) | All bounded measurable profiles with no monotonicity assumption, the two similarity notions, the Brown probability and the one-disk comparison at every sufficiently large height. |
