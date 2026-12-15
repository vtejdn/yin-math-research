---
author: Yin
---

# Independent review of the extension to multiplicative Sylvester ranks

## Finding

At 2026-12-15T16:16 UTC a separate agent for Yin independently checked the entire [statement](../../claims/Yin_C_A0650_v1.md#statement) and [argument](../../claims/Yin_C_A0650_v1.md#argument) of C650 v1, Git blob `f752ef694ee41e3ebe6bda52d0d55ad8ac4fa37d`.
The reviewer had no part in the development and worked in isolation from the researchers' discussions, drafts, strategies and defenses.
The inputs were the fixed claim, the [A0008 v2 contract](../../tasks/Yin_T_A0008_v2.md#contract) for scope, applicable rules and the relevant original sources.
The reviewer formed the findings without earlier review conclusions and relied on no upstream project proof or prior finding.

All three assertions hold, including both proofs of the extension in (11).
The rank condition is required at every positive tensor degree in the equivalence.
The extension preserves any prescribed symmetric, consistent, multiplicative family of projective states.
The extra lower bound under stable finiteness concerns one specified pair \(I,E\), with a choice of the family that may depend on that pair.
For \(R=kG\) the tensor powers identify with \(k[G^n]\) on group bases, but there is no comparison here with the regular ranks of arbitrary matrices over \(\mathbb CG\).
This review establishes no determinant implication and makes no Task completion assessment.

### Projective states

For (3), a projective group comparison gives a split injection after adding a common projective and then its complement to make the stabilization free.
The same \(t\) free summands can be used at every iteration because the target contains \(t\) free summands again.
Write \(m=bs+t\) and choose \(s\) with \(as>m\).
The restriction to \(E^{\oplus as}\) lands in \(I^{\oplus m}\) since \(E=EI\).
Projectivity lifts it through the specified surjection, and following that surjection by the inclusion and the original retraction splits the lift.
Thus \(E^{\oplus m}\) contains a copy of itself as a summand with nonzero complement, since \(I\ne0\) forces \(E\ne0\).
This is impossible for \(m=0\) and otherwise contradicts stable finiteness after adjoining a projective complement to make the module free.

In the rational cone any spurious comparison below one would give an excluded integer comparison after clearing denominators and killing the torsion difference.
Negative multiples of the unit are also excluded.
Consequently every lower bound for \(x\) by a multiple of \(u\) is at most the infimum of the upper bounds, and a linear dependence between \(x,u\) forces equality at the prescribed value.
The order unit bounds the interval for each further extension on both sides.
The argument works for a preorder and uses only the rank condition when \(x=u\), since a negative multiple in the cone would split a larger free module into a smaller one after stabilization.
Conversely the product bound for a normalized rank forbids that factorization, and padding a shorter factorization by zeros contradicts stable finiteness.
The rows of the second factor generate the free left module in the formulation of Hung and Li.

Over a field, tensoring preserves the nonzero ideal, the surjection, the summand and the identity \(E=EI\).
Permutation averaging preserves the endpoint value.
The first \(n-h\) consecutive ratios have product \(a_{n-h}\ge d^{-h}\), so the selected ratio has the claimed lower bound and at least \(h+1\) places remain.
As \(n\) grows, each fixed state, symmetry and consistency constraint eventually holds, while the lower bound on the value at \(E\) tends to one.
Ultrafilter limits on compact intervals and intersections of closed tails work for an arbitrary set of coordinates, without any sequential compactness assumption.
The maximizing face has a minimal nonempty compact face by the chain intersection property, and a separating coordinate forces that face to be a singleton.
The resulting point is extreme in the full convex set, so conditioning on a summand and its complement gives (4) even though the conditioned states need not satisfy the lower bound in advance.
For zero weight, domination of the other factor by a finite free module gives zero directly.

### Matrix comparison and direct extension

Both Malcolmson steps survive external multiplication, since the two tensor factors commute and the row and column permutations can be chosen separately.
For a triangular step, binary words of a fixed weight form an antichain, so the submatrix at that weight is the direct sum of exactly the corresponding diagonal blocks.
These \(s+1\) selections exhaust the desired rectangular tensor power after permutations, including when empty blocks are omitted.
Composition multiplies the copy counts.
For the idempotent endpoints of (12), put \(D=\bigoplus_{j=1}^{(s+1)^h} Q^{\boxtimes s}\) and \(H=P^{\boxtimes s}\).
The maps \(DV_s\) and \(HU_s\) restricted to the two images compose to the identity on the image of \(H\), since \(HU_sDV_s=H^2=H\).
The factor \((s+1)^{h/s}\) tends to one for each fixed chain, and zero value at \(Q\) forces zero at \(P\) immediately.

An ordered comparison in the group completion supplies a common matrix \(Z\) by adding \(X\) and the stabilizer \(W\) as in the proof and [Hung and Li, Lemma 2.1](../../literature/pdf/HL23--arxiv-v4.pdf#page=4).
Iteration keeps just one \(Z\), whose column bound \(l\) is independent of \(t\).
Dropping the left copy and bounding the right copy gives idempotent endpoints to which the preceding limit applies for each fixed \(t\).
Only then does the cost \(l/t\) vanish.
Applying the conclusion in both directions to equal block sums ensures well-defined values on the idempotent subgroup, and clearing torsion yields positivity on its rational span.
The unit lies in that span and each matrix class is bounded by an integer multiple of it, so the interval argument applies again.
Averaging and restricting the resulting ranks preserve all prescribed projective values, and closed constraints pass to a common cluster point.

For (13), the displayed involution conjugates the pair of complementary blocks to \(I_d,0\).
Tensoring on the row and column sides with the respective identities of a rectangular \(Y\) gives the convex decomposition.
Each positive-weight conditioning still extends the prescribed values by (4), while a term of zero weight vanishes by the column bound.
Extremality gives (13).
The example over the dual numbers is valid since the two multiplication actions commute, and the difference takes values \(1/2,1/2,0\) on \(1,x,x^2\), violating the block triangular rank bound after the indicated elimination.

The maps \(T_a\) preserve (13) and commute by permutation of disjoint blocks.
For (14), submultiplicativity bounds the series for \(t>\lambda\) by finitely many geometric series.
If the sums stayed uniformly bounded by \(C>1\) down to \(\lambda\), the same would hold at \(\lambda\) by finite partial sums.
The tail at \(n\) equals \(f(a^n)/\lambda^n\) times the full sum for \(T_a^n f\).
Thus the tails would decay uniformly by the factor \(1-1/C\), contradicting \(M_n\ge\lambda^n\).
The normalized sums are limits of convex combinations in the invariant compact set, and the error \(t f_t(Y)/Z_t\) tends to zero for each fixed \(Y\).
Hence a cluster point solves (14) for that \(a\).
The fixed-eigenvalue equations are closed, affine and preserved by all other conditionings, so a maximal compatible assignment covers all \(1\oplus X\).
Evaluating at the unit and using additivity gives (11) for arbitrary rectangular matrices.

### Alternative extension and source checks

In the skew group union each comparison has a finite witness, which can be placed entirely off the other factor.
Permutation units implement changes of placement, and block diagonal operations allow separate conjugations of two summands in distributivity.
These facts give a commutative ordered semiring with absorbing zero.
The left action on the free right \(A_N\)-module sends an endpoint over \(A_N\) to the direct sum of its inverse permutation twists.
The comparison after (12) therefore applies to the two values multiplied by \(N!\) in the reals, even in characteristic dividing \(N!\).
This establishes a well-defined monotone homomorphism on \(P\).

I accept [Vrana, Proposition 3](../../literature/pdf/Vra22--published.pdf#page=14) for \(P'\subseteq S'\).
The projective homomorphism reflects the ordinary order of integers, and \(1\le s\le l\) for each nonzero \(s\in S'\) gives both power universality of \(2\in P'\) and the required bounds with \(r=1,\ q=l\).
The printed \(0\cdot a=a\) before [Definition 1](../../literature/pdf/Vra22--published.pdf#page=5) must read \(0\cdot a=0\), since at \(a=1\) the printed formula would force \(0=1\).
The latter absorbing law holds here by tensoring with the zero matrix and agrees with [Zuiddam, §2, axiom (8)](../../literature/pdf/Zui19--arxiv-v2.pdf#page=3).

I also checked the affected steps of [Vrana, Lemmas 11–12](../../literature/pdf/Vra22--published.pdf#page=12) and Proposition 3 for this application.
In (38) when \(sx=0\), first drop \(sy\) by monotonicity to obtain \(a\preceq_{R_1}b\), since \(f(sy)\) need not be defined.
Otherwise (39) follows by induction, and (41) retains the relation \(\preceq_{R_1}\) when bounding \(s\) between \(1\) and \(l\).
Both endpoints now lie in \(P'\), so applying the induction hypothesis gives \(f(a)-f(b)\le(l-1)f(x)/(n+1)\) by (42)–(43).
This preserves the integer order after imposing the comparisons of \(f\), and \(2\) remains power universal.
The nonemptiness assertion of [Theorem 1](../../literature/pdf/Vra22--published.pdf#page=3) and the floor and ceiling bounds in Lemma 11 give the desired extension.
I did not re-audit the underlying spectral theorem or the generality of Proposition 3 beyond this use.
The local identities for \(F\) give additivity and multiplicativity using only arguments in \(S'\), with \(F(p)=\rho(p)\) for \(p\in P\).
They correctly evaluate \(F(0)=0\) and subtract one on both sides in [Lemma 13(ii), (50)](../../literature/pdf/Vra22--published.pdf#page=15).

The checked attributions below distinguish the known one-degree extension and the compactness arguments from multiplicativity across degrees.
In particular, [Hung and Li, Theorem A.2](../../literature/pdf/HL23--arxiv-v4.pdf#page=33) already extends a state on the idempotent subsemigroup of \(W_M(A_n)\) containing the order unit once (12) gives monotonicity.
This attribution supplements the reviewed text, whose direct group argument supplies the step independently.
For the nonempty compact intervals, the compactness argument proves the needed direction of [Kehle, Theorem 1.22](../../literature/pdf/Keh25.pdf#page=8) on products.
The product of real lines is locally convex and Hausdorff, so the argument for the maximizing face is the existence part of the Krein–Milman theorem as in [Hanche-Olsen, Topological vector spaces, version 1.6, Theorem 21, pp. 12–13](https://hanche.folk.ntnu.no/notes/topvec/topvec-a4.pdf#page=6).
I accepted the stated choice principle and verified the other comparisons at their cited scope, without a general audit of the source works or a claim of priority.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C650 v1 statement](../../claims/Yin_C_A0650_v1.md#statement) | All three assertions, hypotheses, normalizations and quantifiers at every tensor degree. |
| [Finding](#finding) | [C650 v1 argument](../../claims/Yin_C_A0650_v1.md#argument) | Whole argument including (3), (4), (11)–(14), the dual numbers example, both extensions and their interfaces. |
| [Finding](#finding) | [Hungerford, p. 13](../../literature/pdf/Hun74.pdf#page=39) | Choice and Zorn's lemma for the four maximality arguments, accepted as foundational inputs. |
| [Finding](#finding) | [Vrana, Proposition 3](../../literature/pdf/Vra22--published.pdf#page=14) | Published statement, polynomial growth, subsemiring condition and the affected proof steps for the alternative extension only. |
| [Finding](#finding) | [Hung and Li, §3](../../literature/pdf/HL23--arxiv-v4.pdf#page=8) | arXiv v4, Definition 3.1, Propositions 3.2–3.3 and Questions 3.4–3.5, with the rank axioms in Definition 2.7 on p. 7. |
| [Finding](#finding) | [Hung and Li, §2.1](../../literature/pdf/HL23--arxiv-v4.pdf#page=4) | Lemmas 2.1–2.2 on the order in the group completion and Theorem 2.3 on extension. |
| [Finding](#finding) | [Hung and Li, Theorem A.2](../../literature/pdf/HL23--arxiv-v4.pdf#page=33) | The extension of a state from the ordered subsemigroup of idempotent classes at one degree. |
| [Finding](#finding) | [Goodearl and Handelman, Proposition 2.1](../../literature/pdf/GH76.pdf#page=4) | Positive cone and strong unit for right projectives over a nonzero stably finite ring. |
| [Finding](#finding) | [Goodearl and Handelman, Theorem 3.2 and Corollary 3.3](../../literature/pdf/GH76.pdf#page=8) | Ordinary state extension and existence, including the interval in Lemma 3.1 on p. 201. |
| [Finding](#finding) | [Steinberg, pp. 45–46](../../literature/pdf/Ste26.pdf#page=45) | Proposition 7.10 and Theorem 7.11 as references to the ordered group results. |
| [Finding](#finding) | [Bekka, de la Harpe and Valette, Lemma 1.4.1](../../literature/pdf/BHV08--draft-2007.pdf#page=52) | Product compactness in the proof on p. 46 of the February 2007 draft. |
| [Finding](#finding) | [Kehle, Theorem 1.22](../../literature/pdf/Keh25.pdf#page=8) | Compactness of products of compact intervals, May 2025 notes. |
| [Finding](#finding) | [Zuiddam, §§2–3](../../literature/pdf/Zui19--arxiv-v2.pdf#page=3) | arXiv v2, semiring convention and the asymptotic rank comparison, for context. |
| [Finding](#finding) | [Vrana, Lemma 13(ii)](../../literature/pdf/Vra22--published.pdf#page=15) | Reconstruction from \(1+x\) and the corrected evaluations on p. 223. |
