---
author: Yin
---

# Independent review of the weighted interval construction in C3029 v1

## Finding

At 2027-01-02T05:43 UTC an isolated agent who had no part in developing the proof checked the full [statement](../../claims/Yin_C_A3029_v1.md#statement) and [argument](../../claims/Yin_C_A3029_v1.md#argument) for Yin.
The initial inputs were the fixed claim, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract), the mathematical passages identified below and the applicable rules.
The reviewer received no development discussion, author defense or prior finding.
The argument establishes (2)–(5) at the stated scope, uniformly in the choice of subset and without requiring a strictly positive lower bound on \(Y\).

### Form and trace

In [C248 v2 (3)–(4)](../../claims/Yin_C_A0248_v2.md#a-group-recording-a-set-of-lengths), the pairing of the first vector \(e_l\) with the second vector \(e_0\) gives precisely \(\mathbf1_{\mathbb N_0\setminus I}(l)\).
The central copy of \(\mathbb Z\) survives even for the empty pairing.
The central extension and the two cyclic shift extensions preserve torsion-freeness under the given hypotheses, and the shifts generate all translates from the origin, giving the finite generation assertion.
The [lamp calculation](../../claims/Yin_C_A0248_v2.md#a-finite-system-with-two-endpoint-conditions) uses only independence of the commuting translates in trace and zero trace at nonzero height.
It applies to the bounded self-adjoint \(f\) with its entire spectral law.
With shift \(t\), the difference row in (7) is \(f(t^{-1}-w)\), and the left boundary row is \((1-f)Ft^{-1}\).
Thus the weights act at the intended edges without commuting through the shift.
The resulting form is uniformly bounded above for \(\|Y\|\le L\) and dominates four copies of \(Y\), giving both preservation assertions.

On either half of the spectral interval the retained coefficient squared is at least \(1/4\), and the removed one is at most \(4d_j\), including at the tie.
The row norms are controlled by the adjacent vertex norms, so retaining both diagonal charges gives two-sided comparison even at \(u=0\).
For positive forms \(A,B\) with \(\langle BT x,T x\rangle\le K\langle Ax,x\rangle\) and invertible \(T\), the image under \(T\) of the spectral subspace \(A\le r\) has unchanged dimension and \(B\)-form bound \(Kr\|T^{-1}\|^2\).
This is the hypothesis of [C448 (4)](../../claims/Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold) for \(B^{1/2}\).
Reversing the comparison and integrating counts at \(e^{-t}\) loses at most the trace of the identity times the logarithm of the enlarged factor in each direction.
The count integral includes the kernel, so no difference of infinite traces is needed.

### Component estimates

For \(n=l+1\), transport by \(w^{l-j}\) gives the left coefficient \(y_l\) and leaves the right coefficient \(z\) unchanged.
The \(4l\) differences recover all displacements from the right endpoint, each bounded by \(\sqrt l\|b\|\).
The remaining three entries of \(b\) determine the second \(A\) at the right and both \(B\)'s at the left once \(a\) is fixed.
This proves invertibility, the \(O(\sqrt n)\|b\|\) bound on each displacement from \(Ua\), and an \(O(n)\) inverse norm, while the forward norm is bounded.
It also works for \(l=0\) with both boundaries at one vertex.
The unused row differs from \(J_la\) by \(O(\sqrt n)\|b\|\), and the weighted squared displacement costs \(O_L(n^2)\|b\|^2\) since \(e_j\le1/8\).
The two exterior charges occur once and the interior ones twice.
Consequently the weight \(4(n(\lambda+u)+\sum e_j)\) lies between \(4(\lambda+u+D_l)\) and \(8n(\lambda+u+D_l)\), including when both vanish.
The squared triangle inequalities in the two directions now give (8) with polynomial factors, hence error \(O_L(n\log(1+n))\) for the trace of mass \(4n\).

The \(b\) block is the identity.
For \(l\in I\) the last row vanishes on \(Ua\), leaving one scalar logarithm.
Otherwise \(J_l=(c-1)zy_l\), so \(J_l^*J_l\) has the spectral law of \(|1-e^{it}|^2\) under normalized Haar measure by the vanishing nonzero power traces of \(c\).
The logarithmic singularity at \(t=0\) is integrable, uniformly after adding any nonnegative scalar.
Integration in \(\lambda\) uses mass \(k\) by independence of the \(Y\) factor.
Each possible position of the origin corresponds by translation to one diagonal entry on \(E_l\), yielding the full component trace once with no division by \(n\).
Since \(\theta_1\le\beta\le1-\theta_0<1\), infinite intervals have probability zero and the error summed against \((1-\beta)^2\beta^l\) is finite.
Truncation and monotone convergence justify this trace decomposition for infinite negative logarithms as well, proving (3).

### Integral matrix and subsums

The [C3021 construction](../../claims/Yin_C_A3021_v1.md#keeping-a-lower-norm-bound) supplies the auxiliary equations and the pivot induction.
At each inverse operation the new pivot reduces by bounded shears to the old auxiliary pivot and the operand being inverted.
Only fixed operands in the expression for \(f\) need these inverse bounds.
Embedding the lamp at the origin preserves them by the regular representation on its cosets.
All other operations use bounded letters, fixed coefficients and \(Y\), so the finitely many shears and denominator scalings have uniform bounds in both directions.
Including the original output gives a square integral template equivalent to \(H_I(Y)\oplus I\), even when \(Y\) has kernel.
This preserves injectivity and bounded invertibility whenever present.
The same input transformation controls \(v\|x\|^2\) uniformly, and \(1+v\) contributes no negative logarithm.
The factor two between the upper and lower comparisons for \((t+\sqrt v)^2\) costs at most \(4k\log 2\) on the original block, yielding (4) with the indicated square root and multiplier.
Both one-sided inequalities integrate against every stated probability measure.

For (2), dropping \(D_l\) gives the upper estimate, while fixing every edge at its exact endpoint gives the lower one.
Inserting an exact one before the final closed edge preserves every old charge and multiplies the restricted measure by \(\theta_1\).
Under the integrability hypothesis of (5), the upper estimate gives summability and iteration gives \(h\sum_{m>l}b_m\ge h\theta_1 b_l/(1-\theta_1)\ge b_l\).
Even the last of the \(h\) copies is thus at most its remaining tail.
Taking a term precisely when the desired remainder exceeds that tail leaves a remainder between zero and the tail, hence tending to zero.
This covers both endpoints and the zero series.
Assigning the copies to the \(h\) subsets and taking separate auxiliary factors preserves the common \(Y\) and adds at most \(O(h\sigma([0,1]))\) error by (3).
The first lower estimate at \(l=0\) gives the claimed lower bound for the right endpoint.

### Sources and limits

The cited inputs suffice for the mathematical uses checked here.
The display on [Kak14, printed p. 251, March 1914](../../literature/pdf/Kak14.pdf#page=2) gives the term versus absolute tail inequality used above.
The local argument proves sufficiency without an ordering assumption on the sizes of the terms.
No necessity assertion, further conclusion on subsum sets or original source proof is used.
The [C2197 singular bit comparison](../../claims/Yin_C_A2197_v1.md#charging-a-fixed-cost-for-the-singular-bits) uses an affiliated inverse on a support corner in (9) with discarded coordinates, so it supplies no bounded full pivot for this argument.
The earlier claims were checked at these interfaces only.
This review does not certify search exhaustiveness or novelty.
The test at \(u=0\) includes the spectral mass at zero whereas A0006 v2 omits it.
The construction alone gives no decision on the full determinant bounds and this finding supplies no Task completion review.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C3029 v1 statement](../../claims/Yin_C_A3029_v1.md#statement) | All hypotheses, quantifiers, weight bounds, uniform formulas and interval assertion. |
| [Finding](#finding) | [C3029 v1 argument](../../claims/Yin_C_A3029_v1.md#argument) | Whole proof, including group and trace models, form comparisons, integer realization, subsums and citation applicability. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Comparison with the omitted-zero convention and original lower-bound questions only. |
| [Finding](#finding) | [C248 v2 commutators](../../claims/Yin_C_A0248_v2.md#a-group-recording-a-set-of-lengths) | Group law, shifts and central commutator in (3)–(4). |
| [Finding](#finding) | [C248 v2 endpoint system](../../claims/Yin_C_A0248_v2.md#a-finite-system-with-two-endpoint-conditions) | Lamp trace, shifted boundaries and stationarity. |
| [Finding](#finding) | [C448 v1 comparison](../../claims/Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold) | Variational inequality (4) applied to square roots. |
| [Finding](#finding) | [C3021 v1 system](../../claims/Yin_C_A3021_v1.md#keeping-a-lower-norm-bound) | Rounding inequality and bounded auxiliary pivot construction. |
| [Finding](#finding) | [C2197 v1 singular bits](../../claims/Yin_C_A2197_v1.md#charging-a-fixed-cost-for-the-singular-bits) | Comparison of the support pivot in (9) only. |
