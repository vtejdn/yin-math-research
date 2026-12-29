---
author: Yin
---

# Independent review of reciprocal thresholds and small singular values

## Finding

At 2026-12-29T12:27 UTC I independently checked for Yin the entire statement and argument of [C2326 v1 as proposed at 12:24 UTC](../../claims/Yin_C_A2326_v1.md#decision-initial).
I was a separate agent outside proof development and received the fixed proposal, with access to the rules, necessary dependency texts and the questions as stated.
I used no development discussion, author defenses or prior review findings.
After forming my findings I also checked the clarification about counting individual free-generator letters.
The proof establishes (1)–(4), including the sharp powers, both group constructions and the stated consequences.

### Distribution comparison and attainment

The right coset decomposition preserves the range projection and the spectral law even when the overgroup varies.
Orthogonality gives \(ww^*\ge Z^2\ge c^2 e\), so testing this inequality on the left by \(d\) and \(\alpha(a)d\) gives both required second moment bounds.
Spectral truncation costs at most \(2\epsilon+r^2/(1-\delta)^2\) beyond \(F(c)\), with zero cost for a zero norm.
When \(m d_0+\epsilon<1\), the lower bound on \(ad\) on \(L\) forces \(A,J>0\) and ensures that \(dL\) is closed with unchanged dimension.
The two spectral intersections there use dimension inequalities for projections, so no commutation is needed.
After \(m-1\) iterations the distribution at \((DS/\delta)^{m-1}A/\sqrt\epsilon\) is at least \(1-\epsilon-(m-1)d_0>d_0\).
This gives (5) even at the boundary of the closed spectral interval and excludes \(S=0\) under that hypothesis.
Since \(F(c)\downarrow\nu\), a strict shortfall in the proposed lower bound fixes \(c,\epsilon,\delta\) on a whole subsequence.
Applying (5) at \(m-1\) excludes \(q<m-2\) when \(m\ge3\) and \(\nu+\rho<1/(m-1)\).
For \(m=2\) the allowed powers already start at zero.

Both actions extend the coordinate cycle and become inner in the indicated extension by \(\mathbb Z\).
The shift generates the lamp sites, and the free product choice adds only finitely many generators and relations to a finite presentation after adjoining the acting generator.
Projection onto the cyclic quotients and the free product normal form give the asserted torsion control.
The restricted base is an increasing union of finite products, giving the amenability assertion under the two cyclic extensions.
For the infinite conjugacy classes in \(H\), the wreath argument shifts finite supports or uses an infinite cyclic lamp from \(\mathbb Z^m\) against a nonzero shift.
In the free product only the fixed end powers can cancel, so the number of individual letters of the chosen generator or its inverse grows even when the syllable count stays bounded.

The torus projections are real by inversion symmetry and have equal traces with no tie mass.
The join of the group conjugates of a nonzero projection is one by the scalar center of the group von Neumann algebra of \(H\).
Thus the indicated real polar partial isometries exist whenever both remainders are nonzero.
Orthogonality and faithful trace give exhaustion of the smaller projection and equal traces for the two complements in the whole algebra.
The real unitary obtained by matching those complements gives \(\tau(p'P_0)=(1/m-F(s))_+\) in either inclusion order.
The error projection is \(V p'P_0 V^*\).
The \(P_0\) component of \(R V^* y^*\) sees only \(Z\le s\), and the cyclic ratios on that component and its complement are \(x^{-(m-1)}\) and \(x\).
These facts give (6), also when one spectral part vanishes.

Successive approximation in the indicated order keeps the other multipliers bounded at each step, with no uniform operator norm requirement as \(x\) varies.
The last step uses the real vector \(p b\delta_e\) in the closure of the range over \(G\), so \(z\) can be taken over \(\mathbb QG\), including the empty-column case.
At \(s=0\) the bound \(S\le\xi/2\) before approximation leaves room to meet \(S\le\xi\) while the errors in \(r,A,J,\|w\|_2\) tend to zero.
This realizes the lower endpoint \(1/m=\nu+\rho\) as well.

### Finite scales, duality and consequences

When the objective is below \(1/2\), one has \(AJ<T/4\) and \(S<T^{-2}\), incompatible with the \(T^{-11/12}\) lower bound from (5) at the proposed cutoffs.
Hence \(2d_0+\epsilon\ge1\), giving the stated \(4\epsilon\) error after expanding the factor \((1-\epsilon)^2\).
At \(m=2\), \(s=x^2=T^{-5}\), the two penalties in the approximating infimum cost at most \(K/T\) and \(2K/T\).
Clipping and continuity of the trace at decreasing spectral intervals give (2) and the limit.
The first-coordinate map on \(\ker[b,B]\) has kernel of dimension \(\dim\ker B\), so the closure of its image has trace \(\nu\).
Its orthogonal complement is exactly the kernel of the dual residual.
The two clipped values therefore give (3), including \(\nu=0,1/2,1\).

For the corrected columns, C2323 gives full support and the determinant identity with the factor two from \(Z^2\).
The second moment bounds each positive logarithmic part.
Integration of the negative part uses a nonnegative integrand, so divergence is allowed.
Clipping loses at most a factor two, and right endpoint sums at the two specified step sizes approximate the clipped integral within one half-step after scaling.
The two errors in (2) are summable on dyadic scales, uniformly at bounded size and coefficient sum.
This establishes both versions of (4).

C413 applies to the finitely presented torsion-free extension of \(U\) itself.
Its embedding preserves the input laws and carries the acting generator to a single fixed element.
Extra trials can only increase \(h_T\), so the lower estimate survives on the embedded inputs, while the upper estimate holds for every input in \(U\).
The resulting product lower bound on \(U\) bounds each factor below by the uniform upper bounds on the other factors.
This controls every conjugation in the finite trials of C2323 and justifies its transfer to arbitrary torsion-free groups without assuming that each such group embeds in \(U\).

For uncorrected columns, rank increments detect a fractional rank, and the commuting range projections on two direct factors give the asserted product of support traces.
Complementation thus also gives products of nullities.
The two affine contractions cover \([0,1]\) by images meeting at \(u\), with maximal length at depth \(n\) at most \(\max(u,1-u)^n\).
This proves density even after clipping to \([0,1/2]\).
C779 applies separately to the two torsion-free classes, with reduction by finite supports in the unrestricted case.
C2090 gives precisely the universal deletion equivalence.
C2189 supplies scalar injectivity under the amenable domain assertion.
For a prescribed limit \(t\in(0,1/2]\), the singleton rank \(1-t\) lies strictly between zero and one, so C1402 realizes the whole countable list on one group under failure.

### Source scope

I checked the six project inputs below at their stated uses and found no missing substantive input at those interfaces.
C2325 provides motivation only.
This review takes the cited results as established and does not independently audit their internal proof chains, external sources or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2326 statement](../../claims/Yin_C_A2326_v1.md#statement) | All quantifiers, thresholds, powers, group choices, finite-scale bounds, duality and consequences. |
| [Finding](#finding) | [C2326 argument](../../claims/Yin_C_A2326_v1.md#argument) | Whole proof from the spectral comparison through simultaneous scalar realization. |
| [Finding](#finding) | [C2323](../../claims/Yin_C_A2323_v1.md#decision-reviewed-one-shift) | Corrected supports, determinant formula, arbitrary conjugations and uniform transfer. |
| [Finding](#finding) | [C413](../../claims/Yin_C_A0413_v1.md#two-elements-of-a-finitely-presented-group) | Universality for countably generated recursively presentable torsion-free groups. |
| [Finding](#finding) | [C779](../../claims/Yin_C_A0779_v1.md#three-equivalent-tests) | Integral tests for complex ranks in both torsion-free classes. |
| [Finding](#finding) | [C2090](../../claims/Yin_C_A2090_v1.md#statement) | Equivalence (1) for universal deletion. |
| [Finding](#finding) | [C2189](../../claims/Yin_C_A2189_v1.md#the-scalar-case) | Regular injectivity for nonzero scalars in the amenable domain case. |
| [Finding](#finding) | [C1402](../../claims/Yin_C_A1402_v1.md#the-amenable-question) | Countable singleton tuples in (2) under failure of the amenable assertion. |
