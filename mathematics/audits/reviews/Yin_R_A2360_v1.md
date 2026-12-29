---
author: Yin
---

# Review of the exponent and multiplicities for rings of sequence space operators

## Finding

At 2026-12-29T17:04 UTC I completed the independent mathematical review of all four assertions and the complete argument of C2390 v1 for Yin.
The input was the working copy with Git blob ID `bd9808db3771b68c3a139e7aa60ba4de0c4ef196` over HEAD `5c39b8c64f76c2620fadaa68e934ea5dd68d69a9`.
As an isolated agent outside proof development, I received the fixed Claim and Task scope, then checked the relevant definitions, dependencies and sources without development discussion or prior review conclusions on this Claim.

**Mathematical finding.** All four assertions pass at their stated scope.
For A0009 v6 this checks a family of base arrows and an obstruction to Hilbert space representations.
It gives neither a general reconstruction of Banach norms nor a completion review of the Task.

### Ring maps and the two endpoints

In C2346 the unit test gives unitality under character duality.
For the pullback of a unital additive map \(h\), the pair inclusion applied to \(x,L_{h(u)}x\) gives \(x(h(ua))=x(h(u)h(a))\) for every character \(x\), hence multiplicativity.
Conversely simultaneous translations intertwine under pullback for a ring homomorphism, and compactness gives the inclusion after closure.
Thus an arrow from the spectrum of \(B_q\) to that of \(B_p\) gives a nonzero map \(B_p\to B_q\).

For arbitrary ring maps the block construction allows the \(j\)-th threshold to depend on both fixed coordinate maps before choosing the \(j\)-th contraction.
The single block operator has norm at most one even on \(\ell^\infty\), where each output block uses just the corresponding input block.
Submultiplicativity contradicts the thresholds, and a bound \(M\) on the ball gives a bound \(M/k\) on the ball of radius \(1/k\) by additivity.
Rational homogeneity then extends by continuity without completeness of the target.

Sandwiching a nonzero kernel element gives all rank-one maps, so deleting finitely many overlaps preserves each image projection.
Coordinate insertion and restriction force every image projection to be nonzero.
The resulting uniform separation contradicts separability, including for any nonzero separable quotient representation annihilating the finite ranks.
For target \(\ell^\infty\), the complex fourth moment is
\[
  2d^4+\left|\sum_j b_j^2\right|^2-2\sum_j|b_j|^4\le 3d^4.
\]
Hölder gives (1), including zero coefficients.
Approximating finitely many near-norming vectors uniformly by simple sequences and refining their partitions recovers all the dual norms to arbitrary accuracy.
The Euclidean triangle inequality followed by (1) therefore gives (2) even for functionals lacking countable additivity.
At each coordinate only finitely many rows can have norm above any fixed positive threshold.
This would leave some nonzero projection annihilated by every coordinate, a contradiction.

The matrix relations give \(RS=I\) on real sequences, with finite row tests controlling the full norm by partial sums for \(p=1\) and by single coordinates for \(p=\infty\).
In a separable target this already excludes real \(\ell^\infty\).
For finite \(p,q\), disjoint pairs of a coordinatewise convergent subsequence have differences bounded below by \(2^{1/p}/\|R\|\).
Summable block errors change the norm of their partial sums by a bounded amount, forcing the powers \(1/p\) and \(1/q\) to agree.
For \(q=\infty\) the real and imaginary coordinate identification costs at most \(\sqrt2\).
Approximating the rows of the restricted embedding within \(\eta\) costs at most \(\eta\) in operator norm regardless of their number.
The uniform bound on the other factor permits error at most \(1/2\) in the composite, hence trace at least \(n/2\).
Applying (1) to each column of \(V\) and using \(\|V'\varepsilon\|_1\le\|V\|n^{1/p'}\) gives
\[
  \operatorname{tr}(VU)\le\sqrt3\,\|U\|\|V\|\,n^{1-\min(1/p,1/2)}.
\]
The exponent is strictly below one for every finite \(p\).

### Hilbert space cost and involution

For \(n\ge1\) simplicity makes the image of \(E_{11}\) nonzero and the matrix unit relations give \(v_i\ne0\) for every \(i\).
The mean squared norm of the signed sum lies between \(n\min_i\|v_i\|^2\) and \(n\max_i\|v_i\|^2\).
Using a small sum with the row of norm \(n^{1-1/p}\) and a large sum with the column of norm \(n^{1/p}\) gives the two lower bounds, including \(p=1,2,\infty\).
The identity maps in the two directions between \(\ell^p_n\) and \(\ell^2_n\) have product of norms \(n^{|1/p-1/2|}\), giving the matching upper bound.
Each repeated block inclusion preserves the unit, so a nonzero map on \(B_p\) bounds all these costs simultaneously regardless of Hilbert space dimension.
This forces \(p=2\), where the defining representation works.

The exchange involution conjugates scalars and reverses the product because the second summand uses the conjugate opposite algebra.
The square \(x^*x=-1\) contradicts positivity and normalization in the state convention of C2351.
If the restriction to the first summand vanishes, \(b\mapsto\pi(0,\bar b)^\dagger\) gives a nonzero ring map because the opposite multiplication and the adjoint each reverse the product.
At \(p=2\), exchanging the two Hilbert summands conjugates \(a^\dagger\oplus b\) to \(b\oplus a^\dagger\), exactly the required adjoint identity in C2388.
The action is unital, faithful and isometric for the maximum norm.

### Multiplicities and automorphisms

The two spectral projections of \(\rho(\mathrm i I)\) commute with the action.
On the negative summand conjugating the input makes the representation complex-linear.
For finite \(p\), the quotient argument above gives density of finite rank images on either nonzero summand.
Approximating only the range vector of a rank-one map suffices, even at \(p=1\).

For each fixed finite list the unused indices still give arbitrarily close pairs on any fixed initial segment.
Truncating the differences then costs arbitrarily little in total, so the norm of their sum differs from the \(\ell^p\) sum of their norms by at most twice that error.
The forward and reverse coordinate maps have image norms at most \(2C\) and \(C\).
Together with \(\|z_i\|/C\le\|d_i\|\le2C\|z_i\|\) this gives both constants in (3) independently of the list.
Thus \(W\) has closed dense range, and truncation of \(Te_i\) verifies its intertwining formula.
For infinite-dimensional \(Z\), conjugating the block projection by \(I+K\), where \(K=\sum_j(x_j-u_j)\otimes h_j\) has norm less than \(1/2\), gives a complemented copy of \(X_p\) in \(Z\).
The remaining summand is complemented in \(X_p\) since \(Z\) is, so reindexing the countable sum absorbs it.
On each sign the first matrix unit range determines the finite multiplicity by dimension, with every infinite-dimensional range giving countably many copies.
Coordinate enumeration realizes every allowed pair and commutes with coordinate conjugation, giving the sign multiplication rule.
Changing the inner action by conjugation by \(A\) conjugates the composite by the image of \(A\) under the outer action, which is invertible by unitality.

Surjectivity of an automorphism forces unitality and scalar action of \(\rho(\mathrm i I)\), since the commutant of all rank-one operators consists of scalars.
The corner at \(P=\rho(E_{11})\) is one-dimensional and acts by all bounded operators on \(PX_p\), forcing that range to be a line.
After the possible change of sign, the column map \(D\) intertwines the action and has lower bound \(\|v\|/\|\rho\|\) by the row tests.
Every \(Tv\) lies in its range by pulling back \(T\) and multiplying by \(E_{11}\).
This argument also works at infinity without any density of finite support.
The two classes disagree on the center.

### Source finding

The cited comparisons agree with the inspected passages.
I accepted Conway's second edition, II §2 and III §§1, 2 and 6, for adjoints, completeness and norming functionals, including Corollary III.6.7 on the underlying real space.
I checked these inputs at statement and applicability level.
Laustsen's slides 14–15 give Johnson's result for algebra homomorphisms into Banach algebras.
Horváth and Tarcsay, arXiv v2, Propositions 3.5 and 3.8, give the almost disjoint argument for the finite-exponent source and continuous algebra maps to operators on separable spaces.
The local argument also covers \(\ell^\infty\) as source and target and handles additive multiplicative maps directly.
Schlumprecht's 2023 notes, pp. 130–133, support the decomposition comparison with the infinite-dimensional restriction correctly supplied in C2390.

Two further attributions for locally proved steps are Schlumprecht's Lemma 5.3.3, pp. 123–125, for the Khintchine estimate and interpolation in (1), and the proof of Horváth and Tarcsay's Proposition 4.4, pp. 11–12, for Eidelheit's spatial implementation of complex algebra isomorphisms.
The complex fourth moment and the reduction from ring automorphisms are checked here directly.
These comparisons require no appeal to the original proofs of Johnson or Eidelheit, which I did not inspect.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2390_v1.md#statement) | All four assertions, including nonunital maps, Hilbert space costs, signs and endpoint distinctions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2390_v1.md#argument) | Entire proof from automatic real-linearity through conjugacy of automorphisms. |
| [Finding](#finding) | [A0009 v6](../../tasks/Yin_T_A0009_v6.md#contract) | Base morphisms for this Banach family and the stateless exchange algebra only. |
| [Finding](#finding) | [C2346](../../claims/Yin_C_A2346_v1.md#decision-reviewed-pair-reconstruction) | Character reconstruction and pair inclusion for contravariant unital maps. |
| [Finding](#finding) | [C2351](../../claims/Yin_C_A2351_v1.md#paths-and-state-tests) | Definition of state as normalized Hermitian and nonnegative on squares. |
| [Finding](#finding) | [C2388](../../claims/Yin_C_A2388_v1.md#decision-reviewed-bounded-krein) | Definition of a bounded Krein representation in (1) only. |
| [Finding](#finding) | [Con90](../literature/Con90/readme.md#yin) | Basic operator, completeness and duality inputs specified above. |
| [Finding](#finding) | [Lau22](../literature/Lau22/readme.md#yin) | Slides 14–15 on automatic continuity. |
| [Finding](#finding) | [HT20](../literature/HT20/readme.md#yin) | Propositions 3.5, 3.8 and the spatial implementation cited in the proof of Proposition 4.4. |
| [Finding](#finding) | [Sch23](../literature/Sch23/readme.md#yin) | Lemma 5.3.3 and the infinite-dimensional reading of §5.4. |
