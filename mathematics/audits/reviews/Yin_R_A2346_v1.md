---
author: Yin
---

# Repeated first differences on finite orbits and uniform tests for pairs

## Finding

At 2026-12-29T16:16 UTC a separate agent for Yin independently checked the entire statement and argument of [C2377 v1 as proposed](../../claims/Yin_C_A2377_v1.md#decision-initial).
The reviewer had no role in the development and received the fixed proposal, its required inputs and the review instructions without prior findings or author discussion.
The argument passes at the stated scope, including the row estimates under the solution hypotheses of C2364.

### Recovery

The stabilizer \(L\cap xBx^{-1}\) of \(xB\) is abelian, so every orbit of \(L\) is infinite under the nonamenability hypothesis.
On an infinite generator orbit, successive summation gives the same interval bound at each inversion because both constant tails vanish, including for a square summable solution.
On a finite orbit disjoint from the support bound, a transported homogeneous solution is polynomial on all integer indices.
A single zero gives infinitely many zeros even if the return map is nontrivial.
For unitary transports the polynomial is bounded, so the norms are constant on the orbit.
Thus every infinite component after the finite edge deletion carries zero, and only finitely many vertices on the finite components need recovery.

On a return of length \(n\), the value at index \(kn\) in the initial fiber is \(s_i^{-kn}z(y)\).
Subtracting the recursively computed particular solution gives the values of a polynomial of degree less than \(p_i\) at the \(p_i\) distinct indices \(0,n,\ldots,(p_i-1)n\).
These determine the required edge value by rational operations even for \(p_i=1\) or \(n=1\).
The paths and interpolation maps can all be fixed before seeing the input.
Hence the recovery commutes with the fiber maps used in descent and also works on a support bound larger than the actual support.

### The two representations

One can restrict to the countable subgroup of the labels by regular coset decomposition.
The power inequality on unit vectors gives \(\|(1-s_i)\xi\|^{p_i}\le\|A_i\xi\|\), so the level set argument of C2251 gives the gap.
Writing \(J\) for the inclusion with a zero first entry, we have \(PX=P\operatorname{diag}(A_i)JT\), so the same spectral cut on \(T\) controls all entries by bounded left multiplication.
No simultaneous choice of sequences for unrelated lower limits is needed.

In the adaptation of C2348 through C2362, the quotient representations retain the inverse and projection identities by norm approximation.
The finite remainder with zero projection has a square summable primitive by \(B_\Delta\), hence a finite one by recovery.
The estimates and corner moments in C2348 (6)–(11) use the projected blocks and the input poles, so replacing the differences by finite sums of translations preserves the smaller quotient equation.
The preimages of the new coefficient subgroups are still contained in the old free abelian preimages.
On return, separation by C2332 on adjoints with trivial coefficient subgroup applies after collecting positions at the maximal rank, with ordinary coordinate equality at rank zero.
One recovery on the original support then solves all the leading equations modulo lower ranks wherever they hold.
Only rational combinations of monomial multiples occur, so the subtraction preserves pole bounds and the strict decrease in C2348 still applies.

Equation (3) places \(Y_i\) in \(\mathcal A\) since \(A_i^{-1}F_i\) has only conjugated cyclic denominators.
The exact equation \(A_iY_i=X_i\) now meets C2371 v2 (3) for each \(i\), giving coefficients in \(\Lambda\) and length at most \(d+p_i\) with powers of the input directions and conjugates of powers of \(s_i\).
The case of C2348 (4) with no first list applies to each difference by compression of the column cut.
Consequently the adjusted input to \(\Delta Y_1\) changes only by finite terms over \(\Lambda\).
At each maximal rank in the second descent, recovery before reduction agrees with the primitive modulo lower ranks by uniqueness, even when the input at that subgroup is empty.
Splitting, recovery and C2333 (1) keep each positive length term within powers of one input list and its factor count, using the rational span of the weights.
Exactness supplies the finite primitive at rank zero, covering \(d=0\) as well.
Adding the finite differences preserves these bounds.

### Transfer and row estimates

For equality the primitive and its directions can be named by words, and C2333 (4) applies to the cleared equations with the power and conjugation identities retained.
The destination needs the original infinite orders and commutations, with no group structure test.
The remaining pair cases match C2362, C2371 v2 and C2378.
Commuting powers allow direct clearing, and otherwise the controlled common primitive gives rational substitutions on the original weights.
The equalities after substitution therefore certify a rationally defined subspace for each kernel vector, and the certificates for rational bases can be enumerated.
Repeated factors preserve the triangular linearization used for the strict moment bound in C2334.
Together these tests cover the promised closed family, whose enumerable finite exclusions suffice for the finite cover search without deciding the alternative at a marking.

Right translations preserve the first pair in a row.
At a fixed row, clearing to common exponents uses integer substitutions, so the bounded products across solutions and their linear combinations meet the coefficient requirement for the support argument of C2364.
Since \(\pi_{\ker A}=I-CA\), adjoining the identity word suffices for the kernel projection and the integer trace conclusion passes to it.
The ordinary matrices act on the original row variables, and cutting the original factors retains the asserted spectral lengths.
Thus the minor, tolerance and integration estimates of C2364 apply, including its zero rank convention.
The height bound for row ranks at most one assumes a solution of \(CAA^*=A^*\), also guaranteed by the cited tolerance.

The declared sources cover the uses checked here.
The review takes the fixed input results at their stated scopes and checks the adapted steps above.
It does not re-audit their full proofs or original literature, establish priority or assess completion of a Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2377_v1.md#statement) | Entire column implication, representations, transfer, pair hypotheses and uniform estimates. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2377_v1.md#argument) | Whole proof including both descents, interpolation, word certificates and the row applications. |
| [Finding](#finding) | [C2251](../../claims/Yin_C_A2251_v1.md#decision-reviewed-cyclic-gap) | Regular gap for powers at unit phase. |
| [Finding](#finding) | [C2362](../../claims/Yin_C_A2362_v1.md#decision-reviewed-arbitrary-pair) | Common cutoff, adaptation of the descent and simple pairs. |
| [Finding](#finding) | [C2348](../../claims/Yin_C_A2348_v1.md#decision-reviewed-successive-products) | Quotient argument, critical data, coefficient descent and the zero-list implication. |
| [Finding](#finding) | [C2332](../../claims/Yin_C_A2332_v1.md#decision-reviewed-abelian-separation) | Separation on quotient fibers and in the second descent. |
| [Finding](#finding) | [C2371 v2](../../claims/Yin_C_A2371_v2.md#decision-reviewed-normal-abelian) | Cyclic division with direction control and the commuting and cyclic quotient alternatives. |
| [Finding](#finding) | [C2333](../../claims/Yin_C_A2333_v1.md#decision-reviewed-retained-directions) | Rank reduction with retained powers and positive tests. |
| [Finding](#finding) | [C2378](../../claims/Yin_C_A2378_v1.md#decision-reviewed-metabelian-grid) | Pairs with powers generating a torsion-free metabelian group. |
| [Finding](#finding) | [C2334](../../claims/Yin_C_A2334_v1.md#decision-reviewed-uniform-fractions) | Strict moment bounds, rational certificates and effective cover. |
| [Finding](#finding) | [C2364](../../claims/Yin_C_A2364_v1.md#decision-reviewed-row-bounds) | Hypotheses for the kernel, projection, support, minor and spectral estimates in the enlarged format. |
