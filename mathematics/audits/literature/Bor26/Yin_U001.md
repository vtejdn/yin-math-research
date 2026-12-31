---
author: Yin
---
<a id="bor26-u001"></a>
# Block coefficients and the two conclusions of Bordenave's Theorem 3

For the logarithmic estimates in [A0006 v2](../../../tasks/Yin_T_A0006_v2.md#contract) I checked the [second arXiv version of Bor26](readme.md#yin), especially pp. 3, 6–7, 10 and 19–21.
The lead in [C2538](../../../claims/Yin_C_A2538_v1.md#remaining-issue-and-search-scope) was at abstract level.
This unit does not accept either implication of Theorem 3 as a general input.

## Height and the block condition

In [Definition 1, p. 3](../../../literature/pdf/Bor26--arxiv-v2.pdf#page=3), \((\Gamma,S)\) is \((a,k)\)-indicable when \(S=S^{-1}\) is a subset of a group \(\Gamma\), \(a\in S\), \(k\) is a positive integer and some homomorphism \(\phi:\Gamma\to\mathbb Z\) satisfies \(\phi(a)=k>\phi(b)\) for every \(b\in S\setminus\{a\}\).
The definition requires no surjectivity of this particular homomorphism.

The finite matrix index in [the array convention, pp. 6–7](../../../literature/pdf/Bor26--arxiv-v2.pdf#page=6) is \(V=V_0\sqcup V_1\).
The symmetric set \(S\) is finite.
For matrices \(p_g(x)\) indexed by \(g\in S,\ x\in\Gamma\), the action on \(\ell^2(\Gamma;\mathbb C^V)\) in the display before (4) is
\[
             (P f)(x)=\sum_{g\in S}p_g(x) f(g^{-1}x).
\]
Right invariance is invariance of the joint law under \(x\mapsto xy\) for each \(y\in\Gamma\).
For this action the adjoint requirement is \(p_{g^{-1}}(g^{-1}x)=p_g(x)^*\), by exchanging the two endpoints.
The printed relation on p. 6 instead evaluates the reverse entry at \(gx\).
The examples used here have constant nonidentity coefficients and selfadjoint identity coefficients.
They satisfy both relations and are selfadjoint in the displayed action, which also agrees with the deterministic convention (4).
I take \(a\) to be the indicated positive generator in all the examples.
The case with identity in the support is explicitly discussed after the theorem.

In [Theorem 3, p. 7](../../../literature/pdf/Bor26--arxiv-v2.pdf#page=7), \(P\) is bounded by a deterministic \(K\), the inverse of the \(V_0\)-square submatrix of \(p_a(x)\) is bounded by \(1/p_*\) for a deterministic \(p_*>0\), and every \(p_g(x)\) of positive height vanishes on the **columns** \(V_1\).
The compression \(P_1\) uses the \(V_1\)-square submatrices after dropping \(a,a^{-1}\).
The principal blocks there were already zero at these two displacements.

## Interval mass and atoms

Use the sum over the root coordinates of the expected spectral measures, writing \(\mu,\mu_1\) for \(P,P_1\) respectively.
The denominator \(|V|\) in the preceding probability convention on p. 7 is absent in both sums compared by the theorem.
The continuous part is the measure after subtracting all point masses, with no restriction to absolute continuity.
A measure is \(\gamma\)-log Hölder in the convention of [p. 7](../../../literature/pdf/Bor26--arxiv-v2.pdf#page=7) for \(\gamma>0\) when some constants \(c_0,c_1>0\) give
\[
          \mu(I)\le c_0(\log(c_1/|I|))_+^{-\gamma}
\]
on real intervals \(I\) of positive length, with a zero positive part giving no upper constraint.
The small positive lengths suffice for a finite measure.

The first assertion compares \(\mu(\{\lambda\})\le\mu_1(\{\lambda\})\) for every real \(\lambda\).
The second takes a \(\gamma_1\)-log Hölder bound for the continuous part of \(\mu_1\), \(0<\gamma_1\le1\), and asserts a \(\gamma\)-log Hölder bound for the continuous part of \(\mu\) for each \(0<\gamma<\gamma_1/(1+\gamma_1)\).
A mass bound at exponent one alone would still leave the integral of the negative logarithm undecided.

## Checks of the proof and versions

The application in [§4.2, p. 21](../../../literature/pdf/Bor26--arxiv-v2.pdf#page=21) assigns the same height modulo an integer to the two blocks at a site after a common random offset.
For the first block at \(x\) it proposes the first block at \(a^{-1}x\) as witness.
By [Definition 3, p. 19](../../../literature/pdf/Bor26--arxiv-v2.pdf#page=19) such a witness must have every other neighbor strictly below the target label.
But the block of \(p_a(x)\) on rows \(V_1\) and columns \(V_0\) need not vanish.
It can connect the same witness to the second block at \(x\), of equal label.
The condition on the opposite block in the theorem leaves this possibility open.
This issue persists for deterministic coefficients, independently of the site convention.
Separately, a bound involving the **full** measure of a larger interval for the second subsystem cannot simply be restricted to the continuous parts on both sides.
An atom in the subsystem can disappear under the coupling.
See [C2632](../../../claims/Yin_C_A2632_v1.md#statement) for the actual counterexamples to the two conclusions.
Neither is just a failure of a proposed intermediate estimate.

For comparison I also checked [the proof of Theorem 5 across pp. 19–20](../../../literature/pdf/Bor26--arxiv-v2.pdf#page=20).
The displayed lower bound on the inverse norm at the top of p. 20 has the wrong direction for the needed step.
The direct sum of invertible blocks with inverse norms bounded by \(1/p_*\) has inverse norm **at most** \(1/p_*\), by summing squared norms.
A supremum suffices for infinitely many blocks.
This corrects that line only and supplies no conclusion about the rest of Theorem 5.

On 30 December 2026 UTC I checked the [official version history](https://arxiv.org/abs/2606.03006), compared [v1, Theorem 3 on p. 7](../../../literature/pdf/Bor26--arxiv-v1.pdf#page=7) and [its §4.2 on p. 20](../../../literature/pdf/Bor26--arxiv-v1.pdf#page=20) and searched for later versions, corrections, counterexamples and subsequent uses by title, arXiv number and monotone labelling.
The earlier statement bounds the mass of a closed interval in the spectrum by the subsystem mass on that interval plus a constant divided by a logarithm of the reciprocal length.
Its block condition and proposed witness have the same issue.
The official record displayed v2 as the last revision.
I found no further correction to Theorem 3 in that search.
The later [BLT26, Proposition 6.11](../../../literature/pdf/BLT26--arxiv-v1.pdf#page=25) cites Lemma 1 and refers to Theorem 4 of Bor26, which are different statements.
I did not inspect every subsequent use, nor audit all other statements of either work.
These are local mathematical findings, without confirmation from the authors.
