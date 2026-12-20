---
author: Yin
---

# The trace pairing and the least cost of a tracial similarity

## Finding

At 2026-12-20T04:41 UTC an isolated agent for Yin independently checked the full statement and argument of [C863 v1](../../claims/Yin_C_A0863_v1.md#statement) as registered at [2026-12-20T04:38 UTC](../../claims/Yin_C_A0863_v1.md#decision-initial).
The agent took no part in proof development and first read the fixed claim, then the cited inputs and the scope of [A0009](../../tasks/Yin_T_A0009_v1.md#contract).
No earlier verdict, development discussion or author defense was supplied or consulted.
The argument establishes (1), attainment, the classification of minimizers, (2), and both permanence assertions with the stated quantifiers.
This finding concerns the similarity criterion only.
It leaves the spectral constructions and completion criteria of A0009 open.

### The two bounds and the right action

For an admissible similarity the two vectors in the tracial representation have norms \(\|S^{-1}\|_2,\|S\|_2\), and the right action of the opposite algebra has the required multiplication order.
The product giving \(\phi(a)\) belongs to \(L^1\), so any nonintegrable image precludes such a similarity.
For finite functional norm \(C\), evaluation at the unit gives \(C\ge1\).
The estimate on elementary tensors by the product of the factor norms gives density in the maximal completion.
The positive block test gives the lower bound \(C(\sqrt\lambda-\sqrt\delta)^2\) for the value on that block.
Real Hahn–Banach preserves the norm \(2C\) and its value at the identity, hence positivity.
In the resulting representation \(e_{12}^*e_{12}=e_{22}\) gives the second squared norm \(C\), and the product \(e_{11}(xe_{11})e_{12}=xe_{12}\) recovers \(\ell(x)\) with the stated inner product convention.

The span used for compression reduces both actions after closure, by commutation, adjoint closure and norm density.
For a first vector \(\pi(d)^*\eta f\) the functional in \(b\) has density \(f^*\phi(d)\).
An error of size \(\delta\) in the first vector changes its functional by at most \(\delta\|\xi\|\) in norm.
Consequently the compressed vector functional of \(\xi\) belongs to the closed predual even for an initially singular right action.
Its positive density has trace at most \(C\).
Testing (3) at the unit with \(b=(G+\epsilon I)^{-1}\) gives \(0<\tau(b)\le C\) since \(Gb^2\le b\).
Any kernel of positive trace would violate this uniform bound as \(\epsilon\downarrow0\), and monotone convergence gives \(\tau G^{-1}\le C\).

### Unbounded images

In (4) the only right multiplier involving the image is the bounded \(\phi(a)p\).
Associativity in the affiliated algebra identifies \(\phi(d)(\phi(a)p)\) with \(\phi(da)p\), and each side is integrable.
Thus testing against the dense span suffices without extending the right action to unbounded operators.
The bounded Gram identity gives the order test against \(bb^*\) and the separate adjoint test against \(b\), with the cutoff for \(\phi(a^*)\) on the left.
They determine the respective \(L^1\) order and equality.
The cutoffs converge in measure in the original tracial algebra.
In the cone argument, taking the two discarded traces to sum to less than the trace of the bounded negative spectral interval ensures a nonzero common subspace in both domains.
This justifies passage to (5) without a uniform bound on the images.
Congruence by \(G^{-1/2}\) gives a bounded contractive image and the correct involution, so the extension exists.
The reverse implication follows by the inverse congruence.
Now \(C\le c\le\sqrt{\tau G\,\tau G^{-1}}\le C\) forces both traces to equal \(C\).

### Stability and limits

Compression to the kernel of \(K\) would annihilate both positive summands, so \(K\) is invertible in the affiliated algebra.
The congruences \(I\pm D\) have zero kernels.
Even if the spectrum reaches the endpoints, measurable functional calculus gives
\[
  \tfrac12\big((I+D)^{-1}+(I-D)^{-1}\big)=(I-D^2)^{-1}\ge I .
\]
This verifies the two order bounds and integrability without commuting \(D\) with \(K\).
The metric conditions are linear in the metric, and inversion carries them to the dual homomorphism by taking the adjoint of the conjugated image of \(a^*\).
Thus both means are feasible, the two costs coincide by polar decomposition, and \(\tau L\ge c^2/t\).
The factorization through \(K^{1/2}DK^{1/2}\) uses \(\|DK^{1/2}\|_2^2=\tau(K-L)\), giving (2) also for the inverse pair by duality.
At \(t=c\) this forces uniqueness after balancing.
The polar unitary and positive scaling account for precisely the remaining freedom, and at cost one the two square roots \(G^{1/2},G^{-1/2}\) agree in \(L^2\).

A normal trace-preserving inclusion preserves spectral tails and the integrals by truncation.
Restriction of commuting representations can only decrease the enlarged maximal norm on old tensors, so the dual supremum gives the cost inequality opposite to that from carrying over similarities.
Uniqueness then identifies the normalized metrics.
For the common-unit directed union, restriction to the inherited completions makes \(c_j\) increasing.
If its supremum \(m\) is finite, (2) on each earlier algebra bounds both trace norm diameters on the tail by \(2\sqrt{m^2-c_j^2}\), tending to zero.
Both limits have trace \(m\), their products in both orders are the identity in measure, and (5) passes to each fixed element on its tail.
This gives \(c\le m\) and the asserted convergence by uniqueness.
The case \(m=\infty\) follows from \(m\le c\).

### Source scope

I checked [AP18, Lemma 7.4.3, Remark 7.4.4 and Theorem 7.4.5](../../literature/pdf/AP18.pdf#page=119) on printed pages 113–115 in the local PDF.
The faithful normal tracial state permits the standard representation used there, independently of the right action in (3).
I accept the tracial products, cyclicity, positive isometric predual identification and completeness at this scope.
I used [C859's conventions](../../claims/Yin_C_A0859_v1.md#conventions-and-scope) for the two-factor norm estimate and spectral tails, and checked the [support inverse convention](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns) by polar decomposition.
The [FK86 source unit](../literature/FK86/Yin_U001.md#measure-topology-interface) covers all affiliated operators for a finite trace and gives the needed joint continuity of multiplication and continuity of adjoints, including for nets.
I relied on that recorded inspection of §§1.2, 1.4–1.5 and did not re-audit the original source proofs.
The coefficient realization through positive extension and the GNS construction is proved locally.
Separate bibliographic attribution for this standard construction and any priority questions are outside this finding.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0863_v1.md#statement) | All unital complex homomorphisms in the stated tracial setting, both infinite cases, exact dual norm, normalized minimizer, stability, inclusions and directed unions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0863_v1.md#argument) | Whole argument from the tracial coefficient through the two means and the two trace norm limits, including singular actions, affiliated cutoffs and the cited inputs at their uses. |
| [Finding](#finding) | [AP18](../../literature/pdf/AP18.pdf#page=119) | Lemma 7.4.3 through Theorem 7.4.5 on tracial integration and the predual. |
| [Finding](#finding) | [FK86](../literature/FK86/Yin_U001.md#measure-topology-interface) | Finite trace and the topological star algebra of measurable operators. |
| [Finding](#finding) | [C859](../../claims/Yin_C_A0859_v1.md#conventions-and-scope) | Conventions, trace norm bound, cyclicity and passage from trace norm to measure. |
