---
author: Yin
---
# Independent review of logarithmic loss versus the number of signed additions

## Finding

At 2026-12-21T16:00 UTC I found that the [argument of C1108 v1](../../claims/Yin_C_A1108_v1.md#argument) establishes its full [statement](../../claims/Yin_C_A1108_v1.md#statement).
The finite matrices are injective on finitely presented torsion-free groups unconditionally.
The individual example on a finitely generated group allows torsion.
The two further conclusions retain their respective hypotheses about complex strong Atiyah.
This finding covers C1108 alone and makes no Task completion decision.

I reviewed the proposal for Yin in a separate agent context with no role in its development or repair.
I received the fixed input, scope and instructions without proposer dialogue, author defenses or prior verdicts.
I formed my initial findings from the statement, argument, mathematical inputs and source evidence before consulting the assessments and earlier project reviews.
The unfiltered worktree Git blob IDs were `5c1f15f1bc43851d8b57cdaf0b6de8eef36796d9` for C1108, `75d77762e849e3d7c2456eaff5ec02f3dbd31599` for C1107 and `939451410e0cd677494d676ddb1fe99ee7e7a46c` for C1110.
I checked the latter two arguments directly at all their uses below.

### Primes, lines and the Schur complement

The dyadic estimate in C608 with upper endpoint \(16P\) supplies more than \(P/\log_2 P\) primes for large \(P\).
The same estimate applies at \(16m\) in C1110 since its \(m\) is a power of two.
In C1108 the digit widths are integers on the chosen subsequence and \(N=84(s-1)+2<P\) eventually.
A nonempty array contains at most \(P^{0.891}\) primes and a table at most \(P^{0.9}\).
At one selected cell the product outside its row and column equals \(pQ_\tau/(Q_{\tau,a}^{\rm row}Q_{\tau,b}^{\rm col})\).
This gives (4) exactly, including for a row or column class that uses only part of a table.
The row residue in (3) exists because the other factors are units at each of its distinct primes.
Its bit size and the disjoint product in \(w_p\) fit \(H_0\).

For up to three primes in one ordered block pair, the integer evaluation matrix has full row rank, so its torus map sends Haar measure to Haar measure.
Rounding changes each coordinate on the circle by \(O(P^{-8})\), so the enlarged intervals have length \(O(P^{-1})\) even across zero.
An incident pair of distinct points prescribes the direction because the nonzero time difference has magnitude below \(p\).
In a four- or six-cycle all colors are different by the partition property.
A diagonal color saves exactly one free spatial vector in the point count, replacing the one absent direction constraint.
The largest power in the expectation is at most \(6+4\beta<8\).
Each deleted line accounts for \(NS\) extra inner positions, giving the stated \(O(SP^9)\) total.

The sheet difference determines the prime since the block pair fixes its sign and the magnitude is below \(S\).
At a right tip, translation by \(p(v-u)\) bijects the sheets of each line, so the two incidence checks survive passage to sheets.
The diagonal contributes a single face per point and sheet in each block.
The relation \(a^{-1}b=\zeta^{\delta_z}\xi\) gives the face weight \(-\delta_z\) in C787.

The factorials in \(f\) are units at every chosen prime.
The line polynomial degree on each side before the weight \(c_t\) is at most \(r_0-1\).
Thus the paired degree is at most \(N-2\), giving (9) by the difference of order \(N-1\).
On the small grid the two binomials give the exact coordinate row, including at the negative differences.
The \((u,v)\) block of \(C_p C_p^{\mathsf T}\) takes the input sheet \(k+p(v-u)\) to the output sheet \(k\).
The reduction of \(L_g(J'_g)^{\mathsf T}\) at each prime agrees with the corresponding summand in (10), while every other summand vanishes there.
An extra position cancels precisely its deleted point and sheet after division by \(Q_g\).
The change of label on the grid then contributes \((\zeta-1)D_g\) before the factor \(w_p/p\).
Multiplying the last parenthesis in \(Z\) by \(Q\) gives zero modulo each \(p\) by (3) and \(D_g\equiv D\bmod Q_g\).
The parenthesis itself therefore has integral coefficients, and these fit \(O(H)\) bits since \(2^N/Q=o(1)\).
This proves (12) and the negative sign in (13) with the stated order of the group elements.

### Routes and division on full boxes

Writing \(a=\lfloor p\phi_p\rfloor\) and \(b=\lfloor t\phi_p\rfloor\) gives \(ta-pb=p\{t\phi_p\}-t\{p\phi_p\}\in(-p,p)\).
One conditional addition of \(p\) therefore suffices.
All intermediate integer products have \(O(\log P)\) bits, and the reduction of three rows to two followed by balanced carry composition gives depth \(O(\log\log P)\).
I checked the five-cycle commutator and the negation and conjunction operations.
The program length is polynomial in \(\log P\).
The inverse program restores the state after the conditional translation, and summing the binary place values bounds every intermediate displacement by \(O(P)\).

For fixed time, incoming state and outcome the transition covers a whole table or one bit class, independently of the current spatial coordinate.
Inverting the prefix gives a translation of the original kernel for each prime.
At the final state the inverse offset equals \(\Delta_p(t)\) modulo \(p\) for every route.
Consequently the two differences in (19) are divisible at the kernel level by every prime of the class, even where an actual path is omitted.
Expanding the two products cancels the crossed term.
Their sum along a path is its initial product minus its final product, times \(w_p/p\).

At the final intercept the polynomial congruences hold for every prime of the table on the full box.
For \(a<r_0\), the inverse difference column \(\binom{r_0+t-a-1}{r_0-1}\) includes its zeros for \(t<a\).
Its pairing with the weighted right array vanishes by the degree bound of (9).
This gives divisibility by \(Q_g\) on the first \(r_0\) rows on the right, and the direct difference gives it on the remaining rows on the left.
The product of the two triangular Toeplitz lifts is \(I+Q_gE_g\), so transposition gives exactly the correction subtracted in (20).
In particular, each requested time has integral coefficients for every output \(y\) as required by C1107.
The diagonal arrays and labels are common to all primes in their table, which permits (21).

### Integer circuit estimates

In C1107, the rational exponent bound supplies one exact bilinear formula of length below \(b^{2.26}\) for a fixed power of two \(b\).
Clearing the three linear maps at each level gives one common factor \(d^{3j}\) at depth \(j\).
The fixed operand acquires only \(O(\log P)\) extra bits.
Dividing the cost per square tile by \(b^j\) independent columns and summing along the longer axis gives the exponent \(0.26\) on the shorter axis in (4) of C1107.
Integer interpolation has a common positive determinant factor at each level and the signed transpose sums at most two reversed wires per gate plus the output selections.

For C1107 (5), substitution of the three shift indices puts precisely the total binary shift at the input.
Only the initial array discards negative shifts.
The omitted digits contribute at most \(P^{O(1)}2^{2L_1+L_2+L_3}\) per coefficient besides the negligible scalar truncation error.
The difference on requested rows is an integer convolution in the spatial coordinates because only the middle map changes them.
With the widths of C1107 the shift and correction bounds have exponents at most \(0.9,0.968365,0.99176,0.986\) after division by \(P^{d+1}\).
These leave the claimed margin after interpolation and logarithmic costs.
In (14) the first factor depends only on \(t-b_0\), the middle kernels may vary with \(t\), and the last convolution includes transposed Toeplitz matrices.
The lists use at most \(P^{0.4545}\) indices per table.
All tables for each physical sheet and role share the original input, or add into one output by transposition.

For (10), summing the omitted terms \(i>j\) at fixed \(j\) costs at most \(O(Sb_*)\) in absolute value per entry.
Together with the prime sum this leaves \(O(H_0)\) bits per kernel.
Each retained stack uses \(R\le\ell^{1/13}\) circulants on one input or the transpose of that map.
The backward recurrence uses the same factor on every right stack and a second common factor on every left stack.
The principal contribution of (17) relative to \(n_0P\) has exponent at most \(d\delta-\beta+2\nu\) up to logarithms, since \(0.891+2\beta<0.9\).
The removed positions and the final diagonal are smaller.
For (21) the \(l\) shifts are shared before the maps and each output digit matrix uses \(O(b/l)\) square tiles.
C1107 (3a) at volume one gives the relative exponent \(d\delta-0.74\beta+\nu\) up to logarithms.
Even multiplying (16) by \(l\) leaves exponent \(2\beta+(d+1)\delta-10^{-5}\).
All three exponents are below \(-10^{-8}\).

### Off-diagonal matching and the group

The common index \(k_0\) recovers the left sheet from \(a\) and the right sheet from \(b\), since their two offsets sum to \(p(v-u)\).
Given a triple, the prime is fixed and in (19) inversion of the prefix determines the actual point and hence whether the path is used.
In (20) the intercept is already specified.
A line has just one point at each time and its prime fixes both cell indices.
Thus distinct occurrences on it have different \(w\), proving the partial matching on both sides.
The same subset and signs work in every copy.

In C1110, the signed difference of the two subset indicators in a coordinate is the indicator of the toggled singleton.
For a source the parity of the box recovers the toggle string and the box then determines the recovery index.
The direction types are distinct modulo the auxiliary prime, and three different directions are independent by the Vandermonde determinant.
Two different sources therefore share at most one type, and three pairwise distinct intersections cannot form a triangle of recoveries, including when two sources coincide.
In the copy partition the two integer cycle sums have absolute value below \(3Mq^2+1\).
Their vanishing and the telescoping sum exclude four- and six-cycles by the same determinant over the rationals.
Two copies consequently share at most one block on each side.
Any short cycle using more than one copy would force a short cycle in a single recovery graph or in the copy partition.
Opposite blocks fix the copy, and within it the distinct recovery indices prevent repetition of a pair.

Each auxiliary label serves one position, so its endpoint at a common tip is fixed.
The new apex link is simple by pair uniqueness, and the tips inherit the two enlarged incidence graphs.
The original apices are separate and their links do not change.
In the resulting connected complex the angular lower bounds are \(4(\pi/2)\) and \(8(\pi/4)\).
The central extension argument of C787 applies since the contractible two-dimensional cover gives unique finite cellular fillings and the weights are invariant under deck translations.
The untwisted quotient is torsion-free and the central kernel is infinite cyclic.
The new faces give \(\mu^{-1}\lambda=\xi\), so for each assigned pair the signed expansion cancels all contributions outside its prescribed copy even on translated inputs.

For the cyclic matrices of C1110 the input label determines \(s,b_s,\beta\) and hence the other box and color, and the output determines \(t,a_t,\alpha\) and the remaining data.
For fixed \(t,s\) the shift is \((-sf(r_t),tf(r'_s))\), independent of the two free cyclic coordinates.
The sign and the omission test are also independent of them.
The block count times the four-axis cost gives the factor \(K^2m^{4+1.26-6}=K^{-1.7}\) in that claim.
With \(D_*=O(L)\) and \(K_*\ge P^{0.4455/32767}\), the relative exponent in (22) is at most
\[
  \beta+(d+1)\delta+\nu-1.7(0.4455)/32767<-10^{-8}
\]
up to logarithms.
The lists themselves cost less since their length per side is \(WD_*\).

All padding dimensions and bit bounds can be fixed across repetitions of each type.
Each path step supplies a separate summand from the original inputs, and the long recurrence consists of doublings and sums of equally scaled values.
The clearing factors therefore stay independent of the number of steps.
The bounded number of different products and batch requirements admits polynomial common multiples.
Their rescaling costs \(O(\log P)\) per affected output and fits the strict margins above.

### Determinant and transfer

The unit shears are bounded with logarithm zero by the triangular formula.
For infinite-order \(\zeta\) all nonconstant Fourier moments vanish, giving Haar measure.
The logarithm of \(|1-e^{i\theta}|\) is integrable near zero and has mean zero by the doubling identity of C791.
There is no atom at zero.
All the binomial entries of \(D\) are nonzero and the remaining labels are unitary.
Thus the complement and \(K\) are injective, so bounded multiplicativity applies to the omitted-zero logarithm after multiplying normalized traces by the matrix sizes.
The main pivot contribution is \(m_0\sum_g\log Q_g=m_0\log Q\).
The corrections \(SP^9\log Q\) and \(n_0N\) are \(o(n_0P)\), and \(m_0/n_0\to0\).
Since \(\log Q\asymp P\), the logarithm per copy is at most \(-c_1n_0P\) for an absolute \(c_1>0\).
After the \(JT\) copies the extra logarithm is \(O(nP^{0.1}\log P)=o(nP)\).

By (1), \(L(X)\ge-\mathcal P_G(X)\ge cnP\) and \(N_X=O(nP^{1-\delta})\).
Thus \(L(X)/N_X\) grows at least as a constant times \(P^\delta\).
Since \(N_X\) is polynomially bounded in \(P\), this dominates the logarithmic factors in both C482 and C491.
I checked the transfers against [R424](Yin_R_A0424_v1.md#fixed-word-matrix-finding) and [R433](Yin_R_A0433_v1.md#finding).
The fixed templates admit evaluations with \(L\ge4^j\), including the scaling error of C491 bounded by \(O(H(N_X))\).
The interval weights \(2^{-j-2}\) in C448 force divergence, and the exact-nullity supplement in C461 preserves positive mass after eliminating the kernel and taking the Gram matrix.
The unrestricted construction can use an order-two projection.
C491 uses the half projection supplied under failure on torsion-free groups.

For C1099 the dyadic search, finite presentations and signed circuits require no group word test.
A fixed sufficiently large starting threshold can be built into one partial computable map.
The ordinary binary expansion of \(m\) has length \(\lfloor\log_2 m\rfloor+1\), so its exponential weight is at most \(2m\).
The remaining factors beyond \(N_X\) are bounded by powers of \(1+\log P\) for any one fixed \(\epsilon>0\).
The summands in C1099 (1) would be unbounded, giving the stated contradiction under the finitely presented failure hypothesis.
I checked the delayed presentations and the three successive finite groupings against [R1056](Yin_R_A1056_v1.md#delayed-presentations-and-the-weight).

### Source evidence and scope

I checked [Barrington, pp. 152–153](../literature/Bar89/readme.md#five-states) directly for attribution of the program and [Osajda and Przytycki, pp. 1–3](../../literature/pdf/OP22.pdf#page=2) for the metric hypotheses and Theorems E and 2.1.
I used [Hatcher's recorded statements](../literature/Hat02/readme.md#yin), [FK52](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) and [HS07](../literature/HS07/Yin_U001.md#block-trace-weights) at their indicated scopes.
I checked the rational case against [DLSW26, arXiv v1](../literature/DLSW26/Yin_U001.md#dlsw26-u001), including the definitions on pp. 4–6, separation and value estimates on pp. 8–14, polynomial degenerations and Theorem 6.3 on pp. 15–19.
The exponent uses the infimum of exact ranks of powers over the given field, which suffices for the fixed rational formula.
I accept these source inputs at the uses above without a new full audit of the external proofs or companion code.
I found no unresolved substantive source issue.

Restoring the initial selector and omitting the later decision reproduced the reviewed candidate hashes for C482, C491, [C608](Yin_R_A0558_v1.md#prime-selection-and-the-two-targets), [C785](Yin_R_A0737_v1.md#simultaneous-use), [C787](Yin_R_A0739_v1.md#the-central-generator), C1099 and [C1103](Yin_R_A1059_v1.md#signed-gate-counts).
I used their existing independent coverage only for the unchanged inputs at the indicated scopes, including [the source checks for the integer operations](Yin_R_A1059_v1.md#evidence-and-limits).
This reconstruction did not reproduce the C791 proposal hash in [R743](Yin_R_A0743_v1.md#the-grid-and-logarithm).
I checked the circle calculation directly in the current C791 v1 at `7d7c2f170d35c24f07f1d9337623149d49f6d7fa` and verified its agreement with that finding at this use.
I did not run the large finite searches or reassess unrelated portions of the earlier claims.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1108 initial decision](../../claims/Yin_C_A1108_v1.md#decision-initial) | Fixed proposal and selected inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1108_v1.md#statement) | All quantifiers, (1), effectivity, the unrestricted example and both conditional conclusions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1108_v1.md#argument) | Whole argument through (22), including the integral quotient, all circuits, link conditions, determinant and transfers. |
| [Finding](#finding) | [C608](../../claims/Yin_C_A0608_v1.md#decision-reviewed-short-integral-lifts) | Prime count at both dyadic endpoints. |
| [Finding](#finding) | [C787](../../claims/Yin_C_A0787_v1.md#decision-reviewed-superlinear-loss) | Central extension, all link hypotheses, face signs, infinite order and torsion-freeness. |
| [Finding](#finding) | [C1103](../../claims/Yin_C_A1103_v1.md#decision-reviewed-short-factors) | Simultaneous convolutions, clearing factors and signed transpose cost. |
| [Finding](#finding) | [C1107](../../claims/Yin_C_A1107_v1.md#statement) | All three estimates and transposes for (10), (14), (19)–(21) and the cyclic matrices of C1110. |
| [Finding](#finding) | [C1107 proof](../../claims/Yin_C_A1107_v1.md#argument) | Rational formulas, interpolation, digit recurrences, integral correction and uniform batching at these uses. |
| [Finding](#finding) | [C1110](../../claims/Yin_C_A1110_v1.md#statement) | Triple assignments, matching, both graphs, signed identity and scaled gate estimate (22). |
| [Finding](#finding) | [C1110 proof](../../claims/Yin_C_A1110_v1.md#argument) | Recovery colors, copy partition, auxiliary pair uniqueness, cyclic shifts and cost. |
| [Finding](#finding) | [C791](../../claims/Yin_C_A0791_v1.md#decision-reviewed-cost) | Haar law and zero mean logarithm for an infinite cyclic generator. |
| [Finding](#finding) | [FK52](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Products in the bounded finite tracial algebra. |
| [Finding](#finding) | [HS07](../literature/HS07/Yin_U001.md#block-trace-weights) | Unit shears and summed diagonal traces. |
| [Finding](#finding) | [C482](../../claims/Yin_C_A0482_v1.md#decision-reviewed-fixed-template) | Signed circuit convention and unbounded-ratio implication for unrestricted groups. |
| [Finding](#finding) | [C491](../../claims/Yin_C_A0491_v1.md#decision-reviewed-torsion-free-circuit) | Part 2 under failure of complex strong Atiyah on torsion-free groups. |
| [Finding](#finding) | [C1099](../../claims/Yin_C_A1099_v1.md#decision-reviewed-program-weights) | Summability, descriptions and the hypothesis on finitely presented torsion-free groups. |
| [Finding](#finding) | [Bar89](../literature/Bar89/readme.md#five-states) | Attribution and application of the five-state argument. |
| [Finding](#finding) | [DLSW26](../literature/DLSW26/Yin_U001.md#dlsw26-u001) | Exact rational exponent used for C1107. |
| [Finding](#finding) | [C785](../../claims/Yin_C_A0785_v1.md#decision-reviewed-signed-recovery) | Copy partition and transfer of the girth bounds used by C1110. |
