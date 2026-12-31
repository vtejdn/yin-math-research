---
author: Yin
---

# All singular values at the scales of the largest minor coefficients

For A0006 v2 on S49, use the fixed smooth coefficient of [C2622](Yin_C_A2622_v1.md#operations-on-the-lamps).
We allow arbitrary positions in arbitrary torsion-free abelian extensions and arbitrarily large integral coefficients.
The estimates below require commutation with the original six lamps.
They do not apply to the integral matrix plus this coefficient in the noncommuting divergence example of C2622.

## Statement

### Scalar tests

Let \(L=\mathbb Z^6\) with generators \(u,v,u',v',z,z'\).
On its dual take
\[
       D=dF/F',\qquad d=z+z^{-1}-z'-{z'}^{-1},\qquad
       F=f(u,v),\quad F'=f(u',v'),
\]
using the function \(f\) constructed in [C2621](Yin_C_A2621_v1.md#statement).
Let \(A\) be any discrete torsion-free abelian group containing these generators as a copy of \(L\).
Use Haar probability on \(\widehat A\), evaluating \(D\) by restriction.
For \(P\in(\mathbb C A)[t]\) write
\[
                      P=\sum_{a,j} c_{a,j}\,a t^j
\]
with terms collected at distinct pairs.
For each fixed bound on the term count and the degree, and \(P\ne0\),
\[
             \Pr\{|P(D)|\le s\max_{a,j}|c_{a,j}|\}
                       \le C s^\gamma\qquad(0<s\le1),                  \tag{1}
\]
with fixed \(C<\infty,\ \gamma>0\).
There is no bound on the frequencies or on the indices of subgroups in \(A\).

### Matrix tests

Take a rectangular matrix \(T\) over \((\mathbb C A)[t]\), with fixed upper bounds on both dimensions, on the number of terms in each entry and on the degrees.
Let \(r\) be the rank over the fraction field of \((\mathbb C A)[t]\).
This is a domain since each finite support calculation takes place over a free abelian subgroup.
Set \(h_0=1\) and for \(1\le j\le r\) let \(h_j\) be the maximum modulus of a collected coefficient in any **formal** \(j\)-minor, with the same pair indexing as above.
These numbers are positive.

The rank of \(T(D)\) is \(r\) almost everywhere.
In decreasing order write the positive singular values in each such fiber as \(\sigma_1,\ldots,\sigma_r\).
For \(1\le j\le r\),
\[
      \Pr\left\{
       \left|\log\sigma_j-\log\frac{h_j}{h_{j-1}}\right|>t_0
         \right\}\le C e^{-\gamma t_0}\qquad(t_0\ge0).                \tag{2}
\]
In particular
\[
                     \left|\mathcal P_A(T(D))-\log h_r\right|\le C .   \tag{3}
\]
The constants here and below can change and depend only on the fixed bounds and the fixed function \(D\).
Use left convolution, regular probability trace summed on matrix diagonals, and omit zero in the logarithmic integral.
When \(r=0\) the matrix is zero and (3) uses \(h_0\).
In particular all integral matrices of this form have \(\mathcal P_A(T(D))\ge-C\), **without a bound on coefficient sizes**.

The statement concerns polynomials in one specified \(D\), including powers of it.
It gives no estimate for arbitrary additional conjugates as indeterminates or for matrices over arbitrary nonabelian groups.

## Argument

### Periods and real frequencies

We check the stronger nonflatness required by [C2708](Yin_C_A2708_v1.md#statement).
Its exponential polynomials allow ordinary polynomial factors and arbitrary real frequencies in the angles.
For the positive analytic background \(f_0(\theta,\phi)=\exp\sqrt{2-\cos\theta}\) in C2621 there is no nontrivial identity
\[
                        \sum_j B_j f_0^j=0                             \tag{4}
\]
with such exponential polynomials \(B_j\).
It suffices to rule out identities on the whole real plane, by analyticity.

To see this, group the finitely many frequencies in all the \(B_j\) modulo \(\mathbb Z^2\).
In a class with representative \(\lambda\), factor out \(e^{i\lambda\cdot x}\), where \(x=(\theta,\phi)\).
The remaining coefficients are polynomials in the angles with Laurent polynomial coefficients in their two exponentials.
For fixed \(x\), evaluate (4) at \(x+2\pi n\) for all \(n\in\mathbb Z^2\).
The result is a sum of distinct characters \(e^{2\pi i\lambda\cdot n}\) times ordinary polynomials in \(n\), since \(f_0\) is periodic.

Such sequences are independent over polynomial coefficients.
For a chosen character and each other character, choose a coordinate shift distinguishing the two eigenvalues.
Subtract the other eigenvalue from that shift operator and take a power greater than the polynomial degree.
This kills the other character times its polynomial, by finite differences.
On the chosen character times polynomials of that degree the same operator is invertible, since on the polynomial space it is a nonzero scalar plus a nilpotent difference.
The operators commute, so each polynomial must vanish on the integer lattice and hence identically.

In a class with some nonzero coefficient choose an angle monomial of maximal total degree among the nonzero collected terms in that class.
The coefficient of the same monomial in \(n\), after removing the nonzero common phase and a power of \(2\pi\), gives a Laurent polynomial relation on \(f_0\).
Indeed only the selected monomial of that degree supplies that particular highest term in \(n\).
The resulting relation is nonzero as a formal polynomial since within the class distinct frequencies differ by distinct integral vectors relative to the representative.
This contradicts [C2621, Polynomial tests](Yin_C_A2621_v1.md#polynomial-tests), which proves transcendence over the Laurent variables.
This proves the assertion about (4).

The same reasoning excludes a flat point for \(\sum_j B_j f^j\) with the actual \(f\) and a nonzero coefficient list.
Indeed on the boundary \(\cos\theta=\cos\phi\), all the jets of \(f\) and \(f_0\) agree by [C2621 (4) and its proof](Yin_C_A2621_v1.md#smoothness-and-decay).
A flat point there would give a zero jet of the real analytic expression (4) and hence an identity.
In either open region \(f\) is real analytic.
A flat point would force the expression to vanish on the connected component there, hence have a zero jet at a boundary point by continuity of all derivatives.
Every such component in the real plane has nonempty boundary since it is a proper open component, and its boundary is contained in the equality set.
This proves the two-angle assertion.

### Passing to the six angles

Apply the argument of [C2622](Yin_C_A2622_v1.md#individual-polynomial-tests) with exponential polynomials as coefficients.
Write the angles as \(x\) in the first pair and \(y\) in the last four.
Suppose \(\sum_j B_j(x,y)D^j\) is flat at \((x_0,y_0)\), with some \(B_j\) nonzero.
The coefficient of \(F^j\) is
\[
                        B_j(x,y)d(y)^j F'(y)^{-j} .
\]
For a nonzero \(B_j\) the product \(B_j d^j\) is nonzero real analytic as a complex-valued function.
It has a nonzero Taylor series at the point, and multiplication by the smooth unit \(F'^{-j}\) preserves this since \(F'\) is positive.
Thus for some derivative in the \(y\)-variables, the resulting coefficient at \(y_0\) has a nonzero jet in \(x\).
All resulting coefficients for this derivative are exponential polynomials in \(x\), since \(d,F'\) depend only on \(y\).
The derivative of the original sum restricted to \(y_0\) would give a flat point for a nontrivial polynomial in \(F\) of the excluded kind.
This proves the required nonflatness of \((1,D,\ldots,D^k)\) for every fixed \(k\).

Group the terms of \(P\) by their characters \(a\).
The largest vector norm of the resulting coefficient lists is at least the maximum in (1).
Normalize by that norm and apply C2708 to prove (1).

### Exterior powers

A nonzero formal minor of order \(r>0\) is nonzero almost everywhere by (1).
All larger minors vanish identically, giving the rank claim.
On the full measure set of rank \(r\) put \(p_0=1\) and \(p_j=\sigma_1\cdots\sigma_j\).
This is the operator norm of the \(j\)-th exterior power by singular value decomposition.
Its entries are precisely the corresponding minors.
Every formal minor has bounded degree and a bounded number of terms in terms of the fixed parameters, by expanding the determinant.
Since \(D\) is bounded, all evaluated \(j\)-minors therefore have magnitude bounded by \(C h_j\), and the matrix dimensions give \(p_j\le C h_j\).
Conversely \(p_j\) dominates the absolute value of a minor with a coefficient of modulus \(h_j\).
Thus
\[
                \Pr\{p_j\le s h_j\}\le C s^\gamma\qquad(0<s\le1)
\]
by (1).

It follows that \(\log(p_j/h_j)\) has an absolute tail bounded by \(C e^{-\gamma t_0}\) at \(t_0\ge0\), increasing the constant to include the bounded upper part.
Taking differences at consecutive orders and using a union bound at \(t_0/2\) gives (2) with the exponent halved if necessary.
In particular the logarithms are integrable.
By abelian Fourier transformation with the summed matrix trace,
\[
                 \mathcal P_A(T(D))=\int\log p_r\,d\omega .
\]
Integrating the tail bound for \(\log(p_r/h_r)\) gives (3).
For integral entries \(h_r\ge1\) by integrality of formal minors after collection, proving the last lower bound.

## Current assessment

[Selected decision](#decision-reviewed-minor-scales)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T08:43 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform scalar sublevels for the fixed smooth coefficient, ranks, singular values relative to formal minor scales and an additive estimate for the logarithm. |
| argument | [Argument](#argument) | Separation by periods, flat jets at the boundary, specialization to six angles, uniform character estimate and exterior powers. |
| dependency | [C2621](Yin_C_A2621_v1.md#decision-reviewed-simultaneous-rounding) | The smooth function, its positive analytic background, flat difference at the boundary and Laurent transcendence of the background. |
| dependency | [C2622](Yin_C_A2622_v1.md#decision-reviewed-single-dyadic-coefficient) | The six variables and the coefficient in (5), and the previous fixed polynomial estimate. |
| dependency | [C2708](Yin_C_A2708_v1.md#decision-reviewed-uniform-characters) | Uniform estimates over torsion-free abelian extensions with arbitrary moving character frequencies. |

### Decision reviewed-minor-scales

| Field | Value |
| --- | --- |
| date | 2026-12-31T08:47 |
| status | proved |
| reason | Translations by periods and the analytic boundary values exclude flat exponential polynomial tests. Each exterior power is bounded above at its formal coefficient scale and a minor attaining that scale controls its lower tail. Integrating gives (3) with the summed trace. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform scalar sublevels for the fixed smooth coefficient, ranks, singular values relative to formal minor scales and an additive estimate for the logarithm. |
| argument | [Argument](#argument) | Separation by periods, flat jets at the boundary, specialization to six angles, uniform character estimate and exterior powers. |
| dependency | [C2621](Yin_C_A2621_v1.md#decision-reviewed-simultaneous-rounding) | The smooth function, its positive analytic background, flat difference at the boundary and Laurent transcendence of the background. |
| dependency | [C2622](Yin_C_A2622_v1.md#decision-reviewed-single-dyadic-coefficient) | The six variables and the coefficient in (5), and the previous fixed polynomial estimate. |
| dependency | [C2708](Yin_C_A2708_v1.md#decision-reviewed-uniform-characters) | Uniform estimates over torsion-free abelian extensions with arbitrary moving character frequencies. |
| review | [R2693](../audits/reviews/Yin_R_A2693_v1.md#finding) | Independent review of the statement and argument, including the two-angle and six-angle nonflatness, uniformity in the group and frequencies and all matrix conclusions. |
