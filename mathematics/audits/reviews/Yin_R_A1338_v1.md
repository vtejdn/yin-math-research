---
author: Yin
---
# Directional fields and rank one half on the Klein bottle group

## Finding

On 2026-12-23T09:00 UTC I independently reviewed for Yin the complete [C1382 v1 submission](../../claims/Yin_C_A1382_v1.md#decision-initial) of 2026-12-23T08:56 UTC.
I took no part in its development and received the fixed submission in an isolated context without proposer discussion, author defenses or prior findings on it.
I traced the conclusions back to the required field and operator properties, checked the construction in order and inspected the relevant arguments of the cited inputs.

**Mathematical validity.**
The whole statement follows, including the two extra coefficient properties and the meromorphic exclusion.
The rank \(1/2\) occurs over the enlarged ring.
The proof leaves the particular [hyperbolic construction of C1368](../../claims/Yin_C_A1368_v1.md#one-field-on-the-rational-line) undecided.

**The simultaneous field construction.**
On the circle \(h\) is purely imaginary, both radicands lie in \([1,5]\), and inversion gives exactly the stated parity, including the sign of \(Q\) off two points.
After orienting the arguments, each exponent has a simple interior pole shared by no other exponent, since its modulus determines the positive power and its location then determines the rotation.
On the chosen ray exponential growth dominates every finite order of a meromorphic coefficient.
Successive coefficient extraction is valid on the connected complement of the poles.
The specialization in higher dimension preserves every nonzero Laurent coefficient and every distinct argument up to inversion, even for proportional directions.
Continuity justifies specialization of an almost everywhere identity, while successive one-variable uniqueness on positive measure slices excludes partial vanishing of a nonzero polynomial.
This last check permits actual division in \(L^0\).

Over \(\overline K\) the four possible values of \(S_i^2\) at the zeros of the two radicands are distinct and nonzero because \(w_i\) is nonconstant.
Each simple zero detects just one square class by parity of order.
The quadratic descent in the submission thus gives all \(2^{2n}\) basis monomials even after extending constants.
The presentation is a field, so its unital evaluation on the measurable roots is faithful regardless of branch choices.
The same basis over both constant fields forces any element algebraic over \(K\) into \(K(S_i:i)\cap\overline K=K\).
In particular \(P\) is transcendental over the rational functions since its square is nonconstant in the independent variable \(s\).

**Descent and multiplication.**
Common multiples work because power substitutions preserve the initial field, and a root of a rotation supplies the needed lift.
Haar preservation makes pullback injective, and \(f(z^k)\in B\) implies \(f\in B\) by composition.
Finite character averages therefore give precisely the subgroup field and its translated summands, including \(k=1\).
This supplies all the hypotheses of the general family clause of C1369.
Simultaneous powering puts any finite directional expression in \(F_d\) and preserves a nontrivial algebraic equation.
Multiplying out the denominator orbit makes both Laurent polynomials invariant under the independent coordinate rotations, so rationality descends.
The expression and equation together use only a finitely generated free subgroup, with constants in rank zero.
The field observation of C1374 requires only relative algebraic closure here.
On each finite reduced algebra of measurable coefficients the field factors remain fields by irreducibility over \(B_D\), and their nonzero idempotents survive multiplication.
This proves injectivity on every tensor, including those involving indicators.

**One-sided quotients.**
The Poisson extensions are bounded and converge radially in \(L^2\), and \(q_+\) is not identically zero.
Clearing powers of \(q_+\) before taking limits avoids any lower bound on \(q\) and allows zeros even at the origin.
On an inner annulus all the other factors are uniformly bounded, so radial integration of the boundary identity forces each Laurent coefficient to vanish.
At an interior pole of one exponent the quotient is meromorphic and all other exponentials are holomorphic, so extraction retains a formally nonzero polynomial in the remaining variables.
After the last extraction a nonzero polynomial in \(z\) alone could not vanish identically.
The resulting algebraic relation returns to the boundary by the same denominator clearing and \(L^2\) limit.
Relative algebraic closure and power descent apply since positive power substitution preserves nonnegativity of the Fourier frequencies and almost everywhere nonvanishing of the denominator.

**Norm, trace and meromorphic exclusion.**
In the notation of the submission, inversion sends \(Y\) to \(-Y/X^2\).
The expanded numerator \(RX^2+R^3X^2-R^2(1+X^4)\) gives the displayed factorization, and independence of the two exponentials excludes both zero denominators.
The resulting norm is \(s(a)^2R=a\).
In C129 the generators \(u,v\) correspond to \(b,t\), so the parity of the second coordinate gives the indicated index-two subgroup of the torsion-free semidirect product.
The second column in the [left coset representation](../../ledger/Yin_L_A0073_v1.md#the-finite-index-coefficient-matrices) comes from right multiplication of \(v+tw\) by \(t\).
The unit entry and zero determinant for \(t-u\) give rank one almost everywhere, and C399 v4 multiplies the summed trace by two, also for affiliated entries.
For \(w=0,\ v\ne0\) the determinant is \(v\sigma(v)\ne0\).
For \(w\ne0\) a zero determinant would give a norm solution after division by \(w\sigma(w)\).
In the absence of a norm solution, the fixed determinant and the stated adjugate therefore give inverses inside the ring for all nonzero elements.
Elimination then preserves rank and yields integers in every size.

Finitely many meromorphic inputs admit a common product of annuli after shrinking and clearing their poles.
Successive uniqueness transfers the almost everywhere norm identity there.
Expanding over the field of meromorphic functions of \(a\) handles denominators vanishing along \(b=1\).
Inversion preserves the order in \(b-1\), so the norm has twice that order and forces order zero.
The constant coefficient of \(u\) would give a single-valued square root of \(a\) around the circle, contradicting the endpoint test.
The jump of \(Q\) at \(1\) excludes a meromorphic representative, while rational cyclic fields satisfy the power decomposition by the same rotation averages and rational descent.

**Source completeness.**
The four declared inputs cover their stated uses.
[C1373](../../claims/Yin_C_A1373_v1.md#statement) supplies the comparison class of quotients, with additional recurrence and constant-term restrictions there.
The [earlier index-two calculation](../../ledger/Yin_L_A0003_v1.md#complete-norm-criterion-and-the-half-rank-witness) concerns the actual division closure, so I checked the calculation for the enlarged field directly.
The ordinary group-ring corollary is also covered by [Jaikin-Zapirain and López-Álvarez, Corollary 6.2](../literature/JZLA20/Yin_U001.md#atiyah-proof), since each nontrivial subgroup maps onto an infinite cyclic group via its nonzero \(t\)-coordinate image or lies in \(\langle b\rangle\).
This is attribution only, based on the existing source inspection.
The local degree calculation is the multiquadratic case of Kummer theory.
I found no precise general source locator in the submission or the relevant project literature records, and the [rational example in C102](../../claims/Yin_C_A0102_v1.md#quaternion-algebras-with-independent-variable-slots) has narrower scope.
Attribution for that general fact remains to be checked outside these inputs.
The supplied quadratic induction settles the mathematics independently.
I did not re-audit the full upstream theorems or assess Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1382_v1.md#statement) | All cyclic and abelian field properties, rationality of the one-sided quotients, the norm solution, rank one half and the meromorphic exclusion with its rational case. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1382_v1.md#argument) | Whole proof from the simultaneous generators through the Laurent expansion and endpoint contradiction. |
| [Finding](#finding) | [C1369](../../claims/Yin_C_A1369_v1.md#decision-reviewed-abelian-directions) | General cyclic family hypotheses, directional fields, subgroup and finite-index constructions. |
| [Finding](#finding) | [C1374](../../claims/Yin_C_A1374_v1.md#decision-reviewed-algebraic-transport) | Field observation on scalar extension and multiplication by algebraic measurable coefficients. |
| [Finding](#finding) | [C129](../../claims/Yin_C_A0129_v1.md#decision-parity-certificates) | Klein bottle semidirect product and its use for torsion and index. |
| [Finding](#finding) | [C399 v4](../../claims/Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) | Left coset representation on affiliated operators and scaling of the summed matrix trace. |
