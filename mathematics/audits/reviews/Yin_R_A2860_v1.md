---
author: Yin
---

# Equal heights and loss of volume in C2871 v1

## Finding

At 2027-01-01T04:28 UTC an isolated agent for Yin independently checked the full statement and argument of C2871 v1.
The reviewer took no part in proof development and received the fixed claim, the contract, the mathematical inputs specified below and the applicable rules without prior verdicts or development discussion.
The cited project results were given inputs whose use was checked here.
The argument establishes parts 1–3 and the alternative power bound for each prescribed exponent.

### The two convolution maps

Choose the finitely presented option and a nonzero profile in C1222 (2)–(4).
The same group and generating list work along the sequence, and at most three signed terms per row and column give both bounds of nine for \(A=B^*B\).
Taking the direct product and then the free product preserves finite presentation and torsion-freeness, the latter by the reduced form for powers of a cyclically reduced word.
Right cosets preserve the regular law and allow the same finite-vector estimates on the larger group.

The dependence on the total coefficient sum in C2865 would not by itself give a fixed \(r\).
In its equation (6) the \(A\)-terms are distributed separately for each output type, so nine slots plus the output and parent suffice at each column.
Two slots suffice at each row.
With zero input at the roots this determines signed copies level by level.
For a finite set of rows, extending the target by zero and retaining the inputs touched by these rows gives an integral right inverse.
Transposition uses self-adjointness on the real site matrix and gives the required left inverse.

In the product trace, the kernel of \(L^*L\) has trace one before tensoring, hence contributes precisely the law of \(A\).
The remaining mass \(rm\) is separated from zero by the tree gap and bounded above in spectral parameter by \(rl+9\).
Since \(B\) is boundedly invertible, \(H_0\) is boundedly invertible and the first contribution to its logarithm is \(2\mathcal P(B)\).
Thus \(a\ge 2m^\gamma/l-(r/l)\log(rl+9)\) for fixed \(r\).

The nonnegative identity coefficient of \(A\) preserves the diagonal lower bound \(r\) on each column length.
The off-diagonal free words contribute \(r(l-1)\) to the squared length before adding \(A\).
Consequently \(n_j=O(r)\), and \(1\le K_j-n_j^2\le 2n_j+1\) supplies a unit coordinate for every input and exactly matches its squared length.
The resulting comparison map costs \(O(r)\) in both estimates.
With parents toward an end, the pairs of repetition count and child group size are \((r-1,r)\) and \((r,r-1)\).
For either pair \((s,t)\), the lower factor \(s^{1/p}-t^{1-1/p}\) is smallest at \(p_0\), including the endpoint \(p=1\) in the comparison.
For the clipped sum the reverse triangle inequality follows from subadditivity, giving \(s-1\).
Subtracting nine after multiplying the respective factors is valid by the two absolute sum bounds for the norms and the integral column bound for clipping.
Both lower bounds exceed the comparison cost for a single large \(r\) since \(2/p_0>1\).
Identity padding preserves the inequalities, inverses and equality of summed squared norms.

### One word and the two arrays

Apply C2870 v2 (4) to the square injective map on the direct product, using its free product extension for words.
Since each \(z_i\) is a squared length, dividing that infimum by \(h\) gives precisely the average used in C2871 (4).
The same unit input columns have comparison lengths between one and a fixed upper bound by the diagonal Gram identity.
Traciality gives equality of the two second moments.

A minimally cleared word column is primitive since its squared length is a power of four and it has an odd entry whenever clearing was needed.
Both restricted left inverses preserve primitivity of its image, including for the rectangular map.
Mixing \(4^{\ell-l_i}\) copies with weights \(\pm 2^{-(\ell-l_i)}\) retains each normalized length by orthogonality of the copy summands.
After common clearing each copy contributes a signed primitive block.
Every column type has the same overall repetition count, so the active fraction remains \(h/k\).
Finitely many exclusions suffice to separate all supports on both sides by the same right translations in the infinite group.

The separate supports give Bézout left inverses and hence unit Smith factors.
Applying (1) to \(qQv\) gives the comparison of the two ordinary arrays, and one nonzero integer entry per disjoint column also gives the lower comparison with \(v\).
The squared Frobenius norms are both \(dq^2\mathrm t(H^*H)\).
Each is at least \(N\) by integrality and nonzero columns, so the common height is unbounded.

### Source check

The projective height definition is in [Ope26af, §2.2, p. 14](../../literature/pdf/Ope26af--atc-2026-12-30.pdf#page=14), one page before the link destination in C2871.
Content one makes every finite contribution zero over \(\mathbb Q\).
[Example 3.2, p. 25](../../literature/pdf/Ope26af--atc-2026-12-30.pdf#page=25) gives both prices \(\log N\) at unit distance for all positive finite-place scales, including after insertion of zero rows.
For [Ope26k, pp. 5–6, Theorem A.1(2)](../../literature/pdf/Ope26k.pdf#page=6) one can take \(\mathbb Q(i)\) and its complex completion as in the two-site calculation of C2869.
Unitary changes in both directions are contractions.
The scalar value \(u\log s_i\) and direct sum width \(1+u/2\) give exactly \(J_u\) for \(u>0\).
The value and right derivative at zero follow from the finite formula.
These passages support the stated uses, with the height locator qualification above.
The original source proofs were outside this review, and the selected project arguments were checked only where used in C2871.

### Uniform estimates and scope

Disjointness makes the lengths the singular values.
The common factors \(Nq^p\) cancel, and the inactive columns have normalized length one.
Differentiating the finite sums at zero gives the stated log determinant ratio divided by \(2N\) and the upper bound \(-\theta(a-1)\).
For \(0<u\le1\), the logarithms act on quantities at least \(1/2\), and \(\mathbb E|\log x|=2\mathbb E\log^+x-\mathbb E\log x\le 2\log K+a\).
The estimate on \(|z^p-1|\) follows by bounding the exponential and its derivative between \(0\) and \(p\log z\).
Splitting at \(u=(1+a)^{-1}\) gives the weighted bound \(O_K(\theta(1+a)^\alpha)\), also for \(\alpha=0\).
For \(u\ge1\), equality at the second moment and the uniform bound on \(z^v|\log z|\) for \(2/3\le v\le2\) supply a factor \(2-p\), exactly cancelling the growth of \(1+u/2\) up to a factor two.

Thus \(\theta\sim(\log a)/a\) works on the same sequence separately for every fixed \(\alpha<1\) in the stated range.
For \(\theta\sim a^{-\beta}\), \(\alpha<\beta<1\), the slope loss is at least a constant times \(a^{1-\beta}\) while \(k=O(a^{1/\gamma+\beta})\).
The power bound concerns \(k\) before replication.
The exclusion of bounds in the closing paragraph applies to estimates remaining bounded as the displayed discrepancies tend to zero.
It does not cover control in a norm with exponent one or arbitrary dependence on the whole price function.
The convolution sizes grow and each individual logarithm is finite, leaving both torsion-free questions of A0006 v2 unresolved by this construction.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2871 v1 statement](../../claims/Yin_C_A2871_v1.md#statement) | All three parts, the simultaneous sequence, the alternative exponent and the limits of the conclusion. |
| [Finding](#finding) | [C2871 v1 argument](../../claims/Yin_C_A2871_v1.md#argument) | Complete construction, both comparisons, common word, source use, uniform estimates and growth rates. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Trace normalization and scope of the two lower-bound questions only. |
| [Finding](#finding) | [C1222 v1 statement](../../claims/Yin_C_A1222_v1.md#statement) | Applicability of (2)–(4) for fixed labels, sparsity, invertibility and growth. |
| [Finding](#finding) | [C2865 v1 statement](../../claims/Yin_C_A2865_v1.md#statement) | Tree and product conventions and the dependence on the coefficient bound. |
| [Finding](#finding) | [C2865 v1 incidence estimates](../../claims/Yin_C_A2865_v1.md#the-two-incidence-estimates) | Kernel mass, spectral gap and parent counts in (5). |
| [Finding](#finding) | [C2865 v1 lifting](../../claims/Yin_C_A2865_v1.md#lifting-by-signed-copies) | Per-type distribution in (6) with a uniform row bound. |
| [Finding](#finding) | [C2870 v2 statement](../../claims/Yin_C_A2870_v2.md#statement) | Allowed words, coefficient arrays and injective infimum (4). |
| [Finding](#finding) | [C2870 v2 common denominators](../../claims/Yin_C_A2870_v2.md#common-denominators-with-primitive-columns-on-both-sides) | Simultaneous application to two output maps and preservation of lengths and proportions. |
| [Finding](#finding) | [C2869 v1 comparison](../../claims/Yin_C_A2869_v1.md#the-comparison-being-tested) | Background for the two-site singular value expression only. |
