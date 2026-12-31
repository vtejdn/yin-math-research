---
author: Yin
---

# Bounded Mahler measure of an independent determinant before group substitution

On 31 December 2026 UTC I continued [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions).
C2645 suggests using only the ordinary Mahler measure of a scalar determinant in independent phases to bound the number of group labels that matter to an injective input.
It is necessary to separate factors \(1\pm x^a\), which can have zero logarithmic cost and arbitrarily many independent occurrences.
I propose the following general lemma.

Let \(f\) be an integral Laurent polynomial with width at most one in each variable and logarithmic Mahler measure at most \(C\).
Remove monomials and all binomial factors of Mahler measure one.
The number of remaining monomials should be bounded by an explicit function of \(C\) alone, in arbitrary dimension.
The coefficient sizes are automatically bounded by \(e^C\) by successive integrations.
The dimension of the affine span of the remaining support would then be bounded as well.

On 31 December I looked for local and external results on height versus number of monomials, especially in the multiaffine irreducible case.
C1799, AV19 and searches on multivariate Mahler measure, irreducibility, degree in each variable and sparse lower bounds concerned controlling the measure or individual coefficients given sparsity, rather than obtaining this bound for the reduced support.
The estimate below uses the difference of the two logarithms obtained by splitting each variable.

## A drop at every variable of a nonreciprocal irreducible polynomial

Write \(f=A+x_i B\) and use
\[
             m(f)=\tfrac12\left(m(A)+m(B)+
                         \|\log|A|-\log|B|\|_1\right).
\]
Ignore variables constant across the support.
For integral inputs all nonzero coefficient faces have nonnegative measure.
At another variable \(z\), write \(A=a+zb\), \(B=c+zd\).
Conditional on the remaining variables, the first Fourier coefficient of \(\log|A|\) at \(z\) is half of \(b/a\) or \(\bar a/\bar b\), using the larger denominator in modulus.
For \(B\) use the other pair.
The difference has numerator from \(bc-ad\), \(b\bar d-a\bar c\) or their conjugates.
If both Laurent numerators are nonzero, the expected absolute difference is at least \(\tfrac12\exp(-O(C))\).
Indeed the denominators are bounded by the two maxima with logarithmic means \(m(A)\) and \(m(B)\).
For the selected numerator use the smaller modulus of the two polynomials and bound the logarithm of their maximum above by their common size estimate.
The first numerator is nonzero for every active second variable in an irreducible \(f\) by coprimality.
If the second vanishes for every other variable, \(|A|/|B|\) is constant on the torus.
By coprimality then \(A\) and \(B\) are reciprocals up to a scalar and monomial.
A nonunit scalar ratio is separated from one by the coefficient bound.
Thus when \(f\) is nonreciprocal the smaller of \(m(A),m(B)\) drops by some uniform positive \(\delta(C)\) at every split.
If \(f\) is irreducible reciprocal and has more than two terms, every nonconstant factor of \(A\) is nonreciprocal since \(B\) is a reflected copy and there is no common factor.

## Bounding the discarded binomial factors of a face

Even at a split with measure drop the selected face can have many independent factors of logarithmic measure zero.
Their number is bounded by the difference of the two log moduli at the current split.
For each factor on a disjoint variable set, take one coordinate and change it by a signed monomial so that the factor has the form \(1+z_j\).
This preserves independent Haar measure and width one in the chosen coordinates.
For the opposite face \(B=c+z_j d\), the restriction \(c-d\) is nonzero by coprimality.
The real part of its first Fourier coefficient is smaller than \(1/2\) by at least
\[
             \frac{|c-d|^2}{4\max(|c|,|d|)^2}
\]
conditionally.
The expectation of this lower bound is at least \(e^{-2C}/4\) by Jensen.
Thus for \(X=\log|A|-\log|B|\) and \(Y=\sum_{j=1}^k\cos\theta_j\) on the chosen coordinates we have \(E(XY)\ge ke^{-2C}/4\).
On subtracting the mean in those coordinates the variance of \(X\) is at most \(O(k)\) by the one-variable Fourier series for the logarithm and orthogonal projection away from each coordinate constant.
Its first absolute moment is at most \(4C\).
As \(E Y^4=O(k^2)\), Hölder interpolation between the first and second norms bounds the covariance by \(O(\sqrt{C}k^{3/4})\).
This bounds the number \(k\) in terms of just \(C\).
The estimate works with the roles of the faces reversed.

## Turning small faces into a small support

Induct on the measure budget in multiples of \(\delta(C)\).
Every nonmonomial irreducible factor other than the unit binomials costs at least this much, by first treating a nonreciprocal factor, then splitting a reciprocal one into two faces that have no common variable factor.
At each variable of the current nonreciprocal irreducible polynomial, one side has bounded support by induction and the binomial count.
Choose the corresponding subset of the full monomial list and flip that variable if necessary.
If there are too many distinct such subsets, find a large sunflower of sets of equal size using the elementary maximal disjoint family induction.
Setting one selected variable to zero removes all common monomials.
The others now have pairwise disjoint nonempty supports.
The result is a sum of many independent circle terms plus a constant, with nonzero integral Laurent coefficients in the remaining variables.

Three independent uniform phases with nonzero scalar multipliers have mean log modulus at least the average of the three logs of the moduli plus an absolute positive constant.
If the moduli differ significantly, use the largest log.
Otherwise integrate one phase first and take a fixed arc on which the other two align.
By ternary grouping this gives at least a constant times \(\log L\) for \(L\) terms, even allowing dependence among the coefficient polynomials, whose log means are nonnegative.
Thus the sunflower is bounded in size.
Distinct rare subsets are then bounded in number, and duplicating a variable with the same pattern does not increase the number of monomials.
Finally each reciprocal irreducible polynomial has both faces made of nonreciprocal factors already controlled at the current budget.
The proof gives a recursive bound with no novelty assertion.
Verify the appropriate source attribution for the sunflower step, the Fourier projections and the linear sum inequality before retention.

## Integral determinant comparison

For \(T=A+P\operatorname{diag}(g_i)Q\) integral as in the dimension calculation, use the independent scalar determinant \(f(x)\).
Injectivity forces \(f\ne0\).
Choose any exponent \(a\) of nonzero coefficient \(c\).
The zero-character normalization in C2641 gives
\[
  \ell(T)=\log |c|+\ell(I+\operatorname{diag}(g_i^{\epsilon_i})C),
  \qquad f(x)=c x^a \det(I+\operatorname{diag}(x_i^{\epsilon_i})C),
\]
with each \(\epsilon_i\) equal to one or minus one and \(c\) times each minor of \(C\) integral.
In particular \(|c|\le e^{m(f)}\).
The polynomial factors over the strongly connected components of the numerical matrix.
Check Al Ahmadieh's irreducibility result for the generic diagonal determinant for the precise attribution.
There is a direct proof here.
The mixed log derivative in two variables is the negative product of the opposite entries of \(C(I+\operatorname{diag}(x_i)C)^{-1}\).
Each entry corresponding to a reachable pair is nonzero by a shortest directed path, whose interior variables cannot occur in another order at the same minimum length.
The disjoint variable sets in a multiaffine factorization would force such a derivative to vanish.
Thus a binomial factor occupies its own strong component, with exactly one full directed cycle.
If the ratio of the two coefficients is a unit up to sign, the full operator on that component contributes nonnegative logarithm at any injective specialization by the circle law, or by the product of nonzero finite cyclic eigenvalues in a group with torsion.
All those blocks can therefore be discarded for a lower bound.
The remaining block sum has denominator \(|c|\) on every minor and its principal minors are bounded by \(e^{m(f)}/|c|\).
Its determinant polynomial has as many terms as the reduced \(f\) after deleting the unit binomials.
C2645 would compress this to bounded order and bounded integral coefficient sum with a loss of only a bounded constant.
Thus the uniform lower-bound part of A0006 would be equivalent to a bound depending only on \(m(f)\), with no separate input order or weight bound.

## Paying a common minor denominator only once

There is no need to lose the extra \((d-1)\log |c|\).
For the compressed matrix \(S\) of positive order \(d\), use the lattice generated by the rows of \(I,S\).
It lies between \(\mathbb Z^d\) and \(D^{-1}\mathbb Z^d\) for \(D=|c|\).
The determinant of a row basis is \(1/h\) up to sign with \(h\) integral by expressing the identity rows in that basis.
It is an integer multiple of \(1/D\) by multilinearity and the common denominator for all minors.
Thus \(h\) divides \(D\).
The inverse basis matrix gives integral columns on which \(S\) is integral.
Multiply one column by \(D/h\) and triangularize the resulting column lattice by taking successive least positive projections and reducing earlier columns with later ones.
This gives an integral \(E\) of determinant \(D\) with entries of size at most \(D\) and \(SE\) integral.
Consequently \(J=E+\operatorname{diag}(W)SE\) has **exactly** the logarithm of the original lift in a torsion-free group at injective inputs.
Even the independent scalar logarithmic measure is unchanged by discarding unit binomials and restricting coordinates isomorphically on the exponent span.
The latter follows by comparing moments of the two squared moduli using equality of all sum relations between exponents.
For an arbitrary group every discarded injective cycle of finite order \(r\) contributes \((\log 2)/r\).
Apply the same denominator argument without discarding components on an exposed face if needed.

Correction about equality.
A torsion-free group still allows the cycle product to be the identity.
An injective discarded cycle with this product contributes \(\log 2\).
The exact relation includes all the finite-order corrections above, even in the torsion-free case.
