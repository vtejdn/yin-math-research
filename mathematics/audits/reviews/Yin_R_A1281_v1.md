---
author: Yin
---

# Independent review of complementary logarithmic losses under scalar commutation

## Finding

At 2026-12-22T23:38 UTC I independently reviewed for Yin the [C1328 v1 candidate](../../claims/Yin_C_A1328_v1.md#decision-initial) registered at 2026-12-22T23:35 UTC.
I worked in a separate agent context and took no part in developing or repairing the proof.
I received the fixed claim, the scope of its mathematical inputs, the applicable rules and the assignment under [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract), without development dialogue, defenses or prior findings on C1328.
I formed my findings from the claim and its mathematical inputs before consulting the reviews of the dependencies.

**Mathematical finding.**
The full argument proves (1)–(5), including the scalar word estimate and both divergent integrals.
The group conclusion (4) requires a pair in the actual rational regular closure.
The example in (5) supplies a tracial realization and leaves this additional requirement open.

### The truncated cost

The polar factor of a unit is unitary, so inversion reflects the real logarithmic law.
Dividing the truncated integrand by \(T\) gives a function bounded by one and converging pointwise to zero since there is no kernel or infinite spectral value.
These facts apply also with the normalized trace on a matrix algebra.

I checked the quantile bound of C1192 using only its area and expansion arguments.
At equal rank the kernel terms cancel in the upper tails, whose integrated absolute difference equals the quantile distance by nesting of the rearranged upper sets.
For a bounded expansion \(P\) the high and low spectral subspace comparison orders the tails.
The regularization \(H=MM^*+\epsilon I\) gives a common spectral gap along \(P^sHP^s\) for \(0\le s\le1\).
Cyclicity gives traced logarithmic derivative \(2\mathrm t\log P\), with the factor two removed by the square root.
Fatou's inequality at common continuity points gives the bound as \(\epsilon\) decreases.
In the rank comparison a finite upper cutoff on the high space puts its intersection with the low space in both domains.
Intersecting further with the kernel of the difference gives zero, so the estimate survives removal of the cutoff.
The ranks of changes under bounded truncations of the two factors tend to zero and their sum bounds the rank of the product change.
This passes the tail order and integral bound to affiliated operators and allows inverse expansions by reversing the comparison.

Consequently the middle factor of the modulus costs at most the integral of the absolute logarithm on \([-T,T]\) by the Lipschitz bound.
For each remaining factor \(P\) and current product \(M\), the left support of \((P-I)M\) lies in the defining tail projection.
An expansion can increase only the positive part of the cost and a contraction only the negative part.
Integrating the rank bound on that side over an interval of length \(T\) charges each projection just once.
The three charges sum to \(I_T(A)\), including any atoms at the two cutoffs.
No difference of infinite logarithmic moments occurs.

### Rectangles and the group trace

Iteration charges each letter once, including inverses, and a scalar word is necessarily nonzero.
If either cost vanished, faithfulness would make its factor unitary, translating the other real logarithmic probability law by a nonzero period under conjugation.
Equal masses of all translates of a half-open interval of period length preclude this.
The rounded choices therefore exist, give \(dnm\ge T\), and add at most \(a+b\) to \(2\sqrt{Tab/d}\).
The scalar commutator costs \(T\), while for contractions the entire singular law of \(X^nY^m\) lies in \((0,e^{-T}]\).
After division by \(T\) the respective inequalities give
\[
  1\le 4\sqrt{ab/(dT)}+o(1),\qquad
  1\le 2\sqrt{ab/(dT)}+o(1).
\]
Thus the constants are \(d/16\) and \(d/4\).
As each cost is \(o(T)\), a positive lower bound on \(ab/T\) forces both costs to tend to infinity.

I checked C516 (1) for \(K=\mathbb Q\).
In the finite systems of C158 and C399 the relative inverse equations impose the initial support on the output and prescribe its image as the final projection of the input.
This gives the whole graph on affiliated columns, even with nonunique auxiliary lifts.
Clearing denominators in the equations leaves the coordinate rows unchanged.
The coordinate image of the kernel projection has the same left support as the graph isometry.
Thus its positive Gram contraction is dominated by the graph projection and the two corresponding diagonal compressions have equal kernels.
The smaller operator has at least as much low positive mass by the spectral subspace comparison on that support.
Restriction of the stacked test to the kernel of the equations retains its entire kernel, so subtraction of nullity gives the comparison off zero.

Applying the two comparisons at \(e^{-s}\) and \(e^s\) gives the common threshold \((1+e^{2s})^{-1/2}\le e^{-s}\).
For size \(r\) the summed group trace of each input tail is \(r\) times the normalized one used in (3).
The four tests are fixed before choosing \(T\), and zero padding changes no positive spectral mass.
Integrating their combined upper bound on the two absolute logarithmic tails over \(0<s<T\) counts each positive singular value \(t<1\) with weight \(\min(T,-\log t)\).
Endpoints have zero length for each \(t\).
The resulting integral dominates \(a+b\ge 2\sqrt{ab}\), as needed.

### The realization

The residue translations permute equiprobable cylinders and commute at every level.
For the simultaneous action, shifting the distinguished vector and then multiplying by bounded functions spans a dense subspace in each discrete coordinate.
Only opposite shifts contribute to the vector state of a product of two monomials, and translation invariance equates the two orders of multiplication.
Separate weak operator continuity extends traciality in each argument, and the vector state is normal.
If \(A\) kills the vector then for bounded \(B\) in the algebra,
\(\tau(B^*A^*AB)=\tau(ABB^*A^*)\le\|B\|^2\tau(A^*A)=0\).
Cyclicity now gives faithfulness.

The ratio of consecutive dyadic values of \(\phi\) is in \([1,2]\), so the integer exponent defining \(h_k\) increases by zero or one and lies between zero and \(k\).
The floor loses at most a factor two, giving both claimed orders for the side lengths and their divergence.
On the doubling axis, each source has residue equal to the old length modulo twice that length.
The prescribed translation by that length reaches each new corner exactly once, with disjoint paths on each active line.
The stage divergence is therefore \(2^k(\mathbf1_{\Lambda_k}-2\mathbf1_{\Lambda_{k+1}})\).
All later north edges lie in columns of probability \(1/l_k\) and later west edges in rows of probability \(1/h_k\).
Both bounds tend to zero, giving finite amounts almost everywhere simultaneously on the countably many translates.
The residual corner term vanishes eventually almost everywhere by nesting.

With \(b\) counted on arrival, the outgoing west amount is \(b(u-1,v)\).
The exponents in \(XY\) and \(YX\), divided by \(-d\), differ by
\[
 a(u,v)+b(u-1,v)-b(u,v)-a(u,v-1)=1.
\]
Thus the scalar is \(e^{-d}\) in the stated direction.
The weights are positive almost everywhere and at most one, giving injective contractions with affiliated inverses.

The stage source probability is \(2^{-j-1}\).
Counting the translated edges gives expectations \(h_j/2\) and \(l_j/2\) on their respective doubling stages.
These are half the increments of the corresponding lengths.
After multiplication by \(d\), the early sums cost at most \(d(h_k-1)/2\) and \(d(l_k-1)/2\).
The remaining truncated costs are at most \(2^k/l_k\) and \(2^k/h_k\), respectively.
Right unitary factors preserve the laws, so these give the claimed upper bounds.
The contraction estimate gives \(I_{2^k}(X)I_{2^k}(Y)\ge (d/8)2^k\) eventually, hence both reverse bounds by division.
Monotonicity and the factor two bound for each target interpolate the dyadic estimates.
For \(1+\log T\) the derivative of the complementary function is \(\log T/(1+\log T)^2\ge0\), and both functions diverge.

### Sources and limits

I found the source coverage adequate for these uses.
I used the [JZ19 inspection](../literature/JZ19/Yin_U001.md#regular-closure-definitions), journal pp. 476–481, Propositions 3.2 and 3.4, for adjoints of relative inverses and generation by finite expressions in the actual affiliated ring.
I did not re-audit the original source proof.
I compared the relevant checks in [R1143](Yin_R_A1143_v1.md#finding), [R459](Yin_R_A0459_v1.md#finding), [R341 v4](Yin_R_A0341_v4.md#regular-graph-filtrations) and [R172 v2](Yin_R_A0172_v2.md#whole-finding) at those dependency scopes.
The [contraction comparison](../../claims/Yin_C_A1327_v1.md#two-products-with-given-marginal-laws) and [division ring exclusion](../../claims/Yin_C_A1326_v1.md#statement) serve as context.
For the latter, \(d=\log 2\) would give a commutator equal to \(1/2\) if the pair existed in the specified division ring.
This review makes no Task completion assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1328 v1 statement](../../claims/Yin_C_A1328_v1.md#statement) | All hypotheses and conclusions (1)–(5), scalar words, divergence and the logarithmic example. |
| [Finding](#finding) | [C1328 v1 argument](../../claims/Yin_C_A1328_v1.md#argument) | Whole proof including both tail directions, constants, group trace, shift action, flow and both growth estimates. |
| [Finding](#finding) | [C1192 v1 quantiles](../../claims/Yin_C_A1192_v1.md#a-bound-for-changing-coordinates) | Estimate (3) for the middle multiplier without integrability of the product input. |
| [Finding](#finding) | [C1192 v1 comparison](../../claims/Yin_C_A1192_v1.md#expansion-in-a-positive-direction) | Affiliated tail ordering, integral estimate (4) and rank control (5). |
| [Finding](#finding) | [C516 v1](../../claims/Yin_C_A0516_v1.md#a-single-graph-for-both-tails) | Fixed integral tests in (1), positive mass only and summed trace. |
| [Finding](#finding) | [C399 v4](../../claims/Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) | Finite systems over the rational group ring. |
| [Finding](#finding) | [C158 v2](../../claims/Yin_C_A0158_v2.md#coordinate-projections-of-finite-systems) | Relative inverse equations on affiliated columns. |
| [Finding](#finding) | [JZ19](../literature/JZ19/Yin_U001.md#regular-closure-definitions) | Actual regular closure and support identities used by the finite systems. |
