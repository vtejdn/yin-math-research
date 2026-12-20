---
author: Yin
---

# Independent review of the directed rank distance and specialization of primes

## Finding

At 2026-12-20T21:28 UTC I completed an initial independent review for Yin of the full [statement](../../claims/Yin_C_A1035_v1.md#statement) and [argument](../../claims/Yin_C_A1035_v1.md#argument) of [C1035 v1 as registered at 2026-12-20T21:24 UTC](../../claims/Yin_C_A1035_v1.md#decision-initial).
I worked in a separate agent context and took no part in developing the proof.
I received the fixed claim, the applicable rules and human scope, with access to the named inputs and the [A0009 contract](../../tasks/Yin_T_A0009_v1.md#contract).
I first read C1035 and the needed argument of C1034 while its decision was open, then checked the earlier mathematical inputs and their applicable reviews and the source passages below.
I used no separate review of C1034 and received no development dialogue, author defense or prior finding on C1035.

**Mathematical conclusion.**
The argument establishes all assertions, including the minimum over regular couplings and the supremum using only central rows.
I found no unresolved mathematical step.
The comparison uses an arbitrary normalized \(\rho\) and a normalized \(\theta\) satisfying all the central square identities.
This finding concerns the rank comparison alone and makes no Task completion assessment.

### The measure and the comparison used from C1034

I checked [C1034 v1](../../claims/Yin_C_A1034_v1.md#argument) directly for its formulas (1)–(3) and the splitting used here.
In [C982](../../claims/Yin_C_A0982_v1.md#dimensions-of-projected-equations) the free module modulo the equation rows gives witnesses for each implied system, and the witness ranks cancel under projection.
This supplies monotonicity and the image and kernel identity for finite projected equations on all left modules.
The submodule conditions on \(V\subseteq W\) in C1034 ensure that every matrix acts on the corresponding powers modulo \(V\).
In a projection kernel one can subtract the projected coordinates in \(V\) from a representative, since the inverse image contains the whole power of \(V\).
The dimensions subtracted on the two coordinate sets therefore add correctly.
The graph formula gives the product bounds, and projection of a triangular image gives the lower diagonal image while its kernel contains the upper diagonal image.
For the filtration, adjoining \(W_{i-1}^m\) to \(\operatorname{im}T\cap W_i^m\) and subtracting \(m d(W_{i-1})\) gives exactly the difference of the two consecutive intersection dimensions.
This bounds the quotient rank from above and gives (5) by telescoping.

Centrality makes the ranks of \(a^jT\) decreasing and supplies both product inequalities.
The image rank on \((\ker a^j)^n\) lies below \(\rho(T)-\rho(a^jT)\) by the kernel identity on \(\operatorname{im}T\).
The reverse bound loses at most \(n(\rho(a^j)-\rho(a^{2j}))\) since this is the input codimension of the sum of the kernel and image powers.
It tends to zero.
Thus \(Q_a\rho\) is a limit of ranks, and the common infimum over two exponents gives \(P_aP_b=P_{ab}\) and idempotence.
Additivity gives commutation with the complementary operations.

For a summand \(\eta\) with \(h>0\) vanishing power limits, the codimension at step \(hj\) of the simultaneous filtration is bounded by \(\sum_{\alpha=1}^h\eta(a_\alpha^j)\) by the common kernel inclusion.
This tends to zero.
For \(h=0\) the filtration uses the whole space at its first step.
Each indicated \(a_\alpha\) kills the successive quotients.
A full element \(b\) preserves the dimension of \(W_i\) because its kernel has dimension zero.
Consequently \(bW_i+W_{i-1}\) has the dimension of \(W_i\), giving full quotient rank also for \(b^2\) by the Sylvester inequality.
The partial sums in (5) converge coordinatewise to a rank of the full mass dominated by \(\eta\).
Summing and then imposing the closed conditions for all finite lists by compactness gives a rank below \(\rho\) in the square face with prescribed values \((P_a\rho)(I)\).

On that closed face the powers have constant rank by comparison with powers of two.
At an extreme point the idempotent splitting forces each central rank to be zero or one.
The null elements in \(A\) form a proper ideal by subadditivity and the product bounds, and products of full elements are full, giving a prime \(\mathfrak p\).
The kernel of reduction modulo this prime has rank zero entrywise.
Nonzero central denominators in \(A/\mathfrak p\) act injectively on its tensor product with \(E\) by a \(K\)-basis of \(E\).
They preserve matrix ranks by the full rank inequality, so the common denominator argument of [C1020](../../claims/Yin_C_A1020_v1.md#finite-matching-and-localization) applies.
Uniqueness in C1023 now forces \(r_{\mathfrak p}\) for any rank with these central values.

The prime ideal conditions are closed in the product of indicator coordinates.
For a constructibly convergent net, every cluster rank has the prescribed indicator coordinates, hence is the unique rank just identified.
Compactness gives continuity of every \(f_T\).
Finite intersections of principal opens are principal, so inclusion and exclusion recover the masses of all clopen cylinders.
Their finite partitions uniformly approximate continuous tests as in [C1032](../../claims/Yin_C_A1032_v1.md#passing-to-the-limit-over-finite-fields-of-coefficients).
Regularity and Riesz representation give uniqueness and compactness of the probability parametrization.
Its compact convex image contains every extreme point of the face.
A point of the face outside the image would be strictly separated in finitely many coordinates.
The separating functional attains its maximum over the face on a compact face with an extreme point by [C1031](../../claims/Yin_C_A1031_v1.md#the-average-and-restriction).
This proves surjectivity.
Applying this description to the rank obtained by the filtration gives \(\mathscr S\rho\le\rho\) on every matrix, with \(\mu_{\mathscr S\rho}=\mu_\rho\), and gives equality for \(\theta\).

### Descent, specialization and the row tests

The images of \(A\) generate each residue field as a field over \(K\).
The chosen transcendence degree permits all the required embeddings, with no compatibility between different primes needed.
The hypotheses on \(E\) are exactly those of [C1023](../../claims/Yin_C_A1023_v1.md#statement).
Pullback along each embedding and along each scalar automorphism preserves normalization, so uniqueness identifies the residue ranks and gives invariance.
Every finite matrix involves only finitely many tensors, so [C1022](../../claims/Yin_C_A1022_v1.md#polynomial-sublevels) applies with field \(\Omega\) and algebra \(E\otimes_K\Omega\).
Its filtered interpolation bounds \(h_n r(D(z))\) by \(h_{n+l}a\) at a closure point of a nonempty sublevel at \(a\).
A violation forces exponential growth against the polynomial bound, or an immediate contradiction for \(a=0\) or degree bound \(l=0\).

With fixed monomial order, invariance of each bounded degree vanishing space fixes the entries of its unique reduced echelon basis as in [C1024](../../claims/Yin_C_A1024_v1.md#rank-invariance-and-fields-of-definition).
An algebraic element outside the purely inseparable closure has a distinct conjugate, and the conjugacy extends after fixing a transcendence basis over the algebraic part.
Translation of a transcendental basis element by one also extends over the algebraic closure, in every characteristic.
Purely inseparable roots are unique.
In positive characteristic each polynomial has only finitely many coefficients, so a single Frobenius power for that polynomial places it over \(K\) without changing its zero set in \(\Omega\).
The simultaneous equations at the residue tuple therefore amount to membership of their values in \(\mathfrak p\).
Each sublevel is Zariski closed and persists under enlarging the prime, giving \(f_T(\mathfrak q)\le f_T(\mathfrak p)\) when \(\mathfrak p\subseteq\mathfrak q\).

On a summand where some \(a_i\) is full, extracting that entry bounds the row rank below by the whole mass, which is also its one-row upper bound.
On the all-\(Q\) summand concatenation bounds it above by the sum of the vanishing ranks.
The mass on which all entries of any fixed nonempty sublist are full is \((P_{\prod a_i}\rho)(I)\) for the product over that sublist, exactly the mass of the intersection of the corresponding \(D(a_i)\).
Finite inclusion and exclusion yield the limit \(\mu(U)\).
Over each residue field the row rank is \(1_U\) for every positive exponent, giving \(\theta(V_j)=\nu(U)\).
The normalizing divisor is one, with a one-entry zero row available for the empty union.
This proves the lower bound as a supremum without assuming that a finite row realizes it.

### The two orders and attainment

Failure of inclusion is the union of the open rectangles \((X\setminus D(a))\times D(a)\) in the constructible product.
For a point \(\mathfrak p\) of an open lower set, no point \(\mathfrak q\) of its compact complement is contained in \(\mathfrak p\).
Choose an element of \(\mathfrak q\setminus\mathfrak p\) for each such \(\mathfrak q\).
Their clopen zero sets have a finite subcover, so the product of those finitely many elements belongs to every prime of the complement and stays outside \(\mathfrak p\).
This gives a principal neighborhood inside the set, and every principal open is lower.
Taking a compact subset of \(O\) of \(\nu\)-mass within \(\epsilon\) of \(\nu(O)\) gives a finite union \(U\subseteq O\) covering it.
Then \(\nu(U)-\mu(U)\ge\nu(O)-\mu(O)-\epsilon\), the direction needed in (3).

On the compact order graph the positive unital functionals form a closed subset of the product of bounded test intervals.
Riesz representation identifies them with regular probabilities.
Continuous pushforwards are regular by compact inner approximation, and the two marginal maps are continuous on tests.
A pair outside their joint image is outside a finite test projection by compactness.
Separation from the compact convex projection gives the two continuous functions in the proof, with maximum \(c\) attained by a point mass on the graph.
The sections defining \(h\) are nonempty by reflexivity and compact by closedness.
They increase under the order, and projecting the compact portion of the graph where \(f(x)\ge t\) gives \(\{h\ge t\}\).
Taking complements of the strict sublevel inequalities gives \(\alpha(h\ge t)\le\beta(h\ge t)\).
Integrating between \(\min f\) and \(\max f\) compares the integrals of \(h\), even for signed \(f\).
Together with \(f\le h\) and \(h+g\le c\) this rules out strict separation.

The two added isolated points preserve compactness and closedness of the order graph.
The lower set comparison uses the extra mass on the first marginal at the bottom and on the second at the top.
After rescaling, restriction to the clopen square removes at most \(2\delta\) from mass \(1+\delta\).
The two marginal deficits are projections of the restrictions to \(X\times\{\top\}\) and \(\{\bot\}\times X\), respectively.
Both are regular and have mass \(b\le\delta\).
For \(b>0\) iterated integration of a continuous test against these deficits divided by \(b\) gives a positive functional of mass \(b\) with the required marginals.
The inner integral is continuous since compactness in the integrated variable makes the variation of the test uniform there near any fixed first coordinate.
Riesz representation therefore gives a regular Borel correction even when the product Borel sets exceed the product sigma algebra.
For \(b=0\) no correction is needed.
The resulting failure probability is at most \(\delta\), including at \(\delta=0,1\).
Every coupling assigns at least \(\nu(O)-\mu(O)\) to \((X\setminus O)\times O\), where inclusion fails.
Thus the bound is attained.

### All matrix sizes and the whole square face

For each \(m\)-by-\(n\) test the integral for \(\theta\) is exact and the integral for \(\rho\) is a lower bound.
With \(\mu\) first, \(\theta(T)-\rho(T)\) is therefore at most the integral of \(f_T(\mathfrak q)-f_T(\mathfrak p)\).
This integrand is nonpositive on the order graph and bounded above by \(\min(m,n)\) elsewhere.
Dividing by this positive size and combining with the row limits proves (1).
The zero matrix makes the supremum zero whenever \(\theta\le\rho\).
Replacing \(\rho\) by \(\mathscr S\rho\) preserves the measure and thus the supremum, giving \(\theta\le\mathscr S\rho\) for every such \(\theta\).
Since \(\mathscr S\rho\) itself belongs to the face and lies below \(\rho\), it is greatest there.
If \(\rho\le\rho'\), this applies to \(\mathscr S\rho\le\rho'\) and gives order preservation.
For \(\rho_i\to\rho\) pointwise, an excess \((\mathscr S\rho_i)(T)\ge (\mathscr S\rho)(T)+\epsilon\) for some \(\epsilon>0\) on a subnet would persist at a cluster rank by compactness.
The cluster rank belongs to the closed face and lies below the limiting \(\rho\), contradicting greatestness.

### Sources and limits

I checked the [rectangular rank conventions](../literature/JZLA20/Yin_U001.md#rank-and-closures) from §2.4 and used the unchanged coverage of [R940](Yin_R_A0940_v1.md#finding), [R979](Yin_R_A0979_v1.md#finding), [R981](Yin_R_A0981_v1.md#finding) and [R982](Yin_R_A0982_v1.md#finding) for the earlier dimension, localization, sublevel and arbitrary field results at the scopes above.
Only the echelon argument of C1024 is used in arbitrary characteristic.
I checked the compact face and clopen approximation arguments in C1031 and C1032 at their uses.
The normal operator application in C1034 is outside this review.

I verified [BHV08, draft of 23 February 2007, Appendix A.3, printed p. 316](../../literature/pdf/BHV08--draft-2007.pdf#page=322).
I accept the stated Riesz representation theorem on the compact Hausdorff spaces used here, where all continuous tests have compact support and finite mass gives inner regularity on Borel sets by outer regularity of complements.
I checked [Fritz, arXiv v2, pp. 2–3, Definition 1 and Theorem 3(a),(d)](../../literature/pdf/Fri19--arxiv-v2.pdf#page=2).
The closed upper set inequality there reverses on open lower sets by taking complements, with the same marginal order.
This verifies the attribution for the zero-cost criterion, whose compact case is proved in C1035.
I found no unresolved source issue at these uses.
I did not re-audit the original external proofs or assess priority.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1035 v1 statement](../../claims/Yin_C_A1035_v1.md#statement) | Both topologies, specialization, all of (1) with row sufficiency and attainment of the coupling minimum, greatestness, order preservation and coordinate upper semicontinuity. |
| [Finding](#finding) | [C1035 v1 argument](../../claims/Yin_C_A1035_v1.md#argument) | Whole argument over arbitrary ground fields and nonzero commutative unital algebras in scope, with all matrix sizes, regular probabilities and the full square face. |
| [Finding](#finding) | [C1034 v1 statement](../../claims/Yin_C_A1034_v1.md#statement) | Coefficient ring, spectrum, (1)–(3), continuity, the face and preservation of the measure. |
| [Finding](#finding) | [C1034 v1 argument](../../claims/Yin_C_A1034_v1.md#argument) | Direct inspection of quotient ranks, central splitting, simultaneous filtrations, spectral rank identification, integration and comparison used in C1035. |
| [Finding](#finding) | [C1023](../../claims/Yin_C_A1023_v1.md#statement) | Uniqueness for every residue field and the common algebraically closed extension, including pullback by scalar automorphisms. |
| [Finding](#finding) | [C1022](../../claims/Yin_C_A1022_v1.md#polynomial-sublevels) | Closed scalar sublevels for the normalized rank on the scalar extension to the common field. |
| [Finding](#finding) | [C1024](../../claims/Yin_C_A1024_v1.md#rank-invariance-and-fields-of-definition) | Invariance of reduced echelon bases, with the purely inseparable case checked in C1035. |
| [Finding](#finding) | [C982](../../claims/Yin_C_A0982_v1.md#dimensions-of-projected-equations) | Dimension and projection identities on all modules for the subquotients in C1034. |
| [Finding](#finding) | [C1020](../../claims/Yin_C_A1020_v1.md#finite-matching-and-localization) | Passage to full central fractions after prime reduction. |
| [Finding](#finding) | [C1031](../../claims/Yin_C_A1031_v1.md#the-average-and-restriction) | Extreme point of a nonempty compact face. |
| [Finding](#finding) | [C1032](../../claims/Yin_C_A1032_v1.md#passing-to-the-limit-over-finite-fields-of-coefficients) | Uniform approximation by functions on finite clopen partitions and recovery of regular probabilities. |
| [Finding](#finding) | [JZLA20](../literature/JZLA20/Yin_U001.md#rank-and-closures) | Normalization and rectangular rank axioms in §2.4. |
| [Finding](#finding) | [BHV08](../literature/BHV08/readme.md#regular-probability-measures) | Positive linear functionals and regular Borel measures on compact Hausdorff spaces. |
| [Finding](#finding) | [Fri19](../literature/Fri19/readme.md#yin) | Statement and attribution of the zero-cost order test in Theorem 3(a),(d). |
