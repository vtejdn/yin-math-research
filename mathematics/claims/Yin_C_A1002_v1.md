---
author: Yin
---

# An explicit observation radius for ranks with arbitrary complex coefficients

For a fixed finite list of word supports, ranks on two sofic models can be compared simultaneously at all complex coefficients.
The radius below is computable without the group, approximating permutations or scalar coefficients.
The comparison also works for arbitrary unitary tuples under an integral determinant condition on two specified tests and their mixed evaluations.

## Statement

### A local trace comparison

Let \(X_0,X_1\) be tuples of \(g\) unitaries in finite von Neumann algebras with faithful normal tracial states \(\tau_0,\tau_1\).
For \(R\ge0\), let \(S_R\) be the span of the words of length at most \(R\) in the generators and inverses of the free group on \(g\) letters.
Define
\[
  \delta_R=\sup\left\{
     \tfrac12|\tau_0(W(X_0))-\tau_1(W(X_1))|:
        W\in S_R,\ \max_{i=0,1}\|W(X_i)\|\le1\right\}.
\]
It lies in \([0,1]\).

Let \(P\) be a matrix polynomial in such words and \(s\ge1\) scalar slots as in [C1001](Yin_C_A1001_v1.md#the-two-tests), with integer coefficients.
Keep \(n_0,d,n_s,m=2^s\) there.
For every monomial in the scalar slots, let the word polynomial in each entry have word lengths at most \(L\ge1\) and sum of absolute coefficients at most \(H\ge1\).
We may use upper bounds throughout.
Set \(B=\max(2,n_s H)\).

Assume that each of the two matrices \(T=F_{s,\omega}^{\pm}\) in [C1001, (2)](Yin_C_A1001_v1.md#comparing-two-inputs) on each of the \(2^m\) mixed assignments has
\[
                          \int_{(0,\infty)}\log u\,d\mu_{|T|}(u)\ge0.  \tag{1}
\]
The product trace is summed over the matrix diagonal, and zero is omitted.
For every integer \(j\ge2\),
\[
 \boxed{
 \sup_{z\in\mathbb C^s}
     \frac{|\operatorname{rk}P(X_0,z)-\operatorname{rk}P(X_1,z)|}{n_0}
 \le 2(16d)^{3/2}
 \left(\delta_{2jL}^{\,m}
          +\frac{8\log B}{\log j}+2e^{-\sqrt j}\right)^{1/3^s}.}      \tag{2}
\]
This holds also for nullity.
As in C1001, the last slot can be an arbitrary affiliated \(q\times q\) matrix in a common independent finite tracial algebra, dividing the compared values further by \(q\).

### Sofic models

For any two [models of C974](Yin_C_A0974_v1.md#models-and-measurements) condition (1) is automatic.
This includes the regular markings of sofic groups, finite permutation models, and the commuting actions with finitely many free left orbits of a countable sofic group.
The two models may have different left groups.

For each model, at a uniform left orbit record the subset of words of length at most \(R\) fixing a representative of that orbit.
Let \(\theta_R\) be the total variation distance of the two resulting probability laws on subsets, using half the sum of absolute differences.
In (2) one may replace \(\delta_R\) by \(\theta_R\).
In particular, if in both models at least a fraction \(1-\eta\) of the orbits give the same prescribed pattern, one may use \(\eta\).
For two regular markings agreeing on the relations up to \(2jL\) one may use zero.

For every finite list of rank or nullity tests on fixed word matrices with arbitrary complex coefficients, the following choice of common radius is effective.
Give each coefficient its own slot, and allow dummy slots and monomials with coefficient zero to get positive upper bounds as above.
For each template choose \(j\ge2\) large enough for \(n_0\) times the right side of (2) with \(1/j\) in place of \(\delta_{2jL}\) to be strictly smaller than the desired positive rational error.
Use as radius the maximum of the resulting \(2jL\) and require agreement with the common prescribed pattern at error at most the reciprocal of that radius.
The same conclusion holds for ranks of any fixed templates using blocks, arithmetic, adjoints and relative inverses, with a finite effective conversion of the templates.

This makes the rank part of the [common radius of C974](Yin_C_A0974_v1.md#local-comparison) effective.
We make no corresponding rate assertion here for positive-scale slopes or unregularized logarithms.
The radius is a sufficient bound and is not an algorithm for finding a finite approximation of an unspecified group.

## Argument

### Alternating mixed moments

Work in the direct sum \(M\) of the two algebras as in [C1001](Yin_C_A1001_v1.md#two-inputs-and-pure-assignments).
Let \(V_R\subset M\) be the image of \(S_R\) on the direct sum tuple.
The norm on this subspace of the signed functional \(\phi=(\tau_0-\tau_1)/2\), using the two coordinates, is \(\delta_R\).
The opposite copy has the same norm since passage to the opposite is isometric and leaves the functional complex linear.

On the algebraic tensor product of \(m\) copies of these subspaces, ordinary or opposite, the tensor product of the signed functionals has norm at most \(\delta_R^m\) for the spatial norm.
Indeed for a finite sum of simple tensors, evaluate between unit vectors on all the remaining legs, regarding those legs together as a Hilbert space.
This yields a matrix coefficient in the first subspace with norm at most the original operator norm.
Applying the signed functional gives a bound for every such matrix coefficient after slicing.
Thus one slice costs at most \(\delta_R\), and the remaining tensor still lies in the corresponding finite span.
Use faithful spatial representations and iterate.

For either sign take \(T=F_s^\pm\) in the product of the direct sums.
On every mixed assignment \(\|T\|\le B\), since each entry has norm at most \(H\) and the matrix size is at most \(n_s\).
By the entry description of C1001 the same word length \(L\) works on every leg.
The polynomial matrix
\[
                            Q_j(T)=(I-T^*T/B^2)^j
\]
is a positive contraction.
Every entry lies in the indicated tensor of the spaces \(V_{2jL}\), using the specified opposite copies.
Indeed products in an opposite factor simply reverse the order of the words.
Subtract \(I/2\), which contributes zero to the signed trace since \(\phi(I)=0\).
The norm of the result is at most \(1/2\).
Consequently the alternating sum as in C1001, with \(\operatorname{Tr}Q_j(T)\) in place of each ordinary nullity for the one sign and with the corresponding product traces, has modulus at most \(n_s\delta_{2jL}^m/2\).

### From moments to the two kernels

We use the elementary determinant cutoff of [C458](Yin_C_A0458_v1.md#general-approximations) with the polynomial approximation in [C498](Yin_C_A0498_v1.md#an-effective-radius-from-determinant-class).
On one mixed assignment, the mass for \(0<u/B\le j^{-1/4}\) under the law of \(|T|\) is at most \(4n_s\log B/\log j\).
Indeed the logarithm on this interval is bounded by \(\log B-\tfrac14\log j\), on the remaining positive part by \(\log B\), and (1) gives the bound.
On \(u/B>j^{-1/4}\) the multiplier \((1-u^2/B^2)^j\) is at most \(e^{-\sqrt j}\).
At zero the multiplier is exactly one.
It follows that the summed trace of \(Q_j(T)\) differs from the kernel trace by at most
\[
                        n_s(4\log B/\log j+e^{-\sqrt j}).
\]
The sum of the absolute coefficients of the alternating average is one.
Using the estimate for both signs together with the preceding moment bound proves
\[
             D_s/n_s\le \delta_{2jL}^m+8\log B/\log j+2e^{-\sqrt j}.
\]
Applying [C1001, (3)](Yin_C_A1001_v1.md#comparing-two-inputs) proves (2), including its independent substitution, since the two integral tests are unchanged by that substitution.

### Orbit patterns and the effective choice

Use the [orbit representatives of C458](Yin_C_A0458_v1.md#general-approximations).
The unitaries act by monomial matrices with entries in the integral group ring of the left group.
The trace is the average of the vector states at the representatives, each of which takes value one on a word fixing the representative and zero otherwise.
Thus the value of a functional at a representative on \(W\in S_R\) is determined by the recorded subset, independently of the model.
For a pattern occurring in either law, the absolute value is at most one if both represented norms are at most one.
Pairing the difference of the two laws with these values gives
\(\delta_R\le\theta_R\).
If both assign at least \(1-\eta\) to the same pattern, their common mass is at least \(1-\eta\), giving the asserted bound.

The opposite of a coefficient matrix algebra identifies with the same group matrix algebra by transpose and inversion of group elements.
These operations preserve integral entries and the normalized matrix and group trace.
Every mixed \(T\) is therefore an integral group matrix over a product of the left groups, with the normalization from the product of their orbit counts.
By [the sofic determinant argument of C451](Yin_C_A0451_v1.md#sofic-groups-and-arbitrary-conjugacy-classes) this gives (1).
Specifically, products of finitely many sofic groups, repetitions included, are sofic by product permutations.
An integral word matrix on finite permutation models has nonnegative omitted-zero integral because the product of the positive eigenvalues of its integral Gram matrix is a positive integer by the characteristic polynomial.
Moment approximation on a common bounded interval gives weak convergence of the singular laws.
The truncation of the logarithm from below at \(-K\), still taking zero at zero, is upper semicontinuous there.
Thus its integral on the limit is nonnegative, and then \(K\to\infty\) gives (1).
Positive trace normalization preserves this inequality.

Finally the [graph equations of C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns) compute the rank of each fixed relative inverse expression as a difference of two kernel dimensions.
Use the equations defining the output together with its witnesses and then set the output to zero.
The kernel difference is the dimension of the output space.
Push adjoints to the input words and coefficient slots by the block rules and \((T^\dagger)^*=(T^*)^\dagger\).
Each new scalar or conjugate can be regarded as a separate slot until the final specialization.
This constructs a finite list of polynomial matrices, with the word supports and integer coefficients known syntactically.
Choose the separate errors so their sum is below the requested one, with nullities obtainable by subtracting ranks from the known widths.
The right side in the choice of \(j\) tends to zero and the strict inequalities can be certified with rational upper bounds on the displayed elementary functions, for instance by increasing \(j\) and using error \(1/j\) in the final numerical upper bounds.
An orbit pattern at the maximum radius restricts to the patterns for every smaller chosen radius.
This proves effectiveness.

## Current assessment

[Selected decision](#decision-reviewed-effective-radius)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T18:06 |
| status | open |
| reason | Make the observation radius for uniform rank estimates explicit and compare different orbit-pattern laws. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Norm comparison on a local span, the explicit error under the finite determinant hypothesis, and effective radii for ranks and nullities in sofic models. |
| argument | [Argument](#argument) | Signed slices, opposite and mixed weights, moment cutoffs, model traces, the omitted-zero determinant bound and conversion of relative inverse systems. |
| dependency | [C1001](Yin_C_A1001_v1.md#decision-reviewed-two-integral-tests) | The mixed average, size and entry bounds, coefficient exponent and the independent final slot. |
| dependency | [C458](Yin_C_A0458_v1.md#general-approximations) | Realization over the left group with the normalized orbit trace and the integral determinant cutoff. |
| dependency | [C451](Yin_C_A0451_v1.md#sofic-groups-and-arbitrary-conjugacy-classes) | Finite products of sofic groups, integral matrices, moment approximation and upper semicontinuity at the omitted zero. |
| dependency | [C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Effective graph systems on affiliated columns, relative inverses and projection of the output space. |
| support | [C498](Yin_C_A0498_v1.md#an-effective-radius-from-determinant-class) | The earlier polynomial cutoff with a different determinant-class hypothesis. |
| support | [C974](Yin_C_A0974_v1.md#local-comparison) | Earlier common radius for ranks and further measurements, without a numerical bound. |

### Decision reviewed-effective-radius

| Field | Value |
| --- | --- |
| date | 2026-12-20T18:10 |
| status | proved |
| reason | The signed slice estimate on the word span and the two integral determinant cutoffs give an explicit radius for the rank measurements. Only two types of integral matrices have to satisfy the determinant hypothesis on all their mixed evaluations. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Norm comparison on a local span, the explicit error under the finite determinant hypothesis, and effective radii for ranks and nullities in sofic models. |
| argument | [Argument](#argument) | Signed slices, opposite and mixed weights, moment cutoffs, model traces, the omitted-zero determinant bound and conversion of relative inverse systems. |
| dependency | [C1001](Yin_C_A1001_v1.md#decision-reviewed-two-integral-tests) | The mixed average, size and entry bounds, coefficient exponent and the independent final slot. |
| dependency | [C458](Yin_C_A0458_v1.md#general-approximations) | Realization over the left group with the normalized orbit trace and the integral determinant cutoff. |
| dependency | [C451](Yin_C_A0451_v1.md#sofic-groups-and-arbitrary-conjugacy-classes) | Finite products of sofic groups, integral matrices, moment approximation and upper semicontinuity at the omitted zero. |
| dependency | [C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Effective graph systems on affiliated columns, relative inverses and projection of the output space. |
| support | [C498](Yin_C_A0498_v1.md#an-effective-radius-from-determinant-class) | The earlier polynomial cutoff with a different determinant-class hypothesis. |
| support | [C974](Yin_C_A0974_v1.md#local-comparison) | Earlier common radius for ranks and further measurements, without a numerical bound. |
| review | [R960](../audits/reviews/Yin_R_A0960_v1.md#finding) | Full proof of the estimate, the mixed normalized traces, all the stated model and template conclusions and the limits of effectiveness. |
