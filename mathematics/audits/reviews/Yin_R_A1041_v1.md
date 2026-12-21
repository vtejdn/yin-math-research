---
author: Yin
---

# Independent review of the uniform rank bound and descent by congruent characters

## Finding

At 2026-12-21T12:34 UTC I found that the [argument of C1084 v1](../../claims/Yin_C_A1084_v1.md#argument) establishes its [entire statement](../../claims/Yin_C_A1084_v1.md#statement).
I checked the working file for Yin at Git blob `2b9c0c9c3eb1dc6ec2599f4b62d20c4284c2562c` in an isolated agent context outside proof development and repair.
I received the fixed input and scope without development dialogue, defenses or prior verdicts.
I formed my initial findings from the mathematics before consulting the assessment reasons and supporting reviews.
The example answers the question about the bound in C1082 (6).
Descent for arbitrary receiving groups uses the additional character hypotheses.
This review makes no Task completion assessment.

### The example and the rank bound

The specialization kernel is exactly the group in C533.
Its level-three specialization has no torsion by the binomial residues in C121, and a first nonzero coefficient at positive degree survives every positive power over the integers.
The finite-index induction argument applies to the elementary group over the finitely generated unital ring \(\mathbb Z[t]\).
The elementary commutators generate each successive power of \(t\), and reduction retaining one nonzero coefficient separates every nonidentity element.

Lifting an elementary parameter by a multiple of three preserves every specified coefficient modulo two.
In coordinate \(i\), translation of the summation index changes every sign by the same factor determined by the coefficient of \(t^i\), including at \(i=0\).
Thus (8) holds and the infinitely many nonzero coordinates of \(v\) exclude a relation with a finite sum of the \(w_i\).
Projection to \(\Gamma\) and reduction of one integral permutation module give the two required finite separation tests for the semidirect product.
Torsion projects trivially and the module is torsion-free.
After conjugation by the left permutation in (9), the entry at \(y\) is \(z^{x_i(\bar h^{-1}y)}\), as required by the action.
A nonzero integer power of a transcendental circle value is still transcendental.

In the left and right multiplication representation the distance of \(1\) to the fixed space for \(\Gamma\) is at most \(2\sqrt D/\kappa\).
Twice this bounds every displacement in \(\Gamma\).
The kernel for \(v\) reduces both commuting images, giving a uniform displacement bound \(2\sqrt D\) for all its powers, positive and negative.
The four factors for \(b_E^k\) therefore give (10).
The mean squared displacement tends to twice the spectral mass off \(1\) by bounded convergence.
Pairing subsets at one nontrivial coordinate detects at least half the mass off the joint identity, cancelling that factor of two.
Decreasing finite meets converge to the simultaneous fixed projection.
These projections commute with the fixed projection for \(v\) because \(\pi\) is a representation and \(M\) is abelian.
The common fixed space so obtained lies in the fixed space for \(A_m\).
Only on \(A_m\) is cross-commutation needed to identify the squared distance at \(1\) with \(\tau(q_A)\) by multiplication in the abelian trace space.
Adding \(d(v)\) gives the stated constant uniformly in \(m\).

### Compression and doubling

Condition (1) supplies the field and the three-copy expression by C808, part 1.
The fold fixes \(A\), so the same finite expression works before choosing either character or the cycle length.
Diagonalization of the shift gives a direct sum of the trace-preserving twists of C807.
On the joint character summand the subgroup unitaries act by the indicated translations, which extend to affiliated multipliers by spectral truncation.
For a single twist of \(J\), the entries of twisted regular expressions belong to \(R_J\) by matrix regularity.
Rank convergence in this fixed matrix size implies entrywise convergence, also after a constant change of basis placing a unit vector of \(P\) first.
This puts every translate in the same field \(E_J\cap U_A\).

The rank cost for a shift by \(k\) is at most \(2|k|/q\), including negative shifts and wraparound.
Conjugation by the symmetry \(1-2D_q\) turns commutator rank into rank of a difference, so each enclosing relative inverse costs at most three by C417 (8).
The adjoint preserves that rank.
The projection on the \(P\) factor reduces both operators in the commutator for \(f\).
Its contribution to the total normalized rank is exactly \(\operatorname{rank}_{\mathbb C}(P)/n\) times the compressed rank.
This cancels the factor in the upper bound and gives (11) even when the characters use different matrix sizes.

The parameters giving equal translates form a subgroup of the circle by translation invariance.
Once it contains the \(l\)-th roots, it contains either all or none of the odd coset among the \(2l\)-th roots.
In the latter case the difference on that coset is an invertible diagonal affiliated matrix \(H\) by the field assertion.
With the even indices ordered before the odd ones, the diagonal blocks of \(D_q\) are \(I/2\) by the interval sum, so its upper right block \(B\) satisfies \(BB^*=B^*B=I/4\).
The commutator with \(\operatorname{diag}(0,H)\) has off-diagonal blocks \(BH,-HB^*\) and normalized rank one.
This contradicts \(4C_f/(2l)<1\) whenever \(l\ge Q>2C_f\), including the first doubling.

### Support and descent

Invariance at the successive orders \(2^jQ\) forces every such order to divide \(\chi(a)-\psi(a)\) at each nonzero graph coefficient.
Thus this difference vanishes on \(B_f\).
The graph recovery used in C1082 needs only the bounded entries over \(A\) and the affiliated inverse of \((1+f^*f)^{-1}\).
It imposes no countability condition on \(J\).
For any qualifying \(Q>2C_f\), the inclusion \(B_f\le K_Q\) gives \(f\in U_{K_Q}\).
Both (1) and the receiving map restrict as required by C808, part 2, also for the trivial subgroup.
Every nonzero Laurent polynomial on the finitely many variables of a fraction has full support, giving the reverse inclusion in \(D_J\).
Distinct fractions have rank distance one and the field is regular, so it equals \(E_A\).
The same calculation on the countable amalgam by folding now gives exactly C417 (2).

In the example the positive coefficients occupy \(|H_i|/2\) rows.
Multiplication by a permutation preserves the ranks of the row selections, giving the numerator \(\sum_y |x_i(y)|\) and a ratio bounded by \(2\sum_h|c_h|\) independently of \(i\).
Under the divisibility hypothesis, for each \(Q=2^s\) the characters \(\chi_i\) agree modulo \(Q\) for all sufficiently large \(i\).
For an element of \(K_Q\), a late index outside its support fixes their common integer value at the coefficient of \(v\).
Each remaining late coefficient must vanish since \(2m_i\ne0\).
This proves finite rational rank, in particular for \(m_i=2^i\).
For \(J=G\) the regular permutations of separating finite quotients give the required sofic approximation and every \(A_m\) is amenable, so C454 applies without divisibility.

### Sources and limits

I checked the project inputs and the indicated findings at commit `1279f0f73668415856f7947c88b708e9358e425e` at the scopes below.
I reused the statement and applicability check of Ershov and Jaikin-Zapirain, arXiv v2, Theorem 1.1 in [R476](Yin_R_A0476_v1.md#finding), the twist and Fourier conventions in [R759](Yin_R_A0759_v1.md#finding), and the journal inspection of [matrix regularity](../literature/JZ19/Yin_U001.md#regular-closure-definitions) and [sofic rank approximation](../literature/JZ19/Yin_U001.md#rank-and-approximation-definitions).
I found no missing substantive source input at these uses.
I did not repeat external proof audits or assess priority.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1084_v1.md#statement) | All quantifiers in (1)–(7), the uniform example, both descent conclusions and their restrictions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1084_v1.md#argument) | Whole proof including (8)–(11), the two normalized compressions, doubling, subgroup recovery and both applications. |
| [Finding](#finding) | [C533](../../claims/Yin_C_A0533_v1.md#decision-reviewed-relative-rigidity) | Torsion-freeness and property (T) of the specialization kernel with [R476](Yin_R_A0476_v1.md#finding). |
| [Finding](#finding) | [C808](../../claims/Yin_C_A0808_v1.md#decision-reviewed-transcendental-eigenvalues) | Parts 1 and 2 on the field, expression over three copies and finite-rank subgroups with [R760](Yin_R_A0760_v1.md#finding). |
| [Finding](#finding) | [C807](../../claims/Yin_C_A0807_v1.md#decision-reviewed-character-arc) | Trace-preserving twists and (5) on a reducing character summand with [R759](Yin_R_A0759_v1.md#finding). |
| [Finding](#finding) | [C417](../../claims/Yin_C_A0417_v1.md#decision-reviewed-rank-filtrations) | Matrix regularity, rank continuity, relative inverse bound (8) and the countable-copy test (2) with [R359](Yin_R_A0359_v1.md#rank-filtrations). |
| [Finding](#finding) | [C1082](../../claims/Yin_C_A1082_v1.md#decision-reviewed-support-measurement) | Graph coefficients defining the least subgroup and the disagreement bound (6) with [R1038](Yin_R_A1038_v1.md#finding). |
| [Finding](#finding) | [C454](../../claims/Yin_C_A0454_v1.md#decision-reviewed-sofic-descent) | Descent and filtration agreement for the sofic ambient example at every \(A_m\) with [R396](Yin_R_A0396_v1.md#sofic-descent). |
| [Finding](#finding) | [C548](../../claims/Yin_C_A0548_v1.md#graphs-and-a-semicircle) | Finite rotation and half-interval comparison with [R491](Yin_R_A0491_v1.md#finding), used as motivation only. |
