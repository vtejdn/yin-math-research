---
author: Yin
---

# Independent review of matrix rational functions and pole tests

## Finding

At 2026-12-15T22:19 UTC I independently checked the full statement and argument of the [F0463 v1 candidate dated 2026-12-15T22:15 UTC](../../claims/Yin_C_F0463_v1.md#decision-poles-candidate) for Yin.
I worked in an isolated Codex context outside proof development and received no development dialogue, strategy notes or author defenses.
I formed my initial findings from the candidate, Task scope, applicable rules and necessary mathematical inputs before consulting the earlier project reviews of those inputs.

The argument establishes (1)–(3), both growth criteria and the stated applications.
The common event concerns the fixed input and evaluation rule, with all tests of the specified class in the almost-sure assertion.
The rational conclusion uses one scalar letter without its adjoint and the specified denominator.
It entails no eventual invertibility assertion, no equivalence with general pseudoinverse evaluations and no completion of F0012.

### Free law

For each complex \(a\), nonconstancy gives a nonzero formal \(P-a\), so the prescribed-point theorem gives finite free logarithm.
This deterministic conclusion does not require simultaneous random determinant convergence at all centers.
The Brown identity gives \(\nu(\{a\})=0\) and integrability of both log parts.
The affiliated inverse of \(p-a\) exists with finite positive log integral.
The factors and their inverses commute in the affiliated ring, so cancellation in a rational fraction is legitimate and factorization gives the asserted scalar log identity even for poles on the Brown support.

Fixing any \(t_0\notin D\) confines the identically vanishing determinants to the finite spectrum of \(S(t_0)\).
At any other level all pivots can be chosen nonzero over the field.
Every shear and inverse lies in the amplified logarithmic class, and sign conjugation and multiplicativity force both determinants to equal one.
Swaps contribute zero to the logarithm, while the product of the diagonal entries agrees with the scalar determinant up to sign.
The normalized trace therefore introduces precisely \(1/m\).
Rational entry bounds make the averaged root law have finite positive log moment.
For fixed nonexceptional \(w\), the sum of translated positive logs is integrable by this bound and the sum of signed logs is the integrable \(\log|r|\) almost everywhere.
This justifies integration of the negative parts too.
Equality of the locally integrable potentials off finitely many levels suffices for equality of the Laplacians, including any atoms at exceptional levels.

For each finite pole the word pencil has invertible triangular auxiliary block and Schur complement \(p-a\).
Thus it is injective at the free tuple and its first inverse corner is \((p-a)^{-1}\), also in the size-one case.
This corner is an affine realization with constant exterior maps of opposite sign.
The exact fixed-law theorem in an auxiliary model gives all finite positive log powers for its Brown law, since even dimensions suffice there.
The already established scalar pushforward identifies these integrals with those of \(\psi_a^\alpha\).
Boundedness of \(p\) handles infinity.
This use of the fixed-law result imposes no moment assumption on the actual \(P_n\).

### Finite law and examples of the input

On each generalized eigenspace of \(Z_n\), polynomial substitution gives a triangular matrix with diagonal \(d(z)\).
The Drazin rule therefore kills the entire space at a denominator zero, including a removable one.
Elsewhere inversion preserves triangularity and each physical diagonal position contributes the full block \(S(z)\).
The weight per eigenvalue is \(1/(mn)\).
For the inverse of a nonzero nilpotent Jordan block this rule gives zero while the Moore–Penrose inverse is nonzero.
The stabilized kernel and image are complementary and finite pivot choices give a Borel rule.
The forbidden shifts lie among the finitely many \(a-z\) with \(a\in D\) and \(z\) an original eigenvalue, so the first successful trial is measurable and can always preserve exact success.

Translations tending to zero preserve weak convergence pathwise.
Away from \(D\) the monic equation bounds roots locally, and factorization of each subsequential root limit gives continuity of the unordered root law even at collisions.
Deleting small neighborhoods of the finite null set \(D\) gives (1), including the limit along every subsequence of exact successes with zero shift.
Bounded convergence gives the weak mean conclusion.

The affine application uses the nonzero coefficient norm to normalize the active colors.
In the separate-color application the deformation is polynomial in the other colors, so the inverse condition disappears and the stated \(g_n=o(\log n)\) hypothesis remains.
The fixed-law input supplies the weak limit for every scalar polynomial with the original diagonal assumptions.
Each result permits arbitrary coupling across sizes.

### Potential correction

The symmetric function estimate bounds the log of the largest coefficient including the leading one by the sum of positive root logs plus \(m\log 2\).
The reverse estimate costs at most \(\log(m+1)\) by the circular mean, including roots on the circle.
At each genuine pole a coefficient of maximal order has a nonzero leading Laurent term, and all the other coefficients have at most this order.
Using \(1/z\) at infinity gives the same comparison there.
The remaining difference after subtracting the weighted pole logs is bounded even at the assigned values on \(D\), and continuous off \(D\).
Its integral error and the centered kernel norm error both tend to zero almost surely with deterministic bounds, giving every finite positive error moment in (2).
Restriction and Hölder's inequality extend the countable disk and exponent argument to all stated local norms.

On a disk of area \(A>0\), the unadjusted error norm differs from \(A^{1/q}|b_n|\) by at most the adjusted norm.
Bounded clips of each pole test give \(\liminf h_{n,a}\ge0\) and its negative part is bounded by the finite target integral.
Thus the negative parts vanish in every stated mode.
The positive weights in \(m b_n\) exclude cancellation of any persistent positive part, including after multiplication by indicators.
The finite-sum power inequality works also for \(0<r<1\).
For \(B=\varnothing\) the correction vanishes identically.

The first nonzero coefficient is the product of \(a-z\) over all eigenvalues unequal to \(a\), with empty product one.
The identity \(\log|z-a|=\log^+|z-a|-\psi_a(z)\) with the stipulated replacement at \(a\) gives the minus sign in (3).
The difference of the positive logs at centers \(a\) and zero is bounded continuous.
Likewise the affine comparison function tends to \(\log(|B'|R_0)\) at infinity, and the normalized free law is supported inside the chosen circle.
Hence the coefficient substitution with the stated deterministic adjustment has bounded vanishing error in all the claimed modes.

### Growth and conditioning

The coefficient of order \(j\) is bounded by \(\binom mj\rho^j\), while a root of modulus exceeding \(2\max_j|e_j|^{1/j}\) contradicts the geometric sum bound.
These estimates also cover the monomial case.
Consequently the largest root grows with exponent \(\kappa_a\) on each punctured pole neighborhood.
One root contributes \(G(\rho)/m\) to \(H\) and the whole list contributes at most \(G(\rho)\).
Near each genuine pole the other pole tests are bounded, and all assigned values at the finitely many excluded points are finite.
This proves (4) for every positive exponent.
For the displayed two-channel example the characteristic polynomial is \(w^2-(t-a)^{-1}\), giving \(d_a/m=\kappa_a=1/2\).
With lower left entry zero it is \(w^2\) and all tests disappear.

For each nonnegative scalar integrand, subtracting its clip separates the error into a bounded-test error and the difference of the two excess integrals.
The former vanishes in every mode and the target excess decreases to zero.
Taking the indicated iterated upper limits gives both directions of the tail criterion, using a split of the tolerance in probability and the finite-sum inequality for moments.
If \(J\le C(1+\sum_{i=1}^kJ_i)\), then \((J-C(1+kM))^+\le C\sum_i(J_i-M)^+\).
Thus (4) transfers both target finiteness and excess control in both directions.
The radial test forces necessity, and the positive and negative parts of the conditional integral of a general test are continuous off \(D\) with the required common bound.
The pathwise argument uses only weak convergence and finitely many scalar tests, so it needs no uncountable intersection of events.
For \(r=1\) the radial bound also gives eventual integrability against the mean measures.

Multiplication by the success indicator preserves the bounded errors and bounds the weighted target excess by its unweighted value.
This operation gives no division by a small success probability.
For example take \(p=s_1\), \(S(t)=1/t\), and deterministic diagonal approximations to the semicircle law with one exact zero.
Replace the matrix by \(I_n\) with probability \(2^{-n}\).
The replacements occur only finitely often almost surely, but conditional on exact success the output law is always \(\delta_1\).

### Sources and limits

I checked the unchanged interfaces against the earlier findings on [free scalar logs and word order](Yin_R_F0389_v15.md#all-affine-scalar-contracts), [affiliated arithmetic](Yin_R_F0398_v1.md#finding), [free log powers](Yin_R_F0398_v3.md#finding), [centered kernels](Yin_R_F0397_v1.md#power-tests), [affine sums](Yin_R_F0459_v1.md#finding) with their [first direction](Yin_R_F0458_v1.md#finding), [separate additive colors](Yin_R_F0465_v1.md#finding) and [fixed laws](Yin_R_F0190_v46.md#all-supports-completion).
I used the [HS07 logarithmic class rules](../literature/HS07/Yin_U001.md#affiliated-logarithms), the recorded check of Haagerup and Schultz, Theorem 2.7, pp. 7–8, and the [Den09 circular mean](../literature/Den09/Yin_U001.md#mahler-measure) at their stated scopes.
I did not repeat the external proofs or the full proofs of the earlier project theorems.

For attribution I checked the complex-coefficient form of Fujiwara's bound as reported by Ştefănescu, Gerdt and Yevlakov in [SGY09, p. 287, immediately after Theorem 8](https://www.mathnet.ru/links/0fc5eb485acce7bf9fe078090b14d55e/znsl3587.pdf#page=8).
In that formula \(d=m\), \(a_d=1\) and \(a_{d-j}=e_j\) give exactly the upper root bound used here.
The candidate supplies its own proof, so this identification adds no mathematical premise.
I found no unresolved mathematical or source input.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0463_v1.md#statement) | All scalar input hypotheses, applications, rational evaluation, exact successes, two formulas, weak and mean limits. |
| [Finding](#finding) | [Potential criteria](../../claims/Yin_C_F0463_v1.md#offset) | All orders, normalizations, modes, success indicators, determinant and coefficient criteria. |
| [Finding](#finding) | [Growth criteria](../../claims/Yin_C_F0463_v1.md#growth) | Both equivalences, target finiteness, common event, mean implication and two-channel examples. |
| [Finding](#finding) | [Spectral formulas](../../claims/Yin_C_F0463_v1.md#proof) | Full free and finite arguments, inverse realization, measurability, shifts and weak transfer. |
| [Finding](#finding) | [Correction proof](../../claims/Yin_C_F0463_v1.md#correction) | Full log comparison, bounded errors, cancellation, prescribed determinants and affine normalization. |
| [Finding](#finding) | [Growth proof](../../claims/Yin_C_F0463_v1.md#tests) | Root bounds, all pole exponents, both tail directions, success weights and all test classes. |
| [Finding](#finding) | [Array model](../../tasks/Yin_T_F0013_v2.md#input-model) | Independence, normalization, off-diagonal Lindeberg and diagonal truncation for the cited applications. |
| [Finding](#finding) | [Affine inputs](../../claims/Yin_C_F0455_v1.md#statement) | Arbitrary coupling and nonconstant affine transfer. |
| [Finding](#finding) | [Separate color](../../claims/Yin_C_F0461_v1.md#statement) | Polynomial specialization and surviving diagonal growth condition. |
| [Finding](#finding) | [Separate-color limit](../../claims/Yin_C_F0461_v1.md#limits) | Full-sequence almost-sure scalar weak limit. |
| [Finding](#finding) | [Fixed laws](../../claims/Yin_C_F0186_v47.md#statement) | All scalar polynomials with fixed-law diagonals and arbitrary coupling. |
| [Finding](#finding) | [Operator scope](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Specified rational subclass and normalized measures only. |
| [Finding](#finding) | [Affine coefficients](../../claims/Yin_C_F0455_v1.md#test) | Adjusted maximum, choice of radius and all error moments. |
| [Finding](#finding) | [Free scalar determinant](../../claims/Yin_C_F0385_v15.md#scalar) | Finite free log at every prescribed center. |
| [Finding](#finding) | [Affiliated identities](../../claims/Yin_C_F0394_v1.md#proof) | Normalized trace, ring, determinants and Brown representation. |
| [Finding](#finding) | [Fixed-law rational theorem](../../claims/Yin_C_F0394_v3.md#statement) | All free positive log powers for the reciprocal realization. |
| [Finding](#finding) | [Word chain](../../claims/Yin_C_F0385_v15.md#linearization) | Invertible pivot, Schur complement and first inverse corner. |
| [Finding](#finding) | [Circular mean](../literature/Den09/Yin_U001.md#mahler-measure) | Monic one-variable formula including unit-circle zeros. |
| [Finding](#finding) | [Centered kernel](../../claims/Yin_C_F0393_v1.md#kernel) | Deterministic bounded continuity in local norms for finite exponents. |
