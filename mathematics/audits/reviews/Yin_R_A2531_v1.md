---
author: Yin
---

# Independent review of the sign character and integral row subtraction

## Finding

At 2026-12-30T13:52 UTC I independently checked the entire statement and argument of [C2552 v1](../../claims/Yin_C_A2552_v1.md#statement) for Yin.
I was an isolated agent outside proof development.
I received the fixed claim, the five mathematical inputs identified below, the original contract and the applicable rules.
I used no development discussion, author defense or earlier review finding.
I checked the cited constructions and estimates where used, taking the underlying group constructions as given without separately auditing their earlier chains of references.

**Mathematical finding.**
The argument establishes the obstruction for every prescribed partition and the exponential decrease for the specified choice in the direct product.
The latter uses its own least integer after moving \(F\) to the free factor.
Neither the least correction estimate nor the exponential decrease is asserted for all partitions.

For (1), a finite dimensional unitary evaluation respects adjoints and carries an integral inverse to an inverse.
A negative subspace persists under subtraction of a row square, and adding identity coordinates does not change the negative index.
In [C2550 (5)](../../claims/Yin_C_A2550_v1.md#a-stronger-estimate-on-consecutive-powers), projecting off increasing sets of distinct preceding powers gives nonincreasing determinant ratios.
A ratio below one would force the positive integral section determinants to tend to zero.
The primitive restriction dropping \(r\) dimensions thus decreases the current identity determinant by at least \(r/4\).
Summing and applying the representation to the resulting constant positive restriction gives the asserted codimension bound, including \(D(Y)=1\).
This needs only positive injectivity in the regular representation, with no continuity assumption on the specialization in the reduced norm.

For (2), \(2rQ=2^{m+1}\) and the selfadjoint lift doubles the coefficient \((1-2^m)/2^{m+1}\).
The single prime gives \(t=e q(sl)^5\) and \(b=81aeq^5l^6\) without truncation.
Minimality of the allowed power of two gives \(q\asymp m\) and hence the stated orders of \(k,b,b/l\).
Every label in either digit factor for the chosen term carries the same sign, including when coefficients have been collected.
The sign commutes with the digit shift and squares to the identity.
Only the two linear cross terms survive, since the base specialization kills \(F\) and sends \(S_*\) to the identity.
The column of \(I-S\) needed here exists by invertibility and zero augmentation of the tensor entry \(S_{21}\).
Disjointness of the coordinate rows and exclusion of all first positions give (3) for every partition.

In [C2484 (7)–(9)](../../claims/Yin_C_A2484_v1.md#a-nonsingular-contribution-from-the-marked-grid) the right factors remain stacked by point after the left normalization.
Their augmentation on one block modulo two is detected by the last digit block of \(R_0\), since the right digits occur in decreasing order.
An element killed by that stack is killed by each marked \(E_{z,v,v}^{\mathsf T}J_t E_{z,v,v}\).
The first two factors together are injective by surjectivity of the evaluation and perfection of the pairing.
The stacked evaluation is bijective, so restriction of scalars gives rank \(e(sl)^5\), unchanged by \(D_0\).
The product of singular values dominates the absolute value of a nonzero maximal minor.
Each singular value strictly above \(1/(2m_0)\) supplies a negative direction in (3).
Values at equality contribute none and obey the same upper bound for the remaining product.
This yields (4), diverging since \(B_0\) is polynomially bounded and \(m_0\ge1\).
For (1) the starting matrix must still be positive injective and integral.
Restriction to the support subgroup preserves the evaluation, and multiplicity at least a fixed fraction of the representation dimension cancels that dimension in (1).
The inducing coset gives such a fraction at uniformly bounded index.

For (5), \(2\|M\|\|L^*v\|\|Rv\|\le2\|Tv\|^2\) gives the form estimate.
The other symmetrization costs \(O(m_0^2)S_*^2\), so adding a sufficiently large multiple of \(m_0^2H_J\) leaves a lower bound of \(\lambda I\).
In the reverse direction, \(2b\le t\) permits the distinct second positions.
Inverting \(S_{21}\) on the corresponding first positions gives uniformly bounded \(y\).
The rescaled stack on \(\ker S_*\) is a perturbation of a coordinate isomorphism with uniformly bounded inverse because the block \(S\) is fixed.
Thus \(\|u\|=o(1)\), \(T(y+u)=0\) and \(S_*(y+u)=S_*y\).
The leading form is twice the real pairing of \(-D_1z\) with \(D_1z\), multiplied by \(m_0^2\).
Since \(\|D_1^{-1}\|\le2\) and the correction form on this vector is bounded, the matching lower bound follows for either placement of \(F\).

On the independent free factor, the tree bound and the radial Rayleigh quotients \((8n/\sqrt3)/(1+4n/3)\) give the exact endpoint.
Testing simple tensors preserves any uniform lower bound at the limiting endpoint.
The gap of \(G\) off \(E_J\) makes strict inequality above the quotient supremum sufficient, and boundedness of \(G\) rules out equality even for a nonattained supremum.
This explains the floor plus one for large \(m\).
After removing \(x-f\) from the squared polynomial, the remaining five factors are each bounded in modulus by eight on \([f,8]\).
Consequently (6) applies to every partial subtraction, preserving augmentation and the action by \(2^{-m}\) on the prescribed subspace.
The fixed spectral gap of \(S\) bounds \(S_*\) by a constant times \(S_*^2\).
Also \((S^*S)_e\) is positive definite because a common kernel vector of all coefficients of \(S\) would be killed by their sum.
These facts and (5) give the uniform comparison of the identity coefficient with \(\beta_*G_e\).
Independence gives precisely \(N_0\tau(Q_0^*Q_0)G_e\) at the identity, with positive trace factor by the coefficient at \(a^3\).
For large \(m\), \(N_0\ge\beta_* /(2\cdot8^5)\), so conjugation gives the stated fixed fractional decrease in all \(k\) directions.
The sign evaluation still gives (4) on extending trivially across the new factor.

**Sources and scope.**
The five cited mathematical inputs supply the required interfaces.
The exact spectral endpoint is also the free group random walk spectral radius formula, with adjacency divided by four giving \(\sqrt3/2\).
The allowed texts give a complete local proof but no checked external attribution for that known result.
A precise source for this normalization remains to be verified and cited by the responsible author.
This is a bibliographic issue only.
The obstruction concerns the ordinary determinant of the identity coefficient along the indicated operations.
It leaves unrestricted torsion-free overgroups in C2550 and both torsion-free logarithmic determinant questions in [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) unresolved.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2552 statement](../../claims/Yin_C_A2552_v1.md#statement) | All quantifiers, allowed changes, choices of partition and the direct product variant. |
| [Finding](#finding) | [C2552 argument](../../claims/Yin_C_A2552_v1.md#argument) | Whole proof through (1)–(6), the determinant comparison and limits on overgroups. |
| [Finding](#finding) | [C2550](../../claims/Yin_C_A2550_v1.md#decision-reviewed-identity-determinant) | Primitive restriction in (2), (5) and the candidate and operations after (7). |
| [Finding](#finding) | [C2495](../../claims/Yin_C_A2495_v1.md#decision-reviewed-low-spectra) | Specialization of (6)–(11), HNN letters, digit order, coordinate isomorphism and gaps. |
| [Finding](#finding) | [C2484](../../claims/Yin_C_A2484_v1.md#decision-reviewed-fixed-labels) | Dimensions in (1), perfect pairing, evaluation in (7)–(9), point factors and scalar restriction. |
| [Finding](#finding) | [C2013](../../claims/Yin_C_A2013_v1.md#decision-reviewed-congruence-graph) | Rank, augmentation and invertibility of the entries in (1) for the fixed tensor block. |
| [Finding](#finding) | [C2012](../../claims/Yin_C_A2012_v1.md#decision-reviewed-integral-shells) | Edge inequality and resulting adjacency upper bound on the free group tree. |
| [Finding](#finding) | [A0006 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Comparison of scope and determinant conventions only. |
