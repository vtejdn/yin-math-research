---
author: Yin
---

# Independent review of the exact growth criterion for p-adic Fourier uniqueness

## Finding

At 2026-12-14T12:42 UTC I independently reviewed for Yin the entire [C606 v1 candidate](../../claims/Yin_C_A0606_v1.md#decision-initial) of 2026-12-14T12:38 UTC.
The unfiltered Git blob was `c1902bb2321d8f68dca3086dded8d0c59fe595fe`.
I worked in a separate agent context and took no part in developing the proof.
I received the locator, hash and scope without development dialogue, author defenses or prior findings on the candidate.
I formed my findings from the candidate, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract), the project arguments and the original source passages before consulting the supporting project reviews and R508 for format.

**The four conditions are equivalent, and (3) holds on every locally finite \(p\)-group even with zero first reduction and no growth restriction.**
The convergent case gives ordinary integers with identity coefficient one for the eventual bound.
Scaling to meet all precisions preserves nonvanishing and sacrifices that normalization.
The example is outside the rational value ring and leaves the lower bounds in A0006 open.

### The correction and choice of densities

The monic cyclotomic presentation gives the indicated integral power basis.
The uniformizer \(D=1-\zeta_{p^m}\) has valuation \(1/d_m\), also for \(p=2\).
For \(\zeta,\xi\in S_m\) with \(\zeta/\xi\) of order \(p^l>1\), the factor \((\zeta-\xi)/(1-\xi)\) contributes \(1/d_l-1/d_m=\sum_{j=l}^{m-1}p^{-j}\) to the valuation in C597.
Counting selected positions in each nested interval of length \(p^j\) loses at most one per interval, so summing gives (4) with total loss at most \(1/(p-1)\).
A selected zero trivially satisfies the bound.

Since \(q<d_m<p^m\), no \(\xi\) in the product has \(\xi^q=1\).
The geometric sum multiplied by \(T-\xi\) gives \(T^q-\xi^q\), and \(1-\xi^q\) divides \(p\) by the cyclotomic identity at one.
This proves the coefficient ring assertion for the inverse of degree less than \(q\) separately from its valuation estimate.
After \(T=1+DV\), the modulus divided by \(D^q\) is monic and reduces to \(V^q\) since \(v\big(\binom qj D^{j-q}\big)\ge 1-(q-j)/d_m>0\) for \(0<j<q\).
The assertion includes \(q=1\) with no intermediate terms.
The transformed \(F\) has integral coefficients and constant term one, so multiplication is invertible in the residue algebra and hence over \(O_m\) by its unit determinant.
The inverse has constant term one by evaluation at zero.
Returning to \(T\) costs at most \((q-1)/d_m\), and at a lower root \((\zeta-1)/D\) reduces to zero.
Thus (5) controls both the coefficients and every lower level, including the levels beyond the congruence.

Convergence of the series in (1) forces \(N(k)\) to tend to infinity.
Eventually \(m'_k\) is comparable to \(1+\log_p(1+N(k))\), so the sum of the increments \(3/m'_k\) can be kept below \(1/2\).
The independent loss \(E\) is finite with arbitrarily small tail since \(q_m/d_m=O_p(p^{-m/2})\).
For \(s\le n\), each increment with \(m'_k<s\) occurs for exactly \(m'_k\) earlier indices in \(\sum_{j<s}(\lambda_s-\lambda_j)\).
This gives three per index \(k\) even if many levels coincide.
For count \(c\ge1\) the resulting valuation in (6) is at least \(3c-1/(p-1)-E>3c-2\).
For count zero all factors through \(s\) equal one, and later factors have unit values there.
These checks include \(p=2\).

For \(m\ge2s\) the congruence is exact at \(\zeta\in S_s\).
Stabilization on each finite level together with (6) gives uniform convergence of the zero extensions, since the count tends to infinity with \(s\).
For \(h\in\mathbb Z_p\) the cyclic sum retains every exponent congruent to \(-h\bmod p^n\), each with multiplier \(p^n\).
Even with repeated residues its valuation is at least \(n/2-E\) by the coefficient bound.
Summation against \(\zeta^h\) has norm at most one on families tending to zero, proving (7).

### Integer coefficients and the four conditions

Stabilization gives \(b_\zeta\in\mathbb Z[1/p,\zeta_{p^{2s}}]\).
The power basis coordinates lie in \(\mathbb Z[1/p]\cap\mathbb Z_p=\mathbb Z\), and applying the same integral basis to \(p^{-k}b_\zeta\) gives coordinatewise divisibility whenever \(v(b_\zeta)\ge k\).
For \(k\ge2k_0\) and \(s>m'_k\) monotonicity gives \(c\ge k-k_0+1\), so \(3c-2\ge k\).
Multiplication of the second label by \(\omega\) stays in \(\Gamma_{2m'_k}\) on this tail.
Both families therefore have finite counts, and the rectangle contains at most \(p^{3m'_k}\le N(k)\) pairs.
The identity row after subtraction is \(\delta_1-\delta_\omega\).
Multiplication by \(p^j\) makes the first \(j\) reductions zero and replaces the later counts by \(n_a(k-j)\le n_a(k)\).

The factor \(1-\omega^l\) kills the characters with \(l\in p\mathbb Z_p\).
For a unit \(l\), the compatible isometric automorphism fixes the integer coordinates and maps \(\zeta^{h/l}\) to \(\zeta^h\).
Thus (7) covers the other characters.
Every pushed family and each further push by \(p^i\)-th powering has finite counts and coefficients in \(\mathbb Z_p\).
At each precision monic division by \(\Phi_{p^m}\) on a level containing its support has zero remainder by the free basis.
The quotient degree below \(p^{m-1}\) forces constancy on \(\Gamma_1\)-cosets, including the zero cosets outside this level.
Passing to all precisions before cancelling \(p^i\) gives constancy of the original pushed family on \(\Gamma_{i+1}\)-cosets from that on \(\Gamma_i\)-cosets.
Constancy on the whole infinite group forces zero, proving (2).

For abelian \(H\) under \(P^*\), bounded powers with \(r=0\) in (8) give integral scalar values after division by \(p^k\) on every finite subgroup containing the support modulo \(p^k\).
The omitted tail has valuation at least \(k\) before division, so all Fourier values vanish.
Conversely a character on \(F^{r+1}\) restricts along each diagonal to a character on \(F\) extending to \(H\).
Vanishing gives integral values for each generator and hence for the whole algebra.
The separating finite character group has sum zero at every nonidentity label, so summing against an inverse label recovers its coefficient times the order of the character group.
This single denominator works for all products.

An eventual upper bound preserves the divergence needed in C597 (2) and C601 (2) by comparison.
The first applies to the \(K\)-valued Fourier data on arbitrary abelian \(p\)-groups.
The second uses only the algebraic hypotheses on a locally finite \(p\)-group, with both precision costs chosen before the finite subgroup.
Thus (1) gives conditions 2 and 4.
Regrouping gives the implication from 2 to 3, and the abelian calculation gives that from 4 to 3.
The constructed family contradicts 3 whenever (1) fails.
Dyadic blocks in the sample series have sums comparable to \(j^{-1-\varepsilon}\) and \(j^{-1}\), respectively, for \(2^j\le k<2^{j+1}\).
Normalizing a pivot to \(I-pZ\) in the completion and truncating through \(Z^{k-1}\) gives words of length at most \(k+1\) including the two outer labels.
Hence the exponential count bound in C597 (7) applies without an analytic determinant hypothesis and excludes this example from the rational value ring.

### Strict tests

For failure of \(P^*\) the argument of C603 starts here with the unbounded algebra itself.
With \(N=H\) and \(t=1\), the distinct auxiliary cyclic labels separate the diagonal copies of the given reduction.
Boundedness of the powers over \(\mathbb Z_{(p)}\) would persist on taking their \(\mathbb Z_p\)-span and would bound all mixed products, a contradiction.
The minor argument in C595 at a nonzero normalized limit supplies \(eK^q\supseteq p^{-1}e\mathbb Z_{(p)}E\) for the finite subgroup \(E\) of C603.
Consequently the tail terms in C603 (8) occur below the diagonal blocks or have zero reduction on returning to the first block, including \(q=1\).
The column identity retains its formal right side before any substitution.
None of these steps uses a unit coefficient of \(a\).

In fact every excluded label in \(H^l\times J_0\) has a nonidentity \(J_0\)-component of order prime to \(p\).
Raising the label to the order of its \(H^l\)-component gives a nontrivial element of order prime to \(p\) in its normal closure.
Its cyclic subgroup realizes the third alternative in C602, so no increasing orders are needed here.
The averaging identity \(E'k'E_{\rm init}=E'k'\) transports the formal right side under the prescribed multipliers, and \(zV^*=z\) cancels the added constant.
The disjoint coordinates retain a nonzero rational row even for an empty list of excluded labels.
The diagonal blocks of the lift are identities since the product defining \(h_{n'}\) is empty.
The integral lower triangular lift thus has full rank and zero logarithm on its finite support subgroup.
The positive rank of the row yields C603 (6) for sufficiently small rational \(\epsilon>0\) after counting the terms.

Conversely all test data and both lifts fit inside \(E=F^r\times J\) by local finiteness.
Right cosets preserve the regular ranks and logarithm.
At precision \(k+1\), C601 (4) bounds mixed products of all the required word maps together, including inverse words.
The trace calculation there charges one factor of the group order per output and one for coordinate zero, independently of the number of slots in a product.
Projection off coordinate zero sums coefficients over fibres, and convolution over \(J\) uses only sums of products inside the same bounded algebra.
This yields one full lattice preserved by all of (10) and the integral group algebra.

Substitution of \(-p^{-k}\Delta_i(a_k)\) kills the right side of the formal identity.
Its difference from the lift of \(\Delta_i b_k\) is \(-p\) times (10), and the same holds for the adjoint.
Consequently (9) gives both congruences on this lattice without requiring an orthonormal lattice basis.
In the finite regular representation \(PW(y)=0\) bounds the rank of \(W(y)\) by \(dt-f\), and the factors \(U,V\) cannot increase it.
All these ranks agree over \(\mathbb Q_p\) and \(\mathbb C\) by rational minors.
Every minor of order \(h\) of \(A\) requires at least \((h-j)_+\) difference columns, as does each minor of \(A^*\) using \(B^*\).
Expanding each principal minor of \(A^*A\) over the intermediate indices therefore gives valuation at least \(2(h-j)_+\).
The sum is invariant under the basis change and equals the positive integer product of the nonzero squared singular values in the group basis, with empty product one.
Its real logarithm is \(2t\mathcal P_L(A)\), so
\[
 \operatorname{rk}_L A+\operatorname{rk}_L P-d
 =\frac{h+f-dt}{t}\le\frac{(h-j)_+}{t}\le\frac{\mathcal P_L(A)}{\log p}.
\]
This rules out every strict test, including when \(a=0\), and completes (3).

### Sources and limits

I checked Fresnel and de Mathan in the 1978 journal edition, pp. 229–236.
Lemmas 2–3 give the distributed zeros and valuation estimates, and Lemma 1(a) gives the finite coefficient calculation for a representative of degree below the group order.
Lemma 5 and the proof of Theorem 1 use power substitution.
C606 proves its correction and sum over repeated residues directly and uses no nilpotence conclusion.
I checked Hungerford IV.3.9 and its proof on pp. 195–196 of the retained printing and accept the extension property since \(\Gamma\) admits \(p\)-th roots and every power prime to \(p\) acts bijectively.
The determinant expansion is elementary here and C347 v6 supplies a comparison only.

I compared the project interfaces with the supporting findings below.
Restoring the original decision selectors and omitting later assessments in memory reproduced the reviewed candidate hashes for C597, C600, C601 and C603.
I found no unresolved mathematical dependency or source attribution issue for these uses.
I did not re-audit unrelated analytic or group-theoretic results in those claims, assess novelty or review completion of A0006.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0606_v1.md#decision-initial) | Open decision of 2026-12-14T12:38 UTC and all selected inputs at their actual uses. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0606_v1.md#statement) | All four conditions, examples, normalizations, eventual and all-precision bounds and the exclusion from the rational value ring. |
| [Finding](#finding) | [Strict tests](../../claims/Yin_C_A0606_v1.md#a-criterion-for-the-finite-tests) | Both directions of (3) for arbitrary completed elements, abelian equivalence and exact growth criterion for nonzero families. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0606_v1.md#argument) | Whole argument including (4)–(10), all limits, integral descent, product algebras, formal identities, both lattice congruences and the logarithmic comparison. |
| [Finding](#finding) | [C597](../../claims/Yin_C_A0597_v1.md#decision-reviewed-sparse-fourier) | Fourier uniqueness (2), integral bases, automorphisms, distributed zeros (4), cyclic recovery and exponential bound (7) as in [R545](Yin_R_A0545_v1.md#finding). |
| [Finding](#finding) | [C601 words](../../claims/Yin_C_A0601_v1.md#word-maps-in-the-simultaneous-bounds) | Mixed word products (4), inverse words and the lattice at one precision as in [R549](Yin_R_A0549_v1.md#finding). |
| [Finding](#finding) | [C601 uniqueness](../../claims/Yin_C_A0601_v1.md#statement) | Algebraic implication (2) for the actual count sequence under the divergent sum. |
| [Finding](#finding) | [C603 data](../../claims/Yin_C_A0603_v1.md#finite-tests-for-a-completed-element) | Exact data (4)–(6), with the first reduction and count assumptions removed as specified in C606. |
| [Finding](#finding) | [C603 existence](../../claims/Yin_C_A0603_v1.md#existence-of-a-strict-test-before-any-determinant-assumption) | From the unbounded algebra through the formal row (8) to the strict inequality as in [R552](Yin_R_A0552_v1.md#finding), specialized here to locally finite \(p\)-groups. |
| [Finding](#finding) | [C600](../../claims/Yin_C_A0600_v1.md#the-simultaneous-bounds) | All quantifiers, arbitrary lifts and mixed products in the definition of \(P^*\). |
| [Finding](#finding) | [C595](../../claims/Yin_C_A0595_v1.md#a-row-from-consecutive-powers) | Idempotent, minor and successive lattice argument through (7) used by C603. |
| [Finding](#finding) | [C602](../../claims/Yin_C_A0602_v1.md#keeping-the-annihilator-fixed) | Third alternative, averaging projections, fixed row and the empty product for the diagonal in C603. |
| [Finding](#finding) | [C592](../../claims/Yin_C_A0592_v1.md#from-character-values-to-coefficient-sums) | Finite character orthogonality and monic division for cyclic pushforwards. |
| [Finding](#finding) | [C587](../../claims/Yin_C_A0587_v1.md#rational-operations-and-powers-of-a-prime) | Normalizing the pivot and expanding in the completion for C597 (7). |
| [Finding](#finding) | [Hun74](../literature/Hun74/Yin_U003.md#proof-audit) | IV.3.9, pp. 195–196, for extension into the divisible group of roots. |
| [Finding](#finding) | [FM78](../../literature/pdf/FM78.pdf#page=6) | Theorem 1 and Lemmas 1–3 and 5, pp. 229–236, for the method and the estimates in C597. |
| [Finding](#finding) | [C347 v6](../../claims/Yin_C_A0347_v6.md#the-singular-product-on-an-open-time-chain) | Comparison of maximal minors with the singular product in the original group basis. |
| [Finding](#finding) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) | Regular trace with the matrix sum, omitted zero and the remaining scope of the Task. |
