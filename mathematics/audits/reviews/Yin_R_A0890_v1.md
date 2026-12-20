---
author: Yin
---

# Intersections, conditional dimensions and the free rank test

## Finding

At 2026-12-20T11:18 UTC I independently reviewed the whole [statement](../../claims/Yin_C_A0932_v1.md#statement) and [argument](../../claims/Yin_C_A0932_v1.md#argument) of C932 v1 as submitted with its [initial decision](../../claims/Yin_C_A0932_v1.md#decision-initial) at 2026-12-20T11:14 UTC.
I was the isolated reviewing agent for Yin and took no part in developing the proof.
After reading the claim I checked each named input at its use, the relevant source records and the scope of the three supplied Task contracts.
I received no proposer discussion, defense or earlier review of this claim.

**Mathematical finding.**
The full claim holds for the stated coefficient and letter hypotheses, including rigidity of the resolution and transport of the smallest optimizer.

### Images and maximization

The [affiliated column argument](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns) applies to any star-regular subring here.
Positive definiteness is inherited from the ambient ring, and the column construction gives rectangular relative inverses in the subring.
Writing \(X=f(Y)\), \(H=f(Y^\dagger)\), the identity \(XHX=X\) already gives \(\operatorname{im}(XH)=\operatorname{im}X\) and \(\operatorname{im}(I-HX)=\ker X\).
This verifies transport on extending the summands to the full target column modules.
Concatenating generators therefore transports joins.
The transported meet is contained in the target meet and the dimension formula gives equal trace.
Faithfulness gives equality and reflects inclusions by the same comparison with the meet.
No orthogonality of the images of complementary idempotents is required.

For directed finite joins the source rank distance to the ambient join is exactly the trace deficit.
The [rank limit argument](../../claims/Yin_C_A0417_v1.md#operations-and-limits) therefore works by rank closure in each fixed size.
Normality on both sides and dimension preservation identify the image of the limit with the target join, and the decreasing argument handles meets.
In [C417's maximization](../../claims/Yin_C_A0417_v1.md#maximization-on-a-complete-projection-lattice) the needed operations are precisely those just verified.
Intersection with fixed \(P\) is supermodular in dimension, and its increase along an inclusion is bounded by the trace increment.
This justifies passage from finite joins of near maximizers to tail joins and their decreasing limit, and gives both extremal maximizers.
Comparing a maximizer \(W\) at \(s\) with \(V\) at \(t>s\) bounds \((t-s)(\dim V-\dim(V\wedge W))\) above by zero.
Hence the nonempty open intervals between the extremal traces at different levels are disjoint.
The block sign conjugation fixes the largest optimizer and lifts to the same conjugation on the source, so the off-diagonal blocks vanish.
The objective then adds and neither diagonal optimizer can be enlarged.
For \(P=iV\) the two positive weights on the dimension losses force \(W=V\) in the open interval.

### Descent

For an output summand \(Z\), the source preimage is the kernel of \((I-Z)Y\).
Its image lies in \(C^{-1}(iZ)\) and has the latter's dimension, since the kernel dimensions agree and the full ranges meet \(Z,iZ\) in corresponding summands.
Project \(Cx\) off \(iZ\) for \(x\in P\cap iW\).
The resulting map has kernel \(P\cap iU\) with \(U=W\cap Y^{-1}Z\), and its image lies in the projection of \(Q\cap i(Z+YW)\) off \(iZ\).
The kernel of that output projection on the indicated domain is \(Q\cap iZ\).
On the source the map from \(W\) to \((Z+YW)/Z\) induced by \(Y\) is onto with kernel \(U\).
The target gain in intersection dimension thus dominates \(\dim(P\cap iW)-\dim(P\cap iU)\), which optimality of \(W\) bounds below by \(t(\dim W-\dim U)\).
The gain in the objective for \(Q\) is nonnegative, so largest choice forces \(Z+YW=Z\).
This argument also gives order with the identity maps, including the endpoints where the same comparison applies.
Each diagonal unit from the commutant and its inverse preserve every image summand, including the kernel summand, proving (5) for each twist separately.

### Spectral and convex comparisons

For a decreasing resolution the difference of the upper and lower sums is bounded by the mesh times the identity by telescoping.
Refinement then gives norm convergence of tagged sums.
The resulting integral is a positive contraction in the ambient source von Neumann algebra.
The join at parameters strictly above \(t\) reduces the integral, with the integral bounded by \(t\) on the complement and at least \(s\) on every constituent at \(s>t\).
This gives the strict spectral cut, and a discrepancy from the given resolution implies a jump in trace by faithfulness.
Summing the two trial bounds squeezes each value difference between the lower and upper sums of the decreasing trace function.
The endpoint values follow from the identity and zero trials.
Consequently (2) holds even at jumps.
For an event the integrand on the test set is the conditional probability minus \(t\), so the largest maximizing set is where this difference is nonnegative.

For (9) the competitor is defined on \(P\wedge iW\), where its values lie below both \(V_s(P)\) and \(W\) for interior levels.
Splitting at \(t\) gives the two bounds and maximizing gives (3).
Convex polygonal interpolation works because successive slope increments are nonnegative and equal mass and first moment cancel the affine terms.
The difference for the quadratic test is twice the integral of the nonnegative continuous difference of the two tail functions, so equality forces zero difference everywhere.
For \(W=W_t(P)\) both losses in (9) then vanish.
The nonnegative dimension deficits below and above \(t\) vanish almost everywhere, giving the respective inclusions by faithfulness.
Intersecting the full-measure sets for rational \(t\) and excluding the countable jumps squeezes \(V_s(P)\) to \(W_s(P)\).
This checks rigidity of the subspaces themselves.

The common range and common kernel decompose the kernel of \(P-Q\), giving the asserted distance formula.
The meet of the two resolutions dominates the resolution of \(P\wedge Q\).
All three trace terms in the integrated distance formula are monotone separately, and the trace norm of a difference of projections is bounded by its rank since its operator norm is at most one.
This verifies (4).
The matrix identity \(f^\sharp(A)=f(A^*)^*\) preserves ranks, and \(\operatorname{im}(I-f(W)^*)=\ker f(W)^*=(iW)^\perp\).
For \(I-P\) at \(t\) the complementary trial therefore gives the original objective at \(1-t\) plus \(n(1-t)-\dim P\).
Complementation reverses the extremal choices, which coincide off the exceptional levels.

### Free ranks and scope

The dimension of the join of the coefficient images is submodular because joins are preserved and the image of a meet lies below the meet of the images.
Along a nested increment each coefficient adds at most the dimension of that increment to the joined image.
Thus the objective in (7) is supermodular and continuous on monotone families, giving attainment and a smallest source maximizer.
Descent bounds the target objective above by an average of source objectives, and every source trial realizes its value on the target.
For a target maximizer the source deficits thus vanish almost everywhere.
Writing \(W_0\) for the smallest source maximizer, the dimension of \(iW_0\) modulo \(P\) is bounded at such levels by \((1-t)n\) from the zero trial.
Levels approaching one force inclusion by faithfulness.
Applying the same argument to the inclusion into \(L^0(M)\) gives the other smallest optimizer.

[C883](../../claims/Yin_C_A0883_v1.md#a-projection-in-the-coefficient-algebra) identifies this maximum with nullity for the indicated tuples using summed matrix traces and the product state.
The row range there is exactly the join in (7).
I checked the common left regularization by an affiliated unit, the trace-class contractions of the kernel and output cokernel and the compression at the trace vector.
With C883's notation, \(E(C)A_i q E(K)=0\) implies \(s(E(C))A_i q=0\) by density on the support \(q\).
Thus the output cokernel projection \(C\) kills the corresponding amplified images, including the constant term by the pencil equation.
This gives equality at \(q\).
The trace-class hypothesis is on the letter factor only.
The constant-only case follows directly from (5).

For free words the [suffix equations](../../claims/Yin_C_A0408_v1.md#all-matrices-and-the-two-closures) have an invertible pivot even for an inverse letter after substitution.
Coordinate projection restricted to the enlarged kernel is an isomorphism of affiliated summands, with equality of dimensions by its polar decomposition.
The added input size is the same on both sides.
Here \(T_0=I\) keeps the constant blocks unchanged under the twists, while commutation with \(f(B)\) ensures the tensor product substitution is defined.
No mutual commutation of the twists is used.
For the [two unipotents](../../claims/Yin_C_A0931_v1.md#sufficient-conditions-and-a-boundary) the target is the coefficient algebra tensored with \(M_2(\mathbb C)\) with normalized internal trace.
Both units commute with the first factor, even though their fixed lines are distinct.
The unnormalized internal convention of C931 consequently multiplies this rank by two.

This is a free letter comparison assuming all coefficient matrix ranks are preserved.
It gives no general integrality or denominator conclusion for [A0004](../../tasks/Yin_T_A0004_v2.md#contract) or [A0005](../../tasks/Yin_T_A0005_v1.md#contract).
I give no Task completion finding, including for [A0009](../../tasks/Yin_T_A0009_v1.md#contract).

### Source coverage

I checked the named project inputs at the uses above against their arguments and the relevant recorded source passages.
[JZ19, Propositions 3.2 and 3.4](../literature/JZ19/Yin_U001.md#regular-closure-definitions) supplies the regular inverse conventions.
[MSY23, Proposition 6.3](../literature/MSY23/Yin_U005.md#proposition-63-the-haar-example-and-its-sign) requires negative terminal deletion for the generator-first commutator in C883.
The same commutator on the [semicircular](../literature/Miy22/Yin_U001.md#miy22-u001) and [circular](../literature/Miy26/Yin_U005.md#miy26-u005) models uses right creation at the annihilation label.
The bounded dual pairing works for trace-class operators by cyclicity, as required by the [cycle condition](../literature/AMTS26/Yin_U001.md#meromorphic-evaluation).
I did not re-audit the original external proofs.

One attribution remains outside the submitted source list.
The equivalence of equal-mean positive-part tests and convex order in (3) is the classical stop-loss characterization.
C932 proves the required compact-interval version directly.
I found no separate locator for this characterization in the supplied materials and referred that citation check to the coordinating agent.
It affects attribution only.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0932_v1.md#statement) | All conditional dimension assertions, (7) with smallest optimizers on both ambient algebras, (8), the substitution and the two unipotents. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0932_v1.md#argument) | Whole proof, including image summands, monotone limits, descent, spectral cuts, convex order and equality, distance, duality and the free pencil and inverse letter interfaces. |
| [Finding](#finding) | [C417](../../claims/Yin_C_A0417_v1.md#maximization-on-a-complete-projection-lattice) | Attainment, comparison across levels and uniqueness, with the [rank limits](../../claims/Yin_C_A0417_v1.md#operations-and-limits) on the source. |
| [Finding](#finding) | [C837](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Matrix relative inverses, affiliated images and kernels. |
| [Finding](#finding) | [C883](../../claims/Yin_C_A0883_v1.md#decision-reviewed-largest-tensor-rank) | Nullity formula with general affiliated coefficients and the tuples in (2), including free Haar letters. |
| [Finding](#finding) | [C408](../../claims/Yin_C_A0408_v1.md#all-matrices-and-the-two-closures) | Suffix equations at both signs and the dimension comparison after twisting. |
| [Finding](#finding) | [C931](../../claims/Yin_C_A0931_v1.md#sufficient-conditions-and-a-boundary) | The specified unipotent pair and its normalization. |
