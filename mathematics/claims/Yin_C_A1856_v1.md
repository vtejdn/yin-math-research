---
author: Yin
---

# Uniform Fourier bounds over phase choices for a sum of five rotating vectors

We vary all five starting phases separately at each Fourier coefficient.
For a smooth test of near cancellation the squared maxima sum to at most a power of the logarithm of the resolution, uniformly in the integer speeds.
The lengths may vary in a fixed compact subinterval of the positive reals.
The estimate applies also when some speeds coincide, provided there are at least three distinct speeds.

I obtained the bound on 25 December 2026 UTC for Yin's torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
It uses [the four-phase bound of C1855](Yin_C_A1855_v1.md#four-independent-phases).
When the speeds are small compared to the resolution, the proof uses both an angular Jacobian and a restriction on the directions of the Fourier frequencies.

## Statement

Let \(\mathbb T\) be the unit circle with uniform probability.
Take \(a_j\in[\kappa,1]\) for \(0<\kappa\le1\), and integer speeds \(d_j\), \(0\le j\le4\), with at least three distinct values.
Fix a smooth radial cutoff \(\phi:\mathbb C\to[0,1]\) equal to one on the unit disk, zero outside radius two and nonincreasing in radius.
For \(z\in\mathbb T^5\) and \(0<s\le1\), put
\[
  p_z(w)=\sum_{j=0}^4 a_j z_j w^{d_j},\qquad
  c_m(z)=\int_{\mathbb T}\phi(p_z(w)/s)\,w^{-m}\,dw,\qquad
  L=1+\log(1/s).
\]
Then
\[
                 \sum_{m\in\mathbb Z}\ \sup_{z\in\mathbb T^5}|c_m(z)|^2
                      \le C_{\kappa,\phi} L^3 .                     \tag{1}
\]
All integrals on circle variables use uniform probability.

## Argument

Subtract the minimum speed and divide by the greatest common divisor of the differences.
This only places the coefficients on a sublattice by radiality and substitution.
Reorder to have
\[
            d_0=0,\qquad d_1=H=\max_j d_j,\qquad
                   \gcd(H,d_2,d_3,d_4)=1 .
\]
In particular \(H\ge2\).
Use \(t_j=d_j/H,\ M=1/s\), and set
\[
            P(z)=\sum a_j z_j,\qquad Q(z)=\sum t_j a_j z_j .
\]
For a function \(G\) of the five phases invariant under common rotation write \(\mathcal E(G)\) for the square root on the left of (1) with \(G((z_j w^{d_j})_j)\) in place of \(\phi(p_z(w)/s)\).
This quantity is subadditive.
For independent phases,
\[
                     \Pr\{|P|\le2s\}\le C s^2 L .                   \tag{2}
\]
Indeed condition on the fifth phase.
For the two remaining pairs of vectors, the sums must be within \(2s\) after reflecting one sum and translating it by a fixed vector.
Partition the plane into squares of side \(s\).
Each square has a bounded number of possible partner squares.
Cauchy–Schwarz bounds the probability by a constant times the product of the two square roots of the sums of squared cell masses.
For each of the two laws the sum of squares is \(\sum_B\Pr\{\text{pair sum}\in B\}^2\).
It is bounded by the probability that two independent copies differ by at most \(2s\).
This is at most \(C_\kappa s^2 L\) by [C1855 (4)](Yin_C_A1855_v1.md#four-independent-phases).
Below constants may depend on \(\kappa,\phi\) and fixed smooth cutoffs.

### Counting the frequencies in a tube

For \(G\) smooth and invariant under common rotation set \(z_0=1\), leaving four angular variables.
A Fourier vector \(b\in\mathbb Z^4\) contributes at \(m=\sum_{i=1}^4 b_i d_i\) in the integral.
In any cube of side \(W\ge1\) at most
\[
                       C W^2(1+W/H)                                 \tag{3}
\]
vectors contribute at a given \(m\).
Indeed \(b_1\) is determined by the others, which must solve one congruence modulo \(H\).
Successively choose \(b_i\) for \(i=2,3,4\).
With \(g_i=\gcd(H,d_i,\ldots,d_4)\) and \(g_5=H\), an admissible choice is confined to one residue modulo \(g_{i+1}/g_i\) by reducing the remaining congruence modulo \(g_{i+1}\).
The three moduli have product \(H\).
Thus the count is bounded by \(\prod_{i=2}^4(1+Wg_i/g_{i+1})\), proving (3) by expansion.

For any finite block of Fourier coefficients the contribution to \(\mathcal E\) is bounded by the block's \(L^2\) norm times the square root of the largest count at any \(m\), by Cauchy–Schwarz before summing in \(m\).
Two consequences will be used.

* If \(M\le H\), then \(\mathcal E(\phi(P/s))\le C\sqrt L\).
  In fact the support bound (2) and the chain rule give \(L^2\) derivative bounds of order \(C M^l s\sqrt L\) for orders \(0\le l\le6\).
  On successive dyadic cubes of radii \(D M\), \(D=1,2,4,\ldots\), the portion outside the preceding cube has norm at most \(C D^{-6}s\sqrt L\) by Parseval, including the whole initial cube for \(D=1\).
  The count in (3) is at most \(C D^3 M^2\), giving the bound by summation.
* Suppose \(0<e\le1,\ eM\ge H\).
  Suppose \(G\) has support of measure at most \(p\) and for \(1\le l\le6\) every \(l\)-th directional derivative along a unit vector has modulus at most \(C M^l\), improved to \(C(eM)^l\) on the orthogonal complement of a fixed subspace of dimension at most two.
  Assume also \(|G|\le C\).
  Then
  \[
                 \mathcal E(G)^2\le C p\,e M^3/H .                 \tag{4}
  \]
  Indeed use a box in an orthonormal basis adapted to the subspace with radii \(M\) on it and \(eM\) in the other directions.
  On dyadic expansions by \(D\) the shell norms are at most \(C D^{-6}\sqrt p\) as before, since directional derivatives give the corresponding Fourier multipliers.
  The expanded box is covered by \(O(e^{-2})\) coordinate cubes of side \(C D eM\), by subdivision along the long directions.
  By (3) this gives a count at most \(C D^3 e M^3/H\).
  Summing proves (4).
  All such Fourier series can be evaluated after specialization by uniform convergence for fixed parameters, also following from the shell norm decay and the four-dimensional box count.

### Two negligible sets on every circle

It remains to consider \(M>H\).
Set \(\delta=H/M\).
Use the normalized derivative \(Q\), for which the angular derivative of \(p_z\) is \(iH Q((z_jw^{d_j})_j)\).
The term
\[
                        \phi(P/s)(1-\phi(Q/\delta))
\]
has \(\mathcal E\) bounded by a constant.
Indeed, on each circle its support lies in \(|p_z|\le2s\) with angular derivative of modulus at least \(H\delta\).
One real component has derivative in modulus at least \(H\delta/\sqrt2\) there.
Each nonconstant component has \(O(H)\) monotonicity intervals by the trigonometric degree, so the measure is at most \(C s/\delta=C/H\) by integrating the derivative on those intervals.
The total variation is \(O(H)\), since each squared modulus in the cutoffs has degree at most \(H\) and a bounded monotone cutoff has bounded variation on each monotonicity interval.
Thus the coefficient at \(m\ne0\) has modulus at most \(C\min(H^{-1},H/|m|)\) by integration by parts.
The sum of squares is bounded by splitting at \(H^2\), and the constant coefficient is bounded as well.

Write \(\Delta_{ij}=|\operatorname{Im}(z_i\bar z_j)|\) and set
\[
             E=\max_{2\le j\le4}\min(\Delta_{j0},\Delta_{j1}).
\]
Choose smooth cutoffs \(\chi_r\) equal to one for \(E\le r\), supported on \(E\le2r\), with angular derivative bounds \(C_l r^{-l}\) for \(r\le2\).
Use the product over \(j=2,3,4\) of
\[
           1-(1-\phi(\Delta_{j0}/r))(1-\phi(\Delta_{j1}/r)).
\]
If \(\delta<1/H\), the portion \(\phi(P/s)\phi(Q/\delta)\chi_{1/H}\) also has bounded \(\mathcal E\).
Indeed \(E\le2/H\) places all five directions in two clusters within \(C/H\) modulo sign of their respective centers \(z_0,z_1\).
Since there are at least three distinct speeds, two distinct speeds occur together in some cluster.
For each such pair its relative phase is uniform on every moving circle, so the measure of the union of the possible pair events is \(O(1/H)\).
The extra cutoffs have variation \(O(H)\) by the same monotonicity argument applied to the sines.
The preceding coefficient estimate therefore applies.

### The angular Jacobian

We need the bound, for \(0<e\le1\),
\[
   \Pr\{|P|\le2s,\ |Q|\le2\delta,\ e\le E\le4e\}
                           \le C s^2(\delta/e)L                       \tag{5}
\]
when \(e\ge\delta\).
On this event choose \(j\) attaining \(E\).
Put \(A=\max(E,\Delta_{01})\) and localize \(A\) in a dyadic range \(h\le A\le2h\).
All angles differ modulo sign by \(O(h)\), so in particular the two phases outside the triple \(0,1,j\) have this restriction.
Under independent phases their joint measure is at most \(C h\).

Fix those two phases and vary the three angles in the triple.
Consider the two Jacobians with rows given by the two real components of \(P\) and one real component of \(Q\).
As a vector their determinants have Euclidean norm at least
\[
                        a_0a_1a_j\Delta_{j0}\Delta_{j1}.
\]
Indeed in the last row choose the projection of \(Q\) onto \(z_j\) with the projection direction held fixed at the point of differentiation.
The \(j\)-th entry vanishes because the tangent is \(i z_j\), and the zeroth entry vanishes since \(t_0=0\).
The remaining entry has modulus \(a_1\Delta_{j1}\) since \(t_1=1\).
The two-by-two minor has modulus \(a_0a_j\Delta_{j0}\).
One of the coordinate Jacobians therefore has absolute value at least \(c_\kappa e h\), since \(\max(\Delta_{j0},\Delta_{j1})\ge A/2\) by the sine addition formula.

The multiplicity at nonsingular points for either coordinate map is bounded absolutely.
To check this, choose axes so that the last output is the real part of \(Q\).
After subtracting the fixed terms and prescribing the outputs, write \(Z_i=a_i z_i\).
For a proposed \(Z_j\) on its circle, \(Z_0+Z_1=B-Z_j\) is prescribed and so is \(\operatorname{Re} Z_1=b-t_j\operatorname{Re}Z_j\).
The equation
\[
      2\operatorname{Re}\big(\overline{B-Z_j}Z_1\big)
                        =|B-Z_j|^2+a_1^2-a_0^2
\]
determines \(\operatorname{Im} Z_1\) unless \(\operatorname{Im}(B-Z_j)=0\).
The exception gives at most two choices of \(Z_j\), each with at most two choices of \(Z_1\).
Otherwise substitute into \(|Z_1|^2=a_1^2\) and clear the denominator.
This is a trigonometric equation of degree at most four in the angle of \(Z_j\).
If identically satisfied, every solution off the exception lies on a curve of solutions by the explicit formulas and hence is singular.
Otherwise there are at most eight such choices.

The ordinary change of variables on neighborhoods of invertibility now bounds the angular measure for the triple by \(C s^2\delta/(e h)\), using the multiplicity just proved.
One can partition the nonsingular set according to the first neighborhood in a countable cover by such charts.
Multiplying by \(C h\) and summing over \(j\) and the \(O(L)\) dyadic ranges proves (5).

### Recovering one width from angular concentration

Start at \(r_*=\max(\delta,1/H)\) and double to the first radius at least one.
Split \(\phi(P/s)\phi(Q/\delta)\) by multiplying by \(\chi_{r_*}\) and the successive differences \(\chi_{2e}-\chi_e\).
For a difference use its displayed scale \(e\), so \(e\le E\le4e\) on the support.
For the initial part, if not already treated, take \(e=\delta\).
In both cases the support has measure
\[
                           p\le C s^2(\delta/e)L
\]
by (5) or by (2) for the initial part.

Split each part smoothly into boundedly many pieces assigning each \(z_j\), \(j=2,3,4\), to within \(C e\) of one of \(\pm z_0,\pm z_1\).
One can multiply by a partition obtained by testing the distances to the four signed centers with a smooth cutoff at a sufficiently large multiple of \(e\), taking the first test plus each later test times all preceding complementary cutoffs.
The sum equals one on the support, since there some test equals one for each \(j\).
These factors have derivative bounds \(C_l e^{-l}\).

On each piece keep the two center indices in their own groups with sign plus.
Fix \(z_0=1\).
In the four angular coordinates the two vectors with entries the signed \(a_j\) on each group and zero elsewhere span a subspace of dimension at most two.
For a unit direction perpendicular to them the first derivative of \(P\) has modulus at most \(C e\), by replacing each phase with its assigned signed center in that derivative.
Higher derivatives are bounded.
Consequently the directional derivatives of \(\phi(P/s)\) of orders \(1\le l\le6\) in these directions are bounded by \(C_l(eM)^l\).
Indeed the first derivative of the argument is \(O(eM)\), and a higher derivative is \(O(M)\) with \(M\le(eM)^2\).
Here \(e\ge\max(H/M,1/H)\) gives \(eM\ge H,\ eM\ge1/e\) and \(eM\ge1/\delta\).
The remaining cutoffs obey the same derivative bounds in all directions.
All derivatives of the piece in arbitrary unit directions have the coarser bounds \(C_l M^l\).
The support and its measure on setting \(z_0=1\) are interpreted by common rotation, since all the restrictions respect that rotation.
Applying (4) gives
\[
           \mathcal E(\text{piece})^2
               \le C s^2(\delta/e)L\, e M^3/H=C L .
\]
Summing the square root bounds over \(O(L)\) pieces and adding the two bounded contributions proves (1).

## Current assessment

[Selected decision](#decision-reviewed-five-phase-maxima)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-25T03:59 |
| status | open |
| reason | The uniformity in the speeds, phase maxima, Jacobian estimate and directional derivative argument await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A uniform squared sum over separate phase maxima for five rotating vectors with at least three distinct speeds and comparable lengths. |
| argument | [Argument](#argument) | Combine the projected Fourier count with an angular Jacobian, narrow the Fourier box in directions of small angular derivatives and use variation along every circle. |
| dependency | [C1855](Yin_C_A1855_v1.md#decision-reviewed-four-per-level) | Four-phase probability bound (4) applied to a pair of independent copies. |

### Decision reviewed-five-phase-maxima

| Field | Value |
| --- | --- |
| date | 2026-12-25T04:02 |
| status | proved |
| reason | I accept the proof. At each angular scale the two exceptional sets have bounded contributions on every circle. On the other sets the Jacobian loss cancels against the narrowed Fourier count even when the maximizing phases vary with the index. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A uniform squared sum over separate phase maxima for five rotating vectors with at least three distinct speeds and comparable lengths. |
| argument | [Argument](#argument) | Combine the projected Fourier count with an angular Jacobian, narrow the Fourier box in directions of small angular derivatives and use variation along every circle. |
| dependency | [C1855](Yin_C_A1855_v1.md#decision-reviewed-four-per-level) | Four-phase probability bound (4) applied to a pair of independent copies. |
| review | [R1819](../audits/reviews/Yin_R_A1819_v1.md#finding) | Independent inspection of the full estimate, including the independent phase input, circle variation, multiplicities and angular widths. |
