---
author: Yin
---

# One kernel coordinate for rank and determinant tests

## Finding

At 2026-12-24T15:16 UTC I independently checked the full [C1697 v1 submission through its initial decision](../../claims/Yin_C_A1697_v1.md#decision-initial) for Yin.
I worked in isolation with no part in proof development.
I received the fixed proposal, its scope and access to the mathematical prerequisites, without proposer discussions, defenses or prior findings on this submission.
I formed my conclusion from the argument and the invoked inputs before consulting the reviews of those inputs.
The proof establishes all the stated equivalences and bounds.

### Projection and logarithms

The map \((y,z)\mapsto(Ay+vz,z)\) is boundedly invertible and its squared norm on each input is at most the form of \(M=J^2+ee^*\).
Thus \(LL^*=q^2 M\) has bounded inverse and the range projection has summed trace \(n\), leaving kernel trace one.
The last diagonal entry in \(I-L^*(LL^*)^{-1}L\) gives (3) with the factors \(q\) canceled.
In particular \(M\) is the sole matrix denominator.

For \(T=(-A^{-1}v,I)^{\mathsf T}\), the projection onto \(\ker C^*\) is \(T(T^*T)^{-1}T^*\) and \(T^*x=s\).
In \(M\) the leading block is \(C^*C\), so the last Schur complement is \(I+x^*(I-Q)x\).
Since \((T^*T)^{-1}\) is bounded below by a positive constant and at most \(I\), the resulting \(\Delta\) has kernel \(\ker s\) and satisfies \(0\le D\le\Delta\le s^2\).
Elimination of \(A\) preserves rank and gives \(\operatorname{rk}J=n-1+\operatorname{rk}s\), proving (2) and the injectivity criterion.
For \(n=1\) one gets \(D=J^2(I+J^2)^{-1}\), including \(D=0\) at \(J=0\).

For fixed \(\epsilon>0\) the resolvent derivative in C1681 applies along \(K+t ee^*\) since the differentiated integrand is bounded by \((\epsilon+u)^{-2}\) in the resolvent variable \(u\).
Cyclicity leaves the compression of the inverse, and integrating \(g(I+tg)^{-1}\) gives \(\log(I+g)\).
The negative sign in the difference of the two trace logarithms therefore gives the logarithm of \((I+g)^{-1}\).
As \(\epsilon\downarrow0\), invertibility of \(M\) gives norm convergence of the compressed expression to \(D\) from above.
Resolvent order yields logarithmic order after regularization, so the comparison with \(D+\eta I\) and scalar spectral convergence work also for infinite negative part.
The term \(\mathrm t\log M\) remains finite and is at most \(\mathrm t\log(I+ee^*)=\log 2\).
Together with \(D\le s^2\) this verifies both directions of (5) without a uniform gap.

### Construction and class restrictions

The bound \(\|P\|\le l\) makes the padded Gram operator a positive contraction of support trace \(r\).
For \(j\le d\) one has \(j<r\), precisely the strict inequality required for the leading inverse in C1695.
At \(j=d\) the pivot mass is \(r-d\), also when \(d=0\).
The dyadic formula of C1693 gives \(qJ\) as a compression of \((mW)^*\operatorname{diag}(P^*P,0)(mW)\).
Each coefficient occurrence contributes at most \(m^4\) signed terms across all entries, and the extra column contributes \(m^2l^2\), giving (6).

Faithfulness turns integral support trace of a scalar contraction into the zero or injective alternative.
For the converse, C779 at lattice parameter one requires no conjugacy class hypothesis and yields the integral witness by contraposition.
Finite direct powers preserve finite presentation by adding the cross commutators.
Free products with \(\mathbb F_2\) preserve torsion-freeness by cyclic reduction and preserve finite presentation.
Thus a fractional last mass contradicts the test in the relevant class.
In the finitely presented case C413 supplies the embedding, and right cosets give copies of the same regular operators with unchanged identity-vector trace, preserving (3) and its hypotheses.

### Determinants and uniformity

For injective \(J\), \(\mathcal P_\Gamma(qJ)=n\log q+\mathrm t\log J\).
The distinguished column gives \(q\le u\), proving the stated forward bound.
In reverse, for injective square \(P\) every pivot has mass one.
The upper inequality in (5) transfers finiteness to the pivots, and C1695 (2) transfers it to the positive spectrum of \(H\), even with zero padding.
This covers all injective integral Gram matrices, so the unconditional class-wide implication of C461 applies.

In the uniform converse the preceding individual implication is available first.
A rank failure restricts to the finitely generated support subgroup.
C1396 at parameter one then gives a torsion-free example with injective Gram matrix and divergent negative logarithm, since \(\int^\infty t^{-1+\gamma}\,dt=\infty\).
This excludes fractional rank before applying the injective tests to general nonzero square \(P\).
For integer \(r\), C1695 (2) adds \(m h(r/m)\ge0\) when recovering \(\ell^\circ(H)\) from the sum of \(r\) pivot logarithms.
Each term is at least \(-B_0/2\), so \(\mathcal P_G(P)\ge r\log l-rB_0/4\ge-kB_0/4\).
The zero matrix has omitted-zero logarithm zero.
With bounded size and coefficient sum there are finitely many placements and signs of separate letters and finitely many choices for \(q\).
The letters mark their generated subgroup, preserving all the tests by right cosets, and specialization can only decrease the formal coefficient sum.
This gives the fixed-template equivalence for admissible markings.

### Source scope

I checked the cited interfaces against their arguments and the applicable findings for [C413](Yin_R_A0355_v1.md#conjugacy-orbit), [C461](Yin_R_A0403_v1.md#uniform-nullities), [C779](Yin_R_A0731_v1.md#finding), [C1396](Yin_R_A1351_v1.md#finding), [C1681](Yin_R_A1641_v1.md#finding), [C1693](Yin_R_A1653_v1.md#finding) and [C1695](Yin_R_A1655_v1.md#finding).
The universal group use is covered by the recorded inspection of Chiodo, arXiv v4, Theorem 3.9.
The comparison with C1604 supplies no premise.
I found no missing source input or unresolved attribution at the invoked scope.
This review covers the reductions in C1697 without a fresh audit of the full prerequisite chains or a completion finding for either Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1697_v1.md#statement) | All systems (1), rank, denominator, the two group classes, universal group and both determinant equivalences including explicit bounds and templates. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1697_v1.md#argument) | Whole argument through (6), the extended logarithmic limits, both transfers, padding, zero and fractional ranks and admissible markings. |
| [Finding](#finding) | [A0004](../../tasks/Yin_T_A0004_v2.md#contract) | Finitely presented torsion-free quantifier and complex rectangular nullity convention. |
| [Finding](#finding) | [A0006](../../tasks/Yin_T_A0006_v2.md#contract) | Torsion-free individual and class-wide uniform questions, omitted-zero convention, coefficient sum and templates. |
| [Finding](#finding) | [C413](../../claims/Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | A fixed finitely presented torsion-free group containing every group of that class. |
| [Finding](#finding) | [C461](../../claims/Yin_C_A0461_v1.md#decision-reviewed-uniform-nullities) | Unconditional implication from injective Gram matrices across the torsion-free class. |
| [Finding](#finding) | [C779](../../claims/Yin_C_A0779_v1.md#decision-reviewed-corner-transfer) | Single direct power at lattice parameter one for complex rank failure. |
| [Finding](#finding) | [C1396](../../claims/Yin_C_A1396_v1.md#decision-reviewed-endpoint-circuits) | Finitely generated input at parameter one and the divergent tail of an injective Gram matrix. |
| [Finding](#finding) | [C1681](../../claims/Yin_C_A1681_v1.md#decision-reviewed-relative-logarithm) | Resolvent differentiation and logarithmic order on bounded positive invertibles. |
| [Finding](#finding) | [C1693](../../claims/Yin_C_A1693_v1.md#decision-reviewed-free-basis) | Number and signs of words in each entry of the scaled dyadic unitary. |
| [Finding](#finding) | [C1695](../../claims/Yin_C_A1695_v1.md#decision-reviewed-logarithmic-pivots) | Leading inverses, individual support traces and summed logarithms including the integer endpoint. |
