---
author: Yin
---

# Independent review of the dyadic series on the original lamp sites

## Finding

At 2026-12-29T11:24 UTC I independently checked for Yin the entire statement and argument of [C2316 v1 as proposed](../../claims/Yin_C_A2316_v1.md#decision-initial).
I worked in a separate agent context with no role in the development, using the fixed proposal, the A0002 question and the mathematical inputs listed below.
I received no development discussion, author defense or prior review conclusions.
I find the equivalences, both constructions and the integral matrix conclusion proved at their stated scopes.

### Scalars, strings and singular mass

Under the domain assertion, C2189 gives rank one for every nonzero difference of rational scalars, so simultaneous approximation forces eventual equality.
The sign bound in C2197 gives finite negative logarithmic integral for a bounded integral scalar after omitting zero, and division by a positive integer adds at most the logarithm of that integer to this integral.
If the assertion fails, the one-entry tuple \((1/2)\) in C1402 has sum strictly below one.
The resulting scalar square has a nonzero integral right annihilator \(x\), so \(xx^*\) is nonzero, positive and orthogonal to that square.
In the group of order two both \(1+u\) and \(1-u\) have rank one half.
The restricted lamp sum and shift give a finitely generated amenable group in both cases and preserve torsion-freeness in the first.
These choices precede the choice of \(\eta\).

Multiplying the independent site supports and translating back by \(S^{-j}\) gives the displayed \(F_j,I_j\).
At unequal lengths the shorter right endpoint conflicts with an interior site in the longer final support, and the shorter left endpoint does so for the initial supports.
Site zero separates the two families.
The two diagonal blocks of the square of \(Z_j+Z_j^*\) therefore give equal positive singular masses, each of total weight \(b^2 2^{-j}\).
The omitted weights sum to (5).
The word lengths grow at most linearly, whereas \(2^{-m_j}\) absorbs the exponential bound on the coefficient sum even after decreasing the exponent in (2).
The disjoint nonzero heights preserve dyadic coefficients, so the very same truncations satisfy both requirements on the limit.

Conditioning on the nonzero product leaves the product of the separately conditioned laws.
Their negative logarithmic parts have finite means by C2197, since the two conditioning masses are positive.
For \(l_j\ge 2v\) the norm correction is at most \(l_j/2\) for all sufficiently large \(v\), uniformly in those indices.
For \(l_j<v/2\) the sum of the negative parts must reach \(v/2\) to contribute.
The mean bound then costs \(O((j+1)/v)\) per conditional law, hence \(O(v^{-1})\) in total.
Both geometric tails beginning at the cutoffs \(2v\) and \(v/2\) have order \(v^{-\eta}\), including the rounding of \(m_j\).
This proves the estimate in (3) even at \(\eta=1\), where the integral in the second test still diverges.

### Excluding descent

The kernel of \(1-SA\) is contained in the range of every power of \(SA\), whose ranks tend to zero.
Finiteness gives the actual inverse, and the geometric remainder factors through the next power.
The unweighted sum defining \(Q\) thus agrees in rank with the orthogonal sum, without a norm bound on its blocks.
The cut by \(q_0\) kills \(Y^*\) and retains \(Y\).
Blockwise relative inversion gives \(YQ^\dagger=\sum_j r_jF_j\).
The ordinary eigenspaces alone contribute at least
\[
                  b^2\log 2\sum_{j\ge1}2^{-j}m_j=\infty
\]
to C2294 (1), since the \(r_j\) are distinct and \(m_j\ge 2^j\).
All operations used for this extraction are available in the complex regular closure if \(T\) belongs to it.
Right cosets preserve the computation in any overgroup satisfying the integral sign bound, which C2197 supplies on \(L\).

### The actual division expression

The two free copies of \(A\) meet the complementary rank condition of C248 v2 (10), so the output is the original kernel projection in the first free factor.
The two free copies of that fair projection meet the hypotheses of the flip calculation in C491, also in the example with torsion.
Conjugating a diagonal event by a site involution \(V_i\) interchanges its two values since \(D_i\) commutes with the event and the other sites.
This applies to the six preliminary changes and their reversal.
The shifts used to read gaps and their successors remain group unitaries.

For \(r_j\) the bit length is \(O(2^{j/\eta})\), so C2307 gives \(\log_2(N_j/n_j)\le (1-10^{-9})j/\eta+O(1)\) with slope strictly less than one.
The polynomial size bound gives \(\log_2 N_j=O(1+j)\).
Thus the address allocation in C2309 v2 fits, and the quadratic instruction count fits the three cycles for all sufficiently large retained indices.
The omitted finite part includes any exceptional initial values.

For each fixed address set the unitary flips give matrix units with equal diagonal weights and a separate faithful copy of the input coefficient algebra.
The product of the \(D_i\)'s is an affiliated unit and fixes the diagonal and those coefficients by conjugation.
Each routing layer is carried to \(1-J+V_iJ\), using the involution itself.
The variable site permutations only select the required copy in this formula.
Thus the padded matrix and its actual inverse are conjugated by the same unit, leaving the prescribed scalar corner unchanged.
No adjoint of a substituted flip is used as its inverse.

The two-gap tests of C2312 still recognize precisely the retained orbits because they read only the track projections and shifts.
At each fixed time the evaluated instructions act in the data and address group independently of the time rotation.
Consequently the advance stopped at the last position is nilpotent on each retained orbit, and the inverse with identity on the complement exists.
The rotation correction in C2309 v2 gives the similar padded matrix on each start.
There the matrix is invertible by the preceding similarity, so identity padding off the starts gives the second actual inverse.
These arguments only require zero kernel on each reducing piece.
The subsequent address compression lies within the scalar corner and different index gaps have vanishing cross terms.

The site identifications match copies of the entire site group, so the output returns to the prescribed projections.
Conjugation by \(V_0\) fixes all positive sites and supplies the complementary marker.
The group operations preserve torsion-freeness when required, and restriction to the subgroup generated by \(L\) and the finite expression labels preserves all actual inverses by right cosets.
Each \(F_j\) lies under the corresponding positive-site event, giving \(XQ=Y\), hence the claimed membership by adjoint closure.
This witnesses failure of both restricted tests whenever A0002 fails.

Finally the positive-site events exhaust the identity and every value of \(X\) is positive, including \(r_0\).
The tail weights \(2^{-j-1}\) give the same order \(v^{-\eta}\).
The linear system and spectral comparison in C347 v3 use only actual inverses and bounded final output here, independently of the sofic hypothesis of its Brown measure result.
Elimination leaves zero kernel.
Clearing rational denominators translates \(v\) by a constant, and a fixed matrix trace normalization only changes the lower bound constant.

### Scope and sources

I checked the cited mathematical interfaces at the fixed inputs below and found no missing source for an additional substantive step in C2316.
I used those inputs at the indicated scopes without independently reauditing their full proofs or external sources.
This finding covers the conditional and torsion examples and the two tests, with no Task completion assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2316_v1.md#statement) | All quantifiers, restricted tests, (1)–(5), integral realization and torsion case. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2316_v1.md#argument) | Whole proof including the modified computation on the original sites. |
| [Finding](#finding) | [Initial decision](../../claims/Yin_C_A2316_v1.md#decision-initial) | Fixed proposal and its selected inputs. |
| [Finding](#finding) | [A0002](../../tasks/Yin_T_A0002_v2.md#contract) | Meaning of the amenable domain assertion only. |
| [Finding](#finding) | [C2189](../../claims/Yin_C_A2189_v1.md#decision-reviewed-two-letters) | Scalar injectivity in the amenable domain case. |
| [Finding](#finding) | [C2197](../../claims/Yin_C_A2197_v1.md#decision-reviewed-common-kernel-determinants) | Sign for amenable groups and finite negative logarithmic means. |
| [Finding](#finding) | [C1402](../../claims/Yin_C_A1402_v1.md#decision-reviewed-scalar-windows) | Rank-half square and integral right annihilator under failure of A0002. |
| [Finding](#finding) | [C2294](../../claims/Yin_C_A2294_v1.md#decision-reviewed-eigenvalue-heights) | Height bound for the extracted regular operator. |
| [Finding](#finding) | [C248 v2](../../claims/Yin_C_A0248_v2.md#decision-reviewed-all-real-nullities) | Formula (10) with free complementary supports. |
| [Finding](#finding) | [C2307](../../claims/Yin_C_A2307_v1.md#decision-reviewed-rational-corners) | Injective sparse inputs, scalar inverse corner and size bounds. |
| [Finding](#finding) | [C2309 v2](../../claims/Yin_C_A2309_v2.md#decision-reviewed-return-corners) | Track and address construction, instructions, compression and site identifications. |
| [Finding](#finding) | [C2312](../../claims/Yin_C_A2312_v1.md#decision-reviewed-full-partition) | Bit length, orbit test and both actual inverse domains. |
| [Finding](#finding) | [C491](../../claims/Yin_C_A0491_v1.md#decision-reviewed-torsion-free-circuit) | Affiliated flip similarity and group operations. |
| [Finding](#finding) | [C347 v3](../../claims/Yin_C_A0347_v3.md#an-actual-linear-system-and-its-spectral-comparison) | Schur system, kernel and unnormalized singular mass comparison. |
