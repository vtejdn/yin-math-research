---
author: Yin
---
# Independent review of the information bound for integer polynomials

## Finding

At 2026-12-23T08:19 UTC I independently reviewed for Yin the entire [C1375 v1 submission](../../claims/Yin_C_A1375_v1.md#decision-initial) of 2026-12-23T08:17 UTC.
I worked in a separate agent context and took no part in developing the proof.
I received the fixed submission and review instructions without development dialogue, author defenses or previous findings on this submission.
I checked the estimates and their quantifiers directly, then consulted the cited inputs and the existing reviews of those inputs at the scopes below.

**Mathematical validity.**
The proof establishes (1)–(4), including arbitrary dependence, a countable range of polynomials and sharpness of the information exponent in (3).
It draws no conclusion about realizing the lists by a fixed group matrix.

### Uniformity in the polynomial

Removing the lowest Laurent power preserves the modulus on the circle and makes the ordinary degree equal to the span.
The primitive irreducible factors are separable over the rationals, and their leading coefficients may all be taken positive.
For \(d>1\) the top row of the integer matrix in the proof has possible nonzero entries \(a\) and \(da\).
The triangular elimination of the top degrees contributes \(a^{d-1}\), and evaluation at the distinct roots diagonalizes the remaining multiplication map.
Thus division of the determinant by \(a\) indeed gives the discriminant up to sign, with exponent \(2d-2\) on \(a\).
The discriminant is one for \(d=1\).
The squared distances for the \(\binom{N(t)}2\) close pairs save \(N(t)(N(t)-1)t\) in the logarithm, while each root contributes at most \(2(d-1)\log^+|\alpha_i|\) to the general bound.
This verifies (5), including the case of only one nearby root.

At fixed degree the logarithm of the number of coefficient vectors is \(O((d+1)(1+d+s/d))=O(s)\) for \(1\le d\le\sqrt s\).
Summing the arc bounds in the shell \(n\le w^2<n+1\) costs at most \(C e^{-t}\sqrt{n+1}\exp(C_0(n+1)-C_1 n)\).
The shell sum converges, so the common measurable \(B\) has finite second moment.
Integrating \((N(t)-1)_+\le\sqrt2 w/\sqrt t\) leaves exactly the truncated maximum to bound in (6).
This argument controls all factors simultaneously outside a single null set.
In particular all circle zeros of the countably many candidates are negligible even after selection, and values of \(Y_R\) at an indeterminate difference of infinities there have no effect.

Content contributes a nonnegative logarithm, so Cauchy–Schwarz bounds the sum of factor weights with multiplicities by \(W(R)\).
Both the number of copies of \(B\) and the number of root tails in (7) are at most \(D(R)\le W(R)\).
The excess beyond \(u\) therefore has normalized mean at most \(Ce^{-u}\).
The subtraction of one in \(Y_R\) allows Markov's inequality at threshold one, yielding (8) for sufficiently small absolute \(b>0\).
Monomials have zero loss under the stated convention.

### Dependence and sharpness

Countability gives \(\mu\ll\nu\) from the conditional component densities, with \(\int(\log r)^-\,d\mu\le1/e\).
The bound by entropy follows componentwise, with equality for deterministic choices and \(H(P)\le\log N\) for at most \(N\) labels.
For finite information, Jensen uses \(\int e^V/r\,d\mu=\int_{\{r>0\}}e^V\,d\nu\), which suffices even if \(r\) vanishes on a set of positive product measure.
The product integral is bounded by the mixture of (8).
Monotone convergence controls the second moment of \(Y_P(Z)\), while \(B(Z)\) keeps its Haar second moment.
This proves (2), which is vacuous for infinite information, and Cauchy–Schwarz gives (3) with the stated finiteness conditions.

The number of subsquares is strictly smaller than the number of labels, and the logarithm of their diameter is \(-s^2/2+O(s+\log s)\).
Distinct labels give a nonzero polynomial even when their evaluations agree.
Taking the \(s\)-th powers multiplies this logarithmic upper bound by \(s\), and submultiplicativity of the coefficient norm gives the claimed size bound.
The finite list allows a measurable first success at every phase.
For \(k=s^2\) its information is \(O(k)\) and its cost is at most \(Ck\), whereas the expected loss is at least \(ck^{3/2}\).
This excludes every smaller exponent with the same cost.

### Source completeness

Both declared dependencies apply.
For [C566](../../claims/Yin_C_A0566_v1.md#logarithms-on-finitely-generated-subgroups) I used the rank-one case and [R511](Yin_R_A0511_v1.md#review-bindings) for the checked statements of Hungerford, Lemmas III.6.11–13 and Theorem III.6.14, pp. 162–164, on primitive factors and unique factorization over the integers.
The [Mahler convention](../literature/Den09/Yin_U001.md#mahler-measure) agrees with the logarithm in this submission.
For [C542](../../claims/Yin_C_A0542_v1.md#a-choice-among-finitely-many-matrices) I checked the [circle formula](../literature/Luc22/Yin_U001.md#the-determinant-excludes-the-kernel) and [R485](Yin_R_A0485_v1.md#integrality-limits-and-examples) against [Lück, arXiv v2, (1.2), p. 3](../../literature/pdf/Luc22.pdf#page=3).
The leading coefficient survives and roots on the circle contribute zero.
I accepted these established inputs without a new audit of their original proofs.
The [comparison with C542](../../claims/Yin_C_A0542_v1.md#statement) correctly distinguishes its lamp counts and finite color entropy from the present degree and information bound.

One attribution remains open in the submitted text.
The classical integrality of the discriminant of a nonmonic integer polynomial supplies the arithmetic lower bound in (5).
The local determinant calculation proves it fully, but the submission gives no checked source locator for that classical identity.
The remaining source check is to identify a reference with the factor \(a^{2d-2}\) for arbitrary leading coefficient.
This concerns attribution only and leaves no mathematical premise unresolved.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Submission](../../claims/Yin_C_A1375_v1.md#decision-initial) | The initial decision of 2026-12-23T08:17 UTC and both declared inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1375_v1.md#statement) | All assumptions, definitions, conclusions (1)–(4), finite lists and optimality. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1375_v1.md#argument) | Whole proof including (5)–(8), multiplicities, change of measure, pointwise construction and source scope. |
| [Finding](#finding) | [C566](../../claims/Yin_C_A0566_v1.md#logarithms-on-finitely-generated-subgroups) | Integer factorization, content and logarithmic Mahler measure in rank one. |
| [Finding](#finding) | [C542](../../claims/Yin_C_A0542_v1.md#a-choice-among-finitely-many-matrices) | The one-variable formula for Haar probability after removing a Laurent power. |
| [Finding](#finding) | [C542 comparison](../../claims/Yin_C_A0542_v1.md#statement) | Scope of the comparison using occurrence counts and color entropy. |
