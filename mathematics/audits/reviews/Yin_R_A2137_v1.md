---
author: Yin
---

# Ordered Heisenberg coefficients, the wreath product projection and descent to a reflection

## Finding

At 2026-12-28T08:22 UTC an isolated reviewing agent for Yin found the four deductions in [L173 v3](../../ledger/Yin_L_A0173_v3.md#what-the-central-specialization-sees) valid at the stated interfaces.
The reviewer took no part in development and received the fixed scope before inspecting the mathematical inputs, without prior review findings or author discussion.

**Specialization and regular trace.**
The cyclic shift and diagonal operator satisfy \(YX=\zeta XY\) also at the wraparound.
The sum in \(W_{uv}\) sends \(e_j\) to \(D\mathbf1_{j=v}e_j\), after which the shift sends \(e_v\) to \(e_u\).
The choices of the two \(D\)-th powers matter, since multiplying either operator by a scalar phase preserves the central character.
A bound on variation alone allows even a constant small singular value, so it cannot establish the withdrawn measure estimate.

Right multiplication shifts the third coordinate by the same amount whenever the first two coordinates tie.
At maximal \(u-v\) and \(\ell=D-1>0\), the largest third coordinate \(-\ell v\) determines \(v\) and hence \(u\) uniquely.
The [scalar comparison in C1425](../../claims/Yin_C_A1425_v1.md#keeping-terms-over-a-subgroup) applies to these finite group-ring coefficients.
An injective leading coefficient forces both ranks to be one, as required for the logarithmic inequality, even if the lower bound is \(-\infty\).
A nonzero noninjective group-ring coefficient would have kernel trace strictly between zero and one by faithfulness, violating [A0001](../../tasks/Yin_T_A0001_v1.md#contract).

For the [last family in C1620](../../claims/Yin_C_A1620_v1.md#prescribed-lists-and-cubic-covers), write \(D\) for its side size \(N\).
The specialized logarithm divided by \(D\) is at most \(\log D-D^{\alpha/410}\), since the biadjacency is invertible.
Every labeling of the simple cubic base has \(3D\) unit entries and leading logarithm zero.
The scalar therefore has nonnegative logarithm, and the \(D\) terms per entry give the upper bound \(\log(3D^2)\) for its positive part in trace.
This comparison supplies no fiberwise bound for [C608](../../claims/Yin_C_A0608_v1.md#statement) or general solution of [A0006](../../tasks/Yin_T_A0006_v2.md#contract).

The two short qualifications hold conditionally as stated.
For a normalized faithful trace taking integer values on the group, equality in Cauchy–Schwarz against the identity forces the represented unitary to equal \(I\) or \(-I\).
Injectivity and absence of involutions exclude both for nonidentity elements.
The graph for two labels splits on right cosets of their subgroup, so the cycle calculation at the identity uses that subgroup.

**Projection and logarithms.**
Under [C2169 v2, Part 2](../../claims/Yin_C_A2169_v2.md#statement) with \(\mathcal B\) locally indicable, the map to \(P\) has kernel \(M\subseteq G_1\) since the final component is trivial.
Invertible row and column operations over the affiliated division closure of \(G_1\) preserve regular rank, and the right cosets of \(M\) preserve it on restriction.
The torsion-free virtually abelian quotient \(P\) is elementary amenable and its sole finite subgroup has preimage \(M\).
Thus [C1175 (1)](../../claims/Yin_C_A1175_v1.md#statement) applies with denominator one and trivial multiplier.
A nonzero scalar then acts injectively, excluding a nonzero annihilator for this [A0002](../../tasks/Yin_T_A0002_v2.md#contract) family.

The base inherits the division ring property from \(G_1\) by [subgroup restriction](../../claims/Yin_C_A0513_v1.md#the-rank-reduction).
Each finite support lies in a finite product of copies of \(P\), with a free abelian subgroup of finite index.
Thus [C513](../../claims/Yin_C_A0513_v1.md#statement) supplies determinant class on the base, then on \(G_1\) by its [locally indicable quotient](../../claims/Yin_C_A2169_v2.md#escape-from-virtual-local-indicability-and-torsion-free-elementary-amenable-quotients).
In the four left cosets, the diagonal traces of a spectral projection evaluate at four representatives and agree by right translation.
The factor four therefore persists on integrating the negative logarithm away from zero, giving individual finiteness.

**Anti-invariant height.**
[C2169 v2, Part 1, Case 2](../../claims/Yin_C_A2169_v2.md#statement) supplies exactly the fraction field, principal ideal and automorphism properties used in [C36's right ideal argument](../../claims/Yin_C_A0036_v3.md#the-right-ideal-and-the-exponent-of-the-conjugate).
Applying \(\alpha^{-1}\) to a right denominator gives a nonzero member of \(J\).
Since \(\alpha^2=\operatorname{Ad}_h\), one has \(T^2(p)=p h^{-1}\), which gives stability of \(J\).
Semilinearity gives \(q b\alpha(b)=q h^{-1}\), forcing twice the Laurent width of \(b\) to vanish.
Conjugating by \(c^n\) on the left and \(c^{-n}\) on the right adds \(2n\) to the exponent modulo \(K_0\).
For either remaining exponent \(i\), \(c^i t\) normalizes \(K_0\), lies outside it and squares into it.
The homogeneous involution thus satisfies the index-two criterion over the restricted skew field, and zero divisors pass back by inclusion.
The [normalization examples](../../claims/Yin_C_A0036_v3.md#comparison-and-limits) each drop one simultaneous hypothesis and establish no further descent here.

The inspection covered the cited project inputs at their uses.
It excluded earlier ledger versions, strategy history, underlying source proofs, external attribution completeness and Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Central specialization](../../ledger/Yin_L_A0173_v3.md#what-the-central-specialization-sees) | Integral encoding, representation choices and limits of variation bounds. |
| [Finding](#finding) | [Regular trace](../../ledger/Yin_L_A0173_v3.md#what-the-regular-trace-sees) | Largest coefficient, rank and logarithm comparison, cubic estimates and conditional trace and cycle observations. |
| [Finding](#finding) | [Top group](../../ledger/Yin_L_A0173_v3.md#the-projection-onto-the-top-group) | Rank transfer, domain conclusion and individual determinant class with local indicability. |
| [Finding](#finding) | [Height descent](../../ledger/Yin_L_A0173_v3.md#how-far-the-anti-invariant-height-descends) | Right ideal, parity, reflection subgroups and limits of the normalization examples. |
