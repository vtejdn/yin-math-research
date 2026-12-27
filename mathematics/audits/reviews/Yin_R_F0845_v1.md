---
author: Yin
---

# Independent review of the pole test for differences of quadratic forms

## Finding

At 2026-12-27T22:50 UTC an isolated agent acting for Yin checked the entire [mixed quadratic claim](../../claims/Yin_C_F0841_v1.md#statement) in its version of 2026-12-27T22:47 UTC.
The reviewer had no role in developing the proof and received the fixed candidate, its specified mathematical inputs, the Task scope and applicable rules.
The review used no development discussions, author defenses or prior review findings.

**Verdict.** The proof establishes the stated conclusions.
Equality in (2) is allowed for the qualitative converse.
Strictness suffices for the uniform linear moment bound and the radius independent of the fixed output order.
No mathematical gap remains in this scope.
The test gives a sufficient class for Axis A.1 and leaves the classification outside it open.

### Paths and retained coordinates

With the initial state indexing rows, write \(F\) for the internal block of the paired path sum and \(zG\) for the base block.
The two edges at an internal first pair from \(j\) to \(k\) enclose the base block, giving \((S_j G)\mathcal B_{jk}\).
A first pair from the base using \(j\) must return from internal state \(j\), so its contribution before the remaining base path is
\[
           z^{-1}\sum_{j,k}\mathcal B_{jk} S_j(F_{kj}).
\]
Thus \(F=I+S(G)\mathcal B F\) and the base equation gives (3).
Sharing the state \(k\) among words preserves all weights because the only next edge from it has color \(k\) and weight one.
Pairing does not conjugate a word coefficient.
For instance the internal two-coefficient product on the diagonal uses \(\mathcal B_{jk}\mathcal B_{kj}=|\mathcal B_{jk}|^2\).
Full tables give the ordinary letter trace in \(z(t)\), with no division by the number of letters.

For a failure of the qualitative implication pass to a subsequence with \(\inf\delta>0\).
For a failure of the linear bound take the first \(r\) errors smaller than \(\delta/r\) with \(\delta>0\) as \(r\to\infty\).
In both cases the limiting ratios sum to one and their weighted sum against the signed diagonal vanishes.
The nonzero diagonals force both signs, ruling out failure already for a single list.
An overall reversal multiplies both moments of order \(k\) by \((-1)^k\).
Each replaced edge outside \(I\) costs at most its \(m_j\) in the averaged tree by independence of its two uniform sites.
The original \(\delta\) therefore still controls the errors after replacement.
Full-table inversion and formal composition give \(E h_{\rm old}=1+o(\delta)\) in every coefficient.
All operations at fixed order have size-independent bounds, so replacing \(S(h_{\rm old})\) by \(I-D(h_{\rm old})\) costs \(o(\delta)\) even in site sup norm.

For \(w\in\operatorname{ran}E_\lambda\), orthogonality to every \(E_\lambda e_j\) selected in (1) means \(w_j=0\) on the selected coordinates.
If \(Q\) projects onto this omitted part, then \(QD=DQ=0\) for the diagonal field \(D=D(h_{\rm old})\), since the remaining letters have full tables.
Consequently the omitted block for signed eigenvalue \(\gamma\) contributes \(t\gamma Q/(1-t\gamma)\).
Its diagonal is constant in the sites and supported on full tables, giving exactly the term canceled from \(tz(t)\).
This works inside a repeated eigenspace and removes even an unseen larger pole.
The zero eigenspace needs no invariance under the diagonal field, since each coefficient of the transformed term has coefficient factors at its ends.
The retained matrices still act in the full coordinate lists.
Positivity of the original diagonal ensures a visible positive eigenvalue on each participating list.
For a single negative square the negative matrix has rank one, hence the retained fraction is \(b/(a+b)<1\).
For diagonal matrices (1) selects precisely the participating coordinates, including ties.

### The fixed point and the average

The factorization \(I-(I-X)tU=(I+XB)(I-tU)\) gives \(R\) in the stated order.
Writing \(K=B-R\) leaves \(\sum_j B_{jj}d_j+\mathcal S_+(K)\) on the positive list.
The negative sign gives \(+\mathcal S_-(L)\) after restoring \(S(h_{\rm old})\) at the same coefficientwise cost.
Every occurrence of the unknown on the right of (4) has positive order in \(t\), so coefficient induction transfers the averaged error to the exact formal solution.

For real \(0\le t<t_*\), the sum subtracted in \(c_t\) is strictly increasing to the test value.
The square-root formulas require no inverse of a coefficient matrix.
In the upper bound the two positive-list terms together are at most \(\operatorname{Tr}B\) by \(d_j+S_j\mathbf1=1\).
In a unit logarithmic direction the derivative bounds follow by sandwiching the diagonal variations with \(R\) and \(L\).
The inequalities \(RXR\preceq K\) and \(LYL\preceq L\) follow by functional calculus at \(W\) and \(Z\), respectively.
Each table averages diagonal entries with nonnegative weights, so the absolute variation of \(\Phi_t\) is at most \(\Phi_t-c_t\).
This gives a contraction on all real logarithmic vectors and the stated positive solution bounds.

On each compact initial interval the inverse \(I-XR\) of \(I+XB\) and its negative-list analogue are uniformly bounded.
The rational formulas therefore admit uniform complex neighborhoods, using the sup norm on site fields and the fixed letter dimension.
The logarithm has a common right half-plane domain after shrinking around the real solutions.
Bounded second derivatives and the real Jacobian's identical real and complex row-sum norms preserve a strict contraction on smaller balls.
The common iteration in the cited continuation argument gives compatible holomorphic solutions agreeing with the formal germ at zero.

Symmetry gives \(E(h S_j f)=E((S_jh)f)\) bilinearly, even for complex parameters, proving (5).
Here \(K=BXR\) and \(E\|X\|+E\|Y-HI\|\le\delta\|h\|_\infty\) control the positive term and the negative replacement.
In particular \(LY=I-(I+CY)^{-1}\), so the latter error is bounded by the averaged norm of
\[
                (I+CY)^{-1} C(Y-HI)(I+CH)^{-1}
\]
times the negative list length.
The real bound is uniform up to the pole under strictness since \((I+CY)^{-1}=I-LY\), \(C\) is bounded and \(\inf c_t>0\).
The scalar comparison gives
\[
     (H-1)\left(c_t+\sum_l
        \frac{t b_l}{(1+t b_l H)(1+t b_l)}\right)=O(\delta).
\]
The factor in parentheses is uniformly positive on each compact real interval and uniformly separated from zero on smaller common disks.
Thus \((H-1)/\delta\) is locally bounded on their connected union.
All its Taylor coefficients at zero tend to zero.
Every convergent subsequence of this normal family has zero limit by analytic uniqueness, yielding \(H-1=o(\delta)\) for each fixed real \(t<t_*\).

### The pole and the array conclusions

Cyclicity turns \(\operatorname{Tr}(RX+HK)\) into the trace against \(I+HB\) in the claim.
Put \(A=B^{1/2}X_0 B^{1/2}\).
Inverse order gives \(W(I+W)^{-1}\succeq A(M_t I+A)^{-1}\succeq A/(M_t+p)\).
Taking a trace against the positive \(I+HB\) preserves the inequality without any commutation assumption.
The resulting trace contains \(B+HB^2\succeq p(1+pH)\Pi\), proving (6).
Some selected \(j\) has \(\Pi_{jj}=\|E_a e_j\|^2>0\) by the definition of the retained subspace.
Hence \(\sum_j\Pi_{jj}m_j/\delta\) has positive limit.
At each fixed \(t\) take the model limit first.
The lower bound for \(\liminf\mathcal P/\delta\) then diverges as \(t\uparrow t_*\) since \(M_t=O(1+p)\).
For \(\inf\delta>0\) this contradicts \(\mathcal P\le1\) by positivity in (5).
Under strictness the uniform negative replacement and the fixed-\(t\) estimate on \(H-1\) bound \(\limsup\mathcal P/\delta\) independently of \(t\), again a contradiction.
No uniform limit of the model averages at the pole is needed.

For the strict test, telescoping each product of word coefficients costs \(O_K(\epsilon)\) in normalized trace, including terms with zero central coefficient.
The paired tree difference is at most the sum of its edge losses.
This preserves half the finite moment bound for a single sufficiently small radius, independent of output order, which can also keep every square coefficient nonzero.

The [square-letter truncation](../../claims/Yin_C_F0825_v1.md#argument) uses only that last nonvanishing condition after diagonal removal under (D-trunc).
A persistent band of entry second moments gives positive lower expected rank fraction above any fixed large input threshold by the [row and compression estimates](../../claims/Yin_C_F0537_v1.md#tails).
Compressing a square coefficient to a nonzero scalar and restricting the other inputs as in the [variational argument](../../claims/Yin_C_F0537_v1.md#squares) forces mass outside the compact target, with only a fixed channel factor lost.
Thus the common cutoff and centering preserve the mean weak limit.
The [truncated walk count](../../claims/Yin_C_F0837_v1.md#moments) applies at every fixed length by the same edge bound, leaving opposite traversals on trees regardless of pseudovariance.
Higher even moments give uniform integrability of each required moment.
The finite implications force \(m_j\to0\) for each letter, and the removed variance bounds the original (L-off) quantity by \(nm_j/(n-1)\) eventually at each fixed threshold.

The [selfadjoint array law](../../claims/Yin_C_F0477_v1.md#arrays) applies to each fixed polynomial and order under (L-off) and (D-trunc) in every coupling.
An invertible complex affine output change transports weak convergence in both directions.
The [centered kernel](../../claims/Yin_C_F0510_v1.md#centering) is bounded in each finite disk norm, while [ordinary potential moments](../../claims/Yin_C_F0393_v1.md#statement) use bounded average raw diagonal second moments.
For necessity even ordinary local \(L^1\) convergence in probability suffices by the [Laplacian argument](../../claims/Yin_C_F0537_v1.md#modes), since the smooth measure tests are bounded and the limit has full mass.

**Source scope.** The cited fixed inputs supply the path rule, continuation argument and array results at their indicated hypotheses.
I found no missing substantive source for these uses.
I checked the interfaces and the adaptations above, without a new audit of the underlying literature, a priority search or a Task completion review.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Mixed forms](../../claims/Yin_C_F0841_v1.md#statement) | Both tests, all stated modes and perturbations, empty list, one square and diagonal cases. |
| [Finding](#finding) | [Path equation](../../claims/Yin_C_F0841_v1.md#formal) | Complex coefficients, normalized contradiction and omitted eigenspaces. |
| [Finding](#finding) | [Positive equation](../../claims/Yin_C_F0841_v1.md#equation) | Formal replacement, singular matrices, real bounds and contraction. |
| [Finding](#finding) | [Average and pole](../../claims/Yin_C_F0841_v1.md#average) | Uniform continuation, averaged identity, both limits, perturbation and array transfer. |
| [Finding](#finding) | [Axis A.1](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Necessity per active letter in the stated subclass. |
| [Finding](#finding) | [Array conventions](../../claims/Yin_C_F0840_v1.md#statement) | Hypotheses, coefficient radius, fixed order and convergence modes. |
| [Finding](#finding) | [Finite profiles](../../claims/Yin_C_F0840_v1.md#uniform) | Tree normalization and quantifiers of (3) and (4). |
| [Finding](#finding) | [Contradiction](../../claims/Yin_C_F0840_v1.md#formal) | Extraction, negligible losses and formal substitution. |
| [Finding](#finding) | [Paired paths](../../claims/Yin_C_F0824_v1.md#paths) | First-pair identity with sites as classes and shared internal states. |
| [Finding](#finding) | [Continuation](../../claims/Yin_C_F0840_v1.md#extension) | Uniform disks, iteration and normalized scalar comparison. |
| [Finding](#finding) | [Scalar pole](../../claims/Yin_C_F0840_v1.md#pole) | Order of limits and strict endpoint estimate. |
| [Finding](#finding) | [Transfer](../../claims/Yin_C_F0840_v1.md#transfer) | Coefficient bounds, truncation, moment convergence and weak and potential implications. |
