---
author: Yin
---

# Independent review of the free determinant and averaged returns for paired columns

## Finding

At 2026-12-29T03:01 UTC I independently checked the entire statement and argument of [C2231 v1 through its initial decision](../../claims/Yin_C_A2231_v1.md#decision-initial), Git blob cfc1585fbdf06f84c101de084a7a4abcbf38a26c.
I was an isolated reviewing agent with no role in developing the proof.
I read the fixed proposal, the indicated parts of its dependencies and comparison results, and the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract), without development dialogue, author defenses or prior review findings.
The proof establishes (1)–(7) with the stated scopes, including the doubling construction and the example.
I found no mathematical gap.

**Free determinant.**
The maximizing weights in C2227 give unit vectors at every positive weight.
If \(k\) pairs have two positive weights, their span has dimension at most \(k\) by orthogonality to the other \(d-k\) selected vectors.
Strictness forces \(k=0\) or \(d\), also for one pair.
In the first case reversing chosen columns preserves freeness, and each sequence of input indices in \(X^j\) gives a distinct positive word in the reoriented generators.
Summing squared coefficients therefore gives at most \(d\), by the column sums of the squared moduli.
This bounds the positive logarithms in C1865 with trace \(\mathrm t/d\), and every positive power has zero trace.
Its boundary formula gives zero full logarithm after normalization.
Undoing the scaling contributes \(\tfrac12\log\det K\).
Tight sets split as in C2227, and the indicated shear factorization uses no inverse of a diagonal block.
A deficient subset maps into a module of dimension strictly below its input dimension.

**Positive weights.**
The partial frame sums have trace equal to the number of pairs and norm at most one, giving the dimension condition.
In (8) both projections have trace \(d\).
The two diagonal blocks of \((P-Q)^2\) have identical laws including zero, since passing between opposite products preserves positive laws and the relevant corners have equal trace.
The isometry \(Z\) identifies the first block with the squared modulus of \(D'\operatorname{diag}(\sqrt{s_i s_{\bar i}})\).
The resulting two logarithms of the diagonal factor sum to \(\log\det S\), exactly the contribution of the two outer square roots in (8).
All changes in (9) have bounded inverses with bounds independent of the labels, so subtracting the matched kernel masses is valid.
This also checks (10) at full logarithm \(-\infty\).

**Averages and limits.**
The two diagonal compressions in the real part estimate are those of \(Y\) and \(I-Y\).
Their common lower bound gives (11) for both the operator and its adjoint.
The perturbation times the inverse in the inner region of (12) is bounded by \(C\|L\|\pi\alpha/2\), and in the outer region \(r(z)\) tends uniformly to zero.
One choice of \(\alpha\) thus suffices for all substitutions.
The two binomial series in (3) have nonnegative coefficients, and summing over \(j\) gives \((1-z)^{\alpha-1}/(1-r(z))=1/(1-z)\).
The circle estimates for the derivatives have orders \(n\) and \(n^{1-\alpha}\) before division by \(n-1\).
Applying the circle estimate directly to \(-F(z)/(1-z)\) gives \(\|E_n\|=O(n^\alpha)\).

In (14) the high spectral part uses \(|T|B_n\) bounded by \(\|TB_n\|\) via the polar isometry, without commuting the spectral projection through \(B_n\).
The low part uses \(E_nT\), which vanishes on the kernel.
Splitting the harmonic sum at \(x^{-1/\alpha}\) bounds both tails uniformly, and a fixed change of cutoff adds only a bounded harmonic interval per singular value.
This proves (4) even for complex traces.
For a singular value \(s\) of \(T\) in decreasing rearrangement, the corresponding value along the path is at least \(\max(c(1-r),s-\|L\|(1-r))\ge cs/(c+\|L\|)\).
This justifies logarithmic domination in the finite case and the uniform upper bound allows Fatou's lemma in the infinite case.
The traced derivative gives the factor \(-\alpha\), and (4) makes the negative part summable before passage to the radial limit.
This proves (5) and gives (1) for positive weights because every free path of positive length has a nonempty reduced word.

In (15) both \(\alpha(1+b)\) and \(\alpha(1-b)\) are at least \(\alpha/2\).
For \(x\le1\) and \(m=\min(N,x^{-1/\alpha})\), integration gives \(m^{\alpha b}\le1+\alpha b H_N(x)\).
The error term can therefore be absorbed at finite \(N\) with a single sufficiently small \(b_0\), before monotone passage to infinity.
Fixed rescalings in (9) preserve the moment comparison with the additive constant.
Taking real parts preserves the same error bound.

**Primitive paths.**
Torsion freedom makes each finite component contain at most one vertex per type and makes each returning power have returning primitive period.
The finite blocks thus have only finitely many possible constant forms after conjugation, giving a uniform \(O(n^{-\alpha})\) error after kernel subtraction.
On the other blocks the two weighted identities for \(W\) give the stated stationary measure, and the factors \(\widehat s\) telescope on a closed walk.
For (16) the skew-adjoint perturbation of identity has inverse with real part at most identity.
Along a simple ray the point values of a square-summable function tend to zero.
Telescoping squared moduli bounds \(|f(x)|^2\) by a constant times the product of the norm and the square root of the edge energy, giving the diagonal bound \(C(1-u)^{-1/2}\) with constants from the fixed weights and transition probabilities.
At \(u=N/(N+1)\) the first \(N\) powers of \(u\) are bounded below uniformly.

A deterministic returning cycle cannot have incoming edges from outside by positive stationarity on the finite types, so it would give a finite lifted component.
Every remaining primitive return consequently has a uniform strict weight bound.
The specified start fixes the first period without an extra multiplicity.
On each dyadic interval of scale \(M\), (16) gives \(O(M^{b-1/2})\) for the weighted square contributions, summable for \(b<1/2\).
The geometric factor in the repetition number and the beta integral transferring (17) to (3) then give a bounded total error, including \(b=0\).
The harmonic count through \(x^{-1/\alpha}\) contributes \(|\log x|/\alpha+O(1)\) for \(0<x\le1\), as required in (6).

**Doubling and example.**
Full row rank makes the first normalization invertible.
The complementary isometries on both sides identify the two singular laws with the same scaling, so the duplicate trace applies for repeated labels, with a different free reference.
In the example the diagonal entries of \(URU^*\) are \(2/5,-8/5\), its off-diagonal entries are conjugate phases, and \(UU^*-I=\operatorname{diag}(2/5,8/5)\).
These give the stated quartic on every fiber.
For \(q=\sqrt{9/25+16\mathrm i/5}\) with positive real part, \(|3/5+q|^2>9/25+ (6/5)(13/10)+16/5>4\).
The resulting pole of the logarithmic derivative is inside the unit disk even though \(\det D=-2g_1/\sqrt5\) is bounded away from zero.

**Sources and limits.**
I checked the cited project inputs at their uses below, accepting their established results without a new audit of their underlying sources.
I found no missing substantive source input in this argument.
The three comparisons supply context only.
The estimates leave open uniform bounds on the primitive sums and do not resolve the torsion-free questions in A0006.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2231 statement](../../claims/Yin_C_A2231_v1.md#statement) | All hypotheses and conclusions (1)–(7), group scopes, kernel conventions, uniformity and doubling. |
| [Finding](#finding) | [C2231 argument](../../claims/Yin_C_A2231_v1.md#argument) | Whole proof through the exponential growth example, including the estimates, limits and interfaces above. |
| [Finding](#finding) | [C2227](../../claims/Yin_C_A2227_v1.md#decision-reviewed-edge-estimates) | Metric minimization, maximizing weights and (5) under strictness, with splitting on tight sets. |
| [Finding](#finding) | [C1865](../../claims/Yin_C_A1865_v1.md#decision-reviewed-integrated-tail) | Formula (2) for the normalized trace and sublinear positive logarithms at the one-end choices. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Full determinant multiplicativity including singular factors and determinant one for block shears. |
| [Finding](#finding) | [C1920](../../claims/Yin_C_A1920_v1.md#decision-reviewed-completions) | Strict paired dimensions for both constant spaces at its stated minima, invariant under exchanging and signing endpoints. |
| [Finding](#finding) | [C1815](../../claims/Yin_C_A1815_v1.md#decision-reviewed-sharp-capacity) | Comparison with the capacity bounds (3) for a free Haar pencil. |
| [Finding](#finding) | [C2053](../../claims/Yin_C_A2053_v1.md#decision-reviewed-primitive-walks) | Comparison with the primitive signed walk test on regular bipartite graphs. |
| [Finding](#finding) | [C2151](../../claims/Yin_C_A2151_v1.md#decision-reviewed-reflection-walks) | Comparison with the unitary walk built from the fixed four-dimensional reflection. |
