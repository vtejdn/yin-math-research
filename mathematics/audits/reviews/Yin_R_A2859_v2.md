---
author: Yin
---

# Dyadic spectral tests and explicit bounds on the torsion-free class

## Finding

At 2027-01-01T04:23 UTC an isolated agent for Yin reviewed the complete statement and argument of [C2870 v2](../../claims/Yin_C_A2870_v2.md#statement), including the revised [transfer](../../claims/Yin_C_A2870_v2.md#transfer-to-the-torsion-free-questions).
The reviewer participated in neither proof development nor repair.
I first read v2 and the specified contract and supporting statements, then consulted the [original finding](Yin_R_A2859_v1.md#finding) and [additional finding](Yin_R_A2859_v1.md#additional-finding) for this targeted recheck and compared the two Claim versions.
I find (1)–(7) justified with the stated quantifiers.
The use of C1397 part 2 in v2 resolves the [qualification on explicit bounds](Yin_R_A2859_v1.md#scope-of-the-torsion-free-transfer).

### Coverage through the restricted tests

The preamble, (1)–(5), their proofs and the application of C2865 before the invocation of C1397 agree with [v1](../../claims/Yin_C_A2870_v1.md#argument).
I reuse the original independent finding on those unchanged arguments, including its application of Example 3.2 on p. 25 of the 30 December 2026 edition of the arithmetic tensor curve I.
I also checked the following points directly in v2.

The image of the first \(j\) spectral terms of a lift has support trace at most \(j\) by polar decomposition of a matrix with \(j\) columns.
Cutting the dilated law at trace \(j\) bounds that partial sum by \(\sum_{i\le j} b_i\), including a possible fraction of the zero atom.
Equal totals and the comparison of sums of truncated linear functions give the lower bound for concave costs.
For word lifts the product \(xy^{-1}\) gives the correct outer product and diagonal Jensen gives the other inequality.
The [reduced word argument](../../claims/Yin_C_A0496_v1.md#consequences-for-torsion-free-determinant-class) for infinite conjugacy classes works independently of torsion in the original group.
With trace divided by \(N\), [factor comparison](../literature/AP18/Yin_U004.md#statement-and-use) supplies the nonzero corners.
Taking real parts or imaginary parts and then polar decompositions exhausts the smaller real projection by maximality.
Symmetric arcs therefore permit all required nested spectral cuts and the two equivalent halves of the \(-1\) eigenspace used in the real logarithm.

The two reflection normals have inner product \(1/4\), excluding a rational angle in units of \(\pi\) since \(1/2\) is no algebraic integer.
Sign averaging isolates each skew pair, and diagonal translations supply the group coefficients with the adjoint in the opposite entry.
The exponential integral estimate makes coefficient approximation sufficient in tracial \(L^2\).
In the product approximation it is the product including the final diagonal unitary that converges to \(V\).
Traciality removes that unitary from each column energy, giving simultaneous approximation at fixed \(d\).
The interval oscillation estimate gives (2) and the weak limit with total mass \(k\).
For (3) the infimum over multiplicities at fixed \(s\) precedes the decreasing limit of \(\log(x+1/s)\) on \(x>0\), with the kernel omitted even when the answer is \(-\infty\).
For injective input each Gram matrix is positive definite and \(dr=N\), permitting the opposite order of infima in (4).

Minimal clearing and the power-of-four squared length exclude every common prime divisor.
The finite left inverse preserves primitivity, and mixing \(4^{\ell-l_i}\) copies with coefficients of modulus \(2^{l_i-\ell}\) preserves the energy while making both cleared columns primitive at the same denominator.
Right translation avoids the finitely many forbidden labels on both sides.
Each array thus admits an integral left inverse, so its \(N\) local divisors are units and its price is \(\log N\).
The trace sum of the energies yields (5).
Replication preserves the empirical measure at the new multiplicity, and disjointness makes the new Gram matrix diagonal.
This transfers the common infima over varying multiplicities without requiring equality of the old and new Gram determinants.

### Quantitative transfer

I checked the new invocation of both parts of [C1397 v1](../../claims/Yin_C_A1397_v1.md#statement) against its preamble and equation (1), and recalculated the bounds in the additional finding directly from [C2865 v1](../../claims/Yin_C_A2865_v1.md#statement).
Use the classes without a finite presentation restriction.
At subgroup order one the full class is precisely the torsion-free class and the comparison class consists of its two-generator groups.
In particular the bound on tests must hold across the class, with complexity measured on the input to the test and uniformly over its auxiliary words and multiplicities.
Individual finiteness concerns the infimum for each input.

For \(X\) of order \(m\le n\) with coefficient sum at most the positive integer \(L\), submultiplicativity gives \(\|X^*X\|_1\le L^2\).
Use \(M=L^2\), \(\epsilon=1/4\), \(r=a\) and \(k=a+1\) in C2865.
The site matrix of \(H\) is real symmetric, so the transpose of the right inverse for rows \(S\) gives a left inverse for columns \(S\) on exactly their incident rows.
The group extensions preserve torsion-freeness.
The extra spectral measure has mass \(am\) separated from zero, so nullity is preserved and
\[
 \mathcal P(H)=2\mathcal P(X)+E,\qquad
 E\le an\log\bigl(a(a+1)+L^2\bigr).
\]
The size and coefficient sum of \(H\) are at most \((a+1)n\) and \(na(a+1)^2+(a+1)L^2\), respectively.
For injective \(X\), (4) therefore bounds \(\mathcal P(H)\) below by minus \(F\) at exactly the arguments in (6).
Subtracting the upper bound on \(E\) and dividing by two gives (6).
The same deduction uses (3) when the assumed test bound covers singular inputs.

For individual finiteness the finite correction alone transfers the assertion to every injective Gram input in the comparison class.
For bounded complexity (6) provides the corresponding uniform bound there.
Part 1 of C1397 thus gives the respective full-class assertions and supplies the rank lattice before part 2 is applied.
Conversely, inclusion and the infimum formulas give the restricted assertions.
At \(k=D=1\) the comparison matrix \(Y\) in part 2 has order at most \(n\) and coefficient sum at most \(L'=9(n+L)^2\).
For nonzero \(X\), its positive spectral mass forces \(Y\) to have positive order by the tail inequality there.
Hence (6) applies to \(Y\) with parameters \(n,L'\), and \(\log^+\|Y\|_1\le\log L'\) gives
\[
 \mathcal P(X)\ge \tfrac12\mathcal P(Y)-\tfrac n2\log L'
                 \ge -\tfrac12 B(n,L')-\tfrac n2\log L'.
\]
This proves (7) also for nonzero singular inputs, while \(\mathcal P(0)=0\) suffices for zero.
Formal template bounds survive evaluation because combining equal group labels cannot increase the total coefficient sum.

### Sources and limits

The cited statements suffice for the uses above.
The [C2868 v1](../../claims/Yin_C_A2868_v1.md#statement) comparison concerns the earlier approximation for Gram blocks under its own hypotheses.
I relied on the original finding for the unchanged two-site source calculation and took the supporting statements as given, without a new audit of their proofs.
The transfer supplies an explicit bound given a common explicit test bound.
It gives no initial bound, preservation of its growth rate or reduction through C1397 within one prescribed group.
This review covers the Claim and its relation to the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract), leaving the lower-bound questions open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2870 v2 statement](../../claims/Yin_C_A2870_v2.md#statement) | Complete hypotheses, conclusions and quantitative scope of the torsion-free tests. |
| [Finding](#finding) | [C2870 v2 argument](../../claims/Yin_C_A2870_v2.md#argument) | Whole argument through (7), with the unchanged coverage and the rechecked interfaces specified above. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Summed trace, omitted zero, individual finiteness, complexity bounds and template scope. |
| [Finding](#finding) | [C2865 v1 statement](../../claims/Yin_C_A2865_v1.md#statement) | Parts 1 and 4 for the finite inverse, nullity, correction and effective parameters in (6). |
| [Finding](#finding) | [C1397 v1 statement](../../claims/Yin_C_A1397_v1.md#statement) | Class definition in the preamble, part 1 and part 2 through (1) for the qualitative and quantitative transfers. |
| [Finding](#finding) | [AP18 U004](../literature/AP18/Yin_U004.md#statement-and-use) | Comparison in the complex finite factor before the real construction. |
| [Finding](#finding) | [R2859 v1 finding](Yin_R_A2859_v1.md#finding) | Unchanged spectral and arithmetic coverage, two-site calculation and prior scope qualification. |
| [Finding](#finding) | [R2859 v1 additional finding](Yin_R_A2859_v1.md#additional-finding) | Quantitative implication compared against the revised proof and its inputs. |
