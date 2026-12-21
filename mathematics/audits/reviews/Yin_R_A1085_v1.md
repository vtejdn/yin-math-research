---
author: Yin
---
# Independent review of permutation rank estimates over varying fields

## Finding

At 2026-12-21T18:22 UTC I found that the [argument of C1134 v1](../../claims/Yin_C_A1134_v1.md#argument) establishes its full [statement](../../claims/Yin_C_A1134_v1.md#statement), including the specialization estimate for dense matrices and both directions of the lattice test.
I inspected the working file with Git blob ID `a3821b1df2e4233850cbbf4aa15ade1c8e86f7ac` for Yin in an isolated agent context.
I had no role in developing the proof.
I formed my initial findings from the statement, argument and mathematical inputs before consulting assessments or prior reviews.
I then checked the cited decisions, earlier evidence and source passages.
This review covers the Claim alone.

### Fixed characteristic

In the generic domain the successive adjunctions over \(L^p\) have degree \(p\) whenever the next coordinate is absent, by the coefficient of degree \(j-1\) in a putative monic factor of degree \(0<j<p\).
The coordinates generate the field, so the resulting monomials form a basis.
Separating exponents modulo \(p\) gives (3) with one denominator for all residual monomials.
Localizing permits clearing any further denominator with a power of \(h^p\), and independence persists by the field basis.

After extending scalars, the coefficient algebra injects by flatness over the prime field.
Frobenius onto this algebra is the tensor of the automorphism of the algebraically closed coefficient field and the isomorphism onto the \(p\)-th powers of the localized domain.
This works even if the tensor product has several components.
In a product of \(m\) coordinate differences with multiplicities \(m_i\), grouping by coordinate extracts \(\sum_i\lfloor m_i/p\rfloor\ge\lfloor m/p\rfloor-s\) powers of the form \((z_i-\alpha_i)^p\).
Expanding the remaining factors in the basis preserves these powers in each coefficient, giving (4) by inverse Frobenius.

A drop by \(m\) forces at least \(m\) difference columns in each surviving determinant term of a nonzero generic maximal minor.
The zero generic rank case permits no drop.
Successive choices of nonzero coefficients have degree at most \(Dn/p^j+2C_0\) and vanishing order at least \(m/p^j-2(s+1)\), since the ratio in the two error sums is at most \(1/2\).
When \(m\ge 2s+3\), the selected \(j\) gives positive order and \(m/p^j<p(2s+3)\).
For smaller \(m\), the original minor already vanishes.
In both cases \(m>\delta n\) gives the claimed degree bound independent of \(n\).

Finite generation handles the relations of \(I\), and there are only finitely many polynomials of that bounded degree over the prime field.
The conditions of being a proper prime ideal are closed pointwise, so a finite collection of these neighborhoods covers all kernels of evaluation.
On a shared neighborhood both ranks are bounded above by the same generic rank and below by that rank minus \(\delta n\).
Thus their distance is at most \(\delta n\) even for dense matrices.

In the finite extension of the rational function field the multiplication matrices preserve the zero relations and the inverse identities after specialization off the common denominators.
Successive eigenspaces are invariant under the remaining commuting matrices, so a common eigenvector realizes every test, including the inequations.
The eigenvalues lie in a common finite extension of the prime field.
For the word tests \(n=kN\) gives error at most \(\delta k\) after normalization.
The same regular models in [C1125](../../claims/Yin_C_A1125_v1.md#uniform-finite-tests) apply to both coefficient fields, so their limits differ by at most \(\delta k\) as well.
The two errors together leave \(\epsilon/2\) for the representative field.

### Elimination and detection of small blocks

Projection onto the first unknown identifies the linearized kernel with the original kernel, including at \(z=0\) and for degree bound one.
If the chain has length \(l>0\), membership of the displayed vector in the difference map's image would give a kernel polynomial of degree at most \(l-1\) with constant term \(u_0\ne0\).
The separating functional therefore exists.
Its recurrences shift both indices of \(h_i(v_j)\) together, with zero boundary values off the diagonal from \(Au_0=Bu_l=0\).
The resulting dual lists retract both arrow maps, forcing the entire indecomposable to be the indicated rectangular block.
The chain of length zero gives a common kernel line.
The transpose blocks contribute zero nullity, including the zero-width case.
Without either chain, clearing denominators gives a square pencil invertible at some scalar since the field is infinite.
The stabilized kernel and image split for the shifted endomorphism, and the duals of a longest nilpotent chain split off a Jordan block.
For a singular \(T\) the resulting pencil is invertible at every finite scalar.
For invertible \(T\), \(T^{-1}+cI\) has the same invariant direct decompositions, giving a single type per size contributing at the selected eigenvalue.

In the trace pairing the components between each ordered pair of summands couple only to their reverse components.
An invertible composite splits the first summand off the second, forcing isomorphism.
Every nonunit endomorphism of an indecomposable is nilpotent by simultaneous stabilized kernels and images at the two vertices.
Subtracting an eigenvalue thus reduces an endomorphism to a nilpotent.
Every product term containing a nonunit is singular on that indecomposable, hence nilpotent with zero trace.
The remaining scalar pairing contributes rank one exactly when the total dimension survives in the field.
This verifies the characteristic restriction in (6).

The radical on the first side is \(\ker d_{ij}\cap\operatorname{im} d_{ji}^{\mathsf T}\), and projection of the block kernel onto it has kernel \(\ker d_{ji}^{\mathsf T}\).
The three nullities thus recover the ordinary rank of the pairing.
Equation (7) squares real normalized multiplicities.
For a list of length \(q\), blocks larger than \(m\) cost at most \(qb'/m\) in (5).
If this is below \(\theta/2\), the contributing small types have signed sum of absolute value at least \(\theta/2\).
There are at most \(2m\) such types by the rectangular and Jordan cases.
For characteristic zero or greater than \(m\), Cauchy–Schwarz gives (7) at least \(\theta^2/(8m)\).
All size and degree bounds remain fixed relative to the product normalizations at each of the finitely many eliminations.

### Mixed models and the limiting rank

The initial normalized widths coincide, so negating the rank discrepancy gives (5).
In coordinates a right multiplication acts by transpose on the source factor.
Reordering the two factors for the reverse maps pairs the coordinate matrix units with their trace duals and leaves the connecting identity independent of the assignment.
Transposition of a permutation word gives its inverse.
Thus each ordered pair of templates produces the same three integral constructions for every pair of assignments, with signs multiplied and site counts multiplied.
Induction gives all assignments to \(2^s\) positions, including repeated use of the same tuple on separate factors.

For an evaluated integral matrix of rational rank \(r>0\), choose a nonzero minor of size \(r\).
Its absolute value is at most \(B^r\).
If the rank drops by \(l\), reduction of this minor has at least \(l\) zero rows after invertible row operations.
Lifting those operations changes the determinant by a factor prime to \(p\), giving the stated \(p^l\) divisibility.
The ratio of \(r\) to the product of site counts is bounded by the fixed template dimensions.
Zero rank and characteristic zero require no estimate.

Word traces on the product factor exactly, and a union bound on each finite word ball gives the simultaneous local agreement in [C974, part 1](../../claims/Yin_C_A0974_v1.md#local-comparison).
Use the free marking on the union of the factor generators, lifting the fixed product words to this marking.
The normalized site trace and summed matrix trace give the same limiting complex nullity for all assignments.
Their product signs sum to zero, contradicting the lower bound.
For products of free groups [C1128 (1)](../../claims/Yin_C_A1128_v1.md#tensor-products-with-free-groups) also applies with scalar coefficients, exact inter-factor commutation and convergence of all unitary word moments.

For \(F\) this identifies the complex regular rank with the greatest one.
For \(w\ne1\) the regular kernel of \(1-w\) is zero by infinite orbits.
Consequently the finite regular models of C1125 with \(j\) tending to infinity eventually detect \(w\), which then has no fixed site.
The uniform word estimate \(4n_k/j\) applies on these same models over every \(K_n\), and the discrete formula (2) of C1125 gives integrality over each field.
Failures at successively increasing common cutoffs for the word test and characteristic would now give a separating sequence contradicting the comparison.
Only finitely many primes remain, handled by the preceding specialization estimate.
This proves the deterministic equivalence with convergence at each fixed finite field, retaining that hypothesis in small characteristic.

For the general marked quotient, failure of the joint tail comparison would select two diverging index sequences with the same moving coefficients at each pair, contradicting the mixed comparison.
Fixing the second index then leaves finitely many integral polynomial minor tests before taking the complex approximation limit.
Diagonal stabilization gives a prime ideal disjoint from nonzero integers since the characteristics tend to infinity.
The resulting finitely generated field of characteristic zero embeds in \(\mathbb C\) by choosing a transcendence basis and adjoining the remaining algebraic generators.
This proves subsequential realization and rules out any sequence staying a fixed distance from the prescribed lattice under the forward hypothesis.
Conversely, clearing denominators for each finite list of tests excludes only finitely many primes at which a denominator becomes identically zero.
The multiplication matrices then realize the list over a finite extension as above.
An increasing sequence of lists and primes suffices by closedness of the lattice.
The test allows finite extensions of the prime fields and presupposes a permutation approximation.

### Probability and prior evidence

I checked [C1132 (4)](../../claims/Yin_C_A1132_v1.md#the-linear-case) for the finite field acting on itself against the current proof and [R1082](Yin_R_A1082_v1.md#finding).
In the two-vertex graph, reindexing at edge zero leaves independent uniform permutations.
For matching empirical counts the probability is the reciprocal of the multinomial count at each edge, and the two-copy entropy bound controls the sum by the subgroup maximum up to the stated polynomial factor.
The projected dimensions on the finite module give one inequality for this maximum and the regular quotient estimates of C1125 give the reverse.
Auxiliary unit pivots for inverse letters shift both ranks equally.
Thus a deficit at least \(\epsilon/2\) costs at most \((N+1)^{c_Z}|K|^{-N\epsilon/2}\).
I checked the present C1132 proof directly in blob `8f312806d8e3eae9e3696f03fac0f48eea47fcd2`.
Its clarification of the loop count uses the two incidence slots as in R1082, and the linear graph here has no loops.
The field and matrix lists are finite, so the exponential rate stays positive.

Before the first step nothing is exposed, and before each later step up to the first collision the current site has only the immediately preceding incidence exposed along the path.
Reducedness excludes querying its reverse, so the fresh query has at least \(N-b\) available answers and at most \(b+1\) old sites to hit.
The expected fixed-site count is therefore bounded for each word.
Swapping two available image labels changes at most two paths per occurrence, also for inverse letters.
The conditional expectation increments are centered and bounded by \(2b\).
The secant estimate gives the exponential moment bound in the proof, and optimizing at \(t=u/(4b^2gN)\) gives the claimed exponent.
The finite word union and adjustment for small sizes prove (1).
Summability in \(N\) for each rational tolerance and size, followed by countable intersection, suffices under every coupling.

I compared the relevant arguments with [R932](Yin_R_A0932_v1.md#finding), [R1078](Yin_R_A1078_v1.md#finding) and [R1080](Yin_R_A1080_v1.md#finding).
The C974 and R932 files match commit `0c14ba8b`.
Restoring the initial selector and omitting the later decision in memory reproduces the reviewed C1125 and C1128 blob IDs.
The [quiver pairing](../../claims/Yin_C_A0997_v1.md#two-representations) and [integral tests](../../claims/Yin_C_A1001_v1.md#the-two-tests), checked against [R955](Yin_R_A0955_v1.md#finding) and [R959](Yin_R_A0959_v1.md#finding), supply precedents for the dual systems and independent positions.
The proof here calculates the finite characteristic pairing separately.

### Source coverage

I checked [Jaikin-Zapirain, GAFA 2019, Theorem 10.1, p. 530](../../literature/pdf/JZ19.pdf#page=67) for the fixed complex matrices used through C974.
The left groups are trivial, and a finite nonempty site set gives a free cofinite left action.
I used the [recorded source inspection](../literature/JZ19/Yin_U001.md#jz19-u001) and R932 at their stated scope, including the qualifications and the project completion of the cutoff step.
I did not re-audit the original proof.

For attribution I checked the following statements against the local arguments.
The monomial order step is Dickson's lemma in [Nagel–Römer, arXiv v2, Remark 3.1(i), p. 3](../../literature/pdf/NR17--arxiv-v2.pdf#page=3), and the finite generation conclusion is the field case of [Stacks, Lemma 10.31.3](../../literature/pdf/The26b/00FM--20261101.html#00FO).
The compactness used here is the countable two-point case of [Kehle, Theorem 1.22](../literature/Keh25/Yin_U001.md#exact-accepted-interfaces).
For the fixed prime the finite residue field conclusion also follows from [Stacks, Theorem 10.34.1(1)](../literature/The26b/Yin_U002.md#residue-fields-of-finite-type-algebras) after adjoining inverses of required nonzero values.
The proof supplies its own specialization, including the separate change of characteristic.

The pencil blocks agree with the Kronecker decomposition in [Futorny, Rybalkina and Sergeichuk, arXiv v2, §1.1, (1)–(3), pp. 2–3](../../literature/pdf/FRS14--arxiv-v2.pdf#page=2) after reversing chain bases and using the parameter \(-z\).
The local Jordan argument handles the invertible regular part over each algebraically closed field.
The minor estimate is Hadamard's inequality applied to the transpose, as stated in [Meckes, 27 April 2019, p. 58, before Theorem 6.14](../../literature/pdf/Mec19.pdf#page=58).
The permutation bijection is the one following [Warnke, arXiv v1, Remark 16, p. 8](../../literature/pdf/War16--arxiv-v1.pdf#page=8).
His [Lemmas 21 and 24, pp. 12–13](../../literature/pdf/War16--arxiv-v1.pdf#page=12) give the Hoeffding–Azuma estimate with increment bounds \([-2b,2b]\) and sum of squared interval lengths at most \(16b^2gN\).
These comparisons identify the direct calculations in C1134.
I found no unresolved source issue in the inspected uses.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1134_v1.md#statement) | All fields and bounded word matrices, deterministic tests and sequences, joint probability, sofic limits, lattice equivalence and uniform specialization. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1134_v1.md#argument) | Whole proof of (1)–(7), including the degree and order estimates, realizations, mixed nullities, integral comparison, limit passages and tails. |
| [Finding](#finding) | [C974](../../claims/Yin_C_A0974_v1.md#decision-reviewed-uniform-sofic) | Fixed complex rectangular ranks on finite permutation approximations of the quotient and its finite products. |
| [Finding](#finding) | [C1125](../../claims/Yin_C_A1125_v1.md#decision-reviewed-finite-tests) | Uniform regular models for every field, greatestness, integral values and estimates for words with inverses. |
| [Finding](#finding) | [C1128](../../claims/Yin_C_A1128_v1.md#decision-reviewed-relative-continuity) | Complex regular rank as greatest extension and convergence on exact permutation products for free groups. |
| [Finding](#finding) | [C1132](../../claims/Yin_C_A1132_v1.md#decision-reviewed-subgroup-counts) | Estimate (4) at each fixed finite field, normalization, word linearization and polynomial prefactor. |
| [Finding](#finding) | [C997](../../claims/Yin_C_A0997_v1.md#decision-reviewed-quiver-pairing) | The two complex quiver systems and trace pairing as precedent only. |
| [Finding](#finding) | [C1001](../../claims/Yin_C_A1001_v1.md#the-two-tests) | Linearization and independent opposite factors for complex parameters as precedent only. |
