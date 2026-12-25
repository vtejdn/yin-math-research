---
author: Yin
---

# The critical logarithmic moment for five terms of comparable size per level

For two levels over an arbitrary torsion-free abelian group, the supremum of uniform logarithmic moment orders is two if each level has at most five terms with a bound on the ratio of coefficient moduli within it.
There is no bound on the ratio between levels.
The result includes arbitrary signs and arbitrary labels for five distinct terms of modulus one on each level.

I obtained the estimates on 25 December 2026 UTC for Yin's torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
They use [the periodic coefficient estimate in C1854](Yin_C_A1854_v1.md#statement), [the four terms of C1855](Yin_C_A1855_v1.md#statement) and [the separate Fourier maxima in C1856](Yin_C_A1856_v1.md#statement).

## Statement

Take \(X=f-u g\ne0\) in the setting of [C1855](Yin_C_A1855_v1.md#statement), with \(H\) torsion-free abelian, \(\alpha\) any automorphism and \(u\) the infinite cyclic generator implementing it.
In place of the term bound there allow at most five terms per weight.
Fix \(0<\kappa\le1\).
In any weight with exactly five terms after collection require the smallest coefficient modulus on its support to be at least \(\kappa\) times the largest.
Use the probability trace \(\tau\), largest coefficient modulus \(b\) of \(X\) and \(L(t)=1+\log t\) for \(t\ge1\).
Then \(X\) is injective and for \(t\ge2\)
\[
                 \tau\mathbf1_{[0,b e^{-t}]}(|X|)
                       \le C_\kappa\, t^{-2} L(t)^{10}.             \tag{1}
\]
All positive powers below two of \((-\log(|X|/b))_+\) are uniformly integrable.
At two the moment may be infinite in this class.

For one nonzero weight \(f\) take the logarithm \(F=\log|f|\) on the compact dual of \(H\), its invariant conditional mean \(\bar F\) and orbit sums \(S_n\) as in C1854.
Then
\[
           \|S_n(F-\bar F)/n\|_2\le C_\kappa\,n^{-1/2}L(n)^4.        \tag{2}
\]
Under agreement of marked relations through length \(R\ge2\) as in C1855, the corresponding nonzero evaluations satisfy
\[
          \left|\tau_1(\log|X_1|)-\tau_2(\log|X_2|)\right|
                       \le C_\kappa\,R^{-1/2} L(R)^4.              \tag{3}
\]

## Argument

### Orbits of higher degree

For (2) assume five terms by C1855.
Translate one of the largest terms to the identity and normalize to largest modulus one, changing \(F\) by a constant.
Write
\[
          f=\sum_{i=0}^4 c_i e_{v_i},\qquad v_0=0,\quad
          \Lambda=\langle v_1,\ldots,v_4\rangle,\qquad
          \kappa\le|c_i|\le1 .
\]
Use the invariant decomposition of [C1855](Yin_C_A1855_v1.md#separating-the-orbits).
On the periodic part \(K\) of C1854 and outside the polynomial orbits, the centered sum has norm at most \(C\sqrt n\) by the same argument there.
Indeed [C1801 (5)](Yin_C_A1801_v1.md#approximation-on-one-group) works with four difference labels, and [C1826](Yin_C_A1826_v1.md#statement) still bounds each orbit count by a logarithm on this part.

For orbits of degree at least two with \(\operatorname{rank}\Lambda<3\) the same norm bound follows from the bounded hit count of C1855 by [C1790 (7)](Yin_C_A1790_v1.md#how-many-frequencies-can-add-along-an-orbit).
For \(\operatorname{rank}\Lambda\ge3\), we claim that on each such orbit \(\mathcal O\)
\[
 \#\left\{m\in\mathbb Z^4:\ |m_i|\le M,\
                   {\textstyle\sum_i}m_i v_i\in\mathcal O\right\}
                         \le C M^2,\qquad M\ge1 .                    \tag{4}
\]
Consider one of the boundedly many time residues meeting the span in [C1826](Yin_C_A1826_v1.md#periodic-coordinates).
A point in it has the form
\[
           w_0+j w_1+\binom j2 w_2+\cdots
\]
with independent binomial coordinates through the degree of the orbit.
The sum of two points determines the two step numbers up to permutation by the first two powers.
There are \(O(M^3)\) possibilities for the formal sum of two input vectors \(m,m'\) in the box hitting this residue.
Indeed the rational functional extracting the \(w_0\) coordinate, extended to the full span, takes value two on the specialized sum.
If there is any hit this functional is nonzero on at least one label, so three formal coordinates determine the fourth.
For a fixed formal sum, there are at most two possibilities for the specialized first point, and each has \(O(M)\) preimages by fixing at most one coordinate and using three independent labels.
Then \(m'\) is determined.
This bounds the square of the formal hit count in the residue by \(O(M^4)\), proving (4).

### The rank of the projected labels

Let \(r_0\) be the rank of the image of \(\Lambda\) in \(H/K\), which is torsion-free.
On degree one orbits the projection is periodic.
If \(r_0\ge2\) then (4) holds here as well, since there are boundedly many image hits by C1826 in that quotient, and fixing two coordinates and the image point determines the two other coordinates for an independent pair of images.

Let \(P\) project to the union of the orbit classes treated by (4).
They are infinite so the invariant projection vanishes.
Use the radial cutoff \(\phi\) of C1856.
Then
\[
             \|S_n P \phi(f/s)\|_2
                      \le C_\kappa \sqrt{n L(1/s)}
                         \qquad(0<s\le1).                          \tag{5}
\]
Indeed, before specialization use \(Q_s(z)=\phi((c_0+\sum_{j=1}^4 c_j z_j)/s)\) on four independent circles.
A common uniform rotation gives the independent five phases of [C1856 (2)](Yin_C_A1856_v1.md#argument), so the support has measure \(O_\kappa(s^2 L(1/s))\).
Its fourth derivatives in the individual coordinates have moduli bounded by \(C s^{-4}\) on this same sublevel set.
The portion of its Fourier series in the box of radius \(D/s\) outside the previous box for dyadic \(D\ge1\) thus has norm at most \(C_\kappa D^{-4}s\sqrt{L(1/s)}\), including the full initial box by the support bound.
The shell polynomials sum uniformly by Cauchy–Schwarz and the four-dimensional count.
As in [C1855 (6)](Yin_C_A1855_v1.md#counting-formal-frequencies-before-specialization), after specialization, projection and summation over \(n\) times, the shell norm costs at most an extra \(C\sqrt n\,D/s\) by (4).
This proves (5).

There are no degree one frequencies from \(\Lambda\) for \(r_0=0\).
For \(r_0=1\) fix \(a\in\Lambda\) lifting a generator of the image, so \(v_j=d_j a+h_j\) with \(h_j\in K,\ d_j\in\mathbb Z\).
If \(a\notin P_1\) there is again no degree one contribution by purity of \(P_1\).
Otherwise all nonzero cosets \(m a+K\) consist entirely of degree one frequencies.
With just two different \(d_j\) the binomial estimate [C1854 (2)](Yin_C_A1854_v1.md#statement) bounds the full centered sum by \(C\sqrt n L(n)^{3/2}\), after grouping terms by these integers.
Indeed one of the speeds is zero and the nonzero multiple of \(a\) lies in \(P_1\setminus K\).

With at least three different \(d_j\), let \(P'\) project to the degree one frequencies.
For \(\phi(f/s)\), the Fourier projection on \(m a+K\) is the coefficient of index \(m\) in the phase \(e_a\), multiplied by \(e_{m a}\).
This follows by independence of \(e_a\) from the periodic labels by character integration, since \(a\) has infinite order modulo \(K\).
The starting phases are \(e_{h_j}\) times the phases of \(c_j\).
Hence [C1856 (1)](Yin_C_A1856_v1.md#statement) bounds the sum over cosets of the squared supremum norms by \(C_\kappa L(1/s)^3\).
Apply [C1854 (1)](Yin_C_A1854_v1.md#statement) with four generators and take square roots to get
\[
       \|S_n P'\phi(f/s)\|_2
              \le C_\kappa\sqrt n\,L(n)^{3/2} L(1/s)^{3/2}
                            \qquad(0<s\le1).                        \tag{6}
\]

### Integration and consequences

As in [C1855](Yin_C_A1855_v1.md#integrating-the-scales), the integral of the cutoff over \(0<s\le5\) against \(ds/s\) equals a constant minus \(F\).
The \(L^2\) norm of the integral below \(s=n^{-4}\) is at most \(C n^{-1/2}\) since [C1790 (4)](Yin_C_A1790_v1.md#sublevel-sets-independent-of-the-frequencies) gives a norm bound \(C s^{1/8}\) on the actual group for each cutoff.
For this error use the operator norm bound \(n\) on the sums after projection.
On \(1\le s\le5\) the bounds (5) and (6) hold with \(L(1/s)\) replaced by one by using scale one for coefficients divided by \(s\) and lower bound \(\kappa/5\) in the phase estimates.
Integrating from \(n^{-4}\) through five now gives (2), since (6) costs at most
\[
                   C_\kappa\sqrt n\,L(n)^{3/2} L(n)^{5/2}
\]
and (5) costs at most \(C_\kappa\sqrt n L(n)^{3/2}\).

For both weights nonzero, after division by \(5b\) their moduli are at most one.
The weight containing the largest term can go first by reversing the action if necessary and satisfies the exponential logarithmic tail bound by C1790 (4).
The centered sum variance for the logarithmic difference is at most \(C_\kappa n L(n)^8\) by (2).
Apply [C1789 (3)](Yin_C_A1789_v1.md#statement) with \(\beta=1/2\) and \(a=8\) in [the stationary representation of C1790](Yin_C_A1790_v1.md#the-two-levels) and restore the scale.
This gives (1) including injectivity, and the single weight case follows directly from C1790 (4).
The moment conclusion follows by integration at a slightly higher order below two, and the divergence example of C1855 is in this class.

By the determinant formula in C1789 and the Lipschitz bound for the maximum, replacing the invariant logarithms in the expected maximum by length \(n\) averages costs at most \(C_\kappa n^{-1/2}L(n)^4\).
The [finite block comparison of C1801](Yin_C_A1801_v1.md#agreement-of-short-relations) applies at five terms and \(n=\lfloor R/8\rfloor\) for large \(R\).
Its error apart from the replacement just estimated is \(O(R^{-1/2}L(R)^{5/2})\) by the common polynomial approximation and transport there.
This yields (3), with a single weight or bounded \(R\) treated exactly as in that comparison.

## Current assessment

[Selected decision](#decision-reviewed-five-per-level)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-25T04:01 |
| status | open |
| reason | The five-phase bound, formal multiplicities, projected rank alternatives and the stated consequences await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform moments below two for five terms of comparable modulus, a variance estimate and comparison of determinants at matching short relations. |
| argument | [Argument](#argument) | Bound the number of formal representations on high degree orbits and estimate degree one after projection modulo the periodic subgroup. |
| dependency | [C1856](Yin_C_A1856_v1.md#decision-initial) | Five-phase probability (2) and the uniform bound (1) at rank one modulo the periodic subgroup. |
| dependency | [C1854](Yin_C_A1854_v1.md#decision-reviewed-periodic-coefficients) | Orbit estimates (1) and (2) uniformly in all periods. |
| dependency | [C1855](Yin_C_A1855_v1.md#decision-reviewed-four-per-level) | Four-term result, orbit splitting, shell estimate and critical example. |
| dependency | [C1826](Yin_C_A1826_v1.md#decision-reviewed-orbit-degrees) | Orbit residue, degree and periodic image bounds. |
| dependency | [C1801](Yin_C_A1801_v1.md#decision-reviewed-three-per-level) | Single group approximation and finite block comparison at five terms. |
| dependency | [C1790](Yin_C_A1790_v1.md#decision-reviewed-uniform-levels) | Sublevel estimate (4), orbit estimate (7) and stationary representation. |
| dependency | [C1789](Yin_C_A1789_v1.md#decision-reviewed-stationary-blocks) | Determinant formula and variance to tail estimate (3). |

### Decision reviewed-five-per-level

| Field | Value |
| --- | --- |
| date | 2026-12-25T04:05 |
| status | proved |
| reason | I accept the proof. Counting sums of two orbit points controls repeated formal representations at higher degree. At degree one the passage to cosets needs the separate phase maxima, which have been verified at the stated coefficient ratios. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform moments below two for five terms of comparable modulus, a variance estimate and comparison of determinants at matching short relations. |
| argument | [Argument](#argument) | Bound the number of formal representations on high degree orbits and estimate degree one after projection modulo the periodic subgroup. |
| dependency | [C1856](Yin_C_A1856_v1.md#decision-reviewed-five-phase-maxima) | Five-phase probability (2) and the uniform bound (1) at rank one modulo the periodic subgroup. |
| dependency | [C1854](Yin_C_A1854_v1.md#decision-reviewed-periodic-coefficients) | Orbit estimates (1) and (2) uniformly in all periods. |
| dependency | [C1855](Yin_C_A1855_v1.md#decision-reviewed-four-per-level) | Four-term result, orbit splitting, shell estimate and critical example. |
| dependency | [C1826](Yin_C_A1826_v1.md#decision-reviewed-orbit-degrees) | Orbit residue, degree and periodic image bounds. |
| dependency | [C1801](Yin_C_A1801_v1.md#decision-reviewed-three-per-level) | Single group approximation and finite block comparison at five terms. |
| dependency | [C1790](Yin_C_A1790_v1.md#decision-reviewed-uniform-levels) | Sublevel estimate (4), orbit estimate (7) and stationary representation. |
| dependency | [C1789](Yin_C_A1789_v1.md#decision-reviewed-stationary-blocks) | Determinant formula and variance to tail estimate (3). |
| review | [R1820](../audits/reviews/Yin_R_A1820_v1.md#finding) | Independent inspection of the complete proof and the five-phase input through its initial decision. |
