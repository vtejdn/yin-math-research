---
author: Yin
---

# Weighted translations and scalar compression for every optimal realization

## Finding

At 2026-12-23T03:05 UTC, an isolated agent working for Yin independently reviewed the whole [candidate of 2026-12-23T03:02 UTC](../../claims/Yin_C_A1352_v1.md#decision-initial).
The reviewer took no part in developing the argument, first checked the fixed statement and proof, then checked the cited interfaces and the scope of the [original question](../../tasks/Yin_T_A0001_v1.md#contract).
No earlier review conclusions, development discussions or author defenses were used.

The proof establishes (1)–(6) and the subsidiary estimates with the stated hypotheses.
The example has von Neumann rank one and hence kernel dimension \(k-1\).
It obstructs direct scalar rounding and the indicated uniform commutator bound while leaving the integrality question open.

### Selection and pairing

The sphere size bound \((2d)^n\) suffices for the stated convergence test.
Self-adjointness converts the weighted column sum to the weighted row sum.
Finiteness gives \(MH_k\subseteq\operatorname{Dom}D\) by bounded extension from finite inputs and closedness of \(D\).
Both tails of \(M\) tend uniformly to zero, and the convolution tail has norm at most the square root of the tail of \(c\) divided by \(\sqrt c\).
These estimates justify compactness and continuity separately.
The square root construction preserves the column bound, annihilates \(\ker B\) and realizes the convex combination of Gram operators.
The derivative inequality uses \(0\le I-(I-A)^n\le Q\).
Positivity of the traced summands makes the constraint sets nested, so the common point works for every test and every \(\varepsilon>0\).

For the rank-one test, \(c\|DL\|_{\mathrm{HS}}^2=1\).
Equivariance identifies the total squared norm of the identity row of \(T_LZ^{1/2}\) with that of the identity columns, giving the resolvent estimate with constant \(rc\).
The finite adjoint columns of \(B\) and their translates detect the whole support \(Q\).
Monotone convergence in the spectral measure gives the inverse square root on the specified domain without assuming a spectral gap.
The polar partial isometry gives both \(\tau(P)=r\) and the unique solution in \(\overline{\operatorname{ran}T}\).

The positive trace-class difference \(W^*W-C\) has trace at most zero, hence vanishes.
Cauchy–Schwarz for the positive form now permits a translated second argument even when it lies outside \(\operatorname{ran}M\).
The two conjugations are bounded by \(e^{t|g|}\), and taking adjoints at \(g^{-1}\) interchanges them.
The blocks of \(PE\) give the squared norm sum, its off-identity part and the scalar coefficient bound.
For \(K_s=uz^*\) the weighted commutator extends as
\[
 (D\rho_su)(Dz)^*-(Du)(D\rho_s^*z)^* .
\]
Its trace vanishes by the two forms of (2) at \(g=s^{-1}\), with no \(D^2\) domain assumption.
The two range hypotheses allow this decomposition by singular vectors.
Ordinary trace cyclicity needs neither range hypothesis and gives \(F^2=0\) for a rank-one boundary.
Adding a tuple in \(\ker\partial\) fixes \(F\) and thus every defined pairing.

### Scalar compression

Right translation by \(R_{gx}\) sends the output and input sites \(gx,x\) to \(e,g^{-1}\), giving the block \(P_g\).
The squared Hilbert–Schmidt norm of \(f^{1/2}P\) is finite even with countably many labels.
Expanding the second moment yields (4) by nonnegative summation.
The forward orbit estimate telescopes because \(g\ne e\) has infinite order and \(f\) vanishes at infinity.
For total mass one the convex sum converges in trace norm since every summand before weighting has trace norm \(r\).
Convexity of the squared Hilbert–Schmidt norm and the nonnegative remainder \(\operatorname{Tr}((C_f-L)^2)\) in the contraction test give the two remaining bounds.

### The integral row and the universal quantifier

The coordinate count leaves private entries in each column.
The adjacent products sum to zero, so \(U\) is isometric and \(B\) is integral with support \(UU^*\).
The interval test has squared image norm \(12L/m\) for length \(m\).
The finite shifts in \(U,U^*\) justify the weighted form core.
I obtain
\[
 6L w_n=(q^2-1)(\mathbf1_{\{n=1\}}-\mathbf1_{\{n=-1\}}).
\]
Strict convexity of the diagonal and the opposite signs in the two blocks give the stated basis of the two-dimensional lowest eigenspace.
All lines with \(h\ne e_H\) scale the positive minimum by \(q^{|h|}>1\), even if \(H\) has torsion.

The two filters cancel the cross terms in \(V^*V\), giving the admissible test \(aQ\).
For any optimum, the trace state on \(Q\) bounds the mean of the reciprocal by \(1/a\) in the limit, while (7) bounds the mean by \(a\).
Equality in Cauchy–Schwarz forces scalar Gram operator \(aQ\), and equality column by column forces support on \(\mathcal V\).
The Laurent coefficients at \(-3\) and then \(1\) give \(-\alpha^2Y_{12}=0\) and \(\alpha\beta(Y_{11}-Y_{22})=0\).
Thus \(M^2=(a/2)\pi_{\mathcal V}\).
The remaining constant unitary preserves both the finite propagation and the half-identity compression, and commutes with scalar multipliers.

On the active labels \(J_0^*J_0=I-VV^*\).
The private coordinate gives \(U^*\delta_{i,x}=\delta_x/\sqrt{6L}\), yielding the claimed difference with coefficient \(\sqrt{a/(24L)}\,\alpha\beta\).
If the norm \(N\) on the left of (6) is finite, telescoping bounds \(|f(m,e_H)|\) by \(Ne^{-t(m+1)}/(\kappa(1-e^{-2t}))\).
This gives the plateau bound and divergence under pointwise convergence by fixing \(m\) first.
For a sharp ball \(x=m\ge1\) gives a unit difference and survives input truncation.

### Source coverage

I checked the cited uses against BMM26, arXiv:2612.29630v1, pp. 8–11 and 15–16, and the corresponding source unit.
The local convolution estimate supplies the compactness input to Proposition 4.2, and the proof recovers Proposition 4.3 and (9) in the new setting.
Equation (11) has additional geometric restrictions.
Example 7.3 compares two choices for subgroup compression and supplies the motivation only.
C1057 supplies the convention and the stated comparison concerning preserved equations and ranks, with no assertion of the required range inclusion.
I found no missing source input for this proof.
This inspection does not audit the rest of BMM26 or the proof of C1057.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A1352_v1.md#decision-initial) | Fixed selection of 2026-12-23T03:02 UTC. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1352_v1.md#statement) | All hypotheses, (1)–(6), trace and distance bounds, uniformity and truncation. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1352_v1.md#argument) | Whole argument including domains, trace conventions, extremizers and all cutoff estimates. |
| [Finding](#finding) | [BMM26 source unit](../literature/BMM26/Yin_U001.md#the-variational-argument-in-4) | Variational inequality and adjoint estimate under the changed convolution bound. |
| [Finding](#finding) | [BMM26 §4](../../literature/pdf/BMM26--arxiv-v1.pdf#page=8) | Lemma 4.1 through Corollary 4.4, pp. 8–10. |
| [Finding](#finding) | [BMM26 §5](../../literature/pdf/BMM26--arxiv-v1.pdf#page=11) | Separation and truncation in (11). |
| [Finding](#finding) | [BMM26 Example 7.3](../../literature/pdf/BMM26--arxiv-v1.pdf#page=15) | Same Gram operator and different compressions, pp. 15–16. |
| [Finding](#finding) | [C1057](../../claims/Yin_C_A1057_v1.md#the-commutator-equation) | Translation convention and scope of the approximation statement only. |
| [Finding](#finding) | [A0001](../../tasks/Yin_T_A0001_v1.md#contract) | Comparison of scope only, with no completion finding. |
