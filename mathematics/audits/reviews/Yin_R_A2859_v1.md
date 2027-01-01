---
author: Yin
---

# Independent review of the dyadic spectral approximation and the integral arrays

## Finding

At 2027-01-01T04:17 UTC an isolated agent for Yin reviewed the preamble, statement and argument of [C2870 v1](../../claims/Yin_C_A2870_v1.md#statement) against the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract).
The reviewer had no part in developing the proof and received the fixed mathematical inputs identified below, without development discussions, assessments or earlier review findings.
The review takes the specified supporting statements as given and checks their applications.

I find the spectral assertions, (1)–(5) and the simultaneous conditions on the arrays justified.
The reduction through C2865 works quantitatively even for singular inputs.
There is a qualification to the last paragraph on injective tests if “full scope” includes producing an explicit bound in the original parameters from one on injective inputs.

### Spectral comparison and realization

The identity coefficient in the trace of \(\Gamma(vv^*)\) is the squared coefficient norm of \(v\).
The image of the first \(j\) spectral terms is a product \(WW^*\) with \(j\) columns in \(W\), so its support has summed trace at most \(j\).
Compressing \(A\le vI+(A-vI)_+\) to this support gives exactly the partial sum bound in the argument.
The cutoff contributes the missing fraction of an atom even when that atom is zero.
Equal totals and zero padding thus give the claimed direction for the concave costs, including lifts with more than \(N\) rows.
For the word lifts the order \(xy^{-1}\) gives \(T_dQQ^*T_d^*\), and scalar Jensen on the diagonal gives the upper comparison.

The free product argument uses only reduced words as in [C496 v1](../../claims/Yin_C_A0496_v1.md#consequences-for-torsion-free-determinant-class).
Together with square summability of central coefficients this verifies factoriality, including when one first restricts to the generated subgroup.
The normalized trace is faithful and the [AP18 U004 comparison statement](../literature/AP18/Yin_U004.md#statement-and-use) supplies a nonzero corner in either orientation by taking adjoints.
Conjugation preserves that corner, so a nonzero real part or imaginary part has a real polar partial isometry.
The maximal orthogonal sum exhausts the projection of smaller trace by applying the same argument to the residual pair.
Symmetric arcs in the infinite cyclic subgroup and comparison therefore allow nested real slices of any endpoint eigenspace.
The trace of each slice against \(T_d^*T_d\) is the integral over one unit of the dilated rearrangement, which gives \(b_i\) with the stated factor \(d\).

The reflection normals have inner product \(1/4\), so twice the cosine excludes a rational multiple of \(\pi\) by integrality.
Density of powers gives a full circle, and sign averaging selects exactly the two skew entries of an unordered pair.
The exponential product estimate justifies the linear combination of generators, and diagonal translations give both \(g\) and its required adjoint in the pair.
Finite coefficient approximation works in the tracial \(L^2\) norm by the displayed integral estimate with unitary multipliers.
The real logarithm handles the entire \(-1\) projection because it admits two equivalent real halves.
After moving the diagonal factors to the right, the full product \(U_mD_m\) converges to \(V\), where \(D_m\) is diagonal and \(U_m\) can be approximated by words.
The tracial \(L^2\) norm of column \(i\) of \(T_dU_m\) is invariant under right multiplication by \((D_m)_{ii}\).
Thus convergence of the column energies follows without needing \(U_m\to V\).

### Limits and arithmetic restrictions

The interval oscillations sum to at most the total variation of the decreasing function, yielding (2) and the \(L^1\) estimate for the step averages.
Mass \(1/d\) per entry gives total mass \(k\).
At fixed \(s\) the averaging error tends to zero before taking the infimum in \(s\).
Subtracting \(r\log s\) affects only the positive spectrum and the remaining integrands there decrease to \(\log x\) as \(s\) increases.
The infimum on any unbounded positive set therefore has the stated value, including for zero input and divergent negative integral.
For injective input each finite Gram matrix is positive definite and \(dr=N\), so taking the infimum in \(s\) first gives both formulas in (4).

Minimal clearing leaves no common odd prime divisor by the squared norm and no factor two by minimality or unit norm.
The finite left inverse preserves primitivity on every finite support, also after extension by right cosets.
Each batch has size \(4^{\ell-l_i}\) dividing the replication count \(4^\ell\).
The mixing coefficients have absolute value \(2^{l_i-\ell}\), so clearing by \(2^\ell\) produces signed copies on disjoint summands and preserves the energy before clearing.
Right translation of the columns avoids finitely many forbidden labels on both sides at once.
The resulting disjoint primitive columns give an integral left inverse on each array.
Replication preserves the empirical measure with the new weights, and diagonality now identifies the two costs whose unrestricted infima agree.
This proves preservation of the infima over varying \(d\), without claiming preservation of each old Gram determinant.
The sum of output energies is \(d\,\mathrm t(T^*T)\) at the new multiplicity, giving (5).

For the source comparison I checked [Example 3.2, p. 25, edition of 30 December 2026](../../literature/pdf/Ope26af--atc-2026-12-30.pdf#page=25) at the level of its definition, statement and application.
Both rectangular arrays \(D',S'\) over \(\mathbb Q\) have rank \(N\) and exactly \(N\) local unit divisors, giving \(\log N\) at distance one at every prime and positive scale.
The reference to [C2868 v1](../../claims/Yin_C_A2868_v1.md#statement) concerns the earlier approximation for sums of Gram blocks under its own hypotheses.
It supplies no premise for the exact price calculation.
No original source proof was audited.

### Scope of the torsion-free transfer

For an integer bound \(\|X\|_1\le L\), [C2865 v1, parts 1 and 4](../../claims/Yin_C_A2865_v1.md#statement) applies with \(M=L^2\) and \(\epsilon=1/4\).
Selfadjointness on the real site basis makes the transpose of the finite right inverse the required left inverse on the transposed restriction.
The extra measure is separated from zero, and \(\mathcal P(X^*X)=2\mathcal P(X)\) also for singular \(X\).
In the notation of C2865 an estimate \(\mathcal P(H)\ge -B\) therefore gives
\[
   \mathcal P(X)\ge -\tfrac12\bigl(B+rm\log(rk+M)\bigr).
\]
The size and coefficient bounds there are effective, the additional factors preserve torsion-freeness, and the same factors work at fixed complexity.
For a fixed template this construction can use its formal coefficient bound throughout.

[C1397 v1, Statement part 1](../../claims/Yin_C_A1397_v1.md#statement) gives individual finiteness and existence of a uniform finite lower bound at each bounded size and coefficient sum as the two equivalences.
With the order-one specialization used in C2870, these are the corresponding qualitative reductions to injective Gram inputs, and C2865 preserves injectivity.
The definition of \(\mathcal G_k\) is referred to as “the class above” in the supplied part of C1397 and lies outside that excerpt, so this review takes the indicated specialization as given.
The existence assertion covers template uniformity over the class since bounded size and coefficient sum give finitely many formal patterns after relabeling the finitely many group elements.

The cited part of C1397 gives no quantitative rule for turning a bound on injective Gram inputs into an explicit bound for arbitrary inputs.
The effective estimate through C2865 starts after that reduction when only injective tests are allowed.
Thus the last invocation supports the existence question at bounded complexity, while an assertion of explicit bound transfer through the injective restriction still needs a quantitative argument or a citation supplying it.
This limitation leaves the dyadic formulas and the reduction allowing singular inputs intact.
This review covers neither the supporting proofs nor completion of A0006.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |
| [Additional finding](#additional-finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2870 v1 statement](../../claims/Yin_C_A2870_v1.md#statement) | All hypotheses and conclusions, including the qualification on explicit bound transfer through the injective restriction. |
| [Finding](#finding) | [C2870 v1 argument](../../claims/Yin_C_A2870_v1.md#argument) | Whole argument and applications of the given inputs, with the C1397 limits above. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Comparison of trace, omitted zero and the lower-bound questions only. |
| [Finding](#finding) | [C2865 v1 statement](../../claims/Yin_C_A2865_v1.md#statement) | Applicability of the spectral and finite inverse conclusions. |
| [Finding](#finding) | [C1397 v1 statement](../../claims/Yin_C_A1397_v1.md#statement) | Part 1 only, with the stated limit on class identification and quantitative scope. |
| [Finding](#finding) | [AP18 U004](../literature/AP18/Yin_U004.md#statement-and-use) | Applicability of finite factor projection comparison. |
| [Additional finding](#additional-finding) | [C2870 v1 statement](../../claims/Yin_C_A2870_v1.md#statement) | Scope of testing injective inputs across all torsion-free groups. |
| [Additional finding](#additional-finding) | [C2870 v1 argument](../../claims/Yin_C_A2870_v1.md#argument) | Final transfer with the additional quantitative input identified below. |
| [Additional finding](#additional-finding) | [C1397 v1 statement](../../claims/Yin_C_A1397_v1.md#statement) | Class definition in the preamble and parts 1 and 2, especially (1) at subgroup order one. |
| [Additional finding](#additional-finding) | [C2865 v1 statement](../../claims/Yin_C_A2865_v1.md#statement) | Size, coefficient sum, nullity, finite inverse and upper bound for the logarithmic correction. |
| [Additional finding](#additional-finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Individual finiteness and explicit complexity bounds across the torsion-free class. |

## Additional finding

At 2027-01-01T04:19 UTC the same isolated reviewer received the [C1397 v1 preamble](../../claims/Yin_C_A1397_v1.md) and [part 2 of its statement](../../claims/Yin_C_A1397_v1.md#statement) as additional fixed inputs after recording the first finding.
The preamble identifies \(\mathcal G_1\) with all torsion-free groups because the normal subgroup of order one is trivial.
Use the unrestricted presentation option in parts 1 and 2.
Part 2 supplies the quantitative transfer missing from part 1 alone.
The last paragraph of C2870 cites part 1 explicitly, so the quantitative conclusion below relies on the additional reference to part 2, formula (1).

First suppose individual finiteness holds for all the injective tests with the finite left inverse property.
This follows in particular from any finite bound on those tests at bounded complexity.
Applying C2865 to \(X^*X\) for each injective Gram matrix \(X\) on \(\mathcal H_1\) preserves injectivity and gives \(\mathcal P(X)>-\infty\) by the finite correction above.
Thus C1397 part 1 gives individual finiteness on \(\mathcal G_1\) and hence the rank lattice required by part 2.
The rank hypothesis is available before the quantitative step.

Let \(F(p,h)\) bound the loss on the restricted injective tests at sizes at most \(p\) and coefficient sums at most \(h\), taking a finite maximum if the given bound is for exact parameters.
For a matrix \(T\) of size \(n\) and coefficient sum at most \(L\) with \(L\) integral, take \(k=D=1\) in C1397 (1) and set \(R=9(n+L)^2\).
The resulting injective Gram matrix \(B\) has size at most \(n\), coefficient sum at most \(R\), and
\[
   \mathcal P(T)\ge \tfrac12\mathcal P(B)-\tfrac n2\log R .
\]
Use C2865 with \(A=B^*B\), \(M=R^2\), \(\epsilon=1/4\), and write \(a,b=a+1\) for its parameters \(r,k\).
The resulting injective \(H\) has size at most \(bn\), coefficient sum at most \(nab^2+bM\) and correction at most \(an\log(ab+M)\).
Since \(\mathcal P(H)=2\mathcal P(B)+E\), the transferred bound is
\[
  \mathcal P(T)\ge
  -\frac{F(bn,nab^2+bM)+an\log(ab+M)}4-\frac n2\log R .
\]
All parameters are effective in \(n,L\) given \(F\).
This verifies the explicit implication across the torsion-free class with the enlarged input scope.
It gives no bound on its own, no preservation of a prescribed group through C1397 and no guarantee of the same growth rate.
The checks concern applicability of the supplied statements only.
