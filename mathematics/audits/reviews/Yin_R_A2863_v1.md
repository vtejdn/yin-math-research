---
author: Yin
---
# Independent review of the copied minor index and the regular logarithm

## Finding

At 2027-01-01T05:03 UTC an isolated agent for Yin reviewed the introduction, statement and argument of [C2874 v1](../../claims/Yin_C_A2874_v1.md#statement).
The agent had no role in developing the proof and received the fixed mathematical inputs without earlier reviews, assessments or discussion of the proof.
The [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) fixes the trace convention and the scope of the two lower-bound questions.
I accepted the specified earlier Claim results as inputs and checked their application here.

The price identity, the two-sided estimate, the transfer for the signed lifts and the calibration including the kernel correction are supported.
One additional property of the comparison map in the equal-height example remains to be verified within the original construction.
This affects only the conclusion about arbitrary balanced sets in that example.
The calibration gives no uniform bound of the kind asked for in A0006.

### Tensor and volume calculations

I checked [Ope26j, Appendix B, p. 97](../../literature/pdf/Ope26j.pdf#page=97) and [Ope26k, pp. 5–6, Theorem A.1(2)](../../literature/pdf/Ope26k.pdf#page=5) for the definitions, statement and applicability only.
With one color the ordered selected columns are the transposes of the chosen rows, so the determinant, including its sign, agrees with the minor.
Copying the grouped index is a separate operation.
At the complex place of \(\mathbb Q(i)\) the two points have width one and the scalar rule uses the ordinary absolute value.
The direct sum therefore has exponential sum \(\sum_I |w_I|^{u/(1+u/2)}\), with zero entries contributing zero.
This gives (1) since \((1+u/2)/u=1/p\).
The real formula is used numerically.
Neither source proof nor a theorem extending prices was needed for the copying step.

The alternating arrays count each minor \(m!\) times in the sum of powers.
Applying (4) along each coordinate works also below exponent one, since this step only sums \(p\)-th powers.
Right cosets preserve the column bounds and the regular trace.
The orthonormal input gives \(v(D_E)=1\).
For \(m=bkd\), the trace on the right of the compression inequality is \(bd\,\mathrm t\log(T^*T+\delta I)\) by translation invariance and traciality.
Division by \(2m\) gives the required normalization.
Injectivity ensures a nonsingular finite Gram matrix at the limit, while the regular logarithm can tend to minus infinity.

By [C2870 v2 (4)](../../claims/Yin_C_A2870_v2.md#the-omitted-zero-logarithm), the infimum of \(\ell_T\) is \(\mathcal P(T)/k\), with the same additive shift on both sides when clearing denominators.
For each word the lower bound \(\log c-\ell_T(Q)\) and the upper bound \(\log C-\mathcal P(T)/k\) hold simultaneously for every balanced set.
This proves (5) for each stated order of selection, including infinite loss.
For the [C2865 v1 lifts, part 4](../../claims/Yin_C_A2865_v1.md#statement), transposing the finite right inverse gives a contraction in the absolute sum norm on outputs.
A common bound \(B\ge0\) on one selection per word therefore gives \(\mathcal P(T)\ge-kB\).
The individual and complexity-controlled transfers use the corresponding hypotheses of [C2870 v2, transfer and (6)–(7)](../../claims/Yin_C_A2870_v2.md#transfer-to-the-torsion-free-questions), with the factor \(k\) included in the cost.

### Calibration and the singular part

In the orientation of [C2865 v1](../../claims/Yin_C_A2865_v1.md#the-two-incidence-estimates), the new degrees give \(a=r-1\) repeats for \(L\) and \(b=2r-1\) for \(L^*\).
The respective child sums use every entry once in groups of \(b\) and \(a\).
Hölder gives (10), and below exponent one the child sums each cost at most one copy in powers.
The integral decomposition of \(X^*X\) costs at most \(\|X\|_1^2\) such copies and the scalar shift costs at most one.
This verifies (11) and both asymptotics for every fixed \(0<p<2\).
At exponent two the lower bound for \(L^*\) gives the row gap \(g_r\).

The branch inverses exist for \(t>0\) and the two root recursions use the degrees after deletion of the parent edge.
Writing \(A=2-1/r\), \(B=1-1/r\), the formulas for \(z\) and \(tg\) give
\[
 \frac{dF(z(w))}{dw}
 =\frac{ABw^2-1}{w(1-Bw)(1+w/r)}.
\]
Its partial fractions agree with the displayed derivative in C2874.
The normalization at infinity fixes the integration constant, and \(w=1/A\) gives \(h_r-\log r\) at zero.
Polar decomposition leaves trace \(r\) on the tree kernel and trace \(r\) on its complement.
After division by \(2rn\), the former contributes \(J_s^X/n\), and the latter contributes \(h_r/2\) with an error between zero and \(\tfrac12\log(1+M/g_r)\).
The error in (6) is thus uniform in the shift and the selections.
For \(s=2^{-j}\) the kernel contributes exactly \(-\nu j\log 2/2\) to \(J_s^X\).
After subtraction, monotone convergence from a common upper bound on the positive spectrum gives (7), also for \(X=0\) and for infinite loss.

### Scope of the equal-height comparison

The [C2871 v1 statement](../../claims/Yin_C_A2871_v1.md#statement) and [price derivative](../../claims/Yin_C_A2871_v1.md#the-comparison-at-infinity) give \(\Delta'(0)=\ell_H(Q)-\ell_F(Q)\) by column disjointness and cancellation of the common denominator.
They give the absolute sum bounds for both maps and \(\ell_F(Q)\le\log K\).
For arbitrary balanced translates the argument additionally uses \(F^*F\ge I\) to obtain \(v(F^{\oplus d}D_E)\ge1\).
With this input, (8) and Hadamard indeed give the asserted lower bound \(-\Delta'(0)-2\log K\).

The two inspected passages of C2871 do not state this Hilbert space inequality.
The lower bounds for exponents through \(p_0<2\) and for clipped sums alone do not justify it.
For example, the map \((x,y)\mapsto(x+2y,x+2y,y,y,y,y)\) expands the clipped sums by subadditivity and expands the \(p\)-norms for \(1\le p\le4/3\), since
\[
 |x|^p\le 3^{p-1}(|x+2y|^p+2|y|^p),\qquad 3^{1/3}<3/2.
\]
Yet at \((-2,1)\) the squared norm falls from five to four.
This tests only the proposed inference from the lower bounds.
For the actual pairs the remaining check is the definition of \(F\) in the construction of C2871, outside the assigned passages, or a direct lower bound on the translated volumes.
Disjointness for the original columns already gives the volume ratio for the choice of the identity label in every type.

## Supplement on the comparison map

At 2027-01-01T05:04 UTC the same independent reviewer received the [argument of C2871 v1](../../claims/Yin_C_A2871_v1.md#argument) after recording the [initial finding](#finding).
I checked the construction solely for its use in [the equal-height comparison in C2874 v1](../../claims/Yin_C_A2874_v1.md#what-changes-in-the-equal-height-example).
The earlier mathematical inputs and C2874 v1 are unchanged.

In [the construction of \(F_0\)](../../claims/Yin_C_A2871_v1.md#expansion-before-and-after-the-convolution), different input types have separate output coordinates.
Column \(j\) has squared norm \(n_j^2+(K_j-n_j^2)=K_j\), with at least one unit entry and absolute sum at most \(K\).
The matrix acts separately at each group site.
The [padding and common word](../../claims/Yin_C_A2871_v1.md#matching-the-arrays) give \(F=F_0\oplus I_{k-h}\) before applying the word, so on the full regular space
\[
 I\le F^*F=\bigl(\operatorname{diag}(K_j)\oplus I_{k-h}\bigr)\otimes I_{\ell^2(J)}
 \le K^2 I.
\]
This inequality persists under direct copies.
Since \(D_E^*D_E=I\), compression gives \(v(F^{\oplus d}D_E)\ge1\) even if translated column supports overlap.
For balanced \(E\), (8) and (9) in C2874 therefore imply
\[
 \Delta_1(H,Q,E)-\Delta_1(F,Q,E)
 \ge -\ell_H(Q)-\log K
 \ge -\Delta'(0)-2\log K.
\]
Here the derivative identity uses disjointness only for the original cleared arrays, and the upper operator bound gives \(\ell_F(Q)\le\log K\).
This verifies the remaining implication for the actual pairs uniformly over the stated choices of translates.
Together the two findings support C2874 v1 within the specified dependency and source scope.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |
| [Supplement](#supplement-on-the-comparison-map) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2874 v1 statement](../../claims/Yin_C_A2874_v1.md#statement) | All assertions examined, with the comparison for arbitrary balanced translates conditional on the indicated property of F. |
| [Finding](#finding) | [C2874 v1 argument](../../claims/Yin_C_A2874_v1.md#argument) | Exterior norms, trace inequalities, transfers, source applications, tree logarithm and uniform limits checked. The comparison map requires the additional verification above. |
| [Supplement](#supplement-on-the-comparison-map) | [C2874 v1 statement](../../claims/Yin_C_A2874_v1.md#statement) | Uniform divergence of the copied price differences for the actual C2871 pairs over all balanced choices. |
| [Supplement](#supplement-on-the-comparison-map) | [C2874 v1 argument](../../claims/Yin_C_A2874_v1.md#argument) | Hilbert space lower bound, translated volumes and the resulting estimate in the equal-height example. |
| [Supplement](#supplement-on-the-comparison-map) | [C2871 v1 argument](../../claims/Yin_C_A2871_v1.md#argument) | Definition of the comparison map, padding, common word and slope identity as used in C2874 v1. |
