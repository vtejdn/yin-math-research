---
author: Yin
---

# Independent review of logarithmic bounds for Laurent monomials selected by lamp colors

## Finding

Reviewed at 2026-12-14T02:14 UTC for Yin.
I reviewed the entire [open candidate C542 v1](../../claims/Yin_C_A0542_v1.md#decision-initial) of 2026-12-14T02:07 UTC, unfiltered Git blob `da99a241cbe24e18d94a40a01e5afb92ae2acb9a` at commit `09b188fb6bcf47df0ae62886940b0b723e3a18e6`.
I worked in a separate agent context and took no part in developing the proof.
I received the candidate locator, the scope and the review instructions without the proposer's reasoning dialogue or defenses.
I formed my findings from the candidate, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract), the mathematical inputs and the original source passages before consulting the earlier Claim assessments or a sample review.
I relied on no earlier proof verdict.

**The argument proves (2) and (3) in full.**
The entropy cost compares dependent and independent monomials for complex weights, including equality of the kernel traces.
Integrality enters the separate lower bound for the independent model.
The hypotheses restrict the group and the operators, so this finding leaves the general questions of A0006 v2 open.

### The one-variable estimate and selection

I checked [Dobrowolski, 2017, Theorem 1.1, p. 484](../../literature/pdf/Dob17.pdf#page=1) and the induction on pp. 486–487.
A functional of norm one attaining the norm of a largest coefficient preserves height \(H\), even if some other coefficients disappear.
Removing a monomial preserves the modulus on the circle.
For \(k\ge2\) surviving terms, the theorem uses the maximum coefficient modulus and normalized Haar measure, with no monicity condition.
At threshold \(He^{-u}\) it gives the stated bound with exponent \(1/(k-1)\) and constant at most \(6K\), since \(12\sqrt2/\pi<6\).
For one surviving term the projection has constant modulus \(H\).
When \(u<\log K\) the right side of (4) already exceeds one, and above this range only the lower tail matters.

I also checked the derivative estimate used in that induction.
For the step from \(k\) to \(k+1\), start with \(k+1\) nonzero terms including a constant, so the normalized angular derivative has \(k\) terms.
This reads the coefficient list on p. 486 according to the stated induction step, despite its last index \(k\).
The reciprocal choice puts a coefficient of modulus one at exponent at least half the degree \(d\), hence the normalized derivative has height at least \(1/2\).
For \(f(x):=P(e^{2\pi i x})\) in the chosen orientation, each nonconstant real or imaginary component is monotone on at most \(2d\) arcs since its derivative has at most \(2d\) zeros.
On \(\{|f|\le v\}\) its total absolute derivative integral is at most \(4dv\), by restricting its values on each arc to \([-v,v]\).
The integral for a constant component is zero.
Thus \(\{|f|\le v,\ |f'|\ge2\pi d u\}\) has measure at most \(4v/(\pi u)\), sufficient for the cited \(6\sqrt2\,v/(\pi u)\).
Minimizing \(C_k(2u)^{1/(k-1)}+6\sqrt2\,v/(\pi u)\) gives the recurrence on p. 487 and the constant used in (4).

Integrating (4) gives \(\mathbb E|V|^j\le6Kj!K^j\).
Centering costs at most \(2^j\) in this moment, so the exponential series after the vanishing linear term is bounded by \(6K(2K|t|)^2/(1-2K|t|)\le48K^3t^2\).
The squared norm of the exterior product of the augmented columns equals the regularized Gram determinant.
Its coordinates are the minors themselves, with the identity minor \(\epsilon^{p/2}>0\) present for every conditioning.
At each reveal, independence expresses the martingale difference as a future average of differences centered only in the current variable.
Jensen's inequality and iteration give (6) for both signs of \(t\), uniformly in \(\epsilon\).

For each frozen \(y\), restricting the exponential integral to its selection event costs at most a factor \(1/p_y\) in the conditional expectation.
This uses the unconditional estimate for the fixed matrix even when the selection event depends on additional coordinates.
Taking logarithms, dividing by \(t\) and weighting by \(p_y\) gives the entropy term and compares to the same selection law with fresh variables.
The product of the marginals gives a probability measure, so Jensen applied to its density relative to the joint law on the latter's support gives \(H(Y)\le\sum_v H(y_v)\).

### Permutation models and traces

In the coordinates of [C468](../../claims/Yin_C_A0468_v1.md#fourier-coordinates-and-the-effect-of-one-site), the input at \(g_e^{-1}s\) reaches row \(s\) with multiplier \((s\omega)^{b_e}\).
The lamp generators give the coordinate multipliers at every row, so their joint spectral calculus includes the bounded measurable color functions.
The identity vector gives the expected diagonal at \(s=1\), summed over the input indices for a Gram matrix.
These facts use neither transitivity nor squareness and apply to the two copies of \(X\) with product Haar measure as well.

I checked the finite right actions and fixed-word tests in [Jaikin-Zapirain, GAFA 2019, §1.3, p. 469](../../literature/pdf/JZ19.pdf#page=6).
On the finitely generated subgroup specified for a cylinder, right multiplication by inverse lifts implements the left convention.
For each fixed path length the discrepancy words and all the needed stabilizer tests lie in one finite word ball.
At an \(H_o\)-good point \(v\), the maps \(\sigma(k)\) on the points \(\sigma(h)v\) act exactly by \(h\mapsto kh\).
Thus the whole orbit is good and the partition, including the remaining singletons, has class sizes bounded by \(|H_o|\).
For two row translates in the same site orbit the equality \(s^{-1}x=r^{-1}x'\) is equivalent to \(d_{x'}^{-1}rs^{-1}d_x\in H_o\).
This gives exactly the class test in (7) at the good roots.
Distinct orbits and the independent field use separate variables.

For completed Haar measure one may always choose Borel representatives for the cylinder colors before evaluating them on model arrays.
This keeps evaluations measurable even on exceptional arrays with coinciding coordinates and leaves the true law unchanged under all countably many translates.
At good roots, coincidences and independence give the full joint law.
In a path through an adjoint entry the shift reverses and the coefficient is conjugated at its original output row.
The word tests therefore give the correct expected returning paths in every Gram moment.
The norm bound by the sum of maximum absolute weights controls all exceptional roots.
Dividing by \(|V|\) keeps the sum over matrix indices, and uniform polynomial approximation then applies to each fixed regularized logarithm.

For a fixed variable and occurrence \((e,x)\), bijectivity of \(\sigma(d_x)\) allows at most \(|H_o|\) row sites reading that variable.
The scalar row index \(i_e\) is already fixed.
Even when several terms reach the same entry, each expanded minor uses a given row occurrence at most once.
All minors therefore use subset sums of a common list of at most \(h\) signed exponents, giving at most \(2^h\) powers before taking the squared norm.
The monomials use at most \(b|V|\) variables and the marginal entropy equals \(H(f)\) except on a vanishing fraction of sites, where \(\log|\mathcal C|\) suffices.
Dividing the selection bound by \(|V|\) gives the claimed cost for each fixed \(t\).
Only the finitely many monomial supports contribute to \(h\), even as the color cylinders grow.

### Integrality, limits and examples

Freezing the colors leaves integer Laurent polynomials in the independent variables, including after any identifications in the model.
For generic rank \(r>0\), a nonzero \(r\)-minor vanishes only on a Haar null set by successive one-variable slicing.
The norm of the \(r\)-th exterior power is the product of positive singular values there and dominates the minor's modulus.
I checked [Lück, arXiv:1901.00827v2, (1.2), p. 3](../../literature/pdf/Luc22.pdf#page=3).
The leading factor survives each circle integration, after removing any monomial.
The final leading coefficient is a nonzero integer.
Induction from this constant bounds the negative logarithmic part at each step since the positive part is bounded and the sliced integral dominates the next coefficient's logarithm.
This proves the finite mean bound, including constant matrices, with the empty sum zero in rank zero.

The [C466 polynomials](../../claims/Yin_C_A0466_v1.md#a-rational-logarithm-approximation) work on any common Gram interval \([0,M]\) with an integer \(M\ge1\).
The upper constants decrease to \(\log M\) by the geometric remainder bound and the newly added coefficient is nonpositive since \(H_{l+1}\ge H_M\).
The harmonic-number generating series gives the limit \(\log t\) at \(t>0\) while every polynomial vanishes at zero.
Passing each polynomial trace first and then using decreasing convergence preserves the nonnegative lower bound, with division by two for the Gram spectrum.
No convergence of finite-model nullities is required.

Finite cylinder partitions approximate the given finite partition in measure.
For each fixed path, invariance bounds the probability of a color mismatch by its length times the one-site error.
This gives moment convergence for both models with the same norm bound, and continuity of finite-alphabet entropy allows the comparison for each fixed \(t,\epsilon\) before taking the infimum.
For \(0<\epsilon<e^{-1}\), the ratio \(\log(u^2+\epsilon)/\log\epsilon\) is uniformly bounded on the common singular spectrum and converges to the indicator of zero.
The uniform comparison therefore identifies the nullities.
Subtracting the common kernel term gives decreasing convergence to the omitted-zero integrals, including the possibility of simultaneous divergence for complex weights.
For integer weights the independent lower bound excludes divergence.
When \(b=0\) the operators have the same law, and when \(H(f)=0\) sending \(t\) to zero gives zero cost.

For the example on \(\mathbb Z\), the selected arc is \(0<|\theta|<\pi/3\) up to null sets.
There the logarithm of \(2|\sin(\theta/2)|\) is negative and differs from \(\log|\theta|\) by a bounded term.
Off the arc the zero values are omitted.
Independence gives one third of the full circle logarithm, hence zero.
The argument applies to finite collections of measurable bits and recovers the integral group-ring bound for constant colors.
An infinite stabilizer could remove the uniform bound on the number of row occurrences of one variable.
The [C508 comparison](../../claims/Yin_C_A0508_v1.md#statement) changes the field law for a fixed matrix and supplies context only.

### Source coverage

I found no missing substantive source input.
I accept the stated one-variable bound and circle formula within the checked scopes.
I did not inspect Lawton's original proof or reprove Jensen's circle formula.
Inversion of the group basis takes left translation by \(g\) to right translation by \(g^{-1}\) while fixing the trace vector.
I used [Lück, §§14.1–14.4](../../literature/pdf/Luc22.pdf#page=21) only for the trace and kernel conventions as clarified in the cited source unit, using the spectral projections of \(|A|\) on the nonnegative half-line.
The proof uses the definition of soficity alone from Jaikin-Zapirain.
This review covers the cited interfaces of the earlier Claims and makes no wider assessment of their proofs or of the source articles.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0542_v1.md#statement) | All hypotheses and conclusions (1)–(3), both weight classes, arbitrary measurable finite colors, the example and limits of applicability. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0542_v1.md#argument) | Whole proof, including (4)–(7), the entropy comparison, integer minors, finite models, measurable approximation and both spectral limits. |
| [Finding](#finding) | [Fourier coordinates](../../claims/Yin_C_A0468_v1.md#fourier-coordinates-and-the-effect-of-one-site) | Row convention, Haar field and trace for an arbitrary collection of orbits and the doubled lamp field. |
| [Finding](#finding) | [Small values](../../literature/pdf/Dob17.pdf#page=1) | Published Theorem 1.1 on p. 484 and the induction on pp. 486–487 for a scalar projection of the vector of minors. |
| [Finding](#finding) | [Sofic approximation](../literature/JZ19/Yin_U001.md#rank-and-approximation-definitions) | Right action by inverse word lifts and finite stabilizer and path tests, §1.3, p. 469. |
| [Finding](#finding) | [Circle formula and kernel convention](../literature/Luc22/Yin_U001.md#the-determinant-excludes-the-kernel) | Equation (1.2) with the leading coefficient, diagonal sum trace and omission of zero, arXiv v2. |
| [Finding](#finding) | [Polynomial majorants](../../claims/Yin_C_A0466_v1.md#a-rational-logarithm-approximation) | Pointwise decrease on a common bounded Gram interval, including the value at zero. |
| [Finding](#finding) | [Conditional comparison](../../claims/Yin_C_A0508_v1.md#statement) | Comparison of scope with changes of the field law for a fixed matrix only. |
