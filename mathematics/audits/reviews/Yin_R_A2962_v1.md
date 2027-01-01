---
author: Yin
---

# C2971 v1 on capped sums of conjugation differences

## Finding

At 2027-01-01T22:20 UTC an isolated agent for Yin independently checked the entire statement and argument of C2971 v1.
The reviewer had no part in developing the proof and received the fixed mathematics, the A0006 v2 contract and the applicable rules without proposer discussion, assessments or prior reviews.
The proof establishes (1)–(6) and the stated equivalences, including with a kernel.
No mathematical gap or missing direct source was found.

### Coefficients and the two limits

Summing the squared column norms at the group identity and dividing by \(m\) gives exactly the normalized trace square norm of C2969.
The coefficients are real, and \(c_j\) is the difference of entries \(11,22\) at scale \(r^j\).
Thus the common second factor uses scale \(r^{j+2}\) and the combined equal-scale polynomial vanishes by \(2-1-1=0\).
No dyadic estimate from C2969 is required.

Since \(D_j^2\le D_j\) and \(\sum_{j=0}^J D_j=Q'_0-Q'_{J+1}\le I\), the conjugation difference costs at most two in square norm and gives (3).
For \(J\ge N-1\) the partial sum of (1) equals
\[
 \sum_{j=0}^J w_j d_jd_{j+1}
 -\sum_{j=0}^{N-1} d_jc_{j+1}
 +w_Jd_{J+1}c_{J+2}.
\]
Indeed \(w_{-1}=0\) gives the initial contribution and the last weight increment occurs at \(N-1\), also for \(N=1\).
At fixed \(N\) the final term costs at most \(2N\|d_{J+1}\|_2\to0\) and the first series has absolute norm sum at most \(4N\).
This justifies the ordered sum without interchanging the limits.
Expanding \(c_j=c_{j+1}+d_j\) gives (4) and \(\|E_N\|_1\le(4+4+4)/2\).
If \(K\) projects onto \(\ker R\), bounded convergence gives \(c_N\to c_\infty\) in square norm, where \(c_\infty\) represents \(K-UKU^*\).
The difference of the pointwise squares costs at most \(4\|c_N-c_\infty\|_2\) in \(\ell^1\), and \(\sum d_j^2\) converges there by (3).
Thus the boundary converges even when \(c_\infty\ne0\).

### Spectral comparison and variation

The multiplier relating consecutive \(D_j\)'s lies in \([1/r,r]\), proving (5).
For \(s=-\log\lambda>0\) the selected \(k=\lceil s/\log r\rceil\) satisfies
\[
 (1+\min(N,s))/2\le w_k\le 2+\min(N,s)/\log r
\]
since \(0<\log r<1\).
The stated lower bound at \(k\) and the upper geometric tails squared with weight ratio at most \(1+|j-k|\) give (6) by nonnegative integration.
The range \(\lambda\ge1\) costs a bounded geometric sum with linear weights, and zero contributes nothing.
This verifies the adaptation of C2867 directly for the new scales and caps.

The signed permutations satisfy C2970 (2).
On the low spectral space the energy of \(U\xi\) for unit \(\xi\) is at least \(3\kappa/4\) and at most \(\kappa/4+9\|(I-P)U\xi\|^2\).
This gives the required squared compression bound including zero.
Both outside projections in the trace pairing with \(B_j\) can be inserted since \(PB_j=B_jP=B_j\).
The two compressed factors then cost at most \(1-\rho\) together.
Using \(\|a+b\|^2\ge\|a\|^2/2-\|b\|^2\) after conjugation and orthogonality of \(B_j,Z_j\) before conjugation gives the loss term \((4+\rho)\|Z_j\|_2^2\).
Its weighted sum is bounded by
\[
 (4+\rho)16(r-1)^2\kappa^{-2}(1-r^{-2})^{-2}.
\]
The neighboring coefficient error costs at most \(4(r-1)\|D_j\|_2^2\) by (3) and (5), leaving \(3\rho/4>0\).
The absolute product costs at most \(4r\|D_j\|_2^2\).
These estimates yield the signed lower and norm upper bounds with computable constants.
The uncapped majorant is summable for finite \(L_\infty=\lim_N L_N\), while for infinite \(L_\infty\) the signed totals tend to positive infinity.
For \(f=\sqrt{|F_N|}\) the unsigned gap gives even \(2\delta\|f\|_2^2\) as a lower bound for the sum of the two squared differences, column by column.
The scalar square-root inequality and permutation invariance give both variation bounds.

### Transfer and source scope

The regular bipartite graph satisfies the neighbor inequality by counting incident edges at each positive remaining degree, as used in [C442](../../claims/Yin_C_A0442_v1.md#factorizations-and-rank-bounds) and C2970.
Deleting a perfect matching twice leaves a third.
In either orientation any first matching acts unitarily and its unsigned permutation preserves the gap of the positive matrix.
Adjunction preserves the singular law by polar decomposition.
Consequently
\[
 -mL_\infty/2\le\mathcal P(R)\le m\log3-mL_\infty/2 .
\]
This restores the summed trace and omits the atom at zero.
Any one test bounded uniformly over the cap controls \(L_\infty\) by (2), and a lower bound on \(\mathcal P\) controls all three tests.

The template length in C2957 is fixed independently of the cap in (1).
For fixed girth, \(p_0\) and admissible length choices the costs use only the original size and budget, with reverse application at \(m,3m\).
C2957 (3) transfers divergence with factors one and two on the respective input domains.
For either family one can first use injective two-generator inputs, retaining the entire group in the finitely presented case.
[C1397, parts 1–2](../../claims/Yin_C_A1397_v1.md#statement) with trivial finite subgroup first gives the full class implication and the rank condition, then the explicit transfer with budget \(9(k+b)^2\).
This avoids assuming finite presentation of a support subgroup.
The individual test allows dependence on the evaluation, while the uniform test requires one bound per original size and budget across evaluations and caps.
The finite-section constants of the injective family need no such uniformity.

The cited fixed results were checked for applicability at these interfaces.
This finding does not re-audit the upstream constructions or original literature, supply the missing uniform estimate or decide A0006 v2.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2971 v1 statement](../../claims/Yin_C_A2971_v1.md#statement) | All hypotheses, capped tests, convergence and template consequences. |
| [Finding](#finding) | [C2971 v1 argument](../../claims/Yin_C_A2971_v1.md#argument) | Whole proof, both limits, all estimates and the two directions of transfer. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Omitted-zero convention, summed trace and torsion-free individual and uniform quantifiers. |
| [Finding](#finding) | [C2969 v1](../../claims/Yin_C_A2969_v1.md#two-scales) | Real coefficient matrices and normalized pairing. |
| [Finding](#finding) | [C2867 v1](../../claims/Yin_C_A2867_v1.md#the-weighted-mixed-difference) | Geometric comparison adapted in C2971. |
| [Finding](#finding) | [C2970 v1](../../claims/Yin_C_A2970_v1.md#regular-operators) | Low spectral compression, matching choices and unsigned gap. |
| [Finding](#finding) | [C2970 v1 proof](../../claims/Yin_C_A2970_v1.md#approximate-eigenvectors) | Gap estimate for permutations with signs and squared differences. |
| [Finding](#finding) | [C2957 v1](../../claims/Yin_C_A2957_v1.md#two-templates) | Both positive families, gap, sizes and logarithmic comparison. |
| [Finding](#finding) | [C2957 v1 transfer](../../claims/Yin_C_A2957_v1.md#quantifiers) | Parameter dependence, injective restriction and finitely presented class. |
| [Finding](#finding) | [C1397 v1](../../claims/Yin_C_A1397_v1.md#statement) | Parts 1–2 for normal subgroup of order one in C2957. |
