---
author: Yin
---
# Independent review of the moment threshold and scalar approximation

## Finding

At 2026-12-21T14:13 UTC I found that the [argument of C1096 v1](../../claims/Yin_C_A1096_v1.md#argument) establishes its full [statement](../../claims/Yin_C_A1096_v1.md#statement) at Git blob `fe65638e4d6f8301f9136864d8b03096acd198d7`.
I worked for Yin in a separate agent context and took no part in development or repair.
I received the objective, fixed input, scope and applicable rules without proposer dialogue or defenses.
I formed my initial findings from the mathematics and necessary inputs before reading assessment outcomes and earlier reviews.
This finding covers the Claim alone.

### The threshold and the inverse requirement

At the regular tracial point of C1078, cyclicity gives half the observation in (2) as the summed trace of \(t|X|^2/(1+t|X|^2)\).
The substitution at a positive singular value \(x\) gives \(x^s c_s\), with integrable powers at both ends precisely for \(0<s<2\).
The zero atom contributes nothing, and division by \(d\) gives the probability normalization used in (1).
The exact point with empty background gives the summed rank before that division.

In (10) the intersection of the two lower spectral subspaces lies in both domains.
It meets the spectral subspace of \(|A+B|\) above \(t\) trivially, so the trace of that upper projection is bounded by the sum of the two codimensions.
Integrating yields the factor \(2^s\), also for \(s<1\).
The single lower subspace gives the left product bound, and polar decomposition passes it to the right.
The product trace in (11) multiplies the normalized moments and the support masses, so one strict drop below one suffices at each exponent.

For the change of modulus the moments of \(A_i\) are uniformly bounded, and for fixed \(h\) each telescoping term has a factor with moment tending to zero.
Rounding \(b^h/c\) gives \(|1-ca/b^h|\le c/(2b^h)\) before taking the limit in \(i\).
Thus even with the factor in (10) a strict drop survives at the original \(s\).
Concavity gives downward closure and boundedness of each fixed test gives openness at positive exponents.
Row signs make the trace at least \(d\) because each identity coefficient on the diagonal is \(1\bmod b\).
Pairing the polar contraction against the positive absolute value bounds this trace by \(\mathrm t|X|\).
This excludes a strict drop at exponent one and gives the asserted value at every positive endpoint.

As \(s\downarrow0\) the bounded singular values give the support mass in the limit.
At full support the secant slopes of \(x^s\) from zero decrease to \(\log x\) for \(x>0\).
Subtracting them from a common upper bound permits monotone convergence even for logarithm \(-\infty\).
A negative secant forces a negative limiting slope, and a negative limit gives a negative secant.
This proves the equivalence of (4) with \(\sigma(G)=0\) under the omitted-zero convention of [A0008](../../tasks/Yin_T_A0008_v2.md#original-question).
For a kernel, C587 applies on the very power tested at any \(p\mid b\), since the reduction is the identity.

Starting with an inverse failure, left multiplication by the lifted inverse gives an \(X\) that still kills every vector of the original kernel.
The same holds for \(I-(I-X)^a\) at the higher congruence.
Tensor powers reduce each rank fraction strictly below the reciprocal of the number of distinct primes.
Subgroup inclusion and diagonal repetition preserve these fractions, so the sum with the prescribed residues has fraction strictly below one.
This proves (5), including a single prime power.
C738 part 2 applies separately at each prime on all powers, with symmetry under coordinate permutations.
Only the inverse clause is tested here.
The argument leaves open whether the inverse tests imply equality of rational relations or (4) implies the full determinant inequality.

### Corners and the two closures

Finite support gives the forward reduction to a finite group \(D\), whose regular representation takes its trace to the normalized matrix trace.
The right cosets give the same spectral measure in an overgroup.
In the reverse direction a single system of C762 has \(b_0\) diagonal positions, enough for \(d\), each of trace \(b_0^{-2}\).
The off-diagonal trace vanishes by cyclicity, so the factor against the summed trace is \(b_0^{-2}\).
At odd \(p\) the multiplier clears the denominators and is one modulo \(p\).
At two, squaring \(I+2^r Z\) raises \(r\ge1\) by at least one.
After \(2v\) squarings the denominator \(2^{2v}\) leaves a factor of two.
The complement of the corner carries \(\lambda\), so a nonzero kernel persists and at full support its scalar logarithmic contribution combines with the corner to give \(\log\lambda+2k b_0^{-2}\mathcal P(X)\).
The choice at two has \(\lambda=1\), and at odd primes \(k\) can grow with \(\lambda\) fixed.

The independent products use only finitely many copies at each step.
In rank they give \(1/p\) in the closure at every failed prime.
Conversely for a reduced \(a/c\) the integer combination with one gives \(1/c\), hence every \(1/p\) for \(p\mid c\).
A sufficiently close integral approximant then yields a kernel by the finite representation.
Rank subadditivity and both product bounds justify the ring operations.

For the positive moments the scalar multiplication argument fixes a bounded first approximant before choosing the accuracy of the second.
Thus no uniform multiplier bound on an approximating sequence is needed.
Integer multiples of powers of an element in \((0,1)\) approximate all reals, and (10) passes real limits to the closure.
An integral approximation to \(1/2\) gives a strict drop at modulus two by the finite representation.
Conversely a positive threshold gives a failing test there, so (12) and independent products give \(1/2\) in the closure at some \(0<s<1\).
Conjugation in the group basis preserves the trace on positive operators and commutes with the real spectral cutoffs.
The discarded tails have vanishing \(s\)-moment, and the column at the identity gives real finite approximations to each bounded cutoff in trace Hilbert norm.
Concavity controls the moment by the \(s\)-th power of that norm for \(0<s<1\).
These steps apply in every overgroup after the scalar approximations have been obtained.

### Simultaneous limits and geometry

Each finite set of residue prescriptions uses only a finite union of supports.
Approximating \((T-B)/b\) works at any required accuracy for that fixed \(b\), so successive finite stages suffice even as \(b\) grows.
Under the all-primes hypothesis \(E_0(J)\) contains the rational group ring, and hence its entire rank closure.
The opposite inclusion follows from the inclusion of the integral group ring.

In (8) the exponent \(s_0\) is fixed before \(c\).
After \(R\) is chosen, the bound on \(H\) controls the moment of \(RH\), while rank is bounded by that of \(R\).
Taking the positive square preserves rank and gives exactly the former moment at \(s_0/2\).
With \(c=db\), divisibility of \(1-V_k\) by \(db\) clears the denominators of \(T\) and leaves the required residue.
The error has \(V_k\) on the left, so the right product bound applies without commutation.
The least admissible \(k\) grows at most logarithmically in \(1/\epsilon\) for the fixed data, giving polynomial coefficient cost.
The positive tests are allowed a kernel, which supplies the stated mass tending to one for the rational eigenvalue.

For (9) the last output compression of the graph projection cancels the two factors \(v^{-1/2}\) against the inverse scale.
The nonzero row scalings preserve the kernel of the stacked difference.
Projection to the input identifies the common graph with that kernel by a bounded isomorphism, leaving trace \(\delta\) in each orthogonal remainder.
Compression cannot increase the trace of either positive remainder.
C1076 gives both trace norm limits with the same two parameters, so the bound \(2\delta\) passes to the visible projections even for singular stacks.
Entrywise rank subadditivity suffices for every fixed matrix size.

### One group and the scope of the evidence

The single group in C755 (3) is torsion-free, belongs to \(\mathcal C\), passes all field and power tests and supplies a kernel at every prime.
The recursive input of C750 has finite stages \(G^j\times D\) on its powers, and its restricted direct power contains (6).
The finite regular representation on \(D\) is faithful over any field by its identity column.
C762 (8) applies to repeated factors, using split matrix rings in odd characteristic and the split augmentation with nilpotent kernel in characteristic two.
C747 (ii) applies with \(G^j\in\mathcal C\), coefficient algebra \(kD\) and rational localization.
The natural Laurent summands of \(K_0\) allow descent of every negative class to one finite stage.
This verifies the separate vanishing hypothesis of C750 on every power in positive characteristic.
The construction is independent of the field, and the finitely generated coefficient field and polar isometry argument of C755 covers characteristic zero.
For finite subgroups the first quotient has successive free quotients, the second HNN step has the tree fixed point used in C762, and the final cyclic shifts have infinite order in the quotients.
Each finite subgroup therefore embeds into a finite product of the \(B_v\), whose squares and commutators lie in a central subgroup of exponent two.
The embedded \(B_v\) have unbounded orders.

I checked the eight selected decisions, the relevant arguments and the applicable independent findings [R1035](Yin_R_A1035_v1.md#finding), [R1033](Yin_R_A1033_v1.md#finding), [R533](Yin_R_A0533_v1.md#finding), [R689](Yin_R_A0689_v1.md#finding), [R714](Yin_R_A0714_v1.md#finding), [R707](Yin_R_A0707_v1.md#finding), [R698](Yin_R_A0698_v1.md#finding) and [R701](Yin_R_A0701_v1.md#finding).
Restoring each initial selector and omitting the later decision in memory reproduced all eight reviewed Claim blobs.
I reuse their upstream coverage only at the interfaces below.

I found the source evidence adequate.
I checked the original passages bound below at statement and applicability depth.
The spectral measures are finite, the scale measures are sigma-finite, and the kernels used for changing the integration order are nonnegative and product measurable.
The integers form a principal ideal ring, and distinct exact prime powers generate pairwise comaximal ideals.
The operator results apply in finite tracial amplifications, with the normalization changed explicitly in (1).
I did not re-audit the general external proofs or assess priority or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1096 statement](../../claims/Yin_C_A1096_v1.md#statement) | All quantifiers, (1)–(9), the prescribed limits, finite subgroup restrictions and the single presentation. |
| [Finding](#finding) | [C1096 argument](../../claims/Yin_C_A1096_v1.md#argument) | Whole proof, including (10)–(12), the endpoints, all congruences, both metrics, geometry and the example. |
| [Finding](#finding) | [A0008 conventions](../../tasks/Yin_T_A0008_v2.md#original-question) | Regular rank, summed trace, omitted-zero logarithm, completed rings and inverse requirement only. |
| [Finding](#finding) | [C1078](../../claims/Yin_C_A1078_v1.md#decision-reviewed-intrinsic-spectrum) | Exact and quadratic observations at the regular point with empty background. |
| [Finding](#finding) | [C1076](../../claims/Yin_C_A1076_v1.md#decision-reviewed-two-errors) | Affiliated image and the joint trace norm limit in (1)–(2) for the two bounded systems. |
| [Finding](#finding) | [C587](../../claims/Yin_C_A0587_v1.md#decision-reviewed-completed-ring-evaluations) | Affiliated invertibility under the determinant sign on the tested power. |
| [Finding](#finding) | [C738](../../claims/Yin_C_A0738_v1.md#decision-reviewed-modular-inverses) | Part 2 for the primes with no inverse failure on any power. |
| [Finding](#finding) | [C762](../../claims/Yin_C_A0762_v1.md#decision-reviewed-positive-tests) | Single corner, denominator and trace, finite coefficient algebras in (8), passage to unions and finite subgroups. |
| [Finding](#finding) | [C755](../../claims/Yin_C_A0755_v1.md#decision-reviewed-hyperbolic-examples) | Single group, (3), class membership, stable finiteness on powers and the characteristic-zero argument. |
| [Finding](#finding) | [C747](../../claims/Yin_C_A0747_v1.md#decision-reviewed-relative-assembly) | Finite products in the class, part (ii) with finite group algebra coefficients and Laurent descent. |
| [Finding](#finding) | [C750](../../claims/Yin_C_A0750_v1.md#decision-reviewed-simultaneous-presentation) | Recursive embedding with the whole restricted power, (1)–(2) for each positive characteristic and the two extension steps. |
| [Finding](#finding) | [AP18](../../literature/pdf/AP18.pdf#page=109) | Draft, Proposition 7.2.3, spectral projections and polar part of an affiliated operator. |
| [Finding](#finding) | [AP18](../../literature/pdf/AP18.pdf#page=111) | Lemma 7.2.7 and Theorem 7.2.8 for subspace traces and closed sums and products. |
| [Finding](#finding) | [MSY23](../../literature/pdf/MSY23.pdf#page=28) | Published pp. 28–29, Lemmas 5.1–5.3 and Definition 5.4 for polar decomposition, kernel, matrix amplification and summed rank. |
| [Finding](#finding) | [Tao11](../../literature/pdf/Tao11--author-preliminary.pdf#page=123) | Preliminary edition, Theorem 1.4.44 for increasing nonnegative differences from the common upper bound. |
| [Finding](#finding) | [Tao11](../../literature/pdf/Tao11--author-preliminary.pdf#page=127) | Theorem 1.4.49 for bounded tests and integrable spectral tails. |
| [Finding](#finding) | [Tao11](../../literature/pdf/Tao11--author-preliminary.pdf#page=216) | Theorem 1.7.15, printed pp. 200–201, for (2) and the tail integrals in (10). |
| [Finding](#finding) | [Hun74](../../literature/pdf/Hun74.pdf#page=166) | III, Theorem 3.11(ii), printed p. 140, for coprime integers in the denominator and congruence arguments. |
| [Finding](#finding) | [The26b](../../literature/pdf/The26b--algebra-20261002.pdf#page=30) | Commutative Algebra, Lemma 15.4(1), integer congruences on each finite set of coefficients. |
