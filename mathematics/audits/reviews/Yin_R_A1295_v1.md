---
author: Yin
---

# Geometrically weighted free sums and the atom at zero

## Finding

At 2026-12-23T01:16 UTC I independently reviewed the whole [statement](../../claims/Yin_C_A1342_v1.md#statement) and [argument](../../claims/Yin_C_A1342_v1.md#argument) of C1342 v1 for Yin, with the [open decision](../../claims/Yin_C_A1342_v1.md#decision-initial) dated 2026-12-23T01:13 UTC.
I was a separate agent outside proof development.
For this initial review I received the fixed claim, its named inputs, the applicable rules and the [A0006 contract](../../tasks/Yin_T_A0006_v2.md#contract) for scope.
I examined the proof and its inputs without proposer deliberations, defenses or prior verdicts on the claim.
I also verified the clarified locator of the inverse order identity in C1335.

The argument proves (1)–(5) at the stated quantifiers, including both behaviors at equality.
The trace is a state throughout, and the inputs are positive and injective with a common upper norm bound.
This finding gives no conclusion on the omitted-zero lower bounds for integral group-ring matrices in A0006.

### Free projections and affiliated order

The reduced-word inner product calculation in C1330 works for every finite list of free algebras.
A mismatch of initial indices leaves a centered alternating product, and peeling off matched pairs gives orthogonality also for different lengths.
The reduced words and scalars span a dense subspace in the trace representation of the generated algebra.
Multiplication by \(P_j-p_j I\) sends the scalar and each reduced word starting with an index other than \(j\) into the space of words starting with \(j\).
This yields \(Q_jP_jQ_j=p_j Q_j\), and subtracting the square of this compression gives \(Q_jP_j E_jP_j Q_j=p_j(1-p_j)Q_j\).
The Euclidean norm of the error vector is at most \(\sqrt{1-b}\) by orthogonality of the initial-letter spaces.
For \(m\ge1\) the function \(\sqrt{m-b}-\sqrt{1-b}\) is nondecreasing on \([0,1]\), proving (6) even at \(m=1\).
Probabilities zero and one give scalar projections by faithfulness and cause no division problem.

For \(\delta<m<1+\delta\) the extra trace \(1+\delta-m\) lies strictly between zero and one.
The enlarged sum is bounded below by \((\sqrt{1+\delta}-1)^2>(\delta/3)^2\) since \(1+\sqrt{1+\delta}<3\).
Removing the extra projection leaves high mass at least \(m-\delta\) by C1192 (5).
For \(m\ge1+\delta\) no projection is needed, and for \(m\le\delta\) the asserted bound is nonpositive.
This proves (7) with the strict threshold.

C1192 (5) uses the intersection of the high and low spectral spaces with the kernel of the difference, with a finite top cutoff on the high space for unbounded operators.
That argument applies at every positive threshold and gives the closed tail by increasing the strict threshold from below.
For each finite sum the ranks lost in clipping the summands tend to zero in total, so lower spectral comparisons from the bounded truncations persist.
For positive \(P\) invertible in the affiliated algebra and \(D\ge0\), multiplying \(P^{-1}-(P+D)^{-1}\) on both sides by \(P+D\) gives \(D+DP^{-1}D\).
The congruence in the proof of C1335 (5) therefore applies to positive affiliated units by taking square roots.
The uniform lower bound on \(X_0\) gives bounded inverses, and adding positive summands makes \(H_N\) decrease.

### Counting and sharp thresholds

At \(e^s\) the sum of the removed ranks and the rescaled remaining trace counts exactly \(\sum_{j<N}\tau\min(1,e^{-s-aj}X)\).
For a decreasing summand the initial value and the integral divided by \(a\) bound the grid sum above.
Splitting the integral where \(e^{-s-u}x=1\) gives the coefficients of both \(g\) and \(h\) in (1).
In the other direction the grid count with \(s+t+aj\le\log x\) is at least \((\log^+x-s-t)_+/a\).
The choice \(\delta=3e^{-t/2}\le1\) sends the strict threshold in (7) to \(e^s\) after rescaling.
The partial counts increase to the full count for each input before taking the supremum, including for infinite means.

If \(\Delta<\infty\), then \(g(0)\le s+g(s)<\infty\) for some \(s\), and splitting at \(\log^+X=s/2\) gives the stated decay of \(h\).
Taking \(t=s\) for large \(s\) proves (2), with the lower bound alone sufficient for \(\Delta=\infty\).
Continuous cutoffs at zero bound every limiting atom above.
For near maximizers as \(s\to\infty\), increasing lengths preserves the low-mass bound by spectral comparison.
On the common compact interval a weakly convergent subsequence then places at least the claimed mass in each closed neighborhood of zero.
Thus the supremum is attained with lengths tending to infinity.

If the limiting mass is below one, \(\tau H_N\ge e^{-s}(1-F_a(s))>0\) uniformly for a suitable \(s\).
Mass one gives a sequence with traces tending to zero by compact support.
For \(\Delta>a\) and fixed \(0<\eta<\Delta/a-1\), every large \(s\) admits an input and finite length with total projection trace above \(1+\eta\) at \(t=0\).
Here (6) alone gives the norm estimate, independently of the restriction on \(t\) in (1).
These implications give both existential spacing criteria, and the two scalar comparisons of the excess with the tail integral give the asserted uniform integrability criterion.

At the first endpoint the excess means \((an-s)_+/n\) have supremum \(a\).
A unit vector orthogonal to the first \(\min(N,n-1)\) ranges exists by the trace bound on their join.
Starting at \(j=n-1\) the geometric tail multiplied by \(e^{an}-1\) is at most \(e^a/(1-e^{-a})\), uniformly bounding the bottom of \(Y_N\) from above.
In the second example the means tend to \(a\) for each fixed cutoff, and deleting any fixed finite initial segment as the cutoff grows gives \(\Delta=a\).
For the stated length the smallest projection coefficient is at least \(e^{\sqrt n/2}/2\) eventually, while \(N/n-1\) is of order \(n^{-1/2}\).
Rationalizing \(\sqrt{N/n}-1\) gives a lower bound of order \(1/n\) for its square, enough for divergence of the spectral bottom.

### The singleton and the equation

Monotone bounded convergence gives the strong limit and convergence of the laws by polynomial approximation and normality.
For infinite logarithmic mean, monotonicity turns the zero norm infimum into norm convergence to zero.
For finite mean, dominated convergence gives \(\Delta=0\), so the strong limit is injective by (2) and faithfulness.
The same tail estimate gives uniform tightness of \(Y_N\).
In the inverse difference formula the two outer factors can therefore be clipped with arbitrarily small total rank loss, since the fixed \(H^{-1}\) is also tight.
The middle difference tends to zero in trace square norm, which gives the claimed convergence in measure.

At continuity points the increasing low masses have supremum equal to the limit law's low mass.
The exceptional atoms do not affect the integral with weight \(\gamma s^{\gamma-1}\), locally integrable for every \(\gamma>0\).
For \(L=\log^+X\) the weighted integral of \(g(s)\) is \(\tau(L^{\gamma+1})/(\gamma+1)\) by integration of the nonnegative excess.
For \(g(2s)\) the extra factor is \(2^{-\gamma}\), and the cap in (1) is inactive eventually.
The exponential error has finite integral, and \(h(s)\le e^{-s/2}+\tau\mathbf1_{\{L>s/2\}}\) contributes a finite integral when \(\tau(L^{\gamma+1})<\infty\).
This checks both directions of (4).

In an alternating product of centered conjugates, consecutive indices differ, so the intervening Haar exponents are nonzero even if an exterior exponent vanishes.
This proves freeness.
The recurrence passes to the measure limit.
For any affiliated solution, including a nonnormal one in a finite tracial extension, the remainder after \(N\) iterations has the singular law of \(e^{-aN}|Y|\) and tends to zero in measure.
It forces the same measure limit of \(Y_N\) in that extension, which is impossible if the entire spectrum escapes above each fixed bound.
This proves existence exactly in the stated case and uniqueness in (5).

### Source scope

I checked [GY19, arXiv v1, Appendix A](../literature/GY19/readme.md#the-two-factors-and-the-common-algebra) against [Definition A.1 on p. 30](../../literature/pdf/GY19--arxiv-v1.pdf#page=30) and [the conclusion after Proposition A.2 and Proposition A.3 on p. 32](../../literature/pdf/GY19--arxiv-v1.pdf#page=32).
Over the scalars the given faithful normal tracial states are the required expectations.
The factor expectations preserve the product state, so each generating factor lies in its centralizer as in C1299.
This establishes applicability for the two-point space and the Haar unitary without a separability restriction.
I accept the source construction at statement level and did not re-audit its proof.
The [publisher's abstract of Bercovici (2005)](https://link.springer.com/article/10.1007/s10959-005-7540-4) supports the contextual attribution concerning the free three-series theorem.
I checked the abstract and bibliographic identification only.
The argument uses no convergence theorem from that paper.
I found no unresolved source dependency at the uses reviewed.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1342 v1 statement](../../claims/Yin_C_A1342_v1.md#statement) | All hypotheses and conclusions (1)–(5), including attainment, endpoint examples, moments and tracial extensions. |
| [Finding](#finding) | [C1342 v1 argument](../../claims/Yin_C_A1342_v1.md#argument) | Whole proof from the free projection bounds (6)–(7) to the affine equation, with all four direct inputs. |
| [Finding](#finding) | [C1330 v1](../../claims/Yin_C_A1330_v1.md#ranks-under-free-products-and-inversion) | Orthogonality of reduced words and the initial-letter compression. |
| [Finding](#finding) | [C1299 v1](../../claims/Yin_C_A1299_v1.md#free-amalgamation-and-subalgebras) | Scalar free products with faithful normal trace for the additional projection and the Haar letter. |
| [Finding](#finding) | [C1192 v1](../../claims/Yin_C_A1192_v1.md#expansion-in-a-positive-direction) | Equation (5) for tails and rank perturbations, including truncations and closed endpoints. |
| [Finding](#finding) | [C1335 v1](../../claims/Yin_C_A1335_v1.md#two-logarithmic-costs) | Congruence identity in the proof of (5) and its applicability to positive affiliated units. |
