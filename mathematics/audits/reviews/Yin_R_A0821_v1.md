---
author: Yin
---

# Independent review of deterministic sampling of the common spectral metric

## Finding

At 2026-12-20T04:57 UTC I independently checked the full [statement](../../claims/Yin_C_A0865_v1.md#statement) and [argument](../../claims/Yin_C_A0865_v1.md#argument) in the working revision registered [at 04:54 UTC on 20 December 2026](../../claims/Yin_C_A0865_v1.md#decision-initial).
I was a separate review agent for Yin with no role in developing the proof.
For this initial review I received the fixed candidate, the applicable rules and the human scope, with access to the named mathematical inputs and the [Task](../../tasks/Yin_T_A0009_v1.md#flexible-milestones) for context.
I read the candidate before checking the dependencies at their uses and received no prior finding on it, development discussion or defense.

**Mathematical finding.**
The argument establishes (1)–(4) with the stated sharpness.
The sampling and sublevel conclusions include infinite common cost.
The trace norm convergence requires finite cost on the chosen subspace, and the sum estimate separately assumes \(G-G^{-1}\in L^2\).
This concerns the classical spectral integration test for commuting tuples only and gives no completion finding on A0009.

### Subspaces and sampling

For \(1\le d<\infty\) as in [C862](../../claims/Yin_C_A0862_v1.md#a-single-direction), changing a basis in \(L\) preserves the entire feasible set in both directions.
Indeed the conjugated basis tuple still commutes, and bounded normality makes its linear span consist of normal operators.
This also gives the single-direction upper bound, even for dependent original coordinates.
The empty basis and the zero combination have cost one and identity metric.

In the normal realization the joint spectral projections act on the ambient tracial Hilbert space.
The right multiplications commute with each other because their symbols commute, and they commute with the left multiplications.
The kernel of the difference for \(N_c\) uses the complex bilinear functional \(c\cdot(z-w)\).
By [C860](../../claims/Yin_C_A0860_v1.md#consequences-at-all-matrix-levels), applicable to a bounded normal operator with its ordinary resolution, each affiliated kernel vector commutes with every spectral projection.
Taking adjoints gives the same commutations for its adjoint, so its bounded polar truncations lie in the commutant.
The same truncations work for the common kernel and converge in \(L^2\).
Thus the two closed kernels are exactly the ranges of the indicated orthogonal projections.
For each vector the squared norm of the difference projection is the mass of the off-diagonal part where \(c\cdot(z-w)=0\).
Every off-diagonal pair selects one proper hyperplane.
Counting with multiplicity proves (5), and pointwise eventual avoidance against each pair gives (6) by domination by one for the finite vector measure.
This step requires neither separability of the ambient algebra nor a single index beyond which all hyperplanes are avoided.

If the lower limit is finite, a subsequence realizing it with finite costs exists and spans the whole coefficient space, since otherwise its span is visited infinitely often.
The [bounded orbit argument](../../claims/Yin_C_A0862_v1.md#passing-to-an-auxiliary-normal-tuple) needs only a basis from this subsequence.
The finitely many commuting groups each have a bounded orbit and their product has a bounded orbit by the triangle inequality.
The fixed point gives a single \(P\) for the tuple and for every sampled combination, even before any common integrability is known.
For fixed \(m\), (6) applies to both bounded truncations.
Polynomial approximation on the common bounded interval gives \(L^2\) convergence of their projected square roots, so the two-factor product converges in \(L^1\) and its norm converges.
By [C864 (2)](../../claims/Yin_C_A0864_v1.md#the-cost-from-any-auxiliary-normal-realization) the limiting truncated fidelity is bounded by the subsequential cost limit for every \(m\).
Its supremum is the full cost, with no exchange of limits.
An infinite lower limit already forces infinite full cost by the upper bound.
A basis isomorphism transfers the argument to each nonzero \(L\).

When \(v_L<\infty\), both positive similarities conjugate the same single-coordinate resolution to orthogonal projections by [C864](../../claims/Yin_C_A0864_v1.md#common-similarities-and-mixed-words).
Thus [C863 (2)](../../claims/Yin_C_A0863_v1.md#attainment-and-stability) applies with \(h_1=v_L,\ h_2=c(\phi)=v(X_c)\).
Its bound tends to zero for both signs in (3).
If a sublevel in an \(l\)-dimensional \(L\) with \(v_L>r\) has no finite proper-subspace cover, the successive forbidden spans are each proper and finite in number at every stage.
Choosing outside them makes every selection of up to \(l\) entries independent, contradicting (2) for the resulting sequence.
Intersecting with the finitely many covering subspaces strictly reduces dimension, giving a finite union by induction, including the empty set for \(r<1\).
A hyperplane on the polynomial curve cuts out at most \(d-1\) distinct parameters, including zero such parameters for \(d=1\).

### Simultaneous losses

For \(P=G^{1/2}\), the two terms in [C864 (4)](../../claims/Yin_C_A0864_v1.md#reduction-to-a-positive-variable-in-the-commutant) equal \(v\) at the identity.
Differentiating along bounded self-adjoint commutant directions is valid by norm differentiability paired with \(L^1\) weights.
This gives orthogonality of \(Z\) to the common commutant and hence \(\Phi Z=0\) in \(L^2\).

The polar comparison with \(S=G_c^{1/2}\) in that same reduction puts \(H=|SP^{-1}|^2\) in the affiliated directional commutant.
The objective there has value \(v(X_c)\) since discarding the polar unitary preserves both norms.
The contraction \(T=(I-H)(I+H)^{-1}\) takes neither endpoint on a nonzero spectral projection, even when \(H\) or its inverse is unbounded.
In the scalar spectral integrals for \(q\), the two affine parts \(I\mp2T\) are bounded and the full two integrals are finite.
Consequently the two positive remainders in (7) are separately finite and the signs give precisely \(\tau(ZT)\) in the loss.

The squared \(L^2\) norms of \(A^{1/2}G^{1/2}\) and \(G^{-1/2}B^{1/2}\) are those remainders.
Their product cancels the middle factors in the affiliated algebra and equals the positive function \(T^2(I-T^2)^{-1/2}\).
Trace Hölder and the arithmetic-geometric mean therefore bound the sum below by \(2\|T\|_2^2\) without commuting \(G\) past \(T\).
Since \(\Phi_c T=T\), the linear term is at most \(u\|T\|_2\) for \(u=\|(\Phi_c-\Phi)Z\|_2\).
The maximum of \(us-2s^2\) for \(s\ge0\) is \(u^2/8\).
Equation (5) now applies to the single vector \(Z\) for the entire list.
Every loss is nonnegative, so the finite bounds on the curve pass to the supremum of all finite subsums.

Each rank-one idempotent in the example has ordinary trace norm \(\cosh a\), hence normalized trace norm \(\cosh(a)/2\).
The two singletons attain the variation by [C859](../../claims/Yin_C_A0859_v1.md#idempotents-of-finite-variation), and [C860 (3)](../../claims/Yin_C_A0860_v1.md#two-tests-on-the-regularized-inverse) identifies it with the first-coordinate minimum.
The zero coordinate imposes no restriction and \(\tau G=\tau G^{-1}=\cosh a\), verifying the chosen normalized optimizer.
For the one nonzero coefficient vector giving the zero operator, \(b=1\) and \(Z^2=4\sinh^2(a)I\).
The ratio is \(1/(4(\cosh a+1))\), tending to \(1/8\) through \(a>0\).

### Source coverage

I found no unresolved source dependency at these uses.
I checked [Anantharaman and Popa, Theorem 9.1.2 and Remark 9.1.3, printed p. 140](../../literature/pdf/AP18.pdf#page=146), including the projection identification in the proof.
The two commutants are unital von Neumann subalgebras of the stated tracial algebra.
I also checked [Lemma 7.4.3 through Theorem 7.4.5](../../literature/pdf/AP18.pdf#page=119) for the product, trace and dual pairing used in the estimates.
I accept these inputs at this scope.
I checked the relevant arguments of the fixed Claims and used the existing source checks on [finite-trace products in measure](../literature/FK86/Yin_U001.md#measure-topology-interface), [the cone and its separability convention](../literature/BHL21/Yin_U001.md#separability-in-the-applications) and [the one-pair fidelity formula](../literature/FJR16/Yin_U001.md#fjr16-u001).
The orbit construction here takes place inside the finitely generated tracial algebra, and C864 uses the fidelity formula for a single pair of bounded weights at each truncation.
This review does not re-audit the complete original external proofs or unrelated conclusions of the input Claims.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0865_v1.md#statement) | All four assertions for commuting bounded tuples, arbitrary subspaces, finite thresholds, infinite limits, both metrics, multiplicity and sharpness. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0865_v1.md#argument) | Whole proof including the common auxiliary realization, projections, limit order, stability, subspace induction, affiliated remainders and normalized example. |
| [Finding](#finding) | [C864](../../claims/Yin_C_A0864_v1.md#decision-reviewed-family-integration) | Common admissibility by involutions, the fidelity limit and the positive-variable objective with both pairings. |
| [Finding](#finding) | [C863](../../claims/Yin_C_A0863_v1.md#decision-reviewed-trace-duality) | Stability for two normalized feasible metrics and their inverses in a single representation. |
| [Finding](#finding) | [C862](../../claims/Yin_C_A0862_v1.md#decision-reviewed-common-direction) | Basis construction from finite directional costs, joint spectral variables and upper bound. |
| [Finding](#finding) | [C860](../../claims/Yin_C_A0860_v1.md#decision-reviewed-resolvent-variation) | Affiliated commutation, unique resolution and single-operator cost. |
| [Finding](#finding) | [C859](../../claims/Yin_C_A0859_v1.md#decision-reviewed-minimal-metric) | Variation and normalized optimizer of the two-idempotent resolution. |
| [Finding](#finding) | [AP18](../../literature/pdf/AP18.pdf#page=146) | Theorem 9.1.2 and the orthogonal projection identification on the tracial Hilbert space. |
