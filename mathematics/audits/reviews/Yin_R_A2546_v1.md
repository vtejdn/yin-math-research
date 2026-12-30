---
author: Yin
---

# Independent review of the finite root blocks and simultaneous denominator endpoints

## Finding

At 2026-12-30T15:46 UTC an isolated agent for Yin independently checked the entire statement and argument of C2567 v1 in the revision of 2026-12-30T15:43 UTC.
The reviewer had no role in developing the proof and received the fixed mathematics, the A0006 v2 contract and the direct inputs below, without earlier findings or development discussions.
I find the argument valid, including (1)–(6) and the example.
The equivalences concern individual finiteness and existence of finite uniform bounds over the torsion-free class.
The conditional conclusions neither exhibit a failure of the enlarged bound nor decide the original questions.

### Realization and logarithms

For the centered integral lift, \(\sum u_j^2\ge n|\bar u|\ge 2n\bar u^2\), giving the asserted cost after subtracting \(n\bar u^2\).
Projection away from constants subtracts precisely the Gram of the row sum divided by \(n\).
For a positive high block its trace is its trace norm, so C2549 (2) applies in the torsion-free case, with the zero block immediate.
Conversely the first diagonal entry of the inverse root Gram is \(1-1/n_i\), giving the complement \(S\) from \(R\).
The roots have diagonal two, determinant \(n_i\) per component and zero trace excess.
Adding twice a signed root contributes eight per high coordinate, with nonnegative cross terms totaling at most \(4\|T\|_{\ell^1}\).
The empty list gives \(Y\) directly.

The estimate \(T^*T\le2R\) gives the equivariant extension on the dense range of \(R^{1/2}\).
The reverse inertia comparison loses at most the dimension of the spectral range of the congruence factor in \([0,\epsilon]\), which tends to zero by injectivity.
This justifies both sign counts and nullities without a bounded inverse.
Polar decomposition matches the nonzero spectral measures of the two products involving \(V\), and the extra units contribute zero logarithm.
The bounded product and shear formulas in FK52 and HS07 give (1) after multiplying normalized logarithms by their matrix orders.
All factors whose ordinary logarithms are identified with omitted-zero logarithms are injective, and no infinite term is subtracted.
For \(Y\ge0\), \(T^*T\le R\) gives \(B\ge I\), while \(S\le R\) gives the other half of (2).
For fixed data the bound \(\|Y_-\|\le\|T\|^2/n_m\) gives finite branching whenever an absorption is needed.
Clearing a fixed denominator by scaling \(S\) by \(q^2\) costs exactly \(2h\log q\) by injectivity.

### Counts and the example

The nullity comparison for \(Y_j\) gives \(r_j=\operatorname{rank} C_j\).
The spectral measures of \(C_j\) and \(I-U_j^*U_j\) can differ only at one.
The latter operator and \(Y_j\) have equal rank, so comparison of decreasing singular values on this common rank gives the stated loss \(h\log M\) under congruence.
Above \(x>1\) the negative spectrum of \(E_jC_jE_j\) contributes nothing to the lower count since this compression is at least \(-I\).
For the upper count, on the indicated subspace of codimension \(r_j\) the quadratic form is bounded by
\((\|v\|+\sqrt{n_{j+1}}\|w\|)^2\le2x(\|v\|^2+\|w\|^2)\).
Integration loses at most \(\log 2+\log^+(1/s)\) per positive singular value \(s\) in the lower estimate and \(m\log2\) in the upper one.
Tied denominators give empty intervals.
Inertia identifies the mass below one with \(\beta\), and every negative spectral value of \(Y\) has modulus at most \(M/n_m\).
These give the cutoff loss in (3), including when a negative logarithmic integral diverges.

The cyclically reduced relation forbids a continuation after each possible preceding letter.
The resulting growth bound permits the square-summable radial test with quotient strictly above six.
Below length \(l\) the two height ranges for the copies of \(b\) are disjoint, giving the tree moments through \(2s<l\).
The oriented tree estimate assigns \(9/3+3=6\) to each vertex.
For each fixed cancellation length both reduced input splits are unique, giving the claimed Cauchy–Schwarz bound and hence the ball factor \((r+1)^{3/2}\).
Its \(s\)-th root tends to one.
Here \(B=(1+nY)(1+Y)^{-1}\) and \(0<1-n\epsilon_l\le\epsilon_l\), which verifies the small gap at trace excess five.
For fixed \(l,n\) the finite image groups preserve every fixed word test eventually.
The normalized mass at zero tends to zero by the limiting gap, so truncation preserves the lower bound from integral minors in the limit.
Thus this example retains \(F\ge0\).
The estimates attributed to Kes59 and Haa79 are proved locally at the scope used.
The attribution locators and original papers were outside this review, as was any new audit of the sources underlying the supplied mathematical inputs.

### Uniform bounds and endpoints

The integral block with opposite off-diagonal signs has complement \(S\).
It suffices for individual finiteness in one direction, and the empty list includes every injective integral Gram for the class-wide converse of C461.
C1114 excludes failure of complex strong Atiyah under the original uniform bound since its conditional tail has divergent logarithmic integral.
The same exclusion follows from finiteness on all injective squares.
Thus C2541's selection of a full-rank square by columns and rows preserves the mass of positive singular values while decreasing their upper counts.
This gives the required lower bound for arbitrary inputs, including rank zero separately.
By the upper estimate in (3), a uniform lower bound on \(F\) forces the upper bound on \(L_p-A\) for each fixed \(p>0\).
Conversely the original bound gives \(\ell(Y_j)\le h\log M+f(h,M)\) even at nontrivial kernels, so one such bound on \(L_p-A\) suffices by the lower estimate.

With all denominators tending to infinity, \(r_1=0\) gives the small off-diagonal norms by positivity of \(B\).
Multiplication by \(W\) in \(H_i\) preserves rank on the right by density of its range and on the left by injectivity.
Thus any nonzero \(C_{1i}\) has rank one by integrality of the rank of \(H_i\).
The logarithm comparison would then bound its norm away from zero uniformly.
Deleting the resulting identity summand preserves \(F\) and keeps coefficient sums bounded.
Once \(r_1=1\), nested compression gives \(A\ge\log n_1\).
The lower count and bounded \(\mathcal P(R)\) give \(\ell(B)-A\to\infty\), while \(\beta\log n_m\le2h\log M+f(h,M)\) limits the loss at the cutoff in (4) to \((1-\theta)A\).

Minimality in the number of rows ranges over all fixed finite coefficient bounds, so it survives both fixed-denominator absorption and replacement of any one denominator by one.
For (5) the current admissible \(n_i\ge2\) already gives \(t_i^*t_i\le2R_i\).
The same bounded operator \(u\) therefore works throughout the real interval.
The finite value at one exceeds the current value for \(F<-K\), so concavity makes the value at the last admissible integer no larger than the current one.
Increasing other denominators decreases \(S\), preserving every previous exclusion even if it arose from a kernel.
At the final tuple, for \(\alpha_i>0\) one has \(\beta\log\alpha_i\le F-F(1)\le F+K<0\).
Using \(\beta\le H/\log n_m\) and \(q_i-n_i=(n_i-1)\alpha_i/(1-\alpha_i)\) proves (6) simultaneously, with zero error when \(\alpha_i=0\).
If \(q_i=n_i+1\), nonadmissibility there would force a kernel of dimension at least one by integral rank after clearing denominators.
The strict negative form of \(Y\) on this kernel contradicts \(\beta\to0\).
Minimality also excludes deletion along any subsequence of these final tuples, so (4) still holds.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2567_v1.md#statement) | All hypotheses, quantifiers, conclusions and conditional restrictions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2567_v1.md#argument) | Entire proof, including the free group example, (1)–(6) and the direct applications below. |
| [Finding](#finding) | [Contract](../../tasks/Yin_T_A0006_v2.md#contract) | Comparison with the two torsion-free questions and their trace convention only. |
| [Finding](#finding) | [C2549](../../claims/Yin_C_A2549_v1.md#statement) | Application of (2) to a positive integral high block. |
| [Finding](#finding) | [C461](../../claims/Yin_C_A0461_v1.md#statement) | Class-wide implication from individual finiteness on injective integral Grams. |
| [Finding](#finding) | [C2541](../../claims/Yin_C_A2541_v1.md#consequences-for-the-original-questions) | Final rank selection and comparison of positive singular measures. |
| [Finding](#finding) | [C1114](../../claims/Yin_C_A1114_v1.md#statement) | Conditional torsion-free example and the resulting integrality implication. |
| [Finding](#finding) | [FK52](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Products in finite tracial algebras including zero determinant. |
| [Finding](#finding) | [HS07](../literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Bounded triangular factors, shears and trace weights. |
