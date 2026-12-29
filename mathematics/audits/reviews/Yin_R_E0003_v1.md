---
author: Yin
---

# Independent review of the signed wreath profile and uniform coefficient comparisons

## Finding

At 2026-12-29T11:08 UTC I found the full [initial statement](../../claims/Yin_C_E0003_v1.md#statement) established by its [argument](../../claims/Yin_C_E0003_v1.md#argument) at Git blob `5ad590eda7ef9a418f2876e85e981773ae261a23`.
I reviewed the proposal for Yin as an isolated agent with no role in developing or repairing the proof.
I formed my findings from the proposal and its mathematical inputs without proposer discussion, defenses or prior conclusions on this Claim.
I then checked the applicable findings on the antecedents at their uses.
The A-series inputs are at commit `11a51f180ff525681fc9e076008a80148befc65d`.
The E2 and E1 inputs are at blobs `44a7e50edeba2c6e534c604b1b10581b215e6287` and `39d5fef17b541e1f4a5e222efac8e3324137f12b`, respectively.

### A common row and two spectral estimates

The fixed coefficient bound on \(B\) and \(\|Y\|\le3\) give a contraction, and restriction to right cosets preserves both block laws.
Injectivity turns the positive spectral counts in C2179 into counts including zero.
One can first make the two contributions from \(v\) small, then use \(p^{-N-2}\le2^{-N-2}\) to reach the common margin \(1/2\).
C1699 with one column gives \(a=v(\sqrt{1+1/(2n)}-1)^2>0\), and its comparison at \(\sqrt u\) gives (7), including injectivity at zero.
Multiplication by \(W_n^*\) preserves the kernel, makes the last column constant and leaves common rational denominators by C1693.
Thus E2 applies with one choice of auxiliary groups and integral words for each tolerance, preserving the law and giving both spatial bounds simultaneously for all its nonzero fields.

Direct products and free reduction require only finitely many old word tests at any fixed radius, including the pairwise quotients used to compare products.
The torsion in the direct product lies in the C2179 factor, and a finite-order free product element is conjugate into a factor by cyclic reduction.
The marked letter of order \(p\) survives both operations.
In the cyclic trace count a period \(d\mid qj\) with \(d\nmid j\) carries the entire required prime power.
For \(d\mid j\), absence of order \(q\) preserves the return test, and the factor \(d\) completes the coefficient divisibility from successive \(q\)-th powers, also for \(q=2\).
The designated letter violates (2) at \(j=1,\ q=p\).

Integrating \(F_A(au)\) against the resolvent density gives \(H_A(s-\log a)\) before discarding \(u\ge1\), where the loss is at most \(n/(1+e^s)\).
The upper comparison extends there since \(F_A(2u)=n\).
Writing \(D_Y=YY^*/(1+YY^*)\), one has \(D_Y/9\le YY^*/9\le10D_Y/9\).
Thus the wreath contribution has the profile of C2170 v2 (4) between fixed shifts, with coefficient one in summed trace.
Dropping the other blocks gives the lower estimate independently of \(\xi\).
At the upper cutoff \(h e^{-s/4}\) for \(|B|\), C2179 (2) costs \(O(e^{-s/64}+\xi)\), and the rest of that block costs \(O(e^{-s/2})\).
For (4) the lower cutoff is \(h\sqrt a\,e^{-s/2}\), so C2179 (1) applies beyond a threshold depending on \(p\) alone.
The resolvent retains at least half the mass there.
These estimates give the asserted divergent integrals at every finite stage and convergence at the limit.

### Uniformity at all scales

On compact scale intervals the geometric ratio is uniformly below one, and approximating \(P^{-1}\) in each finite polynomial uses the common Gram bounds.
Fixed translations, inversion and conjugation preserve eventual matching of these finite lists.
The lower profile excludes \(D=1\) in each model.
Injectivity and the identities for \(E^*z_s\) and the residual Gram operator then give nonvanishing, so compact convergence gives common positive lower bounds for the norms in sufficiently late models on each such interval.

For \(X_s=H U_s\), the squared norm integrates \((1+cu)^{-2}\) against the positive measure \(B\mapsto\tau(H^*H\mathbf1_B(D))\), with no commutation hypothesis on \(H\).
Thus \(\|X_s\|_2\) decreases to zero while \(c\|X_s\|_2\) increases.
In the limit model (3) forces \(\tau D^{-1}=\infty\).
Thus \(c^2\|X_s\|_2^2\) diverges for all three fields, using \(D(1-D)\) for the residual and \(\|E^*z_s\|_2^2\le K\|z_s\|_2^2\) for the solution.
Both monotonicities transfer bounds at one fixed late scale to the whole remaining half-line by compact convergence.
The first controls \(\|X_s\|_2^{1-\theta}\) for each fixed \(\theta<1\).
For full normalization first choose \(\delta\) so \(2\psi(\log(1/\delta))\) is small in the limit and eventually in the family.
Then the second monotonicity controls \(\|H\|/(c\delta\|X_s\|_2)\).
Splitting the trace norm at that spectral cutoff by Cauchy–Schwarz gives the stated cap, hence uniform smallness in supremum norm and in every \(\ell^u\) above two by the unit square norm.

After telescoping, Hölder uses \(\ell^k\) when all \(\theta<1\) and \(\ell^{ku}\) when full normalization is allowed and \(ku>2\), including the supremum case.
On each graph edge the product of the factor norms sums to at most one by Cauchy–Schwarz on two factors.
A spanning tree rooted at the added vertex may omit any specified original edge, including a loop or one of two parallel edges.
Summing leaves costs at most one and retains the small supremum on an omitted edge containing a large scale.
On compact boxes each truncated factor has small square norm error, giving a small absolute sum on its error edge by the other factor.
The remaining tree restricts labels to bounded distance from the pins when all factors are truncated.
This proves uniform convergence for each fixed graph and fixed marked operations, including finite windows by summing pins and (5) by parallel edges.

### Endpoint tests and scope

The mixed resolvent identity at \(t=s+1\) squeezes \(\tau U_s^2/\psi(s)\) to one in the limit model, giving \(b^{-1}\) at \(t=bs\).
In any divergent case an eventual ratio bound \(q<1/b\) makes the integrals over successive dilated intervals summable.
Along a sequence realizing the upper limit of the ratio, the mixed identity divided by \(\sqrt{\psi(s)\psi(bs)}\) therefore gives a lower limit at least \(b^{-1/2}\).
The actual denominator is no larger.
Under every shared bijection the uniform correlation discrepancy is therefore at least \(b^{-1/2}-b^{-1}>0\).
It is bounded above both by twice the uniform \(\ell^2\) distance for one list and by the uniform \(\ell^1\) distance for the mixed product with a conjugated factor.

I found no missing substantive source input at these interfaces.
I used the established antecedents at the scopes below without reauditing their entire dependency chains or assessing Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [E3 statement](../../claims/Yin_C_E0003_v1.md#statement) | All quantifiers, common integral row, prime tests, spectral estimates, uniform coefficient and graph limits, and both endpoint failures. |
| [Finding](#finding) | [E3 argument](../../claims/Yin_C_E0003_v1.md#argument) | Whole proof including (7), trace normalization, joint tails, graph truncation and the divergent-profile inequality in (6). |
| [Finding](#finding) | [E2](../../claims/Yin_C_E0002_v1.md#decision-reviewed-row-comparison) | Constant input column, fixed integral output, law, common Gram bounds, cap and simultaneous estimates (3) and (4). |
| [Finding](#finding) | [E1 v2](../../claims/Yin_C_E0001_v2.md#definition-of-the-graph-sums-and-their-integer-comparison) | Directed multigraph and underlying connectivity conventions only. |
| [Finding](#finding) | [C2179](../../claims/Yin_C_A2179_v1.md#decision-reviewed-prime-intervals) | Fixed Gram template, torsion, word tests, injectivity, and uniformity in (1) and (2). |
| [Finding](#finding) | [C2170 v2](../../claims/Yin_C_A2170_v2.md#decision-reviewed-markov-wreath-profiles) | Signed wreath injectivity and the logarithmic profile in part 2, equation (4). |
| [Finding](#finding) | [C1693](../../claims/Yin_C_A1693_v1.md#decision-reviewed-free-basis) | Fixed dyadic unitary, freeness and rational coefficients. |
| [Finding](#finding) | [C1699](../../claims/Yin_C_A1699_v1.md#decision-reviewed-free-columns) | One-column application of (1) and (2), nullity and invariance under left multiplication. |
| [Finding](#finding) | [C2274](../../claims/Yin_C_A2274_v1.md#decision-reviewed-uniform-walks) | Cyclic trace count for (2) under absence of elements of order \(q\). |
