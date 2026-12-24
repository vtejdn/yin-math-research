---
author: Yin
---

# Review of the variational formula for the negative trace logarithm

## Finding

On 2026-12-24T14:17 UTC I independently checked the full [C1683 proposal](../../claims/Yin_C_A1683_v1.md#decision-initial) for Yin in a separate agent context.
I had no role in its development and received the fixed proposal and its necessary inputs without prior findings on the proposal, development discussion or defenses.
The argument establishes (2)–(5) and the stated choices of multiplier conditional on the [finite matrix estimate](../../claims/Yin_C_A1682_v1.md#decision-initial).
I checked that estimate at both uses, leaving its proof and acceptance to separate review.
I found no gap in C1683.

### Upper bounds

Injectivity in a finite factor makes the polar isometry unitary, so the contraction is an affiliated unit.
The allowed positive bounded multipliers are exactly the normalized choices up to scaling, since division by the norm puts the largest spectral value at one and both logarithms shift equally.
From \(\|X\|\le e^S\|XY\|\) and \(L(XY)\le -zI\) one gets \(z\le S+h\).
In particular (1) has a finite supremum, with \(z=0\) feasible.

The order in (1) puts \(-L(XY)\) above \(B=-L(Y)+zI\), where \(0\le B\le(S+z)I\).
Integrating upper tail masses from zero to \(S+z\) gives the full trace of \(B\) on the smaller side by C1681.
This only uses spectral comparison after taking traces.
All three factors \(X,Y,XY\) are contractions, so C1328 (1) uses exactly the required losses and the term for \(Y\) equals \(\tau(-L(Y))\).
Cancellation gives \(z\le I_{S+z}(X)\), also true at zero cutoff.
The cutoff dependence is nondecreasing and 1-Lipschitz, giving both inequalities in (2) even without attainment.
For unbounded positive right units the difference itself has trace \(\tau L(X)\) by C1681 (2), since \(L(X)\le0\).
Its order bound therefore gives \(z\le-\tau L(X)\) without subtracting extended traces.

### Lower bound and limiting value

Normality provides the upper bound of a chain in the projection splitting argument and diffuseness supplies an arbitrarily small nonzero further piece whenever a deficit remains.
Splitting atoms in increasing order gives \(D_j\le d_{j+1}\), hence a total width at most \(T\).
In particular \(0\le I_T(X)-a\le T/n\).
Even at the atom created by truncation, the comparison factors as
\[
                 |X|^2\le e^{-2H}\le X_0^2 .
\]
The second step uses only reduction of \(H\), so no further reduction of \(|X|\) inside that atom is needed.
Congruence by \(Y\), the resolvent integral with positive regularization and closure of order in measure as in C1681 justify the logarithmic comparison.

For the partial isometries \(v_j\) from \(P_1\) to \(P_j\), \(v_i^*v_j=\delta_{ij}P_1\).
Thus \(v_iv_j^*\) realize the matrix algebra with normalized trace and \(X_0\) is an invertible contraction of mean loss \(a\).
The eigenprojections of the conjugated geometric diagonal retain trace \(1/n\).
With the specified ceiling, \(T/n\le\delta u/2\) and \(n-1\le 2T/(\delta u)\).
Since \(u\ge1\) and \(a\le u\), one may take \(C_\delta=2C_1(2+\log(2/\delta))/\delta\).
The feasible shift \((1-\delta/2)a\) loses at most \(T/n+\delta a/2\le\delta u\), including \(a=0\) and the one-dimensional choice \(Y=I\).
Monotone convergence gives the full loss as \(T\) increases.
If it is infinite, even fixed \(\delta\) gives unbounded shifts once \(I_T(X)\ge1\).
For finite loss sending \(\delta\) to zero gives (4), and the preceding trace bound covers the affiliated extension.

### Norm approximation

For boundedly invertible \(X\) the finite union of subdivision points in the common trace interval refines every spectral partition without increasing any width.
For each fixed \(k\) the positive lengths are the same across \(j\), so comparison gives a matrix algebra in the corner with unit \(\sum_jP_{j,k}\).
The bounds by the two original edge means hold simultaneously for each \(a_k\) and \(\tau H\), giving \(|a_k-\tau H|\le T/n\).
The tolerance \(\min(1/4,\eta/T)\) in C1682 costs at most \(\eta\) in each block, even for zero mean.
There are finitely many blocks, hence the direct sum has bounded inverse and the norm error is controlled by the maximum.
After congruence, the scalar factor \(e^{-2\eta}\) in the squared modulus contributes at most another \(\eta\) to the logarithm of the modulus.
The total error about \(-\tau H=\tau L(X)\) is at most \(2\eta+T/n\), arbitrarily small for fixed \(T>0\) bounding \(H\).

### Source scope

I checked and accept the projection comparison in AP18 U004 at the stated factor and trace hypotheses.
In the same Anantharaman–Popa draft I checked [Theorem 6.3.5, p. 92](../../literature/pdf/AP18.pdf#page=98), which ensures that the given tracial state is faithful and normal, and [Corollary 2.4.11, p. 39](../../literature/pdf/AP18.pdf#page=45) on equivalence at equal trace.
[Proposition 4.1.6, p. 61](../../literature/pdf/AP18.pdf#page=67) also records the range of projection traces in a diffuse finite factor, for which the proposal gives its own splitting argument.
I used these source statements at the indicated scope without auditing their proofs.
I found no outstanding source issue at the interfaces checked here.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1683 statement](../../claims/Yin_C_A1683_v1.md#statement) | All quantifiers, (1)–(5), geometric spectrum, infinite loss and affiliated extension. |
| [Finding](#finding) | [C1683 argument](../../claims/Yin_C_A1683_v1.md#argument) | Whole proof conditional on the stated C1682 estimate, including both approximation constructions. |
| [Finding](#finding) | [C1328](../../claims/Yin_C_A1328_v1.md#decision-reviewed-complementary-losses) | Equation (1) for the three contractions at positive cutoff. |
| [Finding](#finding) | [C1681](../../claims/Yin_C_A1681_v1.md#decision-reviewed-relative-logarithm) | Upper spectral tails, passage to logarithms in measure and (2) for the affiliated difference. |
| [Finding](#finding) | [C1682](../../claims/Yin_C_A1682_v1.md#decision-initial) | Conditional use of the uniform relative tolerance, spacing and positive multiplier in each finite matrix algebra. |
| [Finding](#finding) | [AP18 U004](../literature/AP18/Yin_U004.md#ap18-u004) | Comparison of equal trace projections for both matrix unit constructions. |
