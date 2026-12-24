---
author: Yin
---
# Independent review of invariant lower probabilities and inverse moments for integral columns

## Finding

At 2026-12-24T12:37 UTC I found the full statement and argument of [C1655 v1 through its initial decision](../../claims/Yin_C_A1655_v1.md#decision-initial) correct, including the free group example.
I reviewed the proposal as a separate agent outside proof development, first reading the fixed submission and then its four cited inputs at the uses below.
I received no development discussion, author defense or prior verdict on this submission.

### From ordinary to stationary comparison

The [principal determinant tests](../../claims/Yin_C_A1651_v1.md#couplings) give exactly the infimum in (1) on setting every probability equal.
Convergence of joint cylinder probabilities preserves both marginals, the translation equations and zero probability of a violation at each site.
Countability gives inclusion simultaneously, so both suprema are attained.
The path count uses \(l+1\) distinct occupied vertices and at most \(\Delta-1\) choices after the first step.
It excludes infinite components below the claimed threshold for \(\Delta\ge2\), including every \(q<1\) for degree two.
At smaller degrees even the whole graph has finite components.

For \(p_*(B)>0\) each finite block \(B[F,F]\) on a subprojection of the subcritical mask is positive definite with spectrum in \((0,1]\).
The diagonal of its negative logarithm is nonnegative, with sum at most \(-|F|\log p_*(B)\).
For the proposed transport \(h\) the identity
\[
 \sum_{i,j,g}\mathbb E h((1,i),(g,j))
   =\sum_{i,j,g}\mathbb E h((g^{-1},i),(1,j))
\]
uses right translation by \(g^{-1}\) and holds before integrability is known.
The incoming sum at each selected root equals the block average, at most \(-\log p_*(B)\), and vanishes at unselected roots.
This controls the full logarithm even for unbounded component sizes.
For a covariant test with zero expected mass off the mask, every off-mask entry vanishes almost surely by stationarity and countability.
All other tests have left side \(-\infty\), allowed in C1651 (2).
The resulting conditional product law is an independent thinning of the independent mask, with unconditional parameter \(q p_*(B)\).
Taking the supremum needs no assertion about finite clusters at criticality, and a zero factor permits the empty selection.
The [ordered coupling](../../claims/Yin_C_A1638_v1.md#statement) imposes no propagation restriction on the larger kernel.
The [conditional joining](../../claims/Yin_C_A1640_v1.md#general-kernels-and-simultaneous-sampling) over the common determinantal sample preserves both inclusions and stationarity.

### Integral columns and the inverse form

Both functions of \(A\) in (2) vanish on its kernel, so a finite relation kills a principal determinant of each.
In the absence of a finite relation the finite Gram matrices are positive definite integral matrices, hence have determinant at least one.
Scaling by \(1/M\) and \(1/(M+\lambda)\) gives the two ordinary bounds on the same bounded degree graph.
The spectral comparisons hold throughout \([0,M]\), including at zero.
This proves the equivalences and (2) for every indicated parameter.
The logarithmic estimate for \(A/M\) at the whole subcritical mask bounds the restricted trace from below by \(-\mathrm t(Y)\log M\), exactly the loss restored in (4).

Attainment and further independent thinning give the coupling at every probability asserted for (3).
The [injectivity conclusion](../../claims/Yin_C_A1643_v1.md#stationary-equality-and-the-small-singular-values) applies to \(T/\sqrt{\lambda}\) since it is bounded and covariant and its sampling kernel is \(K_\lambda\).
Inclusion restricts both the injective domain and the competitors in the [inverse form](../../claims/Yin_C_A1643_v1.md#inverse-forms).
Finiteness on all finitely supported vectors transfers on the same event.
Each term of the tensor difference contains one positive difference and otherwise positive factors, so compression to alternating tensors gives the required order without commutation.
The scaled inverse is \(\lambda Z_E\) and the complementary kernel is \(\lambda(\lambda I+A)^{-1}\), giving the same factor \(\lambda^j\) in both exterior powers.
Cancellation gives (3) for every finite coordinate set and every indicated degree.
Summing degree one at the roots uses the unnormalized restricted trace, giving \(n/\lambda\) as an upper bound.

On the free group each unoriented tree edge occurs once.
A leaf detects a nonzero coefficient in any putative nonempty finite relation.
Orthogonality forces a constant on the connected infinite tree, hence zero in \(\ell^2\).
The polar partial isometry therefore has final trace one and initial trace one, leaving kernel trace one on two input types.

### Sources and limits

The four fixed project inputs cover the non-elementary steps at the indicated locators.
I found no missing source for the deductions in this proposal.
I checked those interfaces using the accepted inputs, without re-auditing their full proofs or original literature.
This finding concerns C1655 alone and makes no Task completion assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1655_v1.md#statement) | Both lower probabilities, the degree threshold, all integral equivalences, estimates (1)–(4), inverse trace and possibility of a square summable kernel. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1655_v1.md#argument) | Entire proof including stationary limits, logarithmic transport, scaling, exterior comparison and the free group example. |
| [Finding](#finding) | [C1651](../../claims/Yin_C_A1651_v1.md#decision-reviewed-log-deficits) | Countable determinant criterion and conditional product comparison with zero parameters off the mask. |
| [Finding](#finding) | [C1638](../../claims/Yin_C_A1638_v1.md#decision-reviewed-invariant-coupling) | Monotone stationary coupling for ordered deterministic positive contractions. |
| [Finding](#finding) | [C1640](../../claims/Yin_C_A1640_v1.md#decision-reviewed-invariant-product-comparison) | Stationary joining over the intermediate configuration. |
| [Finding](#finding) | [C1643](../../claims/Yin_C_A1643_v1.md#decision-reviewed-inverse-moments) | Selected input injectivity, variational inverse, almost sure finiteness and exterior bounds at the rescaled operator. |
