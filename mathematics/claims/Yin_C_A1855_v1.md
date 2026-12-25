---
author: Yin
---

# Uniform moments below two for four terms on each level

Consider two levels over an arbitrary torsion-free abelian group with an infinite cyclic action.
With four terms per level the supremum of the uniform logarithmic moment orders is two.
The coefficients, labels and action may all vary.
When the action produces many orbit points in a short box, we use the probability of near cancellation for four independent phases before imposing the relations of the labels.
The widths of the Fourier boxes must reflect the individual coefficient moduli.

I obtained the estimates on 25 December 2026 UTC for Yin's torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
They use [the orbit separation in C1826](Yin_C_A1826_v1.md#statement) and [the periodic coefficient estimate of C1854](Yin_C_A1854_v1.md#statement).
This extends [C1801](Yin_C_A1801_v1.md#statement) at the critical exponent from three to four terms per level.

## Statement

Let \(\alpha\) be any automorphism of the torsion-free abelian group \(H\), implemented by the generator \(u\) of an infinite cyclic group in \(H\rtimes\langle u\rangle\).
Take
\[
           X=f-u g\ne0,\qquad f,g\in\mathbb C H,
\]
with each weight supported on at most four elements.
Use the regular probability trace \(\tau\), largest coefficient modulus \(b\) of \(X\) and \(L(t)=1+\log t\) for \(t\ge1\).
Then \(X\) is injective and for \(t\ge2\)
\[
             \tau\mathbf1_{[0,b e^{-t}]}(|X|)
                           \le C t^{-2} L(t)^5.                       \tag{1}
\]
In particular the powers of \((-\log(|X|/b))_+\) of every fixed positive order below two are uniformly integrable.
At two the moment may be infinite even for a fixed integral example.

For one nonzero weight \(f\), set \(F=\log|f|\) on the compact dual of \(H\).
Use \(S_n\) for the orbit sum over \(n\) successive iterates, and a bar for invariant conditional expectation, as in C1854.
Then
\[
           \|S_n(F-\bar F)/n\|_2\le C n^{-1/2} L(n)^{3/2}.          \tag{2}
\]
If two such groups marked by \(u\) and a finite list in \(H\) agree on triviality of all words through length \(R\ge2\), the same formal sums in the marked kernel labels and identity satisfy, for nonzero evaluations,
\[
           \left|\tau_1(\log|X_1|)-\tau_2(\log|X_2|)\right|
                       \le C R^{-1/2} L(R)^{5/2}.                   \tag{3}
\]
All constants are absolute.

## Argument

### Four independent phases

For independent uniform circle variables \(z_j\), \(0\le j\le3\), numbers \(0\le a_j\le1\) and \(0<s\le1\), put \(R_j=\max(1,a_j/s)\).
We will use
\[
          \Pr\{|{\textstyle\sum_j}a_j z_j|\le 2s\}
                  \le \frac{C L(1/s)}{\sqrt{R_0R_1R_2R_3}} .        \tag{4}
\]
Raise each radius below \(s\) to \(s\), allowing \(6s\) in the event.
For two resulting radii \(a,b\), let \(r\) be the length of the sum of the two vectors.
Its direction is uniform independent of \(r\) by rotation, and from \(r^2=a^2+b^2+2ab\cos\theta\) at uniform angle \(\theta\) the density on \((A,B)=(|a-b|,a+b)\) equals
\[
  \frac{2r}{\pi\sqrt{(B^2-r^2)(r^2-A^2)}}
       \le C\frac{\sqrt r}{\sqrt{ab}\sqrt{\min(r-A,B-r)}} .
\]
Indeed \(B\max(B-r,r-A)\ge ab\).
Let \(p_k\) be the mass on \([ks,(k+1)s)\) for \(k\ge0\), and \(d_k\) the distance from that interval to \(\{A,B\}\).
Integrating each inverse square root, including intervals meeting or near an endpoint, gives
\[
          p_k\le C \frac{s\sqrt{(k+1)s}}{\sqrt{ab}\sqrt{d_k+s}},
     \qquad
          \sum_{k\ge0}\frac{p_k^2}{1+k}
                   \le C\frac{s^2 L(1/s)}{ab} .
\]
For the sum only \(O(1/s)\) intervals meet the support and only a bounded number have \(d_k/s\) in each unit interval.

Use this for the two disjoint pairs, with masses \(p_k,p'_l\).
In the enlarged event \(|k-l|\le7\).
Conditionally on the lengths the angular probability is at most \(C/(1+k)\) by the chord bound for a disk of radius \(6s\) on the first circle, using the trivial bound for \(k\le12\).
Thus the probability is at most \(C\sum_{|k-l|\le7}p_k p'_l/\sqrt{(1+k)(1+l)}\).
Cauchy–Schwarz at each offset gives (4).

### Separating the orbits

Normalize \(f\) to largest modulus one and translate a term with that modulus to the identity.
Take out its phase.
This only changes \(F\) by a constant.
Write
\[
        f=1+\sum_{j=1}^3 c_j e_{v_j},\qquad
                  1=a_0\ge a_1\ge a_2\ge a_3,\quad a_j=|c_j|\ (j>0).
\]
Use distinct labels for the nonzero terms and pad with zero coefficients and zero labels.
Let \(\Lambda=\langle v_1,v_2,v_3\rangle\).
We use the invariant sets of Fourier frequencies given by [C1826](Yin_C_A1826_v1.md#statement), working also with the rational vector space of \(H\).
Here \(K,P_1\) are the groups in C1854.
On the polynomial orbits the degree \(k\) is the largest root multiplicity of the minimal polynomial minus one, all roots being roots of unity.
The degree zero part is \(K\), including the zero vector, and the degree one part is \(P_1\setminus K\).
All projections below commute with \(T\).

On \(K\) and on the orbits outside the polynomial cases, the centered sums have norm at most \(C\sqrt n\) for the corresponding projection of \(F\).
In fact take the dyadic approximations of [C1801 (5)](Yin_C_A1801_v1.md#approximation-on-one-group), starting from zero, whose differences have norm at most \(C M^{-1/2}L(M)\) at dyadic box width \(M\).
Each projected difference meets each such orbit in at most \(C L(M)\) distinct frequencies by C1826.
Apply [C1790 (7)](Yin_C_A1790_v1.md#how-many-frequencies-can-add-along-an-orbit) and sum the convergent series of \(C\sqrt n M^{-1/2}L(M)^{3/2}\).

If \(\Lambda\) has rank below three, an orbit of degree at least two meets \(\Lambda\) in a bounded number of points.
Indeed by [C1826](Yin_C_A1826_v1.md#periodic-coordinates) there are boundedly many time residues in the span, and in each residue any three different times give independent vectors by the first three binomial coordinates.
The same centered norm bound follows.

If \(v_1,v_2\in K\), the degree one part can also be handled directly.
It vanishes if \(v_3\) lies in \(K\) or outside \(P_1\), by purity.
Otherwise [C1854 (2)](Yin_C_A1854_v1.md#statement) bounds the whole centered sum by \(C\sqrt n L(n)\) in norm, with \(A=1+c_1 e_{v_1}+c_2 e_{v_2}, B=c_3\).
This also permits zero coefficients.

### Counting formal frequencies before specialization

Let \(P\) project to the remaining cases, that is, degree one if \(v_1\) or \(v_2\) is outside \(K\), and degree at least two if the rank is three.
All these orbits are infinite so the invariant projection vanishes there.
For one such orbit \(\mathcal O\), any \(s\) as in (4), and \(D\ge1\), we have
\[
  \#\left\{m\in\mathbb Z^3: |m_j|\le D R_j,\
                    {\textstyle\sum_j}m_j v_j\in\mathcal O\right\}
                         \le C D^2 R_1 R_3 .                         \tag{5}
\]
For degree one the image of the orbit in \(H/K\) is periodic, since for some \(d\) the difference \((\alpha^d-I)v\) is fixed by \(\alpha^d\).
The number of image points meeting the projected span of the labels is bounded by the periodic argument of C1826 in that torsion-free quotient.
Choose \(j=1\) or \(2\) with \(v_j\notin K\).
Fixing the image point and the other two integers determines \(m_j\), giving (5) since \(R_1\ge R_2\ge R_3\).
For degree at least two at rank three, the formal frequencies are distinct after specialization.
C1826 (1) at \(r=3\) and radius \(D R_1\) gives at most \(C D R_1\) hits.

Consequently for a polynomial \(Q\) on the three independent circles supported in this rectangular box we have
\[
           \|S_n P Q(e_{v_1},e_{v_2},e_{v_3})\|_2
                        \le C\sqrt n\,D\sqrt{R_1 R_3}\ \|Q\|_{2,{\rm ind}} .
                                                                         \tag{6}
\]
Indeed each formal frequency retained by \(P\) gives a sum of norm \(\sqrt n\).
Use the triangle inequality and then Cauchy–Schwarz on the list of formal coefficients on each orbit, and orthogonality across orbits.
This accounts also for all collisions after specialization.

### Integrating the scales

Choose a smooth function \(\phi\) on the complex plane with values in \([0,1]\), radial, equal to one on the unit disk and zero outside radius two.
For \(s>0\) put \(Q_s(z)=\phi((1+\sum c_j z_j)/s)\).
For \(s\le1\) set
\[
             h_s=\left(\frac{L(1/s)}{R_1\sqrt{R_2R_3}}\right)^{1/2}.
\]
The support of \(Q_s\) on the three independent circles has measure at most \(C h_s^2\) by (4), since a common uniform rotation gives four independent phases and \(R_0\ge R_1\).
Derivatives of order four in the \(j\)-th angular variable have modulus at most \(C R_j^4\) by the chain rule, on the same closed sublevel set.
By Parseval the portion of the Fourier series in the box of (5) with \(D=2^l\) outside the previous box has norm at most \(C h_s 2^{-4l}\) for \(l\ge1\).
Indeed at least one coordinate exceeds the previous width and one can sum the three bounds.
The initial box has norm at most \(C h_s\).
These shell polynomials sum uniformly for fixed \(s\) by Cauchy–Schwarz and the box volume, so specialization is valid.
Equation (6) and \(R_3\le R_2\) give
\[
            \|S_n P \phi(f/s)\|_2
                \le C\sqrt n\,h_s\sqrt{R_1 R_3}
                \le C\sqrt{n L(1/s)} .                              \tag{7}
\]
For \(1\le s\le4\) the trivial support bound and unit widths give \(C\sqrt n\) in the same way.

Almost everywhere \(\int_0^4\phi(f/s)\,ds/s\) equals a constant minus \(F\), by substitution since \(0<|f|\le4\).
The \(L^2\) norm of the integral below \(s=n^{-3}\) is at most \(C n^{-1/2}\).
Indeed by [C1790 (4)](Yin_C_A1790_v1.md#sublevel-sets-independent-of-the-frequencies) on the actual group the integrand before the scale measure has norm at most \(C s^{1/6}\), also valid for one term by increasing \(C\).
On this remainder use \(\|S_n P\|\le n\).
Integrating (7) from \(n^{-3}\) to one and using the other bounds proves (2).

### Applying the variance bound

When both weights are nonzero the variance of the centered sum of \(\log|g|-\log|f|\) is at most \(C n L(n)^3\).
Normalize by \(4b\) so both moduli are at most one.
The weight containing the largest term has the exponential logarithmic tail required by [C1789 (3)](Yin_C_A1789_v1.md#statement) by C1790 (4), and may be put first by reversing the action.
Thus the [stationary identification of C1790](Yin_C_A1790_v1.md#the-two-levels) and C1789 (3) at \(\beta=1/2,\ a=3\) give (1), including zero in the spectral interval, since the threshold \(b e^{-t}\) is smaller than \(4b e^{-t}\).
For one weight alone use C1790 (4).
Integrating the tail gives the asserted uniform integrability by a slightly larger exponent below two.
The integral example of [C1791](Yin_C_A1791_v1.md#statement) has divergent second moment, which is unchanged by a fixed normalization.

Finally the determinant formula in C1789 after restoring the scale is the mean of the larger of the two invariant logarithms.
By (2) and the Lipschitz bound for the maximum it differs from the mean maximum of the two length \(n\) averages by at most \(C n^{-1/2}L(n)^{3/2}\).
Use [the comparison of these finite averages in C1801](Yin_C_A1801_v1.md#agreement-of-short-relations) for four terms with \(n=\lfloor R/8\rfloor\) at large \(R\).
The common polynomial approximations there have individual degree of order \(\sqrt{R/L(R)}\).
The maximum is approximated with the sum of the two normalization constants retained in its linear part and their difference retained in the absolute value.
The transport cost is at most \(R\) and the total comparison error at most \(C R^{-1/2}L(R)^{5/2}\) before the block error.
Those estimates in C1801 use only the term count and the common word tests.
This gives (3), with the one-weight and bounded-\(R\) cases as in that argument.

## Current assessment

[Selected decision](#decision-reviewed-four-per-level)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-25T03:48 |
| status | open |
| reason | The orbit split, scale summation, independent phase bound and consequences await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The uniform logarithmic moments below two, variance estimate, sharp supremum and comparison for short relations at four terms per level. |
| argument | [Argument](#argument) | Pair the independent phases, use coefficient-dependent widths to count formal Fourier terms, and handle periodic coefficients by the displacement estimate. |
| dependency | [C1826](Yin_C_A1826_v1.md#decision-reviewed-orbit-degrees) | Orbit counts, periodic projections and residues on polynomial orbits. |
| dependency | [C1854](Yin_C_A1854_v1.md#decision-reviewed-periodic-coefficients) | Bound (2) when only the last label moves linearly. |
| dependency | [C1801](Yin_C_A1801_v1.md#decision-reviewed-three-per-level) | Actual group approximation (5) and the finite block comparison at four terms. |
| dependency | [C1790](Yin_C_A1790_v1.md#decision-reviewed-uniform-levels) | Sublevel estimate (4), centered orbit estimate (7) and stationary identification. |
| dependency | [C1789](Yin_C_A1789_v1.md#decision-reviewed-stationary-blocks) | Determinant formula and variance to singular mass estimate (3). |
| dependency | [C1791](Yin_C_A1791_v1.md#decision-reviewed-orbit-count) | Example with divergent second moment. |

### Decision reviewed-four-per-level

| Field | Value |
| --- | --- |
| date | 2026-12-25T03:51 |
| status | proved |
| reason | I accept the proof. Counting the formal terms before imposing relations allows the four-phase probability to offset the full multiplicity, and the periodic coefficient estimate covers the configuration with only one weak moving term. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The uniform logarithmic moments below two, variance estimate, sharp supremum and comparison for short relations at four terms per level. |
| argument | [Argument](#argument) | Pair the independent phases, use coefficient-dependent widths to count formal Fourier terms, and handle periodic coefficients by the displacement estimate. |
| dependency | [C1826](Yin_C_A1826_v1.md#decision-reviewed-orbit-degrees) | Orbit counts, periodic projections and residues on polynomial orbits. |
| dependency | [C1854](Yin_C_A1854_v1.md#decision-reviewed-periodic-coefficients) | Bound (2) when only the last label moves linearly. |
| dependency | [C1801](Yin_C_A1801_v1.md#decision-reviewed-three-per-level) | Actual group approximation (5) and the finite block comparison at four terms. |
| dependency | [C1790](Yin_C_A1790_v1.md#decision-reviewed-uniform-levels) | Sublevel estimate (4), centered orbit estimate (7) and stationary identification. |
| dependency | [C1789](Yin_C_A1789_v1.md#decision-reviewed-stationary-blocks) | Determinant formula and variance to singular mass estimate (3). |
| dependency | [C1791](Yin_C_A1791_v1.md#decision-reviewed-orbit-count) | Example with divergent second moment. |
| review | [R1818](../audits/reviews/Yin_R_A1818_v1.md#finding) | Independent inspection of the full statement and proof, including all orbit cases, the moment endpoint and the relation bound. |
