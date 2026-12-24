---
author: Yin
---
# Fixed weights in coefficient corners and logarithms of a translated power

## Finding

At 2026-12-24T01:20 UTC an isolated agent for Yin independently checked the full statement and argument of [C1531 through its initial decision](../../claims/Yin_C_A1531_v1.md#decision-initial), dated 2026-12-24T01:18.
The reviewer had no part in development and received the proposal and its mathematical prerequisites without proposer discussion, defenses or previous findings on this submission.
The estimates (1)–(3) pass.
The polynomial conclusion also follows on the stated premise of C1530, whose proof lies outside this review.

### Corner operations and descent

Both support projections of \(D=cg\) are \(P\) by the corner inverse identities.
The spectral inverse of \(|D|\) on \(P\), extended by zero, is over \(K\) because \(D^*D=g^{-1}c^*cg\) is.
It has integrable positive logarithm by the corner inverse hypothesis and trace restriction.
Thus multiplying by it gives a homogeneous polar unitary on \(P\), and the inverse of \(D\) has inverse degree.
Right multiplication by a common adjoint polar unitary leaves all output Grams unchanged, including that of the sum.
This justifies normalization even when a group lift by itself does not preserve \(P\).

The levels compare whole coefficient blocks, so deleting strict edges preserves the prescribed source and range projections as bounds.
On zero extensions the extra zero singular values contribute zero to \(\Phi\).
Consequently the corner comparison uses the common additive term \(\tau(P)\log t\) in \(L_t\), or the sum of those terms on the cover.
The ordered coset selection therefore gives its chosen label, and either sign of cyclic height selects the corresponding summand in a binomial.
The induced trace multiplies by the index \(d\) since all \(d\) representative diagonal traces coincide.
Right translation by the covering subgroup preserves comparisons and normality of \(K\) keeps the coefficients over \(K\), also for nonnormal covers.
After trace restriction back to the ambient algebra, conjugation by \(\operatorname{diag}(z_s)\) sends each \(P_s\) to \(P\) and each retained block to its original label.
Hence cycle elimination takes place on one corner and the nonidentity returns have infinite order, giving nonnegative residual logarithms for the fixed matchings.

In the three-path comparison the regularizer on the final block survives the lower shear unchanged when the other regularizing blocks are discarded.
One can compare before congruence, where the larger positive matrix has bounded inverse.
Logarithmic multiplicativity and the unit shear then give the same \(t\) in the Schur complement bound.
In the order of the four rows of C1502, the isolated labels, extra matching and backward pivots give count vectors \((3,1,0),(4,3,2),(2,0,2),(1,1,2)\) in label order \(A,B,C\).
Adding a signed path row cancels its own backward pivots and leaves a matching of size \(5,10,5,5\), respectively.
Each signed occurrence matrix has absolute column sums three.
Thus the maps of C1526 preserve the simplex and contract by at most \(3/5\), with no choice depending on the projection or coefficients.
For \(0<t\le1\) the remainder after \(k\) steps is bounded below by \((\tau(P)\log t-3^k\|l_0\|_1)/5^k\), where \(l_0\) lists the three finite initial logarithms.
This tends to zero at fixed \(t\), and the integrable upper bound at one permits the subsequent decreasing limit.

### The power and the polynomial test

The intertwining identity gives \(T^np=apa^{-1}T^n\) and likewise for every coefficient, so \(S\) commutes with the coefficient algebra.
The lower block equations propagate \(v_j=T^j v_0\), making the first row \((S-wI)v_0\) on \(p\).
For \(n=1\) the two contributions add in the sole diagonal block.
The eliminated triangular part has logarithm zero.
With the inherited trace the diagonal contributes \(\tau(p)\log|w|\), while the signed cyclic maps for the two lifts are unitary before scalar multiplication and have support trace \(n\tau(p)\).
This yields exactly (2).

For \(u=g^{-1}h\) and \(m\ne0\), the coset \(Ku^m\) misses the identity, so \(\tau(p_j u^m)=0\).
Since \(u\) commutes with \(p_j\), its compression has Haar law under the normalized trace.
The circle mean is finite even when \(|\alpha|=|\beta|\), where the single logarithmic singularity is integrable.
Identification by \(g^j\) preserves each factor's singular law and leaves only the unitary \(a^{-1}g^n\) on \(p\) as a final multiplier, giving (3) by multiplicativity.

The inclusion of \(\mathcal N(K)\) in \(\mathcal N(\Gamma)\) preserves the regular trace and \(S\) is bounded.
The one-variable factorization condition of C1530 is automatic.
On every nonzero central projection the extra term in (2) is nonnegative, and (3) supplies the required zero lower bound at the root of the monic test \(z\), since \(\log^\#0=0\).
The weights \(\theta_0,1-\theta_0\) at this test and infinity allow either endpoint after omitting zero weights.
With the stated integral determinant hypothesis this gives maximum scalar rank and nonnegative omitted-zero logarithm at zero cost.

### Sources and limits

The cited interfaces suffice at their indicated scopes.
The [Haagerup–Schultz source record](../literature/HS07/Yin_U001.md#affiliated-logarithms) used by C513 covers finite tracial algebras, so normalizing a nonzero corner trace and then rescaling the logarithm is valid.
The scalar circle computation is supplied in C1519.
I found no missing source for the new deductions and did not re-audit the original source proofs, the finite enumeration underlying C1501 or the proof of C1530.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1531_v1.md#statement) | Both quotient hypotheses, uniform weights in arbitrary coefficient corners, (2)–(3) for every nonzero coefficient projection and the conditional polynomial conclusion. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1531_v1.md#argument) | Whole argument from homogeneous polar normalization through the projection chain and the application of the one-variable test. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Logarithmic ring, inversion, multiplicativity and shears with inherited traces. |
| [Finding](#finding) | [C1425](../../claims/Yin_C_A1425_v1.md#decision-reviewed-ordered-cosets) | Equal-level deletion (5) for zero extensions and positive logarithm comparison. |
| [Finding](#finding) | [C1499](../../claims/Yin_C_A1499_v1.md#decision-reviewed-homogeneous-blocks) | Induction, trace scaling and cycle binomials of infinite order degree. |
| [Finding](#finding) | [C1501](../../claims/Yin_C_A1501_v1.md#decision-reviewed-small-covers) | Nonnormal cover selection and applicability of the four exceptions. |
| [Finding](#finding) | [C1502](../../claims/Yin_C_A1502_v1.md#decision-reviewed-three-paths) | Regularized elimination and the four count and path comparisons in the corner. |
| [Finding](#finding) | [C1503](../../claims/Yin_C_A1503_v1.md#decision-reviewed-three-term-descent) | Ordered cosets, normalization and continuation within two-generator subgroups. |
| [Finding](#finding) | [C1519](../../claims/Yin_C_A1519_v1.md#decision-reviewed-reduced-potentials) | Scalar circle formula including equal moduli. |
| [Finding](#finding) | [C1526](../../claims/Yin_C_A1526_v1.md#decision-reviewed-fixed-weights) | Fixed terminal choices, matching counts, contraction and infinite descent. |
| [Finding](#finding) | [C1530](../../claims/Yin_C_A1530_v1.md#decision-initial) | Statement only, at 2026-12-24T01:16, applied with one bounded variable and the monic linear test at zero cost. |
