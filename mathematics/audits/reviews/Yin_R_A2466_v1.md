---
author: Yin
---

# Independent review of word growth for a divided residual

## Finding

On 2026-12-30T00:36 UTC I verified the full statement and argument of [C2493 through its initial decision](../../claims/Yin_C_A2493_v1.md#decision-initial), Git blob `4a2c68e68fa60ec46d6570240ce5cef9564d635b`.
I was the isolated reviewing agent for Yin and took no part in developing the proof.
I received the fixed proposal, access to the named mathematical inputs and the [A0006 contract](../../tasks/Yin_T_A0006_v2.md#contract), with no proposer discussion, defense or earlier review of this proposal.
I found no mathematical gap.

### Rank and the choice of subspaces

For each shape in (5), the \(sbh\) scalar slots commute and the constant term has summed rank \(ah\).
C128 therefore gives a closed sublevel missing the origin, hence a separating polynomial with constant term one, including the constant one for an empty sublevel.
Write \(q/d=n/e\) in lowest terms and let \(k\) be the polynomial degree.
After restriction of scalars as in C2492 (9), clearing gives \(e^k\Lambda I+nW\) with \(W\) an integral polynomial matrix and \(\Lambda\) fixed for that shape.
If \(n\) fails to divide the content of \(\Lambda\), choose a prime with excess exponent in \(n\).
After division by the prime power in the content, reduction leaves a nonzero scalar polynomial on the diagonal since \(e\) is a unit there.
This excludes vanishing and gives a uniform \(P\) over the finite shape list.

The integer seed belongs to every \(F_j(v)\), so each move enlarges the rational space strictly.
An intersection move uses at least one new dimension of \(Z\) and adds at most \(M\) dimensions.
At termination the intersection equality for \(F_R(v)\) implies it for every smaller \(F_j(v)\) by nesting, simultaneously for all remaining short seeds.
Only the selected word columns enter the flag, so arbitrary complex \(Z\) causes no rationality restriction.

The lattices in this rational flag are saturated, and the primitive-vector construction gives a single unimodular adapted basis.
On a slow-growth step the first \(h'_t\) representatives have their images under every letter in \(D_t\).
Inverting the quotient block of determinant \(\pm d_t\) gives the common denominator for these images and the exact inclusion \(J\) for the representatives.
For \(q>P d_t\) the reduced numerator exceeds \(P\).
In the closed sum of the retained images through this step, projection modulo \(D_{t-1}\) kills the preceding closed sum and has image closure of dimension at least \((a-\delta)h'_t\).
Rank-nullity thus adds at least \((a-\delta)b_t/\lambda\) without any invariance of \(D_{t-1}\).

### Cost and quantifiers

Extending the independent columns by coordinate vectors gives an integer determinant divisible by \(\prod_t d_t\) in the adapted basis.
For the upper bound use the original Euclidean coordinates.
Grouping by word charges the exterior power norm of each letter once per occurrence in that word, regardless of the number of columns.
The singular value product costs at most \(\Phi(Y_i)/2\) in logarithms, giving (6) after projection between groups.
Each discarded large index costs at least \(\log(q/P)\) and accounts for at most \(M\) dimensions.
With \(q\ge\max(2,P^2)\), the last two terms of (7) are at most \(M(3+RM)\epsilon\).
Choosing \(\delta\) before \(R\) permits the stated \(R\)-independent \(c\).

At least \(\operatorname{codim}D\) coordinate vectors lie outside \(D\).
Each starts at dimension one and reaches dimension strictly greater than \(\lambda^R\) even modulo \(D+Z\), proving (4).
In the rank ultraproduct a nonzero scalar class acts invertibly.
For a basis sublist of words, lift its scalar coefficients in each word relation and sum the error images at each index.
For fixed \(R\) the finite sum has dimension \(o(N)\) along the ultrafilter, so (4) forces the basis size above every \(\lambda^R\) for \(1<\lambda<a/\alpha\).
Taking the supremum gives the claimed weak endpoint.

### Residual and examples

Distinct label and matrix-unit pairs recover each \(Y_i\) by row and column compression of the single-site stack.
C2488 (2) with the trivial subgroup gives the factor \(s|L_0|\) after summing.
In C2488 (9) the old Gram matrix is invertible because the stack retains the inputs.
After normalization and passage to the common positive singular distribution, the increase is the trace logarithm of \(I+u\pi u^*\) on one coordinate.
Here \(\pi\) projects onto the old stack image and \(\|u\|\le 2\) for an addition or \(\|u\|\le 1\) for an output, also in the allowed trace-preserving extension.
Increasing \(q_0\) absorbs the fixed multiple of \(N\) in the output cost, and decreasing \(\epsilon\) only restricts the allowed seeds and exceptional dimensions.

Use \(a=1,\ N=n\) in C2484 and the fixed diagonal size \(a\) with \(N=n_m\) in C2487.
Each difference has zero kernel since a square-summable vector constant along infinite orbits vanishes.
The product supports together with the target support bound all residual labels, and the intermediate width gives \(\alpha=\beta a\).
For a uniform subexponential bound choose one fixed \(R\) with bound below \(\lambda^R\) before letting \(m\) grow.
The finitely many rank errors then fit in one allowed \(Z\), forcing order \(mN\) additions since \(\log q=m\log p\).
Even for distinct diagonal differences the separate factor estimate follows from C2488 (2) on one trivial-subgroup site for \(U\) and \(V^*\), with deficit at least \((1-\beta)aN\) and subtraction at most \(aN\log 2\).

I checked the cited results and their uses at the scopes below and found no missing substantive source for the new argument.
I used the established inputs without a fresh audit of their entire construction or original literature.
This finding gives a necessary growth condition for cheap residuals and leaves the fixed-size determinant question open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2493_v1.md#statement) | All short seeds, exceptional spaces, uniformity, rank ultraproduct and both cost applications. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2493_v1.md#argument) | Full proof of (3)–(7), substitutions and examples. |
| [Finding](#finding) | [C128](../../claims/Yin_C_A0128_v1.md#decision-rank-strata-at-fixed-support) | Closed rank sublevels for rectangular bounded operator polynomials in scalar slots. |
| [Finding](#finding) | [C2492](../../claims/Yin_C_A2492_v1.md#decision-reviewed-common-flag) | Clearing in (9) extended to reduced fractions and addition of rectangular diagonal ranks. |
| [Finding](#finding) | [C2488](../../claims/Yin_C_A2488_v1.md#decision-reviewed-factor-cost) | Trivial-subgroup estimate (2), signed addition estimate (9) and separate factor comparison. |
| [Finding](#finding) | [C2484](../../claims/Yin_C_A2484_v1.md#decision-reviewed-fixed-labels) | Fixed supports, congruence, widths and infinite-order central difference. |
| [Finding](#finding) | [C2487](../../claims/Yin_C_A2487_v1.md#decision-reviewed-diffuse-rank) | Fixed supports, congruence, widths and repeated diagonal of infinite-order differences. |
