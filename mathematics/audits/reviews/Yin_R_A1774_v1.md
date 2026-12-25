---
author: Yin
---
# Rank distance and logarithmic comparison for marked abelian groups

## Finding

At 2026-12-25T00:31 UTC an isolated agent for Yin independently checked the full [C1811 proposal](../../claims/Yin_C_A1811_v1.md#decision-initial) dated 2026-12-25T00:30 UTC.
The reviewer had no part in development and received the fixed proposal and its mathematical inputs without proposer discussions, defenses or prior findings on the submission.
The statement, proof and examples pass at the stated scope.
This finding concerns the Claim alone and makes no Task completion assessment.

At every cutoff the Euclidean ball lies in the agreed \(\ell^1\) ball.
Among \(r+1\) nested transitions at least one preserves dimension and hence the span.
Rounding in a real basis of the smaller span leaves parallel norm at most \(ra/2\), so a perpendicular norm below \(a\) puts the remainder inside the larger cutoff.
This proves both equality of the intersections and the lower bound outside them, including zero and full spans.
Intersection with a real subspace preserves saturation in \(\mathbb Z^r\).

Rational orthogonal projection has a common denominator on \(\mathbb Z^r\), ensuring discreteness.
At each induction step the shortest vector is primitive, so the lifted basis and that vector generate the full lattice.
The lifted parallel coefficients contribute at most half the old sum of dual norms to the new dual vector.
For dimension \(b>0\) the resulting bound is \((1+\sqrt3\,3^{b-1})/d\le3^b/d\), with the empty case immediate.
The lifts to \(L_i\) generate modulo \(L_*\) since the latter is precisely the kernel of projection there.

Translation by the real dual directions induces every torus translation of the coordinates \(t_l\).
Averaging over the kernel \(H_{L_i}\) then gives the product law of these coordinates and \(y^\circ\), even for disconnected annihilators.
In each block obtained by diagonalizing the other inclusion's untwisted shifts, the base point remains Haar.
The negative twist cancels exactly the fractional coordinates, leaving integral dual translates of Haar measure on \(H_{L_i}\).
The two block descriptions use the same \(U_*\) and require commutation only within each tuple.
The normalized cost of changing power \(p=q_lv_{l,k}\) is at most \(|p|/q_l\), also for inverse powers.
Thus (4) gives the single inclusion estimate and \(4C'_r/c_r\) suffices in (1) for \(D\ge2\) finite.
For \(D=1\) a product realization suffices, and identical markings permit zero cost.
On the other side the distinguishing word has rank distance from the identity \(1-1/h\) for finite order \(h\ge2\) and one for infinite order.
The telescoping bound \(D d(U_0,U_1)\) gives both claimed lower bounds.

Each intermediate law remains invariant under the next integral dual translation because the initial Haar law is invariant and translations commute.
The uniform average of \((j+t)/q_l\) therefore converts the root sample to the circle with the indicated direction of comparison.
For the rectangular Gram matrices the nonzero spectral measures agree under summed diagonal traces, leaving the constant \((n/2)\log s\) in \(J_s\) after passage to the row Gram of \(P/\sqrt{s}\).
Row monomials act by unitary conjugation there, with zero rows assigned degree zero.
In C468 the mixed derivative is a trace of a positive square after cycling the inverse square root.
The logarithmic growth coefficient is bounded by the sum of the row degrees since each row has trace one.
Thus the disk estimate (6) applies to these bounded operator coefficients, with growth bound \(2mq_l A\|v_l\|_2\).
Division by \(q_l\) and summation give (3) uniformly in \(s\) and the coefficients.
Dividing by the negative \((\log s)/2\) reverses the inequality and yields larger or equal kernel trace after specialization by bounded convergence.
At equal kernel traces the divergent terms cancel, and the remaining integrands decrease from an integrable upper bound, allowing either limit to be \(-\infty\).

For the primitive relation \((N,-1)\), the determinant \(z^N-cw\) vanishes on a Haar null set before specialization and nowhere afterward for the indicated \(c\).
The circle logarithm is integrable even at \(|c|=1\), and the normalized matrix trace divides both determinant logarithms by \(N\).
The change is \(\log|1-c|/N\), giving the asserted order at \(c=-1\) and unbounded losses as \(c\uparrow1\) even at fixed \(N\).
The equal-rank limit transfers both tests to estimates uniform in \(s\).

The cited scopes match their uses.
After forming these findings the reviewer checked the applicable prerequisite reviews.
[R409](Yin_R_A0409_v1.md#lamp-comparison) supplies the source checks for the circle mean and smooth disk formulas used in C468, including the boundary singularity.
The cyclic replacement in [C1514](../../claims/Yin_C_A1514_v1.md#scaling-the-sections), also inspected in [R1473](Yin_R_A1473_v1.md#finding), is a comparison only.
The present argument proves its own rank estimate by telescoping.
No new inspection of the original external proofs was made.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1811 statement](../../claims/Yin_C_A1811_v1.md#statement) | All markings, common subgroup, simultaneous and single couplings, logarithms, rank, sharpness and reverse failure. |
| [Finding](#finding) | [C1811 argument](../../claims/Yin_C_A1811_v1.md#argument) | Whole proof of (1)–(4), limiting arguments and both uses of the matrix example. |
| [Finding](#finding) | [C1811 initial decision](../../claims/Yin_C_A1811_v1.md#decision-initial) | Fixed proposal and its selected inputs. |
| [Finding](#finding) | [C468 decision](../../claims/Yin_C_A0468_v1.md#decision-reviewed-lamp-comparison) | Accepted local root comparison and circle mean. |
| [Finding](#finding) | [C468 argument](../../claims/Yin_C_A0468_v1.md#a-local-logarithmic-comparison) | Applicability of (6) to bounded rectangular polynomial matrices with arbitrary finite coefficient trace normalized per row. |
| [Finding](#finding) | [C1514 decision](../../claims/Yin_C_A1514_v1.md#decision-reviewed-substitution-sections) | Cyclic boundary rank comparison only. |
| [Finding](#finding) | [R409](Yin_R_A0409_v1.md#lamp-comparison) | Local degree and disk estimates, with the recorded source checks for their classical inputs. |
| [Finding](#finding) | [R1473](Yin_R_A1473_v1.md#finding) | Cyclic replacement of truncated shifts in C1514. |
