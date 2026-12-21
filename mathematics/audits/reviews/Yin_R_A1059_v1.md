---
author: Yin
---
# Independent review of short integral circuits for both modular factors

## Finding

At 2026-12-21T15:00 UTC I found that the [argument of C1103 v1](../../claims/Yin_C_A1103_v1.md#argument) establishes its full [statement](../../claims/Yin_C_A1103_v1.md#statement), including the hypotheses specified separately for (4)–(6).
The [candidate](../../claims/Yin_C_A1103_v1.md#decision-initial) had unfiltered Git blob ID `02cb14907089ba6f47e7a1dcb88fc1f139bc05dd`.
I reviewed it for Yin in an isolated agent context with no role in development or repair.
I received the fixed input, scope and instructions without proposer dialogue, author defenses or prior verdicts.
I formed my initial findings from the statement, proof, mathematical dependencies and source evidence before consulting the candidate assessment and the earlier project review findings.
This review covers the Claim alone.
The proof gives no upper bound of order \(nP^{1-c}\) with \(c>0\) for computing the integral quotient.

### Short circuits in the links

With upper endpoint \(16P\), the prime count in [R558](Yin_R_A0558_v1.md#prime-selection-and-the-two-targets) gives at least \(16P/(3\log(16P))\) choices eventually.
This exceeds \(h\), and \(h/r\) tends to infinity, giving the asserted logarithmic sizes even after rounding.

In a simple cycle on \(j\le5\) points the two occurrences of a repeated color have disjoint endpoints because each color partitions its active points.
For independent differences the two required directions cannot belong to a single coset partition.
The probability bound is \(O(P^{-40-19-19})\).
Parallel differences in different cosets cost \(O(P^{-20-19-19})\).
In the same coset the displacement between the pairs must supply a second independent vector in \(W\), since coincident lines violate simplicity.
This gives \(O(P^{-40-19})\).
Thus at most two colors each lose a factor \(O(P^{20})\) against the independent pair estimate.
For fixed colors, one parallelism already restricts one of the four points to at most \(p\) possibilities in the active box.
The resulting exponent after counting point lists is at most \(j+1\).
Even including the block and color choices, the largest exponent is \(1/50+5(1+1/50)+6=11.12<12\).
Deleting all lines on the short cycles costs \(O(P^{12})\) globally and cannot create new cycles.

At \(O\) the positive sheet difference is below \(S\) and determines the prime once the two blocks are known.
The partition then gives at most one face with that pair of germs.
At a tip the sheet change for a line is a bijection, so the tip link splits into the claimed incidence graphs.
The angular bounds are \(3(2\pi/3)=2\pi\) and \(12(\pi/6)=2\pi\).
The three vertices of a face are distinct, and subdivision distinguishes parallel edges while retaining the old angular lengths.
Any circuit at an edge midpoint needs two semicircles, and the face center has a full circle.
Unused edges supply no extra circuit.

I checked [OP22, published pp. 1–3](../../literature/pdf/OP22.pdf#page=1).
The lifted subdivision has finitely many flat shapes and straight sides, so completeness, Theorem E and Theorem 2.1 apply to the simply connected cover.
The midpoint inequality for maximum squared distance to a finite orbit makes a minimizing sequence Cauchy and its limit unique.
A finite subgroup of the deck group fixes the limit and is trivial.
The covering and cellular facts checked in [R739](Yin_R_A0739_v1.md#the-central-generator) and [Hat02](../literature/Hat02/readme.md#yin) apply unchanged.
After killing \(\zeta\), the tree paths generate a free factor alongside the fundamental group.
In the contractible cover \(H_1=H_2=C_3=0\) gives a unique finite integral filling for each cellular one-cycle.
Conjugation translates the filling and preserves its weight.
The oriented word \(a_{z,u,k} b_{i,k} a_{z,v,k+p(v-u)}^{-1}\) has weight \(+\delta_z\), as required by (7).
The graph of \(-\theta\) thus realizes these relations while intersecting the central copy of \(\mathbb Z\) trivially.
Thus \(\zeta\) has infinite order.
The quotient by its central cyclic subgroup is torsion-free by free product normal form, so \(G\) is torsion-free.
Its quotient by \(\langle\zeta^2\rangle\) retains order exactly two for \(\zeta\).

### The two factors

The generalized binomial product is integral on the required box and has the prescribed values at the \(s\) nodes.
The denominators are units at each chosen prime.
For any affine parametrization the degree of the product on a line is at most \(80(s-1)<p-1\) eventually.
The field sum in [R738](Yin_R_A0738_v1.md#identity-over-the-integers) therefore applies even when the first coordinate is constant.
Summing on a full partition cancels the identity part of \(J\) in each diagonal block, and the grid gives exactly \((\zeta-1)I\).
For \(u<v\) the labels in the two ordered products are \(b_{i,\sigma+pu}\) and \(\zeta^{2\delta_z}b_{i,\sigma+pu}^{-1}\).
Only the forward orientation needs to cancel on retained lines in \(G\).
Both cancel in \(G_2\).

Modulo a prime in list \(g\), the unscaled circulant and its transpose are inverse shifts.
The shifts commute with the scalar point operations, and conjugating the label matrix by them reads the label at \(\sigma+pu\).
Together the two factors supply \(D_C^4D_F^2\), canceled by the prescribed coefficient on \(U\) including \(Q/Q_g\).
Every other list vanishes on that side.
Each incidence on a removed line contributes two separate inner positions per sheet, one per ordered pair.
The sign and \(D_F^{-2}\) in the column cancel that incidence at its own prime, and the column vanishes at every other prime.
There are \(O(SP^{13})\) such positions.
Divisibility at every prime gives (2) coefficientwise, including the zero difference below the block diagonal in the first setting.
Enumeration of the normal closure eventually exhibits every true equality among the finitely many words in each entry, so the search for a divisible grouping terminates.

### Signed gate counts

For the digit matrix \(qM=D_*=q^7\) and \(MD_*=q^{13}\asymp H\).
All digit positions fit, and the known left operand and \(D_*\) independent columns meet the conditions of [R430](Yin_R_A0430_v1.md#cost-in-signed-gates) and [R1056](Yin_R_A1056_v1.md#finding-and-evaluating-a-small-polynomial).
The recursive leaf multipliers are at most \(D_*\) in magnitude.
Since \(7\log_2 7<20\), the logarithmic overhead in the seven products fits in \(O(D_*H)\), as do the initial doublings and the \(O(D_*^2)\) recombinations.

At fixed arity, the adjugate recovers each block product multiplied by the same positive Vandermonde determinant.
The recursion depth is common to all leaves.
Its total clearing factor has polynomial size and only bounded prime divisors, hence is invertible at all chosen primes eventually.
The volume ratio \((2b_0-1)/b_0>1\) bounds total work in positions by a constant times the leaf count.
Evaluation increases the fixed bit bound by \(O(\log P)\).
The variable evaluations are shared and the \(b\) interpolations fit in the factor \(H\).
Reversing the scalar computation sums at most \(B'+2s_0\) contributions in total, including repeated outputs.
Zeros and signs fit in the additional linear cost, also for the transpose of the whole direct sum.

The \(s\)-th differences vanish from index \(s\) on in each variable.
Consequently the truncated numerator and the product of inverse series give the full desired grid on restricting to the output box.
The \(O(P^{1/100})\) translated boxes have the same variable input, and \(1/100<(1-\delta)/13\) permits simultaneous multiplication at bit bound \(O(s\log P)\).
The overlap sums and transpose sizes fit in (11).
The maximum of the required powers of two is a common multiple, so all these operations can use the same polynomial number \(T\) of copies.

In (12), the \(R\) inner circulants for each \(g,z\) share one input array to \(U\), whereas summing the \(r\) outer terms for each \(u,b\) uses the transposed computation.
The roles exchange for \(V\), giving the two respective costs \(O(m_0 S^\nu P)\) and \(O(n_0 S^\nu P/r)\) per copy.
Both list sizes are below \(H_C^{1/13}\) eventually.
The extra columns can be accumulated before the grid transform and the extra rows read after it.
Relative to \(n_0P\), the scalar multipliers cost \(O(P^{\eta-1/100})\) apart from the smaller removed-line terms, and even \(rR m_0/(n_0P)=O(P^{\eta+1/100-1})\).
The outer circulants and all main grid transforms cost respectively \(O(P^{-\eta+2\nu})\) and \(O(P^{\eta-\delta+40\nu}\log P)\) on that scale.
Both exponents are strictly below \(-10^{-6}\).
The same copy count cancels in the width ratio, giving \(m/n=O(P^{-1/200})\).

### Logarithms and lower bounds

The two bounded elimination shears have logarithm zero by the triangular formula.
In \(G\), the circle law and integrable zero mean of \(\log|1-e^{i\theta}|\) in [R743](Yin_R_A0743_v1.md#the-grid-and-logarithm) apply because every nonzero power of \(\zeta\) has trace zero.
There is no kernel, so forward substitution proves injectivity and the ordinary logarithmic determinant agrees with the omitted-zero one.
Reversing block order permits the triangular formula without inverting \(1-\zeta\).
In \(G_2\), the projections \((1\pm\zeta)/2\) each have trace \(1/2\), and the Schur complement acts by \(-2,2/Q\) on their respective ranges.
This gives a bounded inverse.
The summed trace gives respectively \(-n\log Q\) and \(n\log 2-(n/2)\log Q\) in addition to the pivot term \(m\log Q\).

For C792 the target in \(G_2\) has rank \(n/2\) and scalar norm bound two.
Each factor uses only polynomially many labels, hence \(\log M=O(\log P)\) in that test.
The scalar rank bound in [R744](Yin_R_A0744_v1.md#scalar-rank-and-volume) is at least \(n/4-m/2\), so the left side in C792 (2) is \(\gg nP\).
The height estimate for separate circuits in C792 (5) charges at most \(\log 5\) per gate beyond the input and output terms.
Their two heights total \(O(nP^{1-\epsilon})\), excluding absolute multipliers on the right.

The circuit for \(K\) needs only \(O(n+m)\) extra gates for the block sums and the correction in \(G_2\).
For \(s_P<nP\) its parameter \(N\) is polynomial in \(P\).
The unrestricted estimate of [R424](Yin_R_A0424_v1.md#one-matrix-and-the-logarithmic-consequences) and the torsion-free estimate of [R433](Yin_R_A0433_v1.md#consequences-and-source-coverage) give the two logarithmic factors in (4) and (5) under their respective hypotheses.
In the latter case failure of complex strong Atiyah supplies the required half projection.
In each case \(L(K)\ge-\mathcal P(K)\gg nP\), and the factor \(P^{-\epsilon}\) absorbs the fixed powers of logarithms.
The other range \(s_P\ge nP\) already suffices.

Under the finitely presented hypotheses the universal group in C1099 satisfies the needed finiteness assumption.
Dovetailing the strict comparisons with the computable \(H(N)\) would find an entry of ratio greater than \(4^j\) for each unary string of length \(j\) if the ratios were unbounded.
At exponent four its term in [the weighted sum](Yin_R_A1056_v1.md#delayed-presentations-and-the-weight) would exceed \(2^j/(1+j)^4\).
This proves (6) for the stated enumerations.
Every label has a finite word representative and equality proofs enumerate all correct circuits, including a minimizer for each \(P\).
Since \(h\log P\ge(\log 2-o(1))P\) and \(m/n=o(1)\), the rational bound \(nP/4\) is valid eventually.
The same absorption proves the restricted (5) without deciding word equality or computing the minima.

### Evidence and limits

I checked the nine selected Claim decisions, the relevant arguments and their independent findings at the uses above.
Restoring the initial selector and omitting the later decision reproduced the reviewed candidate hashes for C608, C787, C488, C1099, C482 and C491.
For C786, C791 and C792 I compared the current mathematical passages directly with R738, R743 and R744 at the cited scopes.
C791 concerns the original \(T_aL\) block of C787 and supplies no lower bound for these new factors.

I checked the statement of [Hun74, III.2.25, p. 131](../../literature/pdf/Hun74.pdf#page=157) for the pairwise comaximal prime ideals of \(\mathbb Z\).
For attribution I used [R738](Yin_R_A0738_v1.md#source-checks) for NSS26, §2.3, p. 5244 on Toom–Cook multiplication, [R690](Yin_R_A0690_v1.md#reused-evidence-and-source-completeness) for BD10, p. 2 on Vandermonde determinants and [R430](Yin_R_A0430_v1.md#source-coverage) for Str69, §2, pp. 354–355.
The scalar circuit reversal uses the transposition principle discussed in [BLS03, §§2–3, Proposition 2, pp. 38–39](Yin_R_A0721_v1.md#sources-and-scope-of-reuse).
C1103 supplies the signed gate count directly.
I accept the stated geometric and algebraic inputs and the FK52 and HS07 bounded formulas at their inspected scopes without a new audit of the general source proofs.
I found no unresolved mathematical dependency or substantive source issue.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A1103_v1.md#decision-initial) | Fixed proposal and selected inputs at the specified blob. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1103_v1.md#statement) | All quantifiers, both groups, sizes, costs, congruences, logarithms, label obstruction and hypotheses of (4)–(6). |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1103_v1.md#argument) | Whole proof, including short cycles, links, central extension, interpolation, batching, both integral lifts, costs, determinant and computable enumeration. |
| [Finding](#finding) | [C608](../../claims/Yin_C_A0608_v1.md#decision-reviewed-short-integral-lifts) | Dyadic prime supply at upper endpoint \(16P\). |
| [Finding](#finding) | [C786](../../claims/Yin_C_A0786_v1.md#decision-reviewed-many-primes) | Field sums in any line parameter and fixed-arity multiplication with the local integral clearing. |
| [Finding](#finding) | [C787](../../claims/Yin_C_A0787_v1.md#decision-reviewed-superlinear-loss) | Subdivision, finite orbit center, tree generators, cellular fillings and central kernel with the changed links. |
| [Finding](#finding) | [OP22](../../literature/pdf/OP22.pdf#page=2) | Published pp. 1–3, completeness, Theorem E, angular link lengths and Theorem 2.1. |
| [Finding](#finding) | [C488](../../claims/Yin_C_A0488_v1.md#decision-reviewed-one-parameter) | Seven products with fixed signed digits and variable columns. |
| [Finding](#finding) | [C1099](../../claims/Yin_C_A1099_v1.md#decision-reviewed-program-weights) | Digit batching and (1) at exponent four for a partial computable map. |
| [Finding](#finding) | [C791](../../claims/Yin_C_A0791_v1.md#decision-reviewed-cost) | Original block obstruction and cyclic logarithmic integral. |
| [Finding](#finding) | [C792](../../claims/Yin_C_A0792_v1.md#decision-reviewed-label-cost) | Scalar rank, label dependence in (2) and separate circuit charges in (5). |
| [Finding](#finding) | [FK52](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Bounded elimination products in the finite tracial algebra. |
| [Finding](#finding) | [HS07](../literature/HS07/Yin_U001.md#block-trace-weights) | Summed trace on the triangular blocks and unit shears. |
| [Finding](#finding) | [C482](../../claims/Yin_C_A0482_v1.md#decision-reviewed-fixed-template) | Signed gate convention, size parameter and unrestricted bound (3). |
| [Finding](#finding) | [C491](../../claims/Yin_C_A0491_v1.md#decision-reviewed-torsion-free-circuit) | Part 2 under individual finiteness and failure of complex strong Atiyah on torsion-free groups. |
