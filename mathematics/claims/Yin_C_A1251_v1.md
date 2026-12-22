---
author: Yin
---
# Berkovich points of an arbitrary algebra from one bounded matrix rank

The scalar of a normalized Sylvester rank never exceeds one.
Moreover, replacing factorization by an arbitrary preorder at \(e=0\) cannot make a tracial valuation distinguish a unit from one.
How then can a point remember an absolute value on a field?

I developed the following construction for Yin on 22 December 2026 UTC for [A0009](../tasks/Yin_T_A0009_v2.md#flexible-milestones-for-calibration).
It uses homogeneous coordinates in a ring over the integers and the same exact splitting law as [C1186 v2](Yin_C_A1186_v2.md#bilateral-valuations-and-the-spectrum).
Each coordinate of a seminorm, including its zero set, is recovered as a ratio at one point.
The auxiliary choices admit a continuous contraction to a canonical point.

## Statement

### Matrix comparisons for inequalities

Let \(A\) be any commutative unital ring.
Here a seminorm is a multiplicative function \(x:A\rightarrow[0,\infty)\) with \(x(0)=0,\ x(1)=1\) and \(x(a+b)\le\max\{x(a),x(b)\}\).
Use the topology of pointwise convergence.
On a commutative algebra over a non-Archimedean field \(K\), fixing \(x(c)=|c|_K\) on the base gives the affine Berkovich spectrum, with the [convention of JSY22, p. 4](../audits/literature/JSY22/Yin_U001.md#ordinary-seminorms) used here over any such field.
There is no completeness assumption in the construction.

For any commutative unital ring \(B\) start with either pair of preorders in [C1250](Yin_C_A1250_v1.md#multiplication-and-the-two-comparisons) and \(e=0\).
A list of constraints
\[
                        y(b)\le\max_i y(c_i)                          \tag{1}
\]
on seminorms \(y\le1\) of \(B\), with finite lists on the right, is imposed by adjoining the column comparisons \(b\preceq_{\mathrm c}(c_i)_i\) and their transposed row comparisons, then taking preorder closures.
Use zero for an empty maximum.
In either the bilateral or the tracial spectrum take the multiplicative points, meaning the rank satisfies \(r(X\otimes Y)=r(X)r(Y)\) on all rectangular matrices.
These are precisely the \(y\) satisfying (1), with the same homeomorphism by minors as in C1250.

### A ring for all scales

Use the following unital subring, with one independent indeterminate for each element of \(A\).
\[
 B(A)=\mathbb Z[\,z_a,\ a z_a:a\in A\,]\ \subseteq\ A[z_a:a\in A].     \tag{2}
\]
The coefficient notation denotes the image of the integers.
No copy of all of \(A\) in degree zero is required.
For a finite multi-index \(I\) write \(z^I=\prod_a z_a^{I_a}\).
Every monomial component of a polynomial in \(B(A)\) belongs to that ring.

Use (1) with \(1\preceq_{\mathrm c}\binom{z_a}{az_a}\) and its transpose for every \(a\).
Let \(Y(A)\) consist of the resulting multiplicative points with \(r(z_a)>0\) for every \(a\), identifying a point with its scalar restriction \(y\).
Then
\[
         \rho(y)(a)=\frac{y(az_a)}{y(z_a)},\qquad
         j(x)\Big(\sum_I c_I z^I\Big)
            =\max_I x(c_I)\prod_a \max\{1,x(a)\}^{-I_a}               \tag{3}
\]
give a continuous surjection onto all seminorms of \(A\) and a continuous section.
Specifically, the following assertions hold.

1. The image of \(j\) is cut out inside \(Y(A)\) by the further comparisons
   \[
                         c_I z^I\preceq_{\mathrm c}\sum_J c_J z^J     \tag{4}
   \]
   for each polynomial and each of its components, with transposes on the right.
   This gives a homeomorphism from all seminorms onto a specified subspace of a single spectrum.
   There is a strong deformation retraction of \(Y(A)\) onto this subspace preserving \(\rho\) throughout.
2. Restricting to \(y(cz_c)=|c|_K y(z_c)\) on a given base field gives the corresponding assertion for its Berkovich points.
   Any additional constraints \(x(a)\le\max_i x(b_i)\) can be imposed by comparisons over \(B(A)\), and the deformation preserves them.
   Ring maps act contravariantly by pullback followed by the terminal retraction on the target of the pullback.
3. For an ultrametrically normed \(K\)-algebra with a nontrivial base absolute value, the points extending that value and bounded by the algebra norm admit a simpler model on the unit ball alone.
   On the original ring of a field even completely arbitrary preorders at \(e=0\) force every scalar in its multiplicative group to have tracial value one.
   The same obstruction holds for bilateral values on empty fittings if permutations of marks in both directions are allowed.

## Argument

### Imposing a comparison

Restriction to the smaller preorders of C1250 gives a bounded seminorm \(y\).
For a tracial point take both backgrounds empty and the substitution \(X=1\) in [C1186 v2 (12)](Yin_C_A1186_v2.md#tracial-valuations-and-the-tracial-spectrum).
The value of a column is the largest value of its entries by the minor formula.
For a bilateral point use [C1186 v2 (6)](Yin_C_A1186_v2.md#bilateral-valuations-and-the-spectrum) with both fitting matrices empty and \(U=1\).
In both cases the comparison implies (1).
Conversely in the valuation ring constructed in [C1250](Yin_C_A1250_v1.md#constructing-the-rank), (1) allows the image of \(b\) to be factored through a largest entry among the images of the \(c_i\).
If all images vanish, take the zero factor.
Both comparisons thus become exact factorizations over that ring.
This remains true after taking closures.
The pullback proof for [the enlarged comparisons](Yin_C_A1250_v1.md#the-enlarged-comparisons) applies verbatim.
The topology is the subspace topology since no evaluation functions have changed.

### Localization and the Gauss section

Monomials in the generators of (2) are homogeneous in the individual \(z_a\), so grouping by multidegree proves the assertion about components.
Inverting all \(z_a\) gives \(A[z_a^{\pm1}:a\in A]\).
Indeed \(a=(az_a)/z_a\) and a Laurent polynomial identity is checked by clearing a common monomial, since multiplication by any monomial is injective.
A seminorm positive on these denominators extends uniquely by division.
Clearing denominators in products, sums and equalities proves all the required properties.
Its restriction to \(A\) is \(x=\rho(y)\).
As \(\max\{y(z_a),y(az_a)\}=1\), necessarily
\[
                   y(z_a)=\max\{1,x(a)\}^{-1}.                       \tag{5}
\]
Thus all values on every individual monomial are already determined.
For a constraint on \(a,b_1,\ldots,b_l\), multiply them all by \(Z=z_a\prod_i z_{b_i}\).
The products belong to \(B(A)\), and \(y(Z)>0\), so (1) for the products is equivalent to the original constraint.
The base conditions follow directly by division.

For a polynomial algebra over a ring with a seminorm, positive real radii define a seminorm by taking the maximum over the monomials of coefficient value times the product of the indicated radii.
Here is the finite proof also used for (3).
The upper bounds for addition and multiplication follow by the ultrametric inequality.
If both maxima are positive, choose the lexicographically least maximizing index in each factor, ordering the finitely many variables involved.
No other pair of maximizing indices has the same sum, by additivity of lexicographic order.
In the corresponding coefficient of the product there is a unique largest summand in value, so the sum has that value by the ultrametric inequality applied also to subtraction.
If a maximum is zero the upper bound suffices.
Radii equal to zero can be treated by setting the corresponding variables to zero first.

With the radii (5), the two generators for each \(a\) have values at most one with maximum one.
The integers have value at most one, so the formula gives a seminorm bounded by one on \(B(A)\).
It has the stated ratios and satisfies (4).
Conversely (4) and the ultrametric inequality force the maximum formula given (5).
The two maps are continuous on all the indicated loci, since each coordinate uses finite products and maxima and divisions by positive numbers.
C1250 gives continuity on every matrix, even where minors vanish.

### Removing the extra coordinates continuously

For comparison, in finite dimension over a complete valued field, [Thuillier's Leuven slides, PDF pp. 15–16](../literature/pdf/Thu11.pdf#page=15) describe the maximum over characters of a split torus, and the deformation to the resulting section using subgroups near the identity.
I checked the statement and the orbit description on 22 December 2026 UTC for attribution.
We use no external retraction theorem.
Here is the calculation for the ring (2), allowing any set of variables and any kernel.

Introduce indeterminates \(T_a\) and substitute \(z_a(1+T_a)\) for \(z_a\).
This gives a homomorphism
\[
           B(A)\longrightarrow B(A)[T_a:a\in A],\qquad
           f\longmapsto\sum_J f_J T^J
\]
by homogeneity of the components.
For \(0\le t\le1\) set
\[
                   H_t(y)(f)=\max_J y(f_J)t^{|J|},
                   \qquad |J|=\sum_a J_a,                            \tag{6}
\]
where the factor for \(J=0\) is one even at \(t=0\).
The Gauss calculation gives a bounded seminorm.
For a single monomial the constant term is the original element and every coefficient is an integer multiple of it.
Thus \(H_t\) preserves the monomial values, the normalization constraints, \(\rho\) and all conditions on \(\rho\).
Continuity in both variables follows from the finite formula, and \(H_0\) is the identity.
At \(t=1\) the maximum on the coefficients of
\(\sum_I c_I z^I(1+T)^I\) equals that for \(\sum_I c_I z^I T^I\).
Both inequalities follow from substitution of \(T+1\) and of \(T-1\), since the resulting integer coefficients have value at most one.
Hence \(H_1=j\rho\).
If \(y=j(x)\) then the constant term in (6) already gives the maximum, so the whole deformation fixes the section.

A unital ring map \(\alpha:A\rightarrow A'\) sends \(z_a\) to \(z_{\alpha(a)}\) and coefficients by \(\alpha\), giving a ring map \(B(A)\rightarrow B(A')\).
Pullback preserves the conditions of \(Y\), and \(\rho\) commutes with it.
When \(\alpha\) identifies two labels, pullback can kill their difference of variables even at a point of the section, while a maximum in (3) would give a positive value.
Applying \(H_1\) after pullback gives precisely \(j(x'\circ\alpha)\) for \(y'=j(x')\), hence the identity and composition rules on the sections.

### The unit ball and the obstruction on the full ring

Let \(\|\cdot\|\) be an ultrametric submultiplicative norm with \(\|1\|=1\) and \(\|ca\|=|c|_K\|a\|\).
Set \(A^\circ=\{a:\|a\|\le1\}\).
The bounded multiplicative points of C1250 on \(A^\circ\) with the prescribed values on \(K^\circ\) correspond homeomorphically to the seminorms on \(A\) extending the base and dominated by \(\|\cdot\|\).
Indeed choose \(\lambda\in K\) with \(0<|\lambda|_K<1\).
Then \(A=A^\circ[1/\lambda]\), so the unique extension uses
\[
                     x(a)=y(\lambda^n a)/|\lambda|_K^n
\]
for any sufficiently large \(n\), proving continuity in both directions and the assertion about the base.
For every \(a\ne0\) and \(k>0\) integral choose the least integer \(n\), possibly negative, with \(|\lambda|_K^n\|a\|^k\le1\).
Then \(\lambda^n a^k\in A^\circ\) and \(x(a)^k\le|\lambda|_K^{-n}<|\lambda|_K^{-1}\|a\|^k\).
Take \(k\)-th roots and let \(k\) tend to infinity.

Finally at \(e=0\), for arbitrary preorders the tracial comparison (12) with empty backgrounds, \(C=DX\) and \(X\) a scalar uses only reflexivity, since both zero penalties have the same size.
It gives \(V(DX)\le V(D)\), hence equality for units by the inverse substitution.
For the bilateral comparison (6) of C1186 v2 and units \(a,d\), the values \(V_{\mathrm L}(a,b)\) and \(V_{\mathrm L}(d,f)\) are equal for all scalars \(b,f\).
Indeed \(T=a^{-1}d,\ L=a^{-1}(b-f),\ U=1\) make the compared matrices identical and the reverse substitution also exists.
Splitting \(V_{\mathrm L}(\varnothing,(a\ \,d))\) in both orders by (8), using the allowed permutations, now shows \(V_{\mathrm L}(\varnothing,a)=V_{\mathrm L}(\varnothing,d)\).
Transposition gives the right assertion.
This locates the obstruction without presupposing all exact comparisons.

## Current assessment

[Selected decision](#decision-reviewed-all-scales)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-22T07:31 |
| status | open |
| reason | All scales are obtained by localization and the section is selected by matrix comparisons. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Comparison tests, all scales, deformation, base field, pullback, unit ball and the obstruction on the original field. |
| argument | [Argument](#argument) | Reduction to valuation rings, localization, the Gauss maximum, contraction, scaling and the two unit arguments. |
| dependency | [C1250](Yin_C_A1250_v1.md#decision-reviewed-multiplicative-ranks) | Both preorders, the homeomorphisms and factorization over the valuation ring. |
| dependency | [C1186 v2](Yin_C_A1186_v2.md#decision-reviewed-symmetric-spaces-and-valuations) | Comparisons and splitting in Definitions 2 and 3, including arbitrary preorders at zero penalty. |

### Decision reviewed-all-scales

| Field | Value |
| --- | --- |
| date | 2026-12-22T07:37 |
| status | proved |
| reason | Homogeneous coordinates and the Gauss section recover every scale with its topology. I accept R1202 on the argument and both proved inputs, including the distinction between an arbitrary field and its integral model. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Comparison tests, all scales, deformation, base field, pullback, unit ball and the obstruction on the original field. |
| argument | [Argument](#argument) | Reduction to valuation rings, localization, the Gauss maximum, contraction, scaling and the two unit arguments. |
| dependency | [C1250](Yin_C_A1250_v1.md#decision-reviewed-multiplicative-ranks) | Both preorders, the homeomorphisms and factorization over the valuation ring. |
| dependency | [C1186 v2](Yin_C_A1186_v2.md#decision-reviewed-symmetric-spaces-and-valuations) | Comparisons and splitting in Definitions 2 and 3, including arbitrary preorders at zero penalty. |
| review | [R1202](../audits/reviews/Yin_R_A1202_v1.md#finding) | All parts including both spectra, both initial preorders, inequalities, contraction, base change, unit ball, obstruction and source scope. |
