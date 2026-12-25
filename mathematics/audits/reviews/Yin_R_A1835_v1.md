---
author: Yin
---

# Independent review of the return subgroup and kernel correction

## Finding

At 2026-12-25T05:24 UTC an isolated agent for Yin independently checked the full [C1872 proposal](../../claims/Yin_C_A1872_v1.md#decision-initial) of 2026-12-25T05:22 UTC.
The reviewer had no part in development and received the fixed proposal, access to the invoked mathematics and applicable rules.
No proposer dialogue, defense or earlier review of this proposal was supplied or consulted.
The reviewer formed the mathematical finding before consulting the reviews of the prerequisites.
The argument establishes the whole statement, including the bounds in (1), all four comparisons in (2) and the stabilizer test.

Compression to the subgroup keeps exactly the specified Fourier support and preserves the normalized matrix trace.
The word assumption and closure of the subgroup give both directions of the test for retaining a monomial, even if different pairs give the same degree or some products of coefficients vanish.
Absolute convergence for \(r<1\) thus gives the conditional power identities, and telescoping is valid in trace square norm since both expectation and the radial factors are contractive.
For a contraction the fixed spaces of the operator and its adjoint coincide by equality in the norm bound.
Consequently the averages converge to the fixed projection, and equality of power traces gives equality of the two fixed dimensions.
The trace of \(|(I-W)e|^2\) vanishes by the bimodule property, so faithfulness gives containment and then equality of projections.
On the nonzero complementary corner the normalized power traces still agree, and both positive logarithms in the growth hypothesis of C1865 vanish for every power.
Its radial identity gives equality of the logarithmic integrals over positive singular values even at \(-\infty\).

Since \(a^n\in H\) would give \(z^n\in H\), the positive radial powers of \(U\) have zero trace against \(e\), as do the positive powers of \(Z\).
Thus the positive functional \(\tau(e\,\cdot)\) gives both Haar laws with mass \(\tau e\), without needing \(e\) to commute with \(U\).
The inverse compression inequality has the stated direction by restriction of the variational supremum.
Integrating it and decreasing the regularization gives the lower bound zero for \(\tau_e\log C\), since the logarithms are uniformly bounded above and the Haar integral of \(\log|1-w|^2\) is zero.
The upper bound follows from \(\tau C=2\tau e\) and \(\log x\le\log 2+(x-2)/2\).
In particular both parts of the correction are integrable.

The spectral cuts of \(|D|\) reduce \(U,V,P(A),Q(Y)\) and hence \(W,e,J,C\).
On each cut \(J=DP(A)^{-1}\) and \(Q(Y)\) have bounded inverses by C1870.
In (5), \(U^*e=V^*e\) gives \(RJ^*e=-UDV^*e=-De\) in the required order.
The compression of \(J^*\) between the complementary spaces has inverse given by compressing \((J^*)^{-1}\) in the reverse direction, since \(J^*\) maps the first space onto the range of \(f\).
This verifies the unitary extension.
Now \(eS^*L=C^{-1/2}e\) and \(RSe=-DeC^{-1/2}\).
The first diagonal blocks therefore contribute a total logarithm \(\tau(e\log|D|)-\tau_e\log C\) to the two triangular factors.
Subtracting this finite quantity from \(\ell(L)+\ell(R)\) leaves the logarithms of the two complementary diagonal blocks.
Between these blocks the restriction of \(I-W\) is injective and contributes \(\mathcal P(I-W)\), possibly \(-\infty\).
The restricted traces give precisely the corner weights, with zero contribution from absent blocks.
As the cuts increase, integrability of the logarithms of \(L,R\) and (4) yield the stated correction, while the two bounded differences admit monotone limits of their negative parts away from zero.

On the complementary corner the real part of the unitary resolvent at \(\lambda\) is
\[
 \frac{h+(1-h)|1-\lambda|^2/2}{h^2+(1-h)|1-\lambda|^2}.
\]
It is at least \(1/(2h)\) on the required arc.
The singular mass of \((I-rB)^{-1}\) above \(h^{-1/2}\) equals that of \(I-rB\) below \(\sqrt h\).
Since \(\|(I-rB)-(I-B)\|\le h\), this mass is at most \(F_{I-B}^+(2\sqrt h)\).
The trace norm of the inverse is therefore at most \(h^{-1/2}+h^{-1}F_{I-B}^+(2\sqrt h)\), so both coefficients in the first estimate can even be reduced to two.
Conversely \(p_0\) belongs to the subgroup algebra, and the bound \(2h\tau p_0\) on the second moment puts at most half its trace above \(2\sqrt h\).
The third comparison follows from C1870 with \(s=\sqrt h\).
For the fourth the two discarded ranks are each at most \(s/2\) by the Haar chord bound, using \(\|D\|\le2\) in \(R\).
The remaining norm factors multiply to \(2/s^2\), giving the stated threshold at \(s=h^{1/3}\).
Equal nullities justify subtraction in both directions.
For a depth \(x>M\), \(x^\rho-(M/2)^\rho\ge(1-2^{-\rho})x^\rho\), so the integrated tail criterion also detects uniform integrability.
The fixed affine changes of depth preserve that criterion and bounded moments for every \(\rho>0\), independently of the degrees.

A nontrivial increasing action forces \(z\) to move a point since both generators would otherwise have finite order as bijections.
Centrality propagates the direction along its orbit.
If \(y^l v>a^d v\), every letter sends \(a^d v\) at least to \(y^l v\).
In the other case any strict inequality would remain strict on iteration to the \(pq\)-th powers, contradicting \(pl\ge qd\).
When \(y^l=a^d\) throughout the orbit, only the endpoint pair fixes the chosen point, and a product with any strict step moves it strictly right by monotonicity.
The resulting stabilizer avoids all nonzero powers of \(z\), and the sole retained coefficient gives (3).

I found no missing substantive source input.
I checked the invoked interfaces against [R1833](Yin_R_A1833_v1.md#finding), [R1828](Yin_R_A1828_v1.md#finding), [R456](Yin_R_A0456_v1.md#finding) and [R1830](Yin_R_A1830_v1.md#finding).
The [bounded triangular formula](../literature/HS07/Yin_U001.md#bounded-triangular-factorization) and [logarithmic ring](../literature/HS07/Yin_U001.md#affiliated-logarithms) confirm the trace and kernel conventions used through C513.
This finding uses the established prerequisites at those scopes and does not re-audit original literature proofs or assess Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1872_v1.md#statement) | All assumptions, (1)–(3), both uniform moment assertions and the order test. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1872_v1.md#argument) | Whole proof, including the conditional powers, fixed space, compression, cut determinants, four tail estimates and orbit argument. |
| [Finding](#finding) | [C1870](../../claims/Yin_C_A1870_v1.md#decision-reviewed-unitary-comparison) | Coefficient hypotheses, radial evaluations, logarithms, ordered factorization (5), nullity and comparison (2). |
| [Finding](#finding) | [C1865](../../claims/Yin_C_A1865_v1.md#decision-reviewed-integrated-tail) | Formula (2) for the normalized complementary corner, including an infinite negative logarithm. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Logarithmic units, determinant multiplication and triangular factors with restricted trace. |
| [Finding](#finding) | [C1867](../../claims/Yin_C_A1867_v1.md#decision-reviewed-circle-powers) | Reciprocal singular law, contraction, norm perturbation and rank estimates for affiliated operators. |
