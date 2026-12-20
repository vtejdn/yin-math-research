---
author: Yin
---

# Singular tails and the largest central summand of innerness

## Finding

At 2026-12-20T09:28 UTC I independently reviewed the full statement and argument of [C915 v1 as registered at 2026-12-20T09:24 UTC](../../claims/Yin_C_A0915_v1.md#decision-initial).
I was a separate review agent for Yin with no part in developing the proof.
For this initial review I received the fixed claim, its mathematical inputs, applicable rules and human requirements, with [A0009](../../tasks/Yin_T_A0009_v1.md#contract), [A0004](../../tasks/Yin_T_A0004_v2.md#contract) and [A0005](../../tasks/Yin_T_A0005_v1.md#contract) for scope.
I formed my findings from the arguments before consulting reviews of the earlier similarity results.
I received no proposer discussion, defense or earlier review of C915.

I find (1)–(5) valid, including the exact mass in (2), recovery for every indicated sequence and the supremum over all matrix sizes.
The result concerns derivations with the stated star and generation assumptions.
It gives no integrality conclusion for group matrices, and this review makes no Task completion judgment.

### Innerness on a cut

For a nonzero central projection \(e\), the map \(e\pi\) is unital into \(eM\) and \(e\partial\) is a derivation between two copies of that representation.
Normalizing by \(\tau(e)\) preserves the measure topology on this summand.
I checked [C914 (5)](../../claims/Yin_C_A0914_v1.md#a-norm-test-for-derivations) directly in its [triangular argument](../../claims/Yin_C_A0914_v1.md#splitting-an-upper-triangular-representation).
The norm test there suffices independently of the cocycle estimates at varying scales.

In fact the derivative at the identity vanishes by the product rule.
The continuous triangular homomorphism therefore meets the norm case of [C896](../../claims/Yin_C_A0896_v1.md#two-completions) with target \(M_2(eM)\).
Its continuous extension keeps both diagonal entries and the zero lower corner by density.
For a unitary \(u\) of \(A\), write \(v=e\pi(u)\) and let \(b(u)\) be the extended upper entry.
The squared modulus of the similarity is a positive affiliated unit invariant under congruence by these triangular images.
Its first diagonal entry \(h_0\) has zero kernel since the similarity is injective on the first column in the affiliated algebra.
Writing \(k\) for its upper entry, invariance gives \(v^*h_0v=h_0\) and \(h_0 b(u)+kv=vk\).
Hence \(h_0^{-1}k\) implements all the upper entries with the sign in (1).
The unitary span is taken in \(A\) after extension, so restriction works even if the unitaries of \(D\) do not span \(D\).
Taking adjoints at \(x^*\) gives the same formula with \(-T^*\), justifying the skew part.

Conversely, an implementer gives \(N_{e\partial(x)}(2s)\le 2N_T(s)\) for contractions, using the original trace.
Thus \(\alpha\le 1-\tau(e)\), including the trivial cut.
This proves (6) and the upper bound in (2) for the eventual \(z\).

### The two high spectral contributions

The [C766 cuts](../../claims/Yin_C_A0766_v1.md#families-of-affiliated-matrices) apply pointwise.
An operator of norm at most \(s\) plus an error of rank at most \(r\) has strict tail at \(s\) at most \(r\).
Indeed the spectral space on each bounded subinterval of \((s,\infty)\) intersects the kernel of the error trivially, so its trace is bounded by the initial support trace of the error.
Increasing the upper endpoint removes the boundedness restriction.
Cutting the first summand by its own spectral projection thus permits a rank perturbation at the same threshold.
Bounded factors on either side multiply the norm bound by at most their norms and cannot increase the error rank.
These arguments also apply to rectangular products with summed traces at fixed sizes.

Choose \(x_j\) to approximate \(\beta(j)\) within \(1/j\), so \(\tau(F_j)\to\alpha\).
Fix \(x,s,R\) as in the proof.
The high part \(Y-Z\) has rank \(\kappa\) and \(T_j+Y=2\partial((x_j+x)/2)\), giving (8).
Since \(T_j\) is self-adjoint, \(F_j\) reduces it even when its high spectrum has both signs.
On this corner the inverse of the unperturbed block has norm at most \(1/j\).
The perturbation after factoring has norm at most \(R/j\), giving \(\|D_j^{-1}\|\le 1/(j-R)\) for \(j>R\).
The triangular elimination cancels the lower left block by \(D_jD_j^{-1}=F_j\) and the upper right by the adjoint identity.
Its multiplier has norm at most \(1+R/(j-R)\) and the correction in \(A_j\) has norm at most \(R^2/(j-R)\).

For sufficiently large \(j\) the two multipliers carry the bounded part at \(s\) to one of norm at most \(4s\).
The entire \(D_j\) corner contributes to the strict tail since \(j-R>4s\).
With the original trace this gives
\[
 N_{A_j}(4s)\le\beta(s/2)+\kappa-\tau(F_j).
\]
Separately, \(j>s\) gives \(N_{E_jT_jE_j}(s)=N_{T_j}(s)-\tau(F_j)\).
Subtracting this low block from \(A_j\) and restoring the correction of norm less than \(s\) uses thresholds \(4s+s+s\).
This accounts for both copies of \(-\tau(F_j)\) without assuming independence or disjointness of the remaining errors.
The same estimates with the empty block omitted include \(F_j=0\) or \(E_j=0\).

For the bounded sequence \(E_j Z E_j\), continuous functions increasing to the strict indicator from below give the required upper bound on the limit tail, including an atom at \(6s\).
Only bounded sequences enter the quotient.
By the [constant inclusion of C873](../../claims/Yin_C_A0873_v1.md#from-finite-lists-to-the-group), trace preservation and faithfulness identify increasing projection suprema, so spectral truncations of constants give the normal inclusion extended in measure.
In particular \(E(Y-Z)E\) costs at most another \(\kappa\) in rank.
The resulting bound is \(\beta(s/2)+\beta(s)-2\alpha+2\kappa\).
Taking \(R\to\infty\) for each fixed \(x,s\) proves (7) with a right side independent of \(x\).
There is no uniform truncation assumption on the derivatives.

### The reverse bound and maximality

The real and imaginary parts of a contraction are self-adjoint contractions in \(D\).
Thus the sum estimate extends the bound in measure to the full ball.
For fixed \(a,b\), expansion of \(E\partial(axb)E\) isolates \(E\pi(a)\partial(x)\pi(b)E\).
The left side uses a fixed rescaling by \(\|a\|\|b\|\) when both are nonzero.
The remaining terms use only fixed derivatives and uniformly bounded factors.
For a finite block row \(W\) this controls every entry of \(W^*\partial(x)W\) since \(a_i^*\in D\).
Multiplication by the fixed affiliated inverse on the support and its adjoint preserves boundedness in measure by truncating all factors and adding discarded ranks.
The resulting compression is exactly by \(P_0=WW^\dagger\).
No uniform estimate for the inverses as the list grows is needed.
For \(X=\partial(x)\) the difference \((P-P_0)XP+P_0X(P-P_0)\) has rank at most \(2\tau_\omega(P-P_0)\).
Normality allows one list to make this arbitrarily small for all \(x\).

Unitality gives \(P\ge E\).
The span defining \(P\) is invariant under \(\pi(D)\) and its adjoints, and normality of the constant inclusion carries generation to the constant algebra.
Consequently \(P\) commutes with the polar factors and the spectral cuts of each constant derivative.
This is where generation of all of \(M\) matters.
For \(q=1_{(s,\infty)}(|X|)\), \(s>0\), the compressed tail projection is \(Pq\), and its trace equals \(\tau(hq)\) by bimodularity.
The same bimodularity makes \(h\) central.
For \(z\) its support and \(0<d\le1\),
\[
 \tau(zq)\le d^{-1}\tau(hq)+\tau(1_{(0,d)}(h)).
\]
First taking the supremum over contractions and sending \(s\) to infinity, then decreasing \(d\) to zero, yields boundedness in measure on \(z\).
Scaling the ball down to each fixed threshold gives continuity.
Since \(0\le h\le z\), this supplies the reverse bound
\(\tau(z)\ge\tau_\omega(P)\ge 1-\alpha\).
Joining another continuity cut with \(z\) preserves innerness by using the second implementer only on the disjoint remainder.
Equation (6) and faithfulness force that remainder to vanish.
This includes \(\alpha=0,1\), and monotonicity forces every \(\beta(s)=1\) when the factor is in the noninner case.

### Recovery, amplifications and sources

For any high projections \(q_j\) in (3),
\[
 \|q_j-(I-z)\|_2^2=\tau(I-z)-\tau(q_j)+2\tau(zq_j)\to0.
\]
Only the assumed trace limit and the uniform implementer bound were used.
Approximating the supremum within \(1/j\) works at any prescribed thresholds tending to infinity.
After scaling, \(q_j\) lies above each fixed \(R\) once \(\sqrt{s_j}>R\).
On \(I-z\) the squared resolvent norm in (4) is therefore bounded by the missing mass plus \((1+R^2)^{-2}\).
On \(z\) continuity makes the tail at any fixed \(\delta>0\) vanish, while below that threshold the difference from the identity is at most \(\delta^2\).
These estimates prove both limits in (4).

The amplified representation is contractive by the star identity and order.
The normalized trace gives \(I_k\otimes T\) exactly the scalar tails of \(T\), so the upper estimate on the inner cut is uniform in \(k\).
Size one furnishes the lower estimate, and scalar diagonal repetitions work even at each fixed size.
The integrand in (5) is at least \(C^2/(1+C^2)\) above \(Cs\) and at most \(C^{-2}\) below or at \(s/C\).
Taking the suprema before sending \(s\) and then \(C\) to infinity proves the asserted equality for all test families.

I found no unresolved source dependency in these uses.
I checked the bounded quotient, limit trace and tracial von Neumann algebra in [AP18, §5.4 and Proposition 5.4.1](../../literature/pdf/AP18.pdf#page=81) and the positive bimodular, trace-preserving expectation in [Definition 9.1.1 and Theorem 9.1.2](../../literature/pdf/AP18.pdf#page=145) for the unital constant subalgebra.
I used [FK86, §§1.2 and 1.4–1.5](../literature/FK86/Yin_U001.md#measure-topology-interface) for finite-trace affiliation, completeness and continuous algebra operations.
I checked the norm extension and the application of [C894](../../claims/Yin_C_A0894_v1.md#unitarization) to the entire unitary image in [C896](../../claims/Yin_C_A0896_v1.md#recovering-the-involution).
That image is bounded in measure by continuity and scaling, including in the normalized two by two corner.
I used [R853](Yin_R_A0853_v1.md#finding) and [R851](Yin_R_A0851_v1.md#finding) for unchanged coverage of the similarity theorem and its stationary and directed union arguments.
I did not re-audit the original external proofs or assess the other conclusions of C914.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0915_v1.md#statement) | Full hypotheses and conclusions (1)–(5), maximality, factor alternative, every near maximizer, all square sizes and normalized resolvent tests. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0915_v1.md#argument) | Whole argument and named inputs at use, including C914 (5), both high block contributions, strict thresholds, bounded ultrapower passage, finite spans, central descent and both bounds in (2). |
