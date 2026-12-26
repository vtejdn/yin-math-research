---
author: Yin
---

# Independent review of scalar observations after removing sites

## Finding

On 2026-12-26T04:49 UTC an isolated agent outside proof development reviewed the full [statement](../../claims/Yin_C_F0549_v1.md#statement) and argument of the [candidate dated 2026-12-26T04:46](../../claims/Yin_C_F0549_v1.md#decision-scalar-candidate).
The initial inputs were the fixed candidate, its listed mathematical dependencies, the two Task scopes and applicable rules.
The reviewer checked the source passages identified below without receiving development discussions, defenses or prior review findings.

**Verdict.** The proof establishes (3), the common choice of sets and the stated revelation property.
I found no gap requiring repair in this scope.
For each given coupling the event has probability one, with the eventual size allowed to depend on the fixed \(B,k,\eta\).
The simultaneous choices at a size include the coefficients, the source sites outside \(A\) and the unit column.
The exceptional coordinates may vary with the column.
For a solution before removal, the residual must satisfy the bound relative to its nonzero norm off \(T\), since the removed input contributes in (2).
This scalar implication leaves the planar convergence question open.

### The rectangle and the enlargement

For a prescribed \(F\), the rectangle from \(F\) to \(A\setminus F\) uses disjoint unordered pairs on distinct rows.
After conditioning on the auxiliary data, a countable approximation retains at least \(\theta n/10\) coefficients of modulus at least \(1/4\) for large \(n\).
The square of allowed output components lies in a disk of radius \(2\sqrt{2}\,d_\sigma\sqrt{m/n}\).
The good-row bound gives probability at most \(1/(4L)\) by first fixing \(L,\theta\), then taking \(d_\sigma\) small and \(n\) large.
There are enough good rows because at most \(6m+o(n)\) rows of \(A\) are lost before counting detections.

Fix \(q=\lfloor\sigma n/2\rfloor\) good rows on which the output is required to be small.
The first witness has at most \(q\) further successes in \(L\) independent copies with conditional probability at least \(1/2\).
Permuting versions independently in each row then costs at most \((2/(L+1))^q\) for any pattern with at most \(2q\) successes, by the arithmetic-geometric mean inequality.
The input and translation coefficients use at most \(2((p_0+1)|F|+\omega n)\) real parameters.
Positive thresholds allow a slight common contraction for counting closed tests by open hyperplane regions.
Even allowing \(4^n\) support and row choices, the logarithm of the bound divided by \(n\) is at most
\[
 \log 4+\frac{\sigma}{8}\log\frac{32e(L+1)}{\sigma}
      +\frac{\sigma}{2}\log\frac{2}{L+1}+o(1),
\]
which is negative for large fixed \(L\).
This verifies the exponential estimate on the smaller row set used here.

Use the strengthened test (5) with (6) to select \(T\).
Before crossing \(m\) added sites the current set has size below \(2m\), and the last step adds at most \(4m\).
Absorbing \(X\mathbb C^T\) into each input preserves its own selected coordinates and exterior norm.
The selected sites are disjoint.
At each such site its own phase traces a circle of radius at least one, of which at most one third can lie inside the disk of radius \(1/2\).
The expected count therefore gives probability at least \(1/3\) that at least half of the sites retain modulus at least \(1/2\).
The expected exterior energy is at most \(5cm\), so \(5c/c'<1/3\) permits the two tests together.
Off the final \(F\) the coordinate terms vanish and all remaining matrix translations in (6) use columns in \(F\), as allowed by (4).
Taking \(C\sqrt{c'}<d_\sigma/2\) in the leakage estimate leaves squared output at least \(c_\sigma d_\sigma^2m/8\), contradicting the energy bound for sufficiently small \(c'\).
The additional matrices of coefficient zero enter only through these translation dimensions and require no singular tail control.

### Normalization and the approximate frozen test

For \(I_l\) the \(l\) largest sites, \(H_j^0\mathbb C^{I_l}\subseteq H_j\mathbb C^{I_l}+\mathcal H\).
Thus (6) absorbs even the bounded part on these sites, and the source on \(J\) vanishes on \(A\).
One may take \(C_*=(1+(1+pBK)^2)/c\).
The identity \(f(l-1)-f(l)=s_l^2\) holds also at ties.
Iteration yields \(f(m)\ge \exp(-C_*(1+\log n))\), so \(r^2=f(m)-e^{-2b^4}\ge f(m)/2\) eventually.
This gives \(r\ge e^{-b^2}\) and \(s_m/r\le\sqrt{2C_*/m}\), as needed for (7).

I checked the perturbation in the first test of [the frozen argument](../../claims/Yin_C_F0547_v1.md#argument).
With positive indexed singular value, a violation puts \(z\) within \(c_0\) of the complement of the leading right singular space.
On the fresh rectangle of that proof the projected dimension is at least \((\xi-2s_0-4\tau)n\), accounting for the cross columns, deleted rows and high singular directions.
Projecting off the image of the right singular complement under the previously exposed block, the high left singular directions and the output space leaves an error at most \((3+\|H\|)c_0+c_2\), independently of \(z_I\).
The common leakage and high singular count are imposed once.
For each prescribed deletion and fixed net center the projection uses only old data.
For any net center satisfying the cap, the row Lindeberg sum in the \(\sqrt n\) scaling is bounded by
\[
 C_{\rm cap}^2\sum_j \mathbb E\!\left[ |X_{ij}|^2
                  \mathbf1_{\{|X_{ij}|>\varepsilon/C_{\rm cap}\}}\right],
\]
which tends to zero off \(o(n)\) rows at each fixed tolerance by (L-off).
In the independent row comparison the probability of exceeding a fixed coupling tolerance on a good row is thus \(o(1)\) uniformly.
For any fixed \(\tau>0\), the probability of more than \(\tau n\) such errors is at most \(2^n o(1)^{\tau n}\), enough for every fixed exponential list.
Even with singular real covariances the projected Gaussian has trace at least \(\xi n s_0/4\) and covariance norm at most \(2s_0\), using the complex projection and the center's squared mass in \([s_0/2,2s_0]\).
Consequently a positive fraction of its real eigenvalues exceed a fixed multiple of \(s_0\).
The Gaussian lower tail at a sufficiently small fixed multiple of \(\sqrt{n s_0}\) pays the prescribed exponential cost uniformly in the translation.
After fixing the mesh and cross fraction as in that test, both \(c_0,c_2\) can be taken inside the remaining error margin.

For prescribed \(S,T,I,J\) with \(T\subseteq I\), the only noise in \(\mathcal V\) comes from columns meeting \(I\).
Enumerating the four sets and any fixed coefficient mesh costs at most \(2^{4n}O(1)<e^{6n}\) eventually.
The mesh error on \(I\) lies in \(\mathcal V\), and on \(I^c\) the normalized column has norm one.
The remaining error is at most \(c_2/2+e^{-b^4+b^2}\).
Since \(2p_0+7+3p\le 10(p_0+2)\), the dimension bound puts the index within the \(\lceil\eta n\rceil\) unit singular values of \(\pi_S\).
The lower bound \(c_0\) contradicts \(\sqrt n\,e^{-b^3+b^2}\) on any such set of small coordinates.

### Stages, revelation and source scope

The sum over the fixed list of active matrices of the upper limits in (1) tends to zero almost surely as the cutoff grows.
The slack between \(\omega/4\) and \(\omega\) permits a deterministic tail start by continuity of probability for decreasing tail events, also using the almost-sure bounds on \(\dim\mathcal E\) and \(|T_0|\).
Summable stage failures suffice by the first Borel–Cantelli lemma.
For each size the enlarged test uses \(X\mathbb C^T\) only on rows of \(A\), so countable coefficient tests and the fallback use just the allowed data.
Conditional on those data, \(T\) is fixed and exposing the pairs meeting it preserves the remaining product law within that size.
No conditioning on other sizes or on success of the global estimates is needed.

I checked the source identification and applicability of [Bai, Cui and Hu, arXiv:2408.13490v2, p. 9, (4.7)–(4.9)](../../literature/pdf/BCH24--arxiv-v2.pdf#page=9) and the [symmetrization step on p. 10](../../literature/pdf/BCH24--arxiv-v2.pdf#page=10).
The concentration input allows independent complex summands and every disk center.
The leakage argument applies the independent-row step separately to the two strict triangles, whose row variances satisfy the required upper bound.
I found no unresolved source use in the candidate.
This review accepts the fixed supporting estimates at the interfaces checked above and does not re-audit the full antecedent Claims or the external paper.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0549_v1.md#statement) | All hypotheses and conclusions, including exposure, relative normalization and additional translations. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0549_v1.md#argument) | Whole proof, including the uniform rectangle and strengthened enlargement (5)–(6). |
| [Finding](#finding) | [Observations](../../claims/Yin_C_F0549_v1.md#visibility) | Relative cap, approximate frozen estimate, simultaneous choices and thresholds. |
| [Finding](#finding) | [Stages](../../claims/Yin_C_F0549_v1.md#choices) | Deterministic cutoffs, exceptional probabilities and conditional product law. |
| [Finding](#finding) | [Input](../../tasks/Yin_T_F0013_v2.md#input-model) | Single zero-diagonal color, normalization, independence and (L-off). |
| [Finding](#finding) | [Planar question](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Scope and coupling comparison only. |
| [Finding](#finding) | [Rectangle](../../claims/Yin_C_F0547_v1.md#exterior) | Copied-row proof of (8) on the restricted rows. |
| [Finding](#finding) | [Witness combination](../../claims/Yin_C_F0419_v1.md#exterior) | Disjoint additions, final complements and scalar phase substitution. |
| [Finding](#finding) | [Copied rows](../../claims/Yin_C_F0419_v1.md#direction) | Permutations and real parameter counts. |
| [Finding](#finding) | [Concentration](../../claims/Yin_C_F0398_v1.md#proof) | Estimate (6) on good rows with arbitrary translations. |
| [Finding](#finding) | [Triangle estimates](../../claims/Yin_C_F0398_v1.md#spread) | Independent rows within each triangle and bounded differences. |
| [Finding](#finding) | [Leakage](../../claims/Yin_C_F0399_v1.md#proof) | Uniform scalar bound at arbitrary fixed positive deletion fraction. |
| [Finding](#finding) | [Frozen estimate](../../claims/Yin_C_F0547_v1.md#argument) | First test (7), projected errors, fresh rows, degeneracies and exponential lists. |
