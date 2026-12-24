---
author: Yin
---
# A square test for rectangular substitutions over a group

## Finding

At 2026-12-24T00:28 UTC I independently checked the full [C1515 v1 proposal](../../claims/Yin_C_A1515_v1.md#decision-initial) of 2026-12-24T00:26 UTC for Yin.
I had no role in proof development and worked in isolation with the proposal, its mathematical prerequisites and the applicable rules.
I received no development dialogue, defenses or prior findings on this submission.
The proof establishes (1), (2) and the stated special cases.
There is a separate attribution issue for the passage to the direct product.

### Corner and rank

The identities \(B=eBf\) and \(D=BV\) give \(DD^*=BB^*\) and \(D=eDe\).
The same calculation uses \(I_n\otimes V\) for the sections and the tensor lift of \(V\) for substitution.
Thus positive singular mass and rank agree with the original rectangular tests, while the domain trace for each square block is exactly \(\rho\).
The coefficients stay bounded and the degree bound is unchanged.
C1514 therefore gives the limit in \([0,d\rho]\) and its estimate with \(L_0\ge L_*\).
The bound on the section norms by the sum of the coefficient norms ensures that \(L_*\) is finite under the hypothesis.

On \(e\), the two outside factors \(|A|\) each have full logarithm \(\mathcal P(A)\).
The middle factor \(V^*P(T)e\) belongs to the logarithmic ring by matrix closure, and the corner identity follows from HS07 after scaling the normalized trace by \(\rho\).
No summand can be positive infinity, so the finite lower bound forces all three logarithms to be finite.
This proves full rank in the compression.
The universal upper bound in C1512 applies to \(P(T)\) because \(T\) commutes with the coefficients.
The contraction estimate of C1513 then compares all \(\rho\) units of positive singular mass, giving precisely the subtraction of \(2\mathcal P(A)\) in (1).

Haar probability is diffuse, so \(A=P(u)\) has rank \(\rho\).
In \(B(u)\) the argument is the very coordinate used to form both copies of \(P(u)^*\) in the coefficients.
Centrality suffices for the upper bound in C1512, and \(A^*AA^*=|A|^3 V^*\) has rank \(\rho\).
Every scalar rank of \(B\) is at most \(\rho\) by factorization, giving the other rank requirement without any independence between \(u\) and \(A\).
If the scalar maximum is zero, faithfulness and polynomial interpolation make every coefficient zero.

### Integral coefficients

Padding and multiplication by a central unitary preserve the positive singular law.
For \(R\) of degree at most \(q\) with \(r\) output rows, the difference between full multiplication and padded cyclic multiplication factors through the last \(q\) output blocks.
Indeed it sends the tail to its original position minus its fold modulo \(n\), even if several degrees fold to the same position.
Its rank is at most \(qr\).
C1512 (3) thus gives convergence of cyclic ranks divided by \(n\) to the scalar maximum, which equals Haar rank by (2) there.
Fourier diagonalization gives weak convergence on the common bounded spectral interval, and the rank limit gives convergence of the kernel masses since the normalized input traces are fixed.
At each cutoff, removing the kernel contribution gives an upper bound on the omitted logarithm of the integral cyclic model.
It is therefore nonnegative and remains so in the limit.
Decreasing the cutoff under a common upper bound proves the Haar inequality without assuming convergence of logarithmic determinants.

All coefficients \(A^*P_jA^*\) lie over the integral group ring of the direct product.
Hence \(L_*\ge0\), and \(\mathcal P(A)\le\rho\log M_0\).
The loss \(a(-\ell(T))+(d\rho-a)c\) is bounded above by \(d\rho\max\{c,-\ell(T)\}\), including both endpoints.
For a full minor the partial permutation identifies its row and column coordinates, has positive singular values one and gives integral sections already over \(H\).
In the division ring case, a rank-maximizing real point exists by the diffuse scalar assertion of C1512.
Rational points approaching it have integer affiliated ranks by invertible elimination and hence eventually attain the same maximum by lower semicontinuity.
Selecting independent columns over the division ring and independent rows in the selected columns gives an invertible submatrix of that size.

### Sources and limits

I checked the cited interfaces against the fixed arguments and HS07 U001.
After forming my findings I checked the separate prerequisite reviews [R1471](Yin_R_A1471_v1.md#finding), [R1472](Yin_R_A1472_v1.md#finding) and [R1473](Yin_R_A1473_v1.md#finding) at those interfaces.
This review does not reassess Task completion or re-audit the original external proofs.

The proposal's direct-product permanence step has a complete local proof but needs attribution to [Schick, Theorem 1.21](https://arxiv.org/pdf/math/9807032v2#page=6).
I checked Definitions 1.1 and 1.3 on p. 2, Definition 1.18 on pp. 5–6, the theorem and the [erratum on PDF p. 27](https://arxiv.org/pdf/math/9807032v2#page=27).
The subgroup \(H\times\{0\}\) is normal with amenable quotient \(\mathbb Z\).
The summed trace and exclusion of zero agree, and the positive matrix \(X^*X\) has logarithm \(2\mathcal P(X)\) in that convention.
This identifies the known special case without adding a proof dependency.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1515 statement](../../claims/Yin_C_A1515_v1.md#statement) | All rank and logarithm hypotheses, (1), (2), Haar realization, full minor and division ring cases. |
| [Finding](#finding) | [C1515 argument](../../claims/Yin_C_A1515_v1.md#argument) | Whole proof including the support identification, cyclic models, kernel correction and rational specialization. |
| [Finding](#finding) | [C1512](../../claims/Yin_C_A1512_v1.md#decision-reviewed-tensor-ranks) | Scalar attainment, Haar rank, commuting substitutions, full multiplication bounds and lower semicontinuity. |
| [Finding](#finding) | [C1513](../../claims/Yin_C_A1513_v1.md#decision-reviewed-tensor-cost) | Cost at zero and singular comparison for compression through all positive mass. |
| [Finding](#finding) | [C1514](../../claims/Yin_C_A1514_v1.md#decision-reviewed-substitution-sections) | Limiting nullity and logarithmic inequality on the square corner with inherited trace. |
| [Finding](#finding) | [HS07 U001](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Logarithmic ring operations and multiplicativity with the kernel counted on the support. |
| [Finding](#finding) | [Sch01](../literature/Sch01/Yin_U001.md#exact-interface-and-normalization) | Convention and erratum for attribution only, with the direct-product specialization checked in the primary source above. |
