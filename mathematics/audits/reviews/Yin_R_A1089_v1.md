---
author: Yin
---
# Uniform rank comparisons over large integer moduli and truncated valuation rings

## Finding

At 2026-12-21T18:35 UTC I found that the [argument of C1137 v1](../../claims/Yin_C_A1137_v1.md#argument) establishes its full [statement](../../claims/Yin_C_A1137_v1.md#statement), including (1)–(4).
I inspected the working file with Git blob ID `2517ac31f30d333cee51e04c99ec7a575de60ccb` for Yin in an isolated agent context.
I took no part in proof development and received no development discussion or author defense.
I formed my initial findings from the statement, argument and mathematical inputs before consulting assessments or prior reviews.
This review makes no Task completion judgment.

### Common limiting group

Each normal subgroup axiom uses finitely many membership bits, so diagonal stabilization gives a normal subgroup.
On each fixed ball the sum of the individual word errors tends to zero, giving the simultaneous agreement required by C974.
Repetition preserves the normalized ranks and traces, including for models of bounded size.

Replacing a fixed block by an equal group word costs a vanishing Hamming fraction even inside a longer word, by invariance under multiplication on either side.
Cyclic reduction preserves the trace.
After starting with a random letter, the only prior random incidence at a fresh endpoint can be the one just used.
Immediate reversal is excluded, and a following nontrivial old block takes a new answer to a fresh site except on the inverse images of visited sites and the fixed set of that block.
These sets occupy a vanishing fraction, uniformly in the initial site.
Thus the expected trace of each remaining mixed word tends to zero.
Finite sums of these errors allow a diagonal choice of the two new permutations for each model.
In the indicated free product decomposition, conjugation by powers of the last generator shifts the outer exponents of any word having a syllable from the other factor.
For nonzero powers of the last generator, conjugation by the first free generator suffices.
This proves the ICC condition also for trivial \(G\).

### The scalar ring

Finite lower bounds on the normalized orders are stable under addition and multiplication.
Order \(+\infty\) gives an ideal there, and an element with finite real order has an inverse of opposite order.
Changing its representative by a member of the ideal preserves its order.
Powers of the uniformizers realize every real value for growing lengths and precisely the grid for constant length.
A fixed prime with normalized order at least \(\eta>0\) would have a fixed power annihilating the scalar identity, bounding the characteristic.
Thus every nonzero integer has order zero in the limiting field and nonzero residue.

For a simple residue root the Newton corrections have positive orders bounded below by the initial error order, while the errors at least double in order until they vanish.
The derivative stays a unit throughout.
For any positive bound strictly below that initial order, the finite intersections in the proof retain this bound on displacement and force the chosen indices to tend to infinity along the ultrafilter.
The diagonal representatives therefore give the required root in \(O\).
Residue independence makes every nonzero rational function of the lifted basis a unit.
Characteristic zero makes each remaining minimal polynomial separable, so its root lifts over the partial field.
Evaluation embeds the resulting simple field extension with the prescribed reduction, justifying the maximality argument.

Lifts from the \(V_i\) define the same class in \(A\) whenever they differ by multiples of \(\pi_i^{b_i}\).
The kernel is exactly the set with limiting truncated order one.
For any representative of a member of \(O\) its negative order part divided by \(b_i\) tends to zero along the ultrafilter.
The clearing multiplier therefore maps to a unit in \(A\).
This gives surjectivity after localization, and injectivity follows from starting with the image subring and inverting elements already invertible in \(A\).

For an upper triangular block matrix, projection to the last output and inclusion of the first image in its kernel give the required lower bound on image length.
An error supported on \(u\) columns has image length at most \(u b_i\).
This handles relations in the group and extends to the finitely many terms of every matrix operation by subadditivity.
A change by entries from the scalar kernel costs zero rank, and the Sylvester product inequality preserves matrix ranks under multiplication by full central denominators.
This checks the localization argument of [C1020](../../claims/Yin_C_A1020_v1.md#finite-matching-and-localization) and [R979](Yin_R_A0979_v1.md#finding) in the image ring, including when some original representatives were nonunits.

### Rational rank and uniqueness

Over \(\mathbb Z_{(p_i)}\) a least order pivot divides every entry of its block, so clearing its row and column uses invertible operations that remain invertible in \(S_i\).
The \(h_i\)-minor ideal of the diagonal form is generated by the product of its nonzero pivots.
Thus their total order is at most \(\log |d_i|/\log p_i\).
The row norm bound gives \(\log |d_i|\le C N_i\), including the empty minor.
A pivot of order \(j\) loses \(\min(1,j\nu_{S_i}(p_i))\) in the length rank, also when the prime maps to zero.
Large primes therefore cost uniformly little, while the loss on every fixed finite list of primes tends to zero by the characteristic hypothesis.
At residue characteristic zero rational elimination works directly.
Clearing ordinary denominators gives the whole rational restriction.

For each fixed complex matrix, the finite ranks in [C974](../../claims/Yin_C_A0974_v1.md#local-comparison) are unchanged by coefficient automorphisms, by minors.
Passing to the limit gives invariance for all such matrices on \(H\).
The ICC factor condition identifies the center of the completed regular ring with its scalar intersection.
By C1025 this field is fixed pointwise by every complex automorphism and hence equals \(\mathbb Q\).
I checked these uses against [R932](Yin_R_A0932_v1.md#finding), [R984](Yin_R_A0984_v1.md#finding) and [R1001](Yin_R_A1001_v1.md#finding).
The epimorphism is to the actual star-regular closure \(D\), and the dense inclusion is from \(D\) to \(E\).
These are the two maps required by C1040 with base field \(\mathbb Q\) and second algebra \(A\).

C1023 forces agreement on all matrices over \(E\otimes_{\mathbb Q}k\), allowing the two ranks to be combined by C982.
In the faithful quotient the change of a commutator with a fixed scalar image has rank at most twice the rank of the change in \(J\).
The inverse of a commuting unit still commutes.
Generation in C1023 is applied inside \(J\) itself, so no regularity or completeness of the quotient is needed.
The maps agree on \(k\) and the resulting tensor rank retains both the rank of \(J\) and the prescribed scalar values.
I checked the corresponding arguments in [R999](Yin_R_A0999_v1.md#finding), [R982](Yin_R_A0982_v1.md#finding) and [R940](Yin_R_A0940_v1.md#finding).

For growing lengths C1136 applies to the surjective real valuation and the lifted residue field.
For constant length \(b\), successive subtraction gives the basis \(1,t,\ldots,t^{b-1}\), independent by distinct orders.
In C1136 (4) the drops on complementary idempotents are nonincreasing with constant sum at the \(b\) steps, so each is constant.
Every endpoint used in (5) for this basis is on that grid.
With \(L=A\) and \(1\in B\) one has \(BL=L\), and both bounds in (3) of C1136 equal \(r(X_L)/b\), including \(b=1\).
Multiplication matrices give the specified scalar ranks by counting the surviving basis powers.
I checked this use of the finite estimate separately from the continuous case in [R1087](Yin_R_A1087_v1.md#finding).
The two model ranks now agree on the same \(A[H]\).
Padding the matrices with zeros and using one slot per word and entry makes any sequence of violations a single matrix over the common scalar ultraproduct.
Its absolute discrepancy could not tend to zero along the ultrafilter, proving (1) for the valuation quotients.

### Integer moduli and free tests

The images on the prime power components form a direct product.
Below a fixed cutoff \(L\) the sum of the logarithms of the contributing prime powers is at most \(\sum_{2\le n<L}\log n\).
After division by \(\log m\) this tends uniformly to zero, and each discrepancy is bounded by \(k\).
This proves (1) with a single enlarged threshold.

The finite regular quotients of C1125 have error at most \(4n_k/j\) for each fixed complexity, simultaneously in the scalar rank.
For every nonidentity word \(w\) the complex regular rank of \(1-w\) is one by its infinite orbits.
The size bound therefore forces the greatest rank to be one.
The same quotients therefore eventually detect each such word and have zero fixed sites for it.
They approach \(F\) and give the comparison with the greatest rank by passage to the limit.
The common quotient sequence also transports the weighted formula to that rank.
Permutation evaluation itself gives an extension by block normalization, verifying the sign of the error.

The fixed word bound of C1134 controls the entire large characteristic family at once.
For each remaining integer modulus the test set is finite and C1132 (4) gives \((N+1)^{c_Z}m^{-N\epsilon}\) at \(t=N\epsilon\) on the module \(\mathbb Z/m\).
The finite union retains a positive exponential rate.
C1134 (1) covers all fields with the same complexity convention.
The events are measurable on the finite sample space, and summability for rational tolerances followed by countable intersection gives the conclusion under every coupling.
For deterministic tuples only finitely many moduli remain after the large modulus comparison, and their component tests follow from fixed prime power convergence.
The reverse implication is by restriction.
I checked these applications against [R1078](Yin_R_A1078_v1.md#finding), [R1082](Yin_R_A1082_v1.md#finding) and [R1085](Yin_R_A1085_v1.md#finding).

### Specialization and finite orders

The polynomial hypothesis makes the kernel of rational evaluation into \(A\) equal to the kernel at \(z_*\), with every element outside that kernel mapping to a unit.
Thus the field generated in \(A\) identifies with \(\mathbb Q(z_*)\).
Applying C1040 and C1023 directly to this field gives equality with the complex tracial rank, since both have the same rational restriction.
The right cosets give copies of the regular \(G\)-action and preserve the trace at the identity.
Every subsequence admits the length selection and the same ultralimit conclusion, giving (3).
As a boundary check the scalar \(p^i\) modulo \(p^{2i}\) has rank \(1/2\).

For fixed \(p\)-adic coefficients, polynomial values that survive have finite order, and all nonzero minors stay nonzero under each indicated field embedding.
The number of nonzero invariant factors thus gives the ordinary complex rank, with the normalized limit from C974.
A factor of order \(d\) contributes exactly \(1-\min(1,d/b_i)\) before site normalization.
Consequently the difference of the two converging quantities controls every tail with threshold \(b_i\).
Failure of (4) would give increasing indices and diverging thresholds, since finitely many fixed evaluations have bounded finite orders.
Rounding up preserves the count at each threshold and contradicts (3) on that subsequence.
The argument controls tail proportions without a moment estimate.

### Source coverage

I used the [JZ19 inspection](../literature/JZ19/Yin_U001.md#jz19-u001) at its recorded scope, including the project completion of the cutoff step.
The [fixed matrix approximation](../literature/JZ19/Yin_U001.md#rank-and-approximation-definitions) uses trivial left groups on nonempty finite sets, normalized site trace and summed matrix diagonal.
The [epimorphism assertion](../literature/JZ19/Yin_U001.md#epic-rank-linearization) applies to \(D\) by Proposition 6.1.
I used [the recorded transcendence basis result](../literature/The26b/readme.md#yin-on-transcendence-degree) for the field choices.
I checked Hadamard's inequality in [Meckes, 27 April 2019, p. 58, before Theorem 6.14](../../literature/pdf/Mec19.pdf#page=58) on the transpose of the minor.
In the Stacks Project chapter on commutative algebra, version ed88ff78, [Lemma 15.4(1), p. 30](../../literature/pdf/The26b--algebra-20261002.pdf#page=30) applies to the pairwise comaximal prime power ideals of \(\mathbb Z\).
[Condition (2) of Lemma 153.3, p. 411](../../literature/pdf/The26b--algebra-20261002.pdf#page=411) identifies the simple-root property proved directly here.
I accept the external inputs at these scopes without a fresh audit of their original proofs.
I found no unresolved source issue in the inspected uses.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1137_v1.md#statement) | All quantifiers, normalized ranks, uniform estimates, free group assertions, specialization and finite order tails. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1137_v1.md#argument) | Whole proof of (1)–(4), including the ICC enlargement, scalar limits, extension, determinant estimate and probabilistic and deterministic consequences. |
| [Finding](#finding) | [C1136](../../claims/Yin_C_A1136_v1.md#decision-reviewed-valuation-product) | Product uniqueness for the real valuation and the finite grid adaptation of the idempotent and interval bounds. |
| [Finding](#finding) | [C1020](../../claims/Yin_C_A1020_v1.md#finite-matching-and-localization) | Preservation of all matrix ranks on clearing full central denominators. |
| [Finding](#finding) | [C974](../../claims/Yin_C_A0974_v1.md#decision-reviewed-uniform-sofic) | Fixed complex rectangular ranks, approximation hypotheses, trace convention and invariance under coefficient automorphisms in the limit. |
| [Finding](#finding) | [C1042](../../claims/Yin_C_A1042_v1.md#passing-to-the-two-scalar-fields) | The actual epimorphism and complete simple regular closure for the ICC factor. |
| [Finding](#finding) | [C1025](../../claims/Yin_C_A1025_v1.md#decision-reviewed-single-group-field) | ICC identification and fixed field of the automorphisms preserving all ranks. |
| [Finding](#finding) | [C1040](../../claims/Yin_C_A1040_v1.md#decision-reviewed-base-change) | Tensor extension with the prescribed rational restriction for the scalar ring and the specialization field. |
| [Finding](#finding) | [C1023](../../claims/Yin_C_A1023_v1.md#decision-reviewed-all-fields) | Uniqueness for the two field extensions and generation of the complete regular ring by limits and unit inverses. |
| [Finding](#finding) | [C982](../../claims/Yin_C_A0982_v1.md#decision-reviewed-arbitrary-base) | Existence of a common rank over the tensor base with matching matrix ranks. |
| [Finding](#finding) | [C1125](../../claims/Yin_C_A1125_v1.md#decision-reviewed-finite-tests) | Greatest extension and one sequence of regular quotients uniform in scalar rings, ranks and bounded word tests. |
| [Finding](#finding) | [C1132](../../claims/Yin_C_A1132_v1.md#decision-reviewed-subgroup-counts) | Fixed finite module probability bound with inverse words and the normalized size dependence. |
| [Finding](#finding) | [C1134](../../claims/Yin_C_A1134_v1.md#decision-reviewed-field-uniformity) | Fixed word probabilities and the simultaneous field estimate. |
