---
author: Yin
---

# Independent review of subgroup solutions for systems of abelian fractions

## Finding

At 2026-12-29T18:32 UTC an isolated agent for Yin reviewed the complete statement and argument of [C2407 v1, initial decision](../../claims/Yin_C_A2407_v1.md#decision-initial).
The reviewer had no part in developing the proof and received the fixed proposal and access to the necessary mathematical inputs, without development discussion, author defenses or prior review conclusions.
The argument establishes the stated claims, including the effective uniform assertions under their respective hypotheses.

### Recovery and the closed image

For a subgroup projection \(e\), faithfulness applied to \(eQe\) gives \(Je=0\) exactly when \(Q^{1/2}e=0\).
The left factor \((I+BB^*)^{-1/2}\) in \(J\) is invertible in the affiliated algebra, so the same test detects \(Be=0\).
Applying it to \(zz^\dagger\) proves (2) for arbitrary affiliated columns.

For the left spectral projection \(e\) of \(\zeta=(I-P)z\) above \(t\), the identity \(JP=0\) gives \(Je=Jz\zeta^\dagger e\).
The cutoff has trace \(d_\zeta(t)\) by polar decomposition and \(\|\zeta^\dagger e\|\le 1/t\).
The trace of \(e\) against the low positive spectral projection of \(Q\) is at most \(\delta\), even without commutation.
This proves the lower estimate for \(\mathrm t(eQ)\).
The high part of \(Bz\) above \(a\) still has rank at most \(d_{Bz}(a)\) after both multiplications, and the remaining product has norm at most \(a/t\).
The contraction \(Je\) has input size \(s\), giving the stated \(s(a/t)^2\) term independently of the number of columns of \(z\).
For differences of preimages one can fix the trace loss first, then the cutoff \(a\) for the corresponding \(\gamma\), before using measure convergence.
The finite matrix corners are closed under measure limits by continuity of multiplication by the corner projections.
Completeness over \(H\), preservation of counts on inclusion and continuity of multiplication by \(B\) therefore prove closedness also for arbitrary affiliated \(B\).

### One system for every column

The initial right coefficients \(D_iP\) need only be affiliated over \(H\).
There is no assumption that \(P\) is already rational regular.
Absorption consumes a left factor and puts the inverse of an infinite-order difference on the right.
The changes of endpoint during absorption lie in the original abelian group on the left, so the absorbed directions on each branch commute after conjugation.
Subsequent splitting and collection preserve transversality and use only left subgroup translations on the right coefficients.

For a normalized highest rank group \(L\), apply C2332 to every column of the relation.
Tensoring the injection from the finite row span \(V\) into the direct sum of its coordinate spaces with \(\mathcal L(L)/\mathcal L_{<}(L)\) preserves injectivity over \(\mathbb C\).
Thus the row vector itself has zero class, including when its entries satisfy linear dependencies.
C2333 gives a lower rank expansion in which each piece keeps an integer multiple of one old row and powers of that term's directions.
Keeping the pieces separate preserves the length allowance of each original column.
Clearing the denominators at the common endpoint yields Laurent coefficients annihilating \(P\).
Conversely their vanishing on a column allows the same replacement by left multiplication, without commuting the column through the endpoint.
The rank decreases to zero, where C2332 gives exactly the translated coset sums.
The resulting equations kill \(P\) and imply \(Bz=0\), hence their kernel projection is \(P\).
Conjugating the absorbed products by the subgroup translations gives the asserted fraction format, and the kernel formula puts \(P\) over \(R_H\).

In another marking the difference made by an absorption at the endpoint is precisely \(x\) times the left side of (7).
This test remains sufficient even for \(h=1\), and is vacuous at the original pair.
Each remaining left denominator uses a nonzero power of a direction promised to have infinite order.
Additional relations among commuting coordinates preserve cleared identities, and extra coset identifications preserve final cancellations.
The subgroup elements can be expressed in the original labels since both endpoints and the abelian translates determining a change of representative lie in the group they generate.
These checks justify enumerating finite rewrites with their row equations without deciding which candidate lattices or cosets are distinct.

### Uniformity and inhomogeneous systems

Fourier projection restricts \(E_H\) on the generated subgroup to expectation onto its intersection with \(H\).
This preserves \(Q\) and \(P\), and the two arithmetic hypotheses descend by trace preservation.
The decreasing approximants of C466 on \(A^*A\) vanish at zero and require the factor \(1/2\) in the summed trace.
Testing uncollected coefficient lists is sufficient because every collected list also occurs and \(F\) is nondecreasing.
After square padding, the negative logarithmic integral off zero is bounded by the positive part plus \(F(k,l)\).
This gives the required uniform small positive mass bound for the polynomial rank tests of C2404.
The graph equations of C837 use only rational operations on the original coefficients, including the two equations for a generalized inverse.
Their output rank difference gives both continuity and lattice inheritance for the expressions used here.

For the moments, the Haar arc bound of C2399 applies at every denominator occurrence.
A rank error \(r\) on \(B\) gives at most \(2r\) on the resolvent by expanding \(B^*B-B'^*B'=(B-B')^*B+B'^*(B-B')\) and applying the inverse difference identity.
With norm error at most two this costs at most \(2\sqrt{2r}\) in trace Hilbert norm, which expectation contracts.
Telescoping the powers of positive contractions and using \(\|I_s\|_2=\sqrt{s}\) gives the claimed \(2n\sqrt{2sr}\) trace error.
For fixed cutoffs the scalar functions have known Lipschitz bounds on bounded intervals, so the polynomial approximations and word tests apply before and after the Fourier projection.
No determinant estimate on the ambient group is needed.

In (9) the zero atom contributes \(\mathrm t(P)\), and \(P_0\le P\).
The strict test therefore controls both the trace deficit and the mass on \((0,\gamma]\) once each of the finitely many powers exceeds \(1/2\) there.
At each marking the certificate with \(P_0=P\) supplies such a test for large \(n\).
The strict inequalities with certified errors and the forbidden patterns for the hypotheses cover the full bit space in the computable case.
Finite coverage is decidable for a proposed finite family by checking assignments on its finite set of bits.

With the rank lattice, a deficit below \(1/b\) forces equality of the nested projections.
For the augmented system the last row \(LP^+\) has a right inverse precisely at rank one, in which case its generalized inverse supplies the last-coordinate lift of \(1\).
The rank error \(1/(3b)\) distinguishes the possible ranks.
If the rank is below one, the complementary range projection \(f\) has trace at least \(1/b\).
Since \(fL\) is contractive and \(fL(I-P^+)w=f\), the count at \(1/2\) is at least \(1/b\).
Under the premise of (6), inequality (3) bounds it strictly below \(1/(2b)+1/(2b)\) by the displayed choice of \(\rho\).
This proves the uniform implication.

### Source scope and limits

The cited input passages cover the uses above.
The retained FK86 inspection of Sections 1.2 and 1.4–1.5 applies to the finite traces here.
The review accepted that established interface without rechecking the original proofs.
It checked the cited Claim interfaces and the local adaptations, with no outstanding source issue found at this scope.
It did not independently reprove the supporting Claims, run a computational implementation or audit any Task for completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2407_v1.md#statement) | All fixed and uniform assertions, hypotheses, output formats and computability. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2407_v1.md#argument) | Whole proof from the bounded transform through the uniform residual test. |
| [Finding](#finding) | [FK86](../literature/FK86/Yin_U001.md#measure-topology-interface) | Completeness and continuous multiplication for finite traces and corners. |
| [Finding](#finding) | [C2332](../../claims/Yin_C_A2332_v1.md#decision-reviewed-abelian-separation) | Highest rank normalization, coordinate separation and rank zero coset sums. |
| [Finding](#finding) | [C2333](../../claims/Yin_C_A2333_v1.md#decision-reviewed-retained-directions) | Absorption, single-term coefficient and direction control, and substitution. |
| [Finding](#finding) | [C466](../../claims/Yin_C_A0466_v1.md#decision-reviewed-finite-tests) | Rational decreasing tests for the omitted-zero logarithm. |
| [Finding](#finding) | [C837](../../claims/Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Rational graph systems and projected rank differences. |
| [Finding](#finding) | [C2399](../../claims/Yin_C_A2399_v1.md#decision-reviewed-relative-tails) | Circle cutoffs and effective polynomial approximation. |
| [Finding](#finding) | [C2404](../../claims/Yin_C_A2404_v1.md#decision-reviewed-varying-subgroups) | Subgroup rank approximation and bounded functional calculus tests. |
