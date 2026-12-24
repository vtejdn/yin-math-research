---
author: Yin
---
# Independent review of the entropy formula for an invariant order

## Finding

At 2026-12-24T10:29 UTC an isolated agent for Yin independently checked the full statement and argument of [C1631 v1](../../claims/Yin_C_A1631_v1.md#decision-initial) as submitted at 2026-12-24T10:27 UTC.
The reviewer had no part in proof development and received the fixed proposal, its mathematical inputs at the uses below and the applicable rules, without development dialogue, defenses or prior findings on the proposal.
The argument establishes (1), including equality and the stated order independence, and both bounds in (2).
No mathematical correction is required.
This review covers the claim alone.

### Patterns and the past

For \(r<1\) every finite pattern matrix has real part at least \((1-r)I/2\), and conjugating by the pattern signs gives its adjoint.
Its determinant stays real and nonzero along the interpolation from \(I/2\).
Continuity gives nonnegative weights at \(r=1\), where some patterns may disappear.
Summing over a bit inserts the corresponding identity column, proving consistency and the prescribed inclusion probabilities.
The measurable successive sampling construction gives the desired extension because uniqueness of these conditional laws makes the joint law translation invariant.

For \(r<1\) the inverse diagonal entry is the reciprocal of the observed probability ratio.
The inverse norm bound for each of the two bit choices puts both probabilities in \([(1-r)/2,(1+r)/2]\).
The past projections converge strongly, and the geometric tails for the extended inverses are uniformly bounded by \(r^{m+1}/(1-r)\) after degree \(m\).
Thus the limiting predictor exists even on pasts sampled from a competing law.
The order is measurable in \(\mathcal B\), so truncating to deterministic finite sets gives increasing information whose union generates the whole past together with \(\mathcal B\).
Projection convergence identifies the predictor under the law of \(K_r\).

### Trace and entropy

For a fixed length \(k\) the telescoped trace difference has at most \(2k\) terms, each a matrix coefficient at the added site bounded by \(\|W\|^k\).
This permits exhaustion inside the logarithm series for \(r<1\).
The [root trace and transport in C1414](../../claims/Yin_C_A1414_v1.md#diagonal-traces-of-closed-paths) apply to the jointly covariant order and operator.
At finite propagation the complex weights are absolutely summable at either end for fixed \(k\), and a closed walk with specified start is counted once at its maximum even on repeated visits.
The [clipping and polynomial approximation in C1625](../../claims/Yin_C_A1625_v1.md#removing-the-propagation-bound) preserve covariance and give uniformly bounded approximants in trace square norm.
Summable squared errors along a subsequence suffice for almost sure strong convergence on every basis vector, also for adjoints by traciality.
The coefficient bound passes the transport identity at each fixed \(k\) without needing a logarithm series for the approximants.

For \(A=I+rW\), cyclicity in the resolvent derivative gives \(\frac12\mathrm t((A^*A)^{-1}(A^*A)')=\operatorname{Re}\mathrm t(A^{-1}W)\).
The bound \(A^*A\ge(1-r)^2I\) justifies differentiation locally.
Integration recovers (3) with the constant \(-n\log2\).
Conditioning on the actual past then gives (4), including deterministic bits by continuity.

### The two limits and the singular values

With the bits fixed, \(4(\operatorname{Re}Z-Z^*Z)=I-W^*W\ge0\) gives (5) since \(r^2+2r\delta=r\).
For finite \(\ell(Z)\) the resulting lower bound is \(\ell(Z_r)\ge\ell(Z)+(n/2)\log r\).
Upper semicontinuity also handles \(\ell(Z)=-\infty\).

For the flipped bits, expanding the conditional inclusion probability gives the principal minors of \(\delta I+rK\).
On each fixed finite set the probability of any flip is at most its size times \(\delta\), uniformly given \(\mathcal B\).
Truncation increases the conditional entropy, so finite entropy continuity followed by exhaustion gives \(\limsup h_r\le h\).
The projection error has squared \(L^2(\mathrm t)\) norm \(\mathrm t((E_r-E)^2)=n\delta\), where \(E_r\) selects the flipped sample.
Polynomial approximation of the regularized logarithm on the common bounded spectral interval gives upper semicontinuity of the full logarithmic trace and hence \(-\ell(Z)\le\liminf h_r\).
Together with (1) this proves equality, which depends only on the joint law of \(K,S\).
Finiteness excludes a kernel by faithfulness, and polar decomposition gives dense range since the trace is finite.

Returning to unchanged bits gives \(\ell(Z_r)\le\ell(Z)\).
Subtracting the integrable logarithm in (5) yields the bound \(-n\log r\) at \(s=(1-r)/(2\sqrt r)\), which ranges over all positive values.
The integrand is at least \(\log2\) through the endpoint \(s\), giving the asserted linear bound.

### Sources

The cited source records support the attributions at their stated scope.
Lyons (8.3) gives the row convention whose adjoint yields the column determinant, and Mészáros §2.7 gives the independent uniform ordering convention after inversion of group indices.
The argument proves the needed finite probabilities directly and invokes no external entropy limit theorem.
The reviewer used the recorded edition and passage checks without reauditing the external proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1631_v1.md#statement) | Joint covariance, conditioning, extension, comparison, equality, order independence, injectivity, dense range and both singular value bounds. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1631_v1.md#argument) | Whole proof from finite probabilities and infinite past prediction through the two limiting laws and the spectral estimate. |
| [Finding](#finding) | [C1414](../../claims/Yin_C_A1414_v1.md#decision-reviewed-random-past) | Faithful finite root trace and transport to the largest site of a rooted closed walk. |
| [Finding](#finding) | [C1625](../../claims/Yin_C_A1625_v1.md#decision-reviewed-single-site-cost) | Uniformly bounded finite propagation approximation of a covariant operator in trace square norm. |
| [Finding](#finding) | [Lyons](../literature/Lyo03/readme.md#yin) | Fourth preprint version, (1.1) and (8.3), inclusion and pattern conventions. |
| [Finding](#finding) | [Mészáros](../literature/Mes20b/readme.md#yin) | Second preprint version, §2.7, uniform random past entropy convention. |
