---
author: Yin
---

# Common spectral metrics from one linear combination

## Finding

At 2026-12-20T04:39 UTC I independently reviewed [C862 v1 as submitted at 2026-12-20T04:34 UTC](../../claims/Yin_C_A0862_v1.md#decision-initial) for Yin.
I was a separate agent with no role in proof development.
For this initial review I received the claim, its mathematical inputs, the applicable rules and the [classical tests in A0009](../../tasks/Yin_T_A0009_v1.md#flexible-milestones) for scope.
I read the statement and argument first, checked the cited results at their uses and consulted the findings on the supporting claims identified below.
I received no proposer discussion, defense or earlier review of C862.

The full argument proves (1), the assertions on minimizers and sublevels, the joint integral and the counterexample.
The failure of coordinate testing is a failure in general, already for \(d=2\) and hence for \(d\ge2\) by adjoining zeros.
For \(d=1\) the coordinate test itself is sufficient.
This finding concerns a commuting tuple of bounded elements without any hypothesis of commutation with adjoints.
It makes no completion judgment on A0009.

### One auxiliary similarity

A common admissible similarity makes all linear combinations normal, since a bounded operator commuting with a bounded normal element commutes with its spectral projections by C860.
This proves the inequality even if the infimum is infinite.
If the directions of finite cost fail to span the parameter space, finite common cost is impossible and every direction outside their span has infinite cost.

In the spanning case, C860 puts each marginal resolution and its balanced metric in the tracial \(L^1\) space of the generated algebra.
Hence each positive square root \(S_i\) and its inverse are affiliated with \(\mathcal M_0\) and lie in \(L^2\).
Applying the commutant assertion first to the bounded \(Y_j\) and then to the affiliated \(E_i(B)\) gives pairwise commutation of all idempotents.
No product of two \(L^1\) values has to be integrable here.

The logarithm bound on \(S_i\) and closure of the group in BHL21 put \(S_i^{-1}US_i\) in the acting group for every unitary \(U\).
Such a conjugate fixes \(A_i=S_i^{-1}(S_i^{-1})^*\) under congruence.
Every \(g_i\in\Gamma_i\) has this form, since the conjugated generators are reflections in orthogonal projections.
Commutation allows any word to be regrouped with at most one factor from each subgroup.
Thus the orbit radius at \(I\) is at most \(2\sum_i d(I,A_i)\), with no dependence on the word or the sets.

Writing \(r_*=\inf r\), the midpoint bound gives
\[
 d(A,B)^2\le 2(r(A)^2-r_*^2)+2(r(B)^2-r_*^2).
\]
Completeness and the Lipschitz bound give a minimizer, unique by the same estimate.
The group preserves the orbit and therefore this minimizer.
For \(P=A^{-1/2}\), the product of \(PgP^{-1}\) with its adjoint is \(I\).
Invertibility gives the reverse product, so the polar decomposition makes it a bounded unitary.
The conjugated involutions give projections.
Normality of the trace gives \(L^2\) convergence of disjoint projection sums to their join.
Continuity in measure identifies both this join and the bounded first moments with their respective conjugates, using trace norm convergence of the original simple integrals.
The commuting orthogonal resolutions thus give a commuting bounded normal tuple after the inverse linear change.
This construction requires no \(L^2\) estimate on \(P^{\pm1}\).

### One exceptional set for all directions

Finite trace makes every \(L^2\) vector a normal functional by trace pairing.
An orthogonal vector to the star polynomials pairs to zero with the entire generated algebra by ultraweak density.
The countable set of words therefore has dense complex span in \(L^2(\mathcal M_0)\), regardless of the ambient algebra.
Right multiplication is linear in its multiplier and takes adjoints to adjoints.
Reversal of products preserves commutativity on the algebra of the normal tuple.
The joint spectral calculus for the two actions thus takes their difference at \(c\) to \(c\cdot(z-w)\) with no complex conjugation of the coefficients.

The weighted scalar measure detects any nonzero joint spectral projection since vanishing of every weighted term forces the projection to kill a dense set.
Removing the diagonal and taking differences therefore gives a single \(\sigma\) which detects strict enlargement of the kernel for every \(c\).
The zero subspace is null.
Minimal positive subspaces exist inside every positive subspace by finite dimension, and two distinct ones have null intersection.
For each integer \(m>0\) there are at most \(m\sigma(\mathbb C^d)\) minimal subspaces of mass at least \(1/m\), by finite additivity after removing the intersections.
Taking all \(m\), the annihilators give the asserted countable union, empty when \(\sigma=0\).
This identifies the exceptions for kernel equality.
A cost equality can still occur on that union.

### Recovering the optimal metric

For a direction of finite cost outside the union, \(B\) is the square root of the intrinsic balanced metric from C860.
Thus \(D=BP^{-1}\) is an affiliated unit in the algebra where kernel equality was checked.
The normal block sum has its ordinary spectral resolution of variation one for the normalized trace.
The matrix with \(D\) in the upper right corner and zeros elsewhere commutes with the block sum by \(ZD=DN_c\), so C860 gives \(Q_Z(F)D=DQ_c(F)\).
Taking adjoints and multiplying gives \(D^*DQ_c(F)=D^*Q_Z(F)D=Q_c(F)D^*D\).
The map \(t\mapsto(1+t)^{-1}\) has a Borel inverse on \((0,1]\), so the bounded resolvent recovers every spectral projection of \(D^*D\).
Each projection belongs to \(\mathcal M_0\), commutes with \(N_c\), and hence commutes with all \(N_j\) by kernel equality.
Truncation and continuity in measure pass this to \(|D|\).
Its cancellation in \(DN_jD^{-1}\) leaves the same unitary conjugation for every \(j\).
Consequently \(B\) is admissible at the single-direction cost.
If the single-direction cost is infinite the original inequality already gives equality.

A nonzero complex linear functional restricts to a nonzero polynomial on the parameter curve and cannot vanish on all of \(\mathbb R^d\).
This proves the parameter and Lebesgue measure assertions and supplies an equality direction whenever the common cost is finite.
In that case the preceding construction attains the infimum.
Every common minimizer is optimal for every equality direction, including exceptional ones.
Balancing its two norms and applying C859 and C860 fixes its squared modulus \(G\) in each \(L^1(W^*(X_c))\), with both traces equal to the common cost.
The unitary polar factor and positive rescaling give exactly all possibilities.

A basis of any nonzero direction subspace identifies its coefficient space linearly with that subspace.
The argument applies even if the corresponding operators are linearly dependent.
At each stage there is a single generic cost and, when finite, a single balanced metric.
At each step at most countably many exceptional subspaces arise, all of strictly smaller dimension.
Every point therefore reaches a generic part or the zero subspace, where the cost is one and \(G=I\).
When the generic cost is at most \(r\), the original inequality includes that whole subspace.
These subspaces exhaust the sublevel set, which is empty for \(r<1\).

### The measure and the example

Conjugating the joint orthogonal resolution back preserves additivity in measure and has variation bounded by the similarity cost by C859 (5).
Conversely C859 orthogonalizes the proposed resolution at its variation and compact support gives bounded normal first moments.
Every marginal has variation at most the joint variation by pulling back partitions.
C860 fixes each marginal, and the intersection identity then fixes rectangles.
The \(L^1\) pairing with bounded elements separates values and produces finite complex measures, determined by rectangles.
Consequently the resolution is unique, its variation equals the infimum and C859 (4) applies with summed traces at every finite rectangular size.
In that formula common truncation of the entries on an exceptional set of probability \(\delta\) costs at most the input width times \(\delta\) in rank.

The same partition bound and the first moment identity apply to every linear pushforward.
C860 and CDSZ20 then identify its scalar trace with the corresponding pushforward of the joint Brown law.
For \(z=x+iy\) and \(c=a-ib\), the real part is \(a\cdot x+b\cdot y\), giving all real frequencies.
Fourier uniqueness applies to the two compactly supported probabilities.
No individual projected coordinate has to generate the joint Borel algebra.

In the example \(\|A_n\|=\sqrt{1+n^{-2}}\) is uniformly bounded.
Each rank-one idempotent has one nonzero singular value \(\sqrt{1+n^2}\), and tensoring with the identity doubles its ordinary trace norm.
The normalized marginal sum on block \(n\) is therefore \(\sqrt{1+n^2}\), summable against \(p_n\).
This controls the tails in countable additivity and the eigenvalue \(1/n\) times \(nA_n\) recovers the first moment.
Each joint tensor idempotent contributes \((1+n^2)/4\) on that block.
A finite partition isolating the distinct joint atoms in the first \(m\) blocks separates all four within each block.
The repeated atom \((0,0)\) across blocks causes no cancellation because the trace norm sums over blocks.
The resulting lower bound contains a positive multiple of \(\sum_{n\le m}1/n\).

### Sources and limits of inspection

I checked the arguments of [C859](../../claims/Yin_C_A0859_v1.md#argument) and [C860](../../claims/Yin_C_A0860_v1.md#argument), using the independent coverage of [R815](Yin_R_A0815_v1.md#finding) and [R816](Yin_R_A0816_v1.md#finding) for their unchanged inputs.
In particular C859 (6) forces the balanced metric by refinement, while the two spectral cutoffs on opposite sides in C860 give the affiliated commutant assertion before removal in measure.
I checked the [affiliated image](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns), the [logarithm limit](../../claims/Yin_C_A0852_v1.md#subharmonic-functions-and-circle-means), the [positive-scale derivative](../../claims/Yin_C_A0858_v1.md#metric-at-a-single-point), [AP18, Lemma 7.4.3 through Theorem 7.4.5](../../literature/pdf/AP18.pdf#page=119) and [FK86, §§1.2 and 1.4–1.5](../../literature/pdf/FK86.pdf#page=4) at these uses.

I checked [BHL21 v2, Theorem 4.1 and Proposition 4.3](../../literature/pdf/BHL21--arxiv-v2.pdf#page=29), the bounded geometry and spectral continuity on pp. 34 and 37, [Theorem 5.10](../../literature/pdf/BHL21--arxiv-v2.pdf#page=40) and [Corollaries 5.15–5.16](../../literature/pdf/BHL21--arxiv-v2.pdf#page=48) against the cited source record.
The product tail estimate at two thresholds \(e^{\lambda/2}\) gives integrability on both sides by rescaling, independently of the numerical factor in the last change of variables on p. 31.
I verified the corrections to (4) and (7) on pp. 42–43.
The integral computes the squared distance, and the thresholds \(e^{\lambda/4},e^{\lambda/2},e^{\lambda/4}\) give the two positive exponents in the majorant for the inverse product.
These estimates survive clipping to \([1/n,n]\).
The bounded metric inequality passes to the limit, and lower semicontinuity of the squared logarithm under weak spectral convergence gives completeness as in the source record.

I checked [CDSZ20 v3, Theorem 6.6](../../literature/pdf/CDSZ20--arxiv-v3.pdf#page=23), [Proposition 8.6](../../literature/pdf/CDSZ20--arxiv-v3.pdf#page=37) and [Lemma 11.1 and Theorem 11.2](../../literature/pdf/CDSZ20--arxiv-v3.pdf#page=48).
Linear polynomials are entire, so the coordinate substitution after (64) is defined here.
The graph argument in the cited record also applies since every character evaluates a linear combination at the corresponding combination of its coordinates.
I accept the named external inputs at these scopes without a full review of their proofs.

The bounded orbit argument is a direct proof of the fixed point conclusion commonly called the Cartan or Bruhat–Tits fixed point theorem.
I did not verify a separate bibliographic attribution for this result in the supplied sources.
This identification remains a source follow-up and creates no missing mathematical premise.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0862_v1.md#statement) | All quantifiers, infinite values, common optimality, sublevels, joint integration and failure of coordinate testing in general. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0862_v1.md#argument) | Whole proof including the common auxiliary similarity, simultaneous exceptional set, transport, recursion, trace identification and example. |
| [Finding](#finding) | [C859](../../claims/Yin_C_A0859_v1.md#decision-reviewed-minimal-metric) | Minimum, uniqueness, trace norm variation and measurable matrix ranks. |
| [Finding](#finding) | [C860](../../claims/Yin_C_A0860_v1.md#decision-reviewed-resolvent-variation) | Both tests, intrinsic metric, first moment uniqueness, Brown probability and affiliated commutation for the tuple and the block sum. |
| [Finding](#finding) | [BHL21](../literature/BHL21/Yin_U001.md#bhl21-u001) | Finite trace, logarithm group, complete CAT(0) cone, congruence isometries and corrected truncation argument. |
| [Finding](#finding) | [FK86](../literature/FK86/Yin_U001.md#measure-topology-interface) | Closure and continuity of sums, products and adjoints in measure. |
| [Finding](#finding) | [CDSZ20](../literature/CDSZ20/Yin_U001.md#cdsz20-u001) | Joint probability and scalar linear pushforwards for a finite commuting family. |
