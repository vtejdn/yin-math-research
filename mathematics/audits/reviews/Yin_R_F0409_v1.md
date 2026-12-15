---
author: Yin
---

# Independent review of one-site restoration with reflected entries

## Finding

At 2026-12-15T14:53 UTC an isolated Codex reviewer outside proof development checked the whole conditional argument of [Yin_C_F0405_v1](../../claims/Yin_C_F0405_v1.md#decision-restore-candidate) for Yin.
The reviewer used the candidate, the [Task contract](../../tasks/Yin_T_F0012_v4.md#contract), the mathematical inputs below and the applicable rules, without prior verdicts, development dialogue or proposer defenses.
The proof establishes (6) for both ranges of \(k\), with the coefficients fixed before sampling the new entries.
The visibility assertion (2) for both operators is a hypothesis.
Its residual, thresholds, tests and exceptional lists agree with the conclusion of F0404 under that result's own hypotheses and events.
This review does not establish those events, audit the proof of F0404 or certify completion of F0012.

### Probability test

For a retained entry, \(\mathbb E|\Delta|^2=2/n\) and \(\mathbb E\Delta^2=2\mathbb E w^2\) by centering and independence.
The lower cutoff costs at most \(n^{-2}\) in either moment.
Above \(2\eta_n\) at least one copy exceeds \(\eta_n\), and the contribution is \(o(1/n)\) by (4), independence and \(\mathbb P(|w|>\eta_n)\le1/(n\eta_n^2)\).
The thinning probability is thus at most \(1/4+o(1)\), and accepted directions have the stated weighted law.
The signs still choose a row of the original product law unconditionally and are independent fair signs given the copies and thinning.

To obtain \(h\) distinct signs from a term of degree at most \(h\), each factor must supply a different sign.
Consequently the only possible interference comes from the orientations of exactly the selected entries.
Under (5) the second moment matrix of \((\theta,\bar\theta)\) given acceptance has eigenvalues \(1\pm |n\mathbb E w^2+o(1)|\).
Tensoring gives the stated lower bound on the conditional second moment, and the pointwise upper bound gives a fixed positive probability of reaching half that lower bound in squared modulus.
For one orientation the phase product has modulus one.
The lower cutoff therefore gives coefficients of size at least \(c_h v_n n^{-h}\) in both cases.

Removing exceptional sites costs \(o(n^h)\) tuples.
The overlap bound for \(\ell\) common sites is \(O(n^{2h-\ell}p^{2h-\ell})\), even when a shared site receives different colors.
Since \(np\to\infty\), the variance is negligible compared with the squared mean.
Among \(O(np)\) accepted positions, each greedy choice removes only \(O((np)^{h-1})\) successful sets.
A real or imaginary projection fixed before sampling the signs preserves half the resulting matching at the stated scale.
Dividing by that scale gives matching rank tending to infinity and projected diameter \(O(n^{-h})\), as required by Theorem 1.6.

### Bases and compressed matrices

The dual tests for \(B_j Z_i\) and \(Z_i^*B_j\) use \(B_j^*A\) and \(B_j A^*\), respectively, with conjugation of the second scalar product.
The two inequalities in (3) supply the respective lower bounds.
Successive distances give determinant at least \((c_1 e^{-an})^{qd}\), and bounded column norms control the other singular values.
Excluding the \(o(n)\) exceptional sites and the bounded number already used leaves a positive fraction at each step.
For the empty list one takes \(\tau<1\).
For each subsequent forcing test the exceptional fraction can be chosen after the preceding fraction is known, including the finite union over adjoint frame dimensions.

The eliminated block has size \(qn-k\) and inverse norm \(e^{o(n)}\) or smaller.
On the stated norm event the shears and their inverses cost only \(e^{o(n)}\).
For \(k\ge q\), the disjoint bases give the mixed coefficient \(q!\) separately for each orientation.
There are only \(O(n^{q^3-q})\) extensions per selected tuple.
The two determinant bounds hold together by a union bound.
Their product controls the \(2q\)-square minor since the error from \(S\) is at most \(e^{-a_0n+o(n)}\).
Taking \(2(C_q+1)a<\min(a_0/2,a'/4)\) leaves room for the norm losses.
The minor supplies \(2q\) singular values of \(T\) above the required intermediate scale by restriction to its input coordinates and projection on its output coordinates.
This leaves at most \(k-q\) exceptions, including zero when \(k=q\).

For \(k<q\), the unmodified blocks of \(C_0\) give \(C_0^*C_0\succeq cI\) independently of the adjustment on other sites.
Since \(W^*C_0N=0\), one has \(MGC_0N=C_0N\) and \(s_{\min}(GC_0N)\ge\sqrt c/\|M\|\).
Orthogonality to \(Y\) keeps the first group unchanged in the polar frame.
The row bases therefore solve \(R_j Z'=I\) with the claimed bounds, which gives (10).

The coordinate subspace on \(J_1\) has dimension \(q^4\).
Intersecting with \((\operatorname{ran}Y)^\perp\) costs at most \(k\) dimensions, and \(M^*G^*=I-YY^*\) gives injectivity of \(G^*\) there and the required support after applying \(M^*\).
Together with \(W\) this gives an admissible adjoint frame of dimension between \(q^4\) and \(q^4+k\).
For every \(v\) annihilating \(R(t)Y\) on the left, \(G^*R(t)^*v\) belongs to that frame's span and hence annihilates \(\Delta\) on the left.
Thus \(R(t)G\Delta\) lies columnwise in the range of \(R(t)Y\).
With \(W^*\Delta=0\), column addition proves (11) even for deficient rank and for \(k=0\), when the change vanishes.

Fixing a common frame dimension on a positive fraction of the row lists makes the total length \(m_0\) fixed.
Each selected tuple has \(O(n^{m_0-2q})\) extensions, and the mixed coefficient \((q!)^2\) involves only boundedly many products of coefficients of size \(e^{O(an)}\).
This gives the required density and scale before pairing the variables.
An entry of \(D\) precludes full degree, while an entry of \(S\) costs \(e^{-a_0n+o(n)}\) at each fixed top coefficient.
With the stated choice of \(a\), the test radius \(e^{-Kan}n^{-4q}/2\) exceeds \(e^{-a'n/2}\) eventually.
Fixed dimension and subexponential norm losses then give (6).

### Source scope

The recorded journal statement and locator for Meka, Nguyen and Vu cover the real multilinear sign polynomials used here at both fixed degrees.
The source proof was accepted without reinspection.
The adaptation of F0402 uses its copy and cutoff construction only.
No further substantive external input was needed.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Restoration](../../claims/Yin_C_F0405_v1.md#statement) | Assumptions (1)–(5), both rank regimes and probability conclusion (6). |
| [Finding](#finding) | [Signs](../../claims/Yin_C_F0405_v1.md#signs) | Complete conditional proof through the final transfer, including the fixed-degree test for paired entries. |
| [Finding](#finding) | [Sites](../../claims/Yin_C_F0405_v1.md#linear) | Dual tests, inverse bounds and successive fractions. |
| [Finding](#finding) | [Old system](../../claims/Yin_C_F0405_v1.md#reduction) | Elimination, norm losses and the minor for \(k\ge q\). |
| [Finding](#finding) | [Top coefficient](../../claims/Yin_C_F0405_v1.md#top) | All three support choices, polar and adjoint frames and determinant identities for \(0\le k<q\). |
| [Finding](#finding) | [Transfer](../../claims/Yin_C_F0405_v1.md#conclusion) | Tuple multiplicities, perturbations, actual sampling and singular values. |
| [Finding](#finding) | [Joint spread](../../claims/Yin_C_F0404_v1.md#statement) | Statement interface only, with visibility assumed in F0405. |
| [Finding](#finding) | [Weighted laws](../../claims/Yin_C_F0402_v1.md#statement) | Difference moments and the two cutoffs. |
| [Finding](#finding) | [Two copies](../../claims/Yin_C_F0402_v1.md#copies) | Independent thinning and orientation used in the fixed-degree adaptation. |
| [Finding](#finding) | [Meka, Nguyen and Vu](../literature/MNV16/Yin_U001.md#matching-rank) | Journal PDF p. 3, Definition 1.5 and Theorem 1.6 at degrees \(q\) and \(2q\), including interval scaling. |
