---
author: Yin
---

# Uniform interval bounds for free group matrices

## Finding

At 2026-12-24T18:50 UTC I independently checked the full [C1742 proposal](../../claims/Yin_C_A1742_v1.md#decision-initial) dated 2026-12-24T18:48 UTC.
I was an isolated reviewing agent with no role in the proof's development.
I received the fixed proposal and access to its prerequisites, without proposer discussion, defenses or prior findings on this submission.
I find both estimates and their sharpness for each fixed rank and length proved.
The optimal exponents refer to the class with those parameters.

### Pointwise estimates and uniformity

The finitely many letters in the support suffice throughout, since restriction to their subgroup preserves every moment in the summed trace and hence the bounded spectral laws.
For \(u=0\) the punctured mass is exactly the positive singular mass in C1740.
For \(u\ne0\) the free division closure in C833 is stable under adjoints, and a nonzero Hermitian matrix with zero diagonal has an invertible principal block with off-diagonal entries \(h,h^*\) for some nonzero \(h\).
In either pivot case restricting the Schur complement to the selected remaining indices commutes with the elimination.
Thus the lifted principal block \(B-uI\) is full and has the rank of the shift, including when the shift has a kernel.
The unshifted compression satisfies \(\operatorname{rk} B\le r\), so C1741 applies with scalar \(-u\) and denominator at most \(2rD\) when \(B\ne0\).
For \(B=0\) there is a gap, and a rank-zero shift has no positive singular mass.
The equal ranks in C1740 (3) give the comparison in the required direction.

In the path expansion a walk between original vertices uses whole chains, with the rightmost letter acting first.
Right translation by \(b^{-1}\) takes the forbidden return edge at \(b\) to the edge from the identity to \(b^{-1}\), explaining both the recursion index and the order of its matrix factors.
The polynomial system has identity Jacobian in its unknowns at zero.
Its determinant stays nonzero as a formal series, so the derivation argument excludes positive transcendence degree by separability.
The finite extension from \(\mathbb C(z^l)\) to \(\mathbb C(z)\) and convergence of the moment expansion near infinity justify the passage to the algebraic transform.

The leading coefficient and discriminant exclude only finitely many points.
On the other intervals the matching simple branch gives locally uniform Poisson limits, hence the claimed density by weak convergence.
The finite exceptional set can carry only atoms.
Reflection and implicit differentiation give algebraic density derivatives, each identically zero or with finitely many zeros by the constant coefficient test.
On each monotone piece translating an interval toward the larger density bounds its mass by the punctured endpoint estimate, even for an unbounded one-sided density.
There are finitely many endpoint constants to sum, and total mass covers lengths above one.
Singletons have zero remaining mass.
For \(P^*P\) the rank stays \(r\) and the length bound doubles.
The injective square root preserves removal of atoms.
On \([0,\|P\|]\) the square map sends the portion of \([a,b]\) in that range to an interval of length at most \(2\|P\|(b-a)\) or to the empty set.

### Sharpness and sources

The reversal makes \(RJ_r\) symmetric.
Each fixed eigenvalue equation has a nonzero leading determinant coefficient in \((2-2\cos\theta)^l\), hence a finite level set on the circle.
The other \(r-1\) singular values tend to one, so the determinant gives order \(2lr\) for the smallest absolute eigenvalue, also for \(r=1\).
Haar length gives the required lower bound for \(l=D\).
For \(l=2D\) each paired row contributes exactly the signed cross terms and constant diagonal additions, including two diagonal units when \(i=j\).
The choice of \(K\) allows integral completion and ensures strict positivity at every circle point.
The square factor in DR10 has the required order \(H^*H\) and degree at most \(2D\), so the central monomial shift gives length at most \(D\).
Both constructions have rank \(r\).
At \(\sqrt K>0\) the change of variable is locally bi-Lipschitz and the squared endpoint difference for radius \(s\) is \(4\sqrt K s\), proving sharpness in both bounds.

I verified the cited source uses against [Sau02, p. 83](../../literature/pdf/Sau02--thesis.pdf#page=83), [pp. 88–89](../../literature/pdf/Sau02--thesis.pdf#page=88) and [DR10, p. 4](../../literature/pdf/DR10--author-survey.pdf#page=4).
Sauer supplies the qualitative comparison and the transform method.
The local argument supplies the uniformity.
I accept DR10 at statement level for the square example only.
This review uses the proved project inputs at their cited interfaces and does not re-audit their full chains or the external proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1742_v1.md#statement) | Both uniform interval estimates after deleting atoms and sharpness for each rank and length. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1742_v1.md#argument) | Full proof from shifts through the algebraic transform, monotonicity and both Gram constructions. |
| [Finding](#finding) | [C833](../../claims/Yin_C_A0833_v1.md#decision-reviewed-free-pair) | Realized free division closure and rank for principal elimination. |
| [Finding](#finding) | [C1740](../../claims/Yin_C_A1740_v1.md#decision-reviewed-sharp-exponents) | Positive singular estimate (1) and equal-rank compression (3). |
| [Finding](#finding) | [C1741](../../claims/Yin_C_A1741_v1.md#decision-reviewed-support-diameter) | Full shift estimate (1) and its singular mass consequence. |
| [Finding](#finding) | [DR10](../literature/DR10/Yin_U002.md#dr10-u002) | Theorem 2.1 for a positive Laurent polynomial on the circle acting on \(\mathbb C^r\). |
| [Finding](#finding) | [Sau02](../literature/Sau02/readme.md#yin) | Theorems 5.21 and 5.29 and formula (5.5) as qualitative context. |
