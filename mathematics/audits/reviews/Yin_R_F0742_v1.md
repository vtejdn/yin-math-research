---
author: Yin
---

# Independent review of recovery from bounded conditional fluctuations

<a id="finding"></a>
## Verdict and scope

At 2026-12-27T11:21 UTC I found the full argument of [the conditional fluctuation claim](../../claims/Yin_C_F0738_v1.md#statement) mathematically sound at its stated scope.
The clipped rectangular estimates, fixed-order nullity bounds and both conclusions for the original full equations follow.
I found no gap requiring repair.
The full recovery statement retains its bounds on the number and size of large diagonals, and the last conclusion retains the flag hypothesis.
These estimates alone do not decide convergence in Axis B.

I reviewed the candidate dated 2026-12-27T11:16 as a separate agent for Yin, with no role in developing the proof.
I received the fixed candidate, its specified mathematical inputs and the review instructions, and inspected the arguments at the interfaces below without development discussions, author defenses or prior findings.
The cited local arguments and elementary background suffice for these steps.
I found no unresolved external source requirement in this use and made no assessment of priority.

### Clipping and conditioning

For fixed sites, conditioning on the joint menu and diagonal data leaves the interior raw vectors independent with their original laws.
One can therefore prove the characteristic function bound under the marginal law of a single raw vector.
In that calculation the conditional copy shares the record and hence the offset.
Writing \(W=\exp({\rm i}t^{\mathsf T}\widehat\xi)\), one has
\[
  |\mathbb E W|^2\le\mathbb E|\mathbb E(W\mid\mathcal D)|^2
       =\mathbb E\cos(t^{\mathsf T}(\widehat\xi-\widehat\xi')).
\]
Only the unconditional second moment of \(t^{\mathsf T}(Z-Z')\) needs a lower bound, since the two centered terms have zero cross moment.
Discarding either clipping event costs at most \(O(e^{-s}\ell^{-4})\|t\|^2\) in that second moment by the uniform bound on the difference and the two marginal tail probabilities.
The ratio to \(\eta^2\|t\|^2\) for \(t\ne0\) tends to zero since \(v+a_n=o(s)\).
The cosine loss is nonnegative on the discarded events and bounded below by a constant times the squared argument on the retained events in the stated frequency range.
This also covers records on which the fluctuations vanish.

The exponential bound on the clipping count is summable at \(n/\ell^2\).
After scaling the centered retained entries by \(1/(2\ell^2)\), each distinct edge of multiplicity at least two costs \(O(1/n)\) in the trace expansion, including its reflected uses.
The mean matrix costs \(O(\ell^{-2})\) in Frobenius norm.
These estimates and the clipped diagonals give the required power of \(\ell\).
For the original off-diagonal part the expected squared Frobenius norm is \(O(n)\), giving failure probability \(O(n^{-3})\) at norm \(n^2\).

### The two dimension ranges

Each reflected pair contributes one vector of Fourier coefficients.
The row and channel bounds put its product with the fluctuation bound at \(O(\ell^C e^{-2s/5})\).
On \(Y^{\mathsf T}T=0\) the cross terms vanish, and the diagonal subtraction after scaling costs \(O(\ell^C/(n\varepsilon^2))=o(1)\) since \(s\le\ell\).
Losing at most \(p^2\) eigenvalues in the Gaussian integral costs \(O(p^2s)\).
The remaining determinant uses \(\eta S\), so each singular value loses at most \(a_n\) in its positive logarithm, including at the cutoff.

The projected drift comparison still uses \(S\) at precision \(\varepsilon\).
Replacing the norm bound by a fixed power of \(\ell\) costs \(O(v)\) per singular value in the comparison and \(O(v)\) per coordinate in the finer nets.
In the growing range the extra singular direction supplies \(ms/10\) before errors, and
\[
  \frac{p(v+a_n)}s=O\left(\frac{(v+a_n)\ell}{s^2}\right)=o(1),
  \qquad \rho_n p=o(1),\qquad p^2/n=o(1).
\]
At fixed order the prescribed zero rows instead save \(\lceil\rho_n n\rceil(s/10-O(v))\).
Here \((v+a_n)/(\rho_n s)\le\sqrt{(v+a_n)\ell}/s=o(1)\), absorbing the full \(O(n(v+a_n))\) loss.
Both savings absorb the remaining menus, bins and site choices with summable failure probabilities.

If imposing the zero rows leaves dimension \(r>\lceil\rho_n n\rceil\), the normalized Gaussian vector argument gives a largest row \(O(\sqrt{p\ell/r})\le\ell/\sqrt n\) eventually at fixed order.
The second rectangular estimate rules this out.
For changes incident to \(q\) sites, the perturbation restricted to those input columns has rank at most \(pq\).
The remaining columns have range in the \(pq\) output coordinates at those sites.
Taking \(q\le O(n/\ell^2)+b_n\) proves the announced transfer, with real dimensions throughout.

### Exterior estimates and the original equations

For fixed \(A,P\) the Gaussian projection retains rank \(n-o(n)\) and is independent of the Gaussian list.
Both the width and the logarithm of the number of set choices are \(o(n)\), so the exponential bounds for the projected Gaussian list still apply.
In the scalar test the expected squared modulus for a unit complex combination is bounded below by \(2c\eta^2\) by applying the real covariance to both parts.
The upper bound \(4C^2ne^{-s}\) then gives qualification probability at least \(c'd_n'/n\), where \(d_n'=e^{s-2a_n}\).
Pairwise exchangeability given the record and invariance of qualification under exchange justify swapping the first qualifying whole vector.
The two possible sums differ by at least \(\sqrt c\,n^{3/2}\eta\to\infty\).

This exchange proves the estimate for one fixed row and coefficient list.
The subsequent independent copy of the tested rows in the uniform argument can be drawn afresh, including the records.
For \(a=|A|\ge1\) and \(\lceil a/\sqrt{d_n'}\rceil\) large coefficient vectors, independence on the disjoint exterior pairs gives at least \(c''\min(n,a\sqrt{d_n'})\) expected failures in that copy.
The rational witness, row swaps and hyperplane count thus retain their stated saving.
When \(a\sqrt{d_n'}\le n\), the logarithmic cost is \(O(a\ell)\) and \(\sqrt{d_n'}/\ell\to\infty\).
Otherwise it is \(o(n)\) uniformly up to \(C'\rho_n n\).
No tested pair is diagonal.

With all altered sites, support and observation exceptions omitted from the ordering, the square left after removing the first \(2k\) further sites agrees with the clipped square.
Projecting away the original columns from the removed set \(A\) bounds the Gaussian coefficients by \(O(\sqrt n\,\ell^C)(1+b_{2k})\), using the ordered norms of the recovery argument.
The scalar test on those original columns loses at most \(p|A|/\sqrt{d_n'}=o(k)\) sites since \(p\rho_n=o(1)\) and \(\sqrt{d_n'}\) dominates \(\ell^2\).
The weighted norm identity for the noise maps then gives the polynomial comparison of \(b_k\) and \(1+b_{2k}\).

If \(b_{2k}>n^5\), the resulting segment has at least \(c'n/\ell^3\) rows of norm between \(B\) and \(2B\), where \(B\ge n^5/2\).
Projection onto the observation kernel followed by normalization gives largest row \(O(\ell^{3/2}/\sqrt n)\) and residual \(O(\ell^{C+3/2}/B)=o(\varepsilon)\).
The gain \(c(1+p)^{-3}\) applies to every nonzero real subspace of the observation kernel after realification in dimension \(2p\).
For each fixed restriction the omitted original columns, Gaussian list and diagonals are jointly independent of the interior strict upper vectors.
The estimates hold before selecting the restriction, avoiding conditioning on its selection by clipping or ordering.
This yields the contradiction and hence both polynomial bounds.

Finally the flag argument for passing from length \(d\) to longer words is entirely in the channel matrices.
The strictly upper triangular product with no positive insertion vanishes, and the other terms cost \(\exp(O(\ell/s))\) including the weights.
The determinant basis has at most \(p\) elements, with the zero span giving zero longer evaluations.
Off the current exceptional set a diagonal multiplies an already controlled longer evaluation.
The original off-diagonal norm bound and the diagonal bound therefore cost at most \(\exp(O(\ell+\ell^{C_1}))\) per step.
The exceptional count contracts by \(p/\sqrt{d_n'}<1/2\) eventually, including when supported sites remain among the exceptional columns.
After \(O(\ell)\) steps the original equations bound the terminal evaluations even on the support.
Restoring the empty word through \(d\) steps keeps the bounded terms within \(\exp(\ell^{C_2})\) for sufficiently large fixed \(C_2\).
Each unrestricted supported term is a common coefficient times an original site product applied to a support vector.
The final failures have summable probability bounds obtained within each size, allowing arbitrary coupling across sizes.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Conditional fluctuations](../../claims/Yin_C_F0738_v1.md#statement) | All three assertions, schedules, diagonal bounds and coupling quantifiers. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0738_v1.md#argument) | Complete proof from clipping through recovery, including the norm, rank and conditional difference estimates. |
| [Finding](#finding) | [Dimension losses](../../claims/Yin_C_F0738_v1.md#loss) | Fixed-input estimate, both entropy comparisons and kernel transfer. |
| [Finding](#finding) | [Original equations](../../claims/Yin_C_F0738_v1.md#exterior) | Both exterior tests, restriction, iteration and restoration with the original arrays. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular evaluation context only. |
| [Finding](#finding) | [Real systems](../../claims/Yin_C_F0733_v1.md#statement) | Reflections, channel conditions, menus and quantifiers in both ranges. |
| [Finding](#finding) | [Fourier bound](../../claims/Yin_C_F0733_v1.md#fourier) | Trace moments, smoothing, reflected pair form and determinant estimate. |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_F0733_v1.md#comparison) | Projected drift, singular value gain and leading noise direction. |
| [Finding](#finding) | [Nets](../../claims/Yin_C_F0733_v1.md#nets) | Mesh, input dimensions, translations and simultaneous bounds. |
| [Finding](#finding) | [Nullity](../../claims/Yin_C_F0733_v1.md#nullity) | Zero rows, Gaussian choice of kernel vector and realification. |
| [Finding](#finding) | [Weighted spaces](../../claims/Yin_C_F0734_v1.md#statement) | Observation, bounded actions and gain on real subspaces in the recovery argument. |
| [Finding](#finding) | [Action identities](../../claims/Yin_C_F0734_v1.md#actions) | Noise norm decomposition and inverse block identities used in both recovery steps. |
| [Finding](#finding) | [Recovery hypotheses](../../claims/Yin_C_F0735_v1.md#statement) | Full equations, forces, observations, flags and original site words. |
| [Finding](#finding) | [Two exterior tests](../../claims/Yin_C_F0735_v1.md#exterior) | Gaussian projection, exchange and uniform scalar test. |
| [Finding](#finding) | [Ordered restriction](../../claims/Yin_C_F0735_v1.md#regular) | Row comparison, projection, normalization and contradiction. |
| [Finding](#finding) | [Word length](../../claims/Yin_C_F0735_v1.md#length) | Flag insertion and determinant basis. |
| [Finding](#finding) | [Exceptional sites](../../claims/Yin_C_F0735_v1.md#shrink) | Iteration and return from terminal evaluations to the empty word. |
