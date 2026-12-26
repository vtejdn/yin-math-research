---
author: Yin
---

# Conditional normalization and three factors over pairwise intersections

## Finding

At 2026-12-26T08:43 UTC I completed an independent mathematical check for Yin of the [C1926 v1 proposal](../../claims/Yin_C_A1926_v1.md#decision-initial) dated 2026-12-26T08:41 UTC.
I worked as an isolated agent outside proof development.
I first checked the complete statement and argument against the Task contract, the fixed mathematical inputs and the source passages retained for their use.
Only after forming my findings did I check the selected decisions and review coverage of the five supporting Claims.
I received no development discussion, draft, defense or earlier verdict on C1926.

I find all assertions proved at their stated scope.
In particular the conditional equation has an exact solution without logarithmic moments.
The periodic equations give necessary restrictions on the subgroup and numerator.
These restrictions provide neither an integral group-ring matrix with divergent logarithm nor a general lower bound for [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract).

### Spectral comparison and uniqueness

Put \(C=I+A+B\) in (7).
The operators \(A^{1/2}C^{-1/2}\) and \((I+B)^{1/2}C^{-1/2}\) are contractions because their squared moduli sum to \(I\).
Also \(eVC^{-1/2}\) has the same squared modulus as the first contraction and its product with its adjoint is \(e f(SPS)e\).
Taking traces in both orders therefore gives
\[
 \tau(e f(SPS))=\tau(A^{1/2}C^{-1}A^{1/2})
 =1-\tau((I+B)^{1/2}C^{-1}(I+B)^{1/2}).
\]
This avoids cyclically moving an unbounded factor through a trace.
Inverse order follows by reducing a positive unit comparison to one with \(I\) by congruence.
The middle expression is nonincreasing in \(B\) for fixed \(A\), and the last is nondecreasing in \(A\) for fixed \(B\).
On the upper cut \(eS^2\ge r^2e\) and \((I-e)S^2\le r^2(I-e)\).
Congruence by \(P^{1/2}\) gives the two required comparisons with the scalar multiplier and the same projection.
On the lower cut both orders reverse, including the correct weak inequality on the complementary eigenspace at \(r\).

The congruence multiplier in the proof is an affiliated unit in \(N\) whose product with its adjoint is \(I\), hence a bounded unitary in \(N\).
Bimodularity gives covariance of solutions and \(f(t^{-1})=1-f(t)\) gives the inverse solution.
After making the first solution \(I\), both expectation equations test to \(\tau(e)/2\) on every projection in \(N\).
For \(r>1\) the upper cut of \(S\) must then annihilate \(f(r^2P)-f(P)\) by (7), positivity and faithfulness.
This difference has full support since \(P\) is a positive unit.
The lower cut for \(0<r<1\) annihilates the opposite difference, also of full support.
Taking countably many \(r\) tending to one excludes both strict sides of one.
For the tail estimate the lower cut of \(D^{-1/2}\) at \((4L)^{-1/2}\) selects exactly \(D>4L\).
On \(P\le L\) the scalar bound on \(f(P/(4L))\) is \(1/5\le1/4\).
Elsewhere the contribution is bounded by the trace of the discarded projection even if the two projections do not commute.
Subtracting \(\tau(e)/4\) gives (2) and inversion gives its other sign.

### Construction and intersections

For bounded interval inputs the complementary resolvent is \(D^{1/2}(D+P)^{-1}D^{1/2}\).
Bimodularity yields (8), with \(2E_N(D+P)^{-1}\) between \(b^{-1}I\) and \(a^{-1}I\).
The two inverse operations preserve order in combination, and their arguments are bounded below by \(2aI\) and \(b^{-1}I\), respectively.
The inverse identity and trace square contractivity of the expectation thus pass the increasing iteration to its limit.
Comparison from a common lower endpoint and uniqueness give monotonicity on all bounded positive intervals, including a singleton.

The approximants satisfy \(P_{a,b}\le I+P\) and \(P_{a,b}^{-1}\le I+P^{-1}\) by scalar calculus in \(P\).
The resolvent formula in the proof gives comparison even for two noncommuting ordered inputs.
By (2) the laws of \(f(D_{a,b})\) have uniformly small mass on
\[
 [0,(1+4L)^{-1})\quad\text{and}\quad (4L/(1+4L),1]
\]
as \(L\) increases.
The contractions increase in the first limit \(b\to\infty\) and decrease in the second \(a\downarrow0\).
Strong monotone convergence with the common bound gives trace square convergence, hence weak convergence of their spectral laws by polynomial approximation.
The mass of each displayed relatively open set in the limit is at most the lower limit of its masses.
The bounds are uniform in the remaining parameter and so survive both passages.
Faithfulness excludes both endpoint projections.

Consequently \(F\) and \(I-F\) are units at each limit.
For positive units \(G_j\to G\) in measure with \(G\) a unit, the inverses are tight in measure since the spectral masses near zero are small at continuity points of the limit law.
The identity \(G_j^{-1}-G^{-1}=G_j^{-1}(G-G_j)G^{-1}\) then gives convergence in measure by the product estimate.
This applies separately to \(F\) and \(I-F\), and continuous square root applies after inversion.
Thus both the solutions and their inverse square roots converge in measure.
The inputs converge by scalar calculus and the bounded images under \(f\) converge in trace square norm by splitting at a small threshold.
Only these bounded images pass through the expectation.
Order survives both strong limits and the increasing map \(F\mapsto(I-F)^{-1}-I\).
For an input over \(B\) each iteration stays over \(N\cap B\), as do its limiting spectral projections.
Testing the expectation against that intersection proves the identification by uniqueness.

### Cyclic product and logarithms

The product gives \(Y_0Y_2=Y_1^{-1}\), so congruence by \(Y_0\) carries the first input of \(m_{M_0}\) to the second.
The intersection property puts their solutions in \(U_{N_0},U_{N_1}\), respectively.
Since \(Y_1Y_0=Y_2^{-1}\), both formulas for \(P_2\) agree and its spectral projections belong to \(M_1\cap M_2\).
This proves the three congruences and cancellation of the intermediate square roots gives product \(I\) for the unitaries.
Each rotated tuple solves the same linear equations in the same intersections.
Their average dominates one third of the original positive units, hence still has full support, and rotating the sum permutes its terms.
Normalized matrix amplification preserves the trace state and the entrywise expectation identities.

The right coset decomposition preserves affiliated inverses and the trace, and projection in trace square norm keeps exactly the subgroup Fourier coefficients.
Applying the two subgroup projections successively gives projection onto the intersection, with no restriction on the size of the groups.
For \(Y_i=\beta^i(X)/2\) the product is \(8/2^3=1\) in the required order.
Here \(N_0=\mathcal N(J)\) and the first congruence gives (5).
Conversely (5) gives \(X=2\beta(P)^{1/2}VP^{-1/2}\) with \(V\) unitary, leaving \(\beta^2(V)\beta(V)V=I\) to check by cancellation in the product.
Both automorphisms preserve the ambient group trace regardless of \(\alpha(H)\).
In C1922 let \(p_T\) be the spectral mass of \(\log|X|\) outside \([-T,T]\).
The clipped logarithm has mean zero by inversion symmetry.
The clipped product has logarithmic determinant zero and differs from \(8I\) in rank at most \(3p_T\).
Its singular space below eight meets the kernel of that difference trivially, so the log bound there of \(-3T\) gives each strict tail mass at least \(\log 2/(6(T+\log 2))\).
Integration excludes a finite positive logarithm for \(X\).
If both logarithmic parts of \(P\) were integrable, the displayed factorization would place \(X\) in the logarithmic ring, a contradiction.
This excludes finite \(J\) and leaves open which part diverges.

### Scalar numerator

Injectivity in the finite algebra makes \(\alpha(u)\) an affiliated unit, so multiplication gives (6).
Write \(X=WU\) with \(W=|X^*|\) and \(U\) unitary.
Then \(W\alpha(u)^*=Uu^*\) is bounded.
If \(W\) is over \(L\), the left cuts \(e_n W\) are bounded in \(\mathcal N(L)\).
Only \(Lg_i\) survives projection after right multiplication by \(g_i^{-1}\), giving
\[
 e_nWa_i=e_n E_{\mathcal N(L)}(Uu^*g_i^{-1}).
\]
The measure limit identifies \(Wa_i\) with the bounded expectation.
There is a nonzero coefficient since \(u\) is injective.
With trivial normal subgroup and field \(\mathbb C\), C513 gives both the division property and integrability of the positive logarithm of \(a_i^{-1}\) for locally indicable \(L\).
Thus \(W=(Wa_i)a_i^{-1}\) has integrable positive logarithm, contrary to its spectral law being that of \(|X|\).
The identity \(\alpha(X^*X)=(XX^*)^{-1}\) transfers the other case to \(\alpha(L)\).

Centrality of \(J\) permits moving \(P\) past \(X\), giving \(XX^*=4\beta(P)P^{-1}\).
Centrality of \(\beta J\) permits moving \(\beta(P)\) past \(X^{-1}\), giving \(P=4\beta(P)(X^*X)^{-1}\).
Either centrality makes the two isomorphic subgroups abelian and mutually commuting in \(H\).
Their generated subgroup is then torsion-free abelian under the stated torsion hypothesis, so every nontrivial finitely generated subgroup surjects onto \(\mathbb Z\).
This contradicts the corresponding square exclusion.

### Source scope

I verified the selected decisions and the applicable independent coverage in [R828](Yin_R_A0828_v1.md#finding), [R1253](Yin_R_A1253_v1.md#finding), [R275](Yin_R_A0275_v1.md#exact-one-sided-criterion-over-the-actual-subgroup-division-ring), [R456](Yin_R_A0456_v1.md#finding) and [R1887](Yin_R_A1887_v1.md#finding).
I used those findings only for the unchanged inputs below.
In particular C872 uses a mean on a family and C1302 has a varying right side, so I checked the constant conditional equation directly.
I accept the recorded AP18, FK86 and BHL21 statements at their inspected scope without a fresh audit of the external proofs.
For BHL21 Proposition 5.7 the sequence, its limit and their countably many bounded spectral truncations can be taken in one tracial algebra with separable trace Hilbert space and unchanged spectral laws.
The [recorded square-root correction](../literature/BHL21/Yin_U001.md#continuous-functions-in-measure) still tends to zero.
Pálfia's kernel at \(s=1/2\) equals \(4f(t)-2\), verifying the attribution for bounded finite probability mixtures only.
I found no missing source input at these uses.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1926 v1 proposal](../../claims/Yin_C_A1926_v1.md#decision-initial) | Fixed proposal of 2026-12-26T08:41 UTC with its stated inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1926_v1.md#statement) | All normalization properties, three factors, equivariance, matrices, both periods and all support restrictions with the stated hypotheses. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1926_v1.md#argument) | Whole proof of (1)–(8), including the noncommutative comparison, both limits, intersection and subgroup arguments, and scalar numerator exclusions. |
| [Finding](#finding) | [C872](../../claims/Yin_C_A0872_v1.md#decision-reviewed-resolvent-center) | Bounded resolvent iteration, unitary covariance and continuity in measure for the positive units. |
| [Finding](#finding) | [C1302](../../claims/Yin_C_A1302_v1.md#decision-reviewed-conditional-normalization) | Method of conditional iteration, limiting spectral cuts and passage through expectation. |
| [Finding](#finding) | [C373 v3](../../claims/Yin_C_A0373_v3.md#decision-reviewed-subgroup-division-criterion) | Actual subgroup embeddings preserving traces, spectral supports and affiliated inverses. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Logarithmic ring closure and the locally indicable scalar complex division and inverse logarithm conclusions. |
| [Finding](#finding) | [C1922](../../claims/Yin_C_A1922_v1.md#decision-reviewed-orbit-products) | Both strict logarithmic tails in (3) for the exact two periods, in the ambient trace state. |
| [Finding](#finding) | [AP18 operations](../literature/AP18/readme.md#central-spectral-variables) | Sections 2.2 and 7.2 on spectral projections, polar factors and affiliated operations. |
| [Finding](#finding) | [AP18 expectation](../literature/AP18/readme.md#expectation-as-orthogonal-projection) | Theorem 9.1.2 and Remark 9.1.3 on positivity, bimodularity and trace square projection. |
| [Finding](#finding) | [FK86](../literature/FK86/Yin_U001.md#measure-topology-interface) | Finite trace and continuity of sums, products and adjoints in measure. |
| [Finding](#finding) | [BHL21](../literature/BHL21/Yin_U001.md#separability-in-the-applications) | Proposition 5.7 on spectral probabilities and continuous calculus for each sequence in a separably represented subalgebra. |
| [Finding](#finding) | [Pal16](../literature/Pal16/readme.md#yin) | Attribution only for the bounded finite mixture equation at one half. |
