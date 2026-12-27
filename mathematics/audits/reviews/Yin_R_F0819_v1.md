---
author: Yin
---

# Nearby centered laws, rank loss and escaping eigenvalues

## Finding

On 2026-12-27T19:57 UTC an isolated agent for Yin independently checked the complete [nearby-laws candidate](../../claims/Yin_C_F0815_v1.md#decision-nearby-laws-candidate) dated 2026-12-27T19:53.
The reviewer had no part in developing the proof and received the fixed candidate, its specified mathematical inputs and the applicable rules.
No proposer discussion, defense or earlier review was consulted.
The review covers the whole argument and its uses of the fixed results below, without a new audit of their entire antecedent chains.

**Verdict.** The argument establishes the stated claims at their respective scopes.
I found no unresolved mathematical gap.
At the cubic drift the proof guarantees at least one escaping eigenvalue.
The count at scale \(L\) uses almost every fixed drift in \([0,1]\) for the chosen deterministic sequences.
The negative matching result concerns the specified primary lists and ordinary axes.
Weak convergence at resonance and the general Task remain undecided by this argument.

### Coupling and kernels

The smaller root satisfies \(d=k^2+O(k^4/n)\), so both laws have \(d\to\infty\) and \(d=o(\log n)\).
The radical is strictly increasing here and each algebraic target excludes at most one possible perturbed degree.
A shared uniform per strict upper entry gives summable disagreement probabilities over the 57 letters.
The two atom values and their derivatives have polynomial bounds throughout the intervening interval.
These estimates require no independence across sizes.

In the fourteen letters of (29), the two-star absence cost has logarithm \(-14(2k+2)d+o(1)\).
The other factors have logarithm \(\log n+O(k\log(2+k))\).
This gives the claimed lower exponent uniformly up to the stated cutoff and exponent \(1-o(1)\) below that scale.
One edge change affects at most two components in the count.
The bounded Bernoulli increments with total variance bound \(O(nd)\) therefore give summable relative-error tails.
Each component supplies a different leaf support with sum \(2k\), so the functional is nonzero and the indicated matching obstruction applies.

In the hatted model the first two equations already force \(y=0\).
Indeed, writing \(B(t)\) for the full integer pencil (27), the imaginary part of its quadratic form gives \(\ker B({\rm i})=\ker B(0)\cap\{y=0\}\).
A maximal minor there stays nonzero at transcendental \(\hat\lambda\), and the intersection persists.
On agreement of indicators this gives \(K_1=K_0\cap\ker J_y^*\), hence \(r=\dim J_y^*K_0\) by (15) and (29).
The disjoint leaf supports give the lower bound on \(r\), and the common support estimate gives \(r=o(n)\).
The zero functional removes precisely the common subtraction in (17).
The strict numerator and the hatted spectral conclusions persist at each fixed real drift used here because the row and column units stay available and the substituted scalar Schur complement still has coefficient \(-1\) on the level.
The free lower bound from the two disjoint differences per input is unchanged.

### Fixed drift

Clearing \(Q\) by \(nk\) works because \(np\) is integral over \(\mathbb Z\) with degree at most two.
The field norm of a nonzero cleared maximal minor and the polynomial entry bounds under all embeddings give a lower bound \(\exp(-O(n\log n))\) for the original minor.
The product of positive singular values dominates its modulus.
Their positive logarithms sum to \(O(n\log n)\), so the sum of their negative log parts has the same bound.
Rank approximation transfers this bound on the positive log parts of the pseudoinverse to \(R_n-zI\) uniformly on the disk.

For the hatted matrix, the input \(I_y v\) is orthogonal to the left kernel by (15).
The identity rows force the last three solution slots to vanish.
Eliminating the six outputs of \(\widehat T\) and imposing orthogonality to its kernel gives exactly the negative inverse compression in (34).
Consequently the quadratic matrix coefficient \(H\) is positive semidefinite.
A leaf tests a unit coordinate against a column whose image has norm \(\sqrt{2k}\,|1-k/\hat\lambda|\).
The singular value inequality bounds that diagonal entry of \(H\), and hence its trace, from below by \(\exp(2n^2-O(\log n))\).

The coefficient extraction at nullity \(\nu\) is valid at \(\hat w\) by the finite singular value decomposition, including zero singular values.
No quotient at the rank change \(w_0\) is needed.
Each cleared affine entry is quadratic or lower in \(w\) over \(\mathbb Z[\sqrt n,u]\), and both trace terms use at most \(2N+2\) affine factors.
Permutation expansion, the polynomial number of choices per factor and binomial translation give the stated \(\exp(O(n\log n))\) conjugate bounds after clearing by \(k^{Cn}\).
In particular \(k w_0\) satisfies \(x^2-\sqrt n\,x+k^2=0\).
The field degree before adjoining \(u_0\) divides four, so the extension degree upon adjoining \(u_0\) is three.
At the first joint nonzero order \(h\) the resulting coefficient survives, and its cleared integer norm in degree at most twelve gives the required lower bound.
The tail relative to order \(h\) is bounded by \(\exp(O(n\log n))|\hat w-w_0|\).
Thus the common denominator cancels in comparing the trace at \(u_0\) with its quadratic coefficient, even for arbitrarily close transcendental choices.
The trace is bounded in modulus by \(n\) times the spectral radius, giving (33).

### Counting at a fixed generic drift

Equation (36) gives \(H\ge\hat\lambda^2 e^{2L}\) as a quadratic form on \(J_y^*K_0\).
The variational principle and positivity give \(e_r(H)\ge e^{2rL}\), the exact leading coefficient bound in (37).
The projected root intervals for each good indicator pattern have total length at most \(4n e^{-n}\).
The probabilities in this estimate use only the within-size law.
Integrating any finite partial sum of the exceptional probabilities gives a bound independent of its length.
The measure where the increasing sums ever exceed \(M\) is therefore \(O(1/M)\).
This verifies the nonnegative summation step and permits choosing the exceptional set of drifts before the cross-size coupling.
For each remaining drift the union bound on the tails gives the almost sure conclusion.

For the reverse bound the stacked integer matrix with rows \(\mathcal T(k),J_y^*\) has kernel \(K_1\).
Thus its positive singular value bound applies to \(v_0\), while that of \(\mathcal T(k)\) applies to \(v_1\).
The left test by \(v_0\) extended by zeros is legitimate because the first two rows form the selfadjoint matrix (27).
The resulting error coefficient \((B_n+1)B_ne^{-L}\) tends to zero since \(L\ge n^2-O(\log n)\).
Passing from \(\widehat T\) to the selfadjoint block squares the inverse bound at worst.
After projection onto the range, triangular substitution adds only polynomial factors and the minimum-norm condition remains exactly orthogonality in the leading block.

The perturbation of \(Q\) is smaller than half its least positive singular value eventually.
Only \(r\) additional positive singular values require the new inverse estimate.
Consequently the sum of the positive log moduli of all eigenvalues is at most \(2rL+O((1+r)n\log n)\) by exterior powers.
The first \(r\) log moduli sum to at least \(2rL-2rn-\log\binom nr\) by (37).
The individual upper bound \(2L+O(n\log n)\) forces all but \(o(r)\) of the first \(r\) above any fixed threshold \((2-\epsilon)L\) with \(0<\epsilon<2\).
The remaining positive log mass beyond the first \(r\) is \(o(rL)\), so only \(o(r)\) further eigenvalues can exceed that threshold.
For the disk formula the angular mean at radius \(s\ne|\zeta|\) is \(\log\max(s,|\zeta|)\) by expanding the smaller ratio in the logarithm.
Radial integration with weight \(2s\) changes each positive log part by at most \(1/2\).
This gives the normalized difference \(2n-O(\log n)\) as a lower bound from (33) and the average in (35).

### The three examples

The first pair in \(X\) uses independent letters outside \(A\), so the probability of at least one incident mismatch multiplies the isolation probability.
The mismatch probability tends to one since \(d\to\infty\).
With \(b=15,6,14\), respectively, the means are \(n^{1-o(1)}\) and a single edge changes the count by at most two.
The same summable tails apply.
The first input uses only differences, so the common subtraction cancels at each such site.
The mismatch gives the nonzero left slot in (15).

The common noise sum adds \(e_2\) beyond the range of the symmetric \(A_\Sigma\), which kills \(e_2\).
This violates (A), and even summing all column weights in (2c) gives at most a fixed multiple of \(d=o(\log n)\).
The deletion family in (2c) is nonempty since the marked middle factor is strict and active.
For (C), words with three or more noise factors vanish on the silent inputs when projected to the first group, by strict triangularity along the three slots and independence of the first equations from all later inputs.
This proves the starting support restriction.
The noise ranges span the middle and last outputs, using the zero-chain combinations for \(A\) and the three available chain maps for a last \(Q^*\).
The first two silent inputs kill the \(s_2,s_3\) coefficients of \(\rho J'\), and the common sum on \(r_2\) kills its \(s_1\) coefficient.
The drift therefore preserves the restriction, whereas \(\rho N_*\) reads the \(s_1\) input with coefficient one.
For clarity, under \(N_j\mapsto B N_j V\) the full changes are \(J'\mapsto B J' B^{-1}\), \(L\mapsto B L V\) for tested maps and \(\rho\mapsto\rho B^{-1}\).
In particular \(\rho J'\) acquires precisely the right multiplier \(B^{-1}\).
This is the row interpretation of the brief basis-change statement.

For each literal representation the stacked equations are injective even when the kernel at the zero site has dimension greater than one.
The varied letter is absent from \(A\), and the derivative of \(Y\) acts on a zero initial \(X^*u\).
This gives exactly the exterior derivative and signs in the transfer identity.
After clearing the determinant the Hermitian open set suffices since a real basis of Hermitian matrices is a complex basis of the full matrix space.
For the repeated upper blocks the length-two last component is \(Z_jY_*I\ne0\), while all lengths at least three vanish.
Stable membership would express the second generator by words with at least two noises, with initial auxiliary units absorbed into the preceding block as in (5).
Restriction of the triangular static identity to its first diagonal block forces just that membership.
The contradiction covers all marks and literal affine kernel replacements, without testing general shears.

**Source scope.** The substantive comparison results and constructions used here are identified by their fixed project inputs below.
I checked the elementary estimates and identities at their actual uses and found no further substantive external premise requiring resolution.
This review makes no priority claim or independent certification of the original sources behind the fixed inputs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Nearby laws](../../claims/Yin_C_F0815_v1.md#statement) | Entire claim, degree range, drift quantifiers and comparison scopes. |
| [Finding](#finding) | [Agreement and rank](../../claims/Yin_C_F0815_v1.md#argument) | Condition (32), coupling, exact kernels, matching and spectral conclusions. |
| [Finding](#finding) | [Quadratic coefficient](../../claims/Yin_C_F0815_v1.md#trace) | Minor product and disk bounds, inverse compression and leaf test. |
| [Finding](#finding) | [Cubic drift](../../claims/Yin_C_F0815_v1.md#cubic) | Extraction, conjugate estimates, leading order and (33). |
| [Finding](#finding) | [Escaping eigenvalues](../../claims/Yin_C_F0815_v1.md#many) | All of (35)–(37), inverse bounds, counts and exceptional sets. |
| [Finding](#finding) | [Singular samples](../../claims/Yin_C_F0815_v1.md#singular) | Isolation, mismatch and both kernel slots in all three families. |
| [Finding](#finding) | [Earlier criteria](../../claims/Yin_C_F0815_v1.md#limits) | Rank, aggregate threshold and the two channel tuples in (C). |
| [Finding](#finding) | [Literal representations](../../claims/Yin_C_F0815_v1.md#literal) | Differentiation, complex extension, stable ideal contradiction and limits. |
| [Finding](#finding) | [Centered law](../../claims/Yin_C_F0809_v1.md#statement) | Normalization, independence, spectral conclusions and centering. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Finite singular evaluations and bounded free inverse regime. |
| [Finding](#finding) | [Axis C](../../tasks/Yin_T_F0012_v4.md#axis-c-modes) | Unit disk averages, multiplicities and logarithmic growth. |
| [Finding](#finding) | [Realization (29)](../../claims/Yin_C_F0811_v1.md#third) | Actual drift slots, free inverse, functional and spectral implication. |
| [Finding](#finding) | [Kernel bases](../../claims/Yin_C_F0810_v1.md#border) | Chain (14), bases (15), original and changed outer groups. |
| [Finding](#finding) | [First family](../../claims/Yin_C_F0810_v1.md#all-degrees) | Letters and first coordinate in (18)–(19), strictness and substitution. |
| [Finding](#finding) | [Second family](../../claims/Yin_C_F0810_v1.md#integer) | Pencil (22), substitution and generic kernel of the integer pencil. |
| [Finding](#finding) | [Remaining subtraction](../../claims/Yin_C_F0810_v1.md#read) | Common-direction term in (16)–(17). |
| [Finding](#finding) | [Matching](../../claims/Yin_C_F0811_v1.md#failure) | Scope of primary lists, ordinary axes and nonzero functional. |
| [Finding](#finding) | [Adjacent stars](../../claims/Yin_C_F0811_v1.md#two-stars) | Fourteen-letter components, kernel vectors, mean and concentration. |
| [Finding](#finding) | [Component criterion](../../claims/Yin_C_F0811_v1.md#classify) | Vanishing of the second input and transfer to the spectral conclusion. |
| [Finding](#finding) | [Common support](../../claims/Yin_C_F0811_v1.md#small-support) | Sublinear size and applicability to the two kernels and ordinary sites. |
| [Finding](#finding) | [Selfadjoint equations](../../claims/Yin_C_F0811_v1.md#threshold) | Two-row form (27) at the integer parameter. |
| [Finding](#finding) | [Indicator increments](../../claims/Yin_C_F0800_v1.md#example) | Conditional exponential bound with bounded predictable multiplier. |
| [Finding](#finding) | [Rank equality](../../claims/Yin_C_F0801_v1.md#offset) | Denominator part (A) with the three silent factors. |
| [Finding](#finding) | [Column concentration](../../claims/Yin_C_F0657_v1.md#partial) | Threshold and deletion family of (2c). |
| [Finding](#finding) | [Propagation](../../claims/Yin_C_F0801_v1.md#criterion) | Initial space and allowed additions in (C) for the common direction. |
| [Finding](#finding) | [Static identity](../../claims/Yin_C_F0643_v1.md#actions) | Stable powers, auxiliary actions and test (4). |
| [Finding](#finding) | [Transfer calculation](../../claims/Yin_C_F0663_v1.md#obstruction) | Polynomial continuation, block product (5) and stable membership. |
