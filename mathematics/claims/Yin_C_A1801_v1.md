---
author: Yin
---

# Uniform moments below two for three terms per level

For two levels over a torsion-free abelian kernel, three terms on each level suffice to reach the critical logarithmic moment two as a supremum, uniformly over actions, labels and coefficients.
For more terms a new exponent approaches one at reciprocal linear speed in the number of terms.
The estimates also control the change in logarithmic determinant when short relations agree.

I obtained the estimates on 24 December 2026 UTC for Yin's torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
They improve the uniform exponents in [C1790](Yin_C_A1790_v1.md#statement) and [C1792](Yin_C_A1792_v1.md#statement) for \(s\ge3\).
For fixed labels and action, [C1791](Yin_C_A1791_v1.md#statement) gives all moments below two regardless of the term count.

## Statement

Let \(H\) be torsion-free abelian, with any automorphism implemented by an infinite cyclic generator \(u\) in \(H\rtimes\langle u\rangle\).
Use the regular probability trace \(\tau\).
Fix \(s\ge3\) and write
\[
       \beta=\frac1{2(s-2)},\qquad p_s=\frac1{1-\beta},\qquad
       h=\frac32+\mathbf1_{\{s=3\}},\qquad L(t)=1+\log t .
\]
Let \(X=f-u g\ne0\) with \(f,g\in\mathbb C H\) each having at most \(s\) terms, and let \(b\) be the largest coefficient modulus after combining terms.
Then
\[
                \tau\mathbf1_{[0,b e^{-t}]}(|X|)
                       \le C_s t^{-p_s}L(t)^{3+4\mathbf1_{\{s=3\}}}
                                    \qquad(t\ge2).                    \tag{1}
\]
In particular \(X\) is injective and for \(0<p<p_s\) the \(p\)-th powers of \((-\log(|X|/b))_+\) are uniformly integrable.
For \(s=3\) one cannot include \(p=p_s=2\), even for a fixed integral example.

For one nonzero weight \(f\) as above, put \(F=\log|f|\) on the compact dual of \(H\) with Haar probability.
Write \(S_n\) for the sum along \(n\) successive iterates of the dual action as in [C1789](Yin_C_A1789_v1.md#statement), and use a bar for invariant conditional expectation.
Then
\[
                  \|S_n(F-\bar F)/n\|_2
                            \le C_s n^{-\beta} L(n)^h .              \tag{2}
\]
For \(f,g\ne0\), \(G=\log|g|\), and \(\ell(X)=\tau\log|X|\), one has
\[
             0\le \frac1n\mathbb E\max(S_n F,S_n G)-\ell(X)
                             \le C_s n^{-\beta} L(n)^h .             \tag{3}
\]

Suppose two groups of this form, marked by \(u\) and a list of kernel elements, agree about triviality of all words of length at most \(R\ge2\) in the markings and their inverses.
For the same formal sums on the two levels with at most \(s\) terms apiece in marked kernel elements or the identity, the two nonzero evaluations satisfy
\[
                       |\ell(X_1)-\ell(X_2)|
                                  \le C_s R^{-\beta} L(R)^h .         \tag{4}
\]
All constants here are uniform over the groups, labels and complex coefficients.

## Argument

### Approximation on one group

Normalize one nonzero weight to largest coefficient modulus one.
Multiply it by the inverse of one of its labels, leaving at most \(r=s-1\) difference labels \(x_i\), padding by zeros in additive notation.
By Haar pushforward we can work on the image subgroup \(G_0\) of the \(r\)-torus under these characters.
Its character group is torsion-free since each character pulls back injectively into \(H\).
For integer \(M\ge2\) there is a trigonometric polynomial \(P_M\) supported in the box \(B_M\) of [C1800](Yin_C_A1800_v1.md#statement) on the \(x_i\) with
\[
                         \|F-P_M\|_2\le C_s M^{-1/2} L(M).           \tag{5}
\]
For this single-group estimate we use a fixed kernel power.

Let \(B(t)\) denote the closed ball of radius \(t\) in the maximum coordinate distance on \(G_0\), and \(\nu\) its Haar probability measure on the group.
For \(b'\ge a'>0\),
\[
                 \nu(B(b'))\le C_r(b'/a')^r \nu(B(a')) .
\]
Indeed partition the ambient cube of representatives into cubes of side at most \(a'\), using only \(O_r((b'/a')^r)\) such cubes to cover \(B(b')\).
Each occupied piece lies in the translate of \(B(a')\) by one of its points.

Fix \(q=r+2\), \(m=\lfloor M/q\rfloor\) and use
\[
         K(v)=\prod_{i=1}^r
                 \left|\frac1m\sum_{j=0}^{m-1}e^{2\pi i jv_i}\right|^{2q}
\]
for \(M\ge2q\).
The kernel is bounded below by a positive constant depending on \(r\) on \(B(1/(10m))\), since the individual summands have real part at least \(1/2\) there.
For \(\delta=\max_i\|v_i\|_{\mathbb R/\mathbb Z}\) the geometric sum gives \(K(v)\le C_r(1+m\delta)^{-2q}\).
Consequently under the probability proportional to \(K\,d\nu\), the mean of \(\delta\) is at most \(C_r/m\), by summing on the annuli \(2^j/m\le\delta\le 2^{j+1}/m\), \(j\ge0\), and using the ball estimate.

By [C1798 (4)](Yin_C_A1798_v1.md#logarithmic-changes-under-a-short-translation) and the uniform first moment, the mean absolute change of \(F\) under translation by \(v\) is at most \(C_r\delta\log(2/\delta)\), also for \(\delta>1/100\).
Truncate \(F\) below at \(-4r L(M)\).
By [C1790 (4)](Yin_C_A1790_v1.md#sublevel-sets-independent-of-the-frequencies) the squared truncation error in mean is \(O_s(M^{-4})\).
The mean squared change of the truncated logarithm is at most \(C_s L(M)\delta\log(2/\delta)\) by its supremum bound.
Convolve the truncated function with the normalized kernel to get \(P_M\).
Jensen's inequality for the square and then concavity of \(\delta\log(2/\delta)\) give (5).
The Fourier support follows from the kernel degree in each coordinate.
For bounded \(M\) take zero, using the uniform second moment.

### Averaging the Fourier shells

On one orbit at most \(C_s M^{s-2}L(M)\) distinct frequencies from \(B_M\) occur by [C1800 (1)](Yin_C_A1800_v1.md#statement).
For \(M=2^j\), \(j\ge1\), put \(Q_M=P_M-P_{M/2}\), using \(P_1=0\).
The \(Q_M\) sum to \(F\) in \(L^2\) by (5), and have norms at most \(C_s M^{-1/2}L(M)\).
By [C1790 (7)](Yin_C_A1790_v1.md#how-many-frequencies-can-add-along-an-orbit) their contributions to the left side of (2) are at most
\[
             C_s M^{-1/2} L(M)
                      \min\{1,\,M^{(s-2)/2} L(M)^{1/2}/\sqrt n\}.
\]
Sum the second option for \(M\le n^{1/(s-2)}\).
Its power of \(M\) is \((s-3)/2\), giving a geometric bound for \(s>3\) and an additional factor \(L(n)\) for \(s=3\).
The first option on the remaining shells sums to \(O_s(n^{-\beta}L(n))\).
This gives (2) since undoing the normalization adds a constant to \(F\).

### The singular measure

Use the identification with stationary weights in [C1790](Yin_C_A1790_v1.md#the-two-levels).
For two nonzero weights the centered sum of \(G-F\) has variance at most \(C_s n^{2-2\beta} L(n)^{2h}\) by (2).
After division by \(s b\), both weights have modulus at most one.
The one with a coefficient of modulus \(1/s\) has exponentially decaying negative logarithmic tail with uniform constants by C1790 (4), and can serve as first weight by reversing the action if needed.
Thus [C1789 (3)](Yin_C_A1789_v1.md#statement) gives (1), since \(2h+2\mathbf1_{\{\beta=1/2\}}=3+4\mathbf1_{\{s=3\}}\) and \(b e^{-t}\le s b e^{-t}\).
The logarithmic determinant is \(\mathbb E\max(\bar F,\bar G)\) by the same claim after restoring the scale.
Conditional Jensen and the Lipschitz bound for the maximum give (3) by (2).
A single nonzero weight satisfies (1) directly by C1790 (4).
Integrating the tail gives bounded moments for every exponent below \(p_s\), hence uniform integrability at each such exponent by choosing a slightly higher one.
The [integral example of C1791](Yin_C_A1791_v1.md#statement) already has an infinite second moment with at most two terms per level.

### Agreement of short relations

The length-two tests allow common simplification and common coefficient normalizations, one per nonzero weight.
For large \(R\) take \(n=\lfloor R/8\rfloor\) and \(M\) of order \(\sqrt{R/L(R)}\), with sufficiently small proportionality constant depending only on \(s\).
For each normalized weight its difference labels have matching character tests through length \(M\) in the two groups since each difference has word length at most two.
By [C1798 (2)](Yin_C_A1798_v1.md#statement) there is one polynomial in these characters of length at most \(M\), bounded by \(C_s L(M)\) on both image groups and approximating the normalized logarithm in \(L^1\) within \(C_s L(M)^2/M\) on each.

Replace the logarithms in the averages in (3) by these polynomials plus the exact normalization constants.
This costs \(O_s(L(M)^2/M)\) in expectation by stationarity.
The difference of the approximated averages has the form \(c+D\) with \(c\) a constant and \(D\) a real polynomial in the transported characters, of total length at most \(M\) and bounded by \(C_s L(M)\).
Following [C1792](Yin_C_A1792_v1.md#the-cost-of-the-maximum), use
\[
            |c+D|=c_0\int_0^\infty
                     \frac{1-\operatorname{Re}(e^{ivc}e^{ivD})}{v^2}\,dv
\]
with absolute normalization \(c_0>0\).
Discarding \(v>M\) costs \(O(1/M)\).
Keep \(e^{ivc}\) and use the Taylor polynomial of degree \(K=\lceil C_s' M L(M)\rceil\) in \(D\) for the other factor.
The remainder for \(0\le v\le M\) is at most \((C_s v L(M))^{K+1}/(K+1)!\le2^{-K}(v/M)^2\) by choosing \(C_s'\) large.
The real numerator vanishes to second order at zero, so integrating gives a polynomial of total length at most \(MK\) with error \(O_s(1/M)\).
This suffices for the maximum by taking half the sum plus half the absolute difference.
If only one weight is nonzero use the polynomial for its mean log directly.

Each resulting character has a representative word of length at most \(2MK+2n\) by ordering the differences by site, as in [C1792](Yin_C_A1792_v1.md#reading-short-words).
Thus the two polynomial expectations agree by the choice of constants.
The error from the logarithm approximation is \(O_s(R^{-1/2}L(R)^{5/2})\), within (4) also for \(s>3\) since then \(\beta<1/2\).
The block error from (3) has the claimed order.
For bounded \(R\) both logarithmic determinants differ from the common \(\log b\) by at most \(C_s\), using the operator norm bound and the mean log of the larger weight as in C1792.

## Current assessment

[Selected decision](#decision-reviewed-three-per-level)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T23:39 |
| status | open |
| reason | The variance sum, critical exponent, uniformity and word cost await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform logarithmic moments through every order below two at three terms per level and quantitative estimates for general term counts. |
| argument | [Argument](#argument) | A short-translation estimate and a uniform orbit count control the variance. Common approximants and ordered transport give the relation bound. |
| dependency | [C1798](Yin_C_A1798_v1.md#decision-reviewed-log-coupling) | Translation bound (4) and common approximation (2). |
| dependency | [C1800](Yin_C_A1800_v1.md#decision-initial) | Count (1) on an orbit for the box of difference labels. |
| dependency | [C1790](Yin_C_A1790_v1.md#decision-reviewed-uniform-levels) | Sublevel bound (4), average (7) and identification with the stationary model. |
| dependency | [C1789](Yin_C_A1789_v1.md#decision-reviewed-stationary-blocks) | Determinant formula and implication (3) with exponent beta and variance logarithmic power twice h. |
| dependency | [C1791](Yin_C_A1791_v1.md#decision-reviewed-orbit-count) | Integral example with divergent second logarithmic moment. |
| dependency | [C1792](Yin_C_A1792_v1.md#decision-reviewed-local-levels) | Absolute value integral, ordered transport and bound for bounded relation length. |

### Decision reviewed-three-per-level

| Field | Value |
| --- | --- |
| date | 2026-12-24T23:42 |
| status | proved |
| reason | I accept the bounds after checking the constants through the orbit estimate and the logarithmic cost of comparing the two maxima. The uniform range for three terms per level has a sharp endpoint. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform logarithmic moments through every order below two at three terms per level and quantitative estimates for general term counts. |
| argument | [Argument](#argument) | A short-translation estimate and a uniform orbit count control the variance. Common approximants and ordered transport give the relation bound. |
| dependency | [C1798](Yin_C_A1798_v1.md#decision-reviewed-log-coupling) | Translation bound (4) and common approximation (2). |
| dependency | [C1800](Yin_C_A1800_v1.md#decision-reviewed-uniform-orbits) | Count (1) on an orbit for the box of difference labels. |
| dependency | [C1790](Yin_C_A1790_v1.md#decision-reviewed-uniform-levels) | Sublevel bound (4), average (7) and identification with the stationary model. |
| dependency | [C1789](Yin_C_A1789_v1.md#decision-reviewed-stationary-blocks) | Determinant formula and implication (3) with exponent beta and variance logarithmic power twice h. |
| dependency | [C1791](Yin_C_A1791_v1.md#decision-reviewed-orbit-count) | Integral example with divergent second logarithmic moment. |
| dependency | [C1792](Yin_C_A1792_v1.md#decision-reviewed-local-levels) | Absolute value integral, ordered transport and bound for bounded relation length. |
| review | [R1763](../audits/reviews/Yin_R_A1763_v1.md#finding) | Independent inspection of all estimates, the endpoint example and the invoked inputs, including the orbit count of C1800. |
