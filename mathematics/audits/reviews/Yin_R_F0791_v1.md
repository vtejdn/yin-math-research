---
author: Yin
---

# Independent review of unit completion on common rows

## Finding

At 2026-12-27T16:52 UTC a separate agent for Yin independently checked the full statement and argument of [F0787 v1](../../claims/Yin_C_F0787_v1.md#statement) as submitted in the [candidate decision](../../claims/Yin_C_F0787_v1.md#decision-unit-completion-candidate).
The reviewer took no part in development and received the fixed candidate, its indicated dependency and Task scope, and the applicable rules without prior findings or development discussion.

**Verdict.** Both deterministic assertions hold with the stated order of choices.
I found no mathematical gap requiring repair.
The fitted profile and level assertions hold under the conventions and hypotheses detailed below.
The cited deterministic extension supplies the only substantive proof input, and I checked its proof directly.
The remaining arguments use elementary linear algebra, compactness and probability, with no unresolved source dependence identified.
Axis B supplies the motivation only.
This review establishes no singular value estimate or convergence statement for the Task.

### The common domain and the first assertion

For the extension in [F0757 v1](../../claims/Yin_C_F0757_v1.md#profiles), replacing one member of a basis by a vector in its span multiplies the volume by the modulus of the corresponding coordinate.
Thus the half-supremum choice bounds every coordinate by two even when the truncated family spans a proper subspace.
The union of basis exceptions costs at most the dimension times the allowance.
A subsequence with a fixed union exists on the finite site set, and every admissible profile is eventually in the truncations.
Scaling and a decreasing positive bound give the same exceptional set at every threshold including zero.

The product space has dimension at most \(D=1+d+d^2\).
Its extension loses at most \(2D\epsilon M\) sites before any list is given.
The squared difference in (3) belongs to that space by expansion, and on a good site its modulus is at most \(2|c|+1\).
The cross term is a linear combination of ordinary columns since the unit terms cancel for two witnesses of the same list.
The two failure sets together have size at most \(2\lfloor\epsilon M\rfloor\le\lfloor2\epsilon M\rfloor\).
Both estimates therefore hold throughout this one domain.

For \(|c|\ge1\) division by \(|f_i|+|c|\) bounds the radial error, and for \(|c|<1\) the squared bound controls \(|f_i|\) directly.
Suppose \(|c'|\le K|c|\) for every witness in the family.
If \(|c|\) is bounded, all residuals are bounded for any unit choice.
For large \(|c|\) the cross estimate bounds \(|f'_i-c'f_i/c|\) by \(C_0(1+K)\), and a phase error of order \(1/|c|\) costs only a bounded additional amount.
The truncated family contains zero and is closed in a compact ball.
Maximization and passage to one subsequence in the finite product of circles work for all witnesses by eventual inclusion, with no countability restriction.
The separate extension for the list keeps the original units wherever it applies in \(I_*\), so at most \(r\lfloor\epsilon M\rfloor\) units there change.
The same units survive scaling and the limit at zero.

The column \(\bar h\) tests the fit directly.
With only \(h\) present the stated conjugation uses \(\bar q_i c+f_i\), equivalent in modulus to \(c+q_i f_i\), also after completion.
For level dependence, a multiplier with modulus in \([a,b]\), \(a>0\), costs a factor \(b/a\) in the extension on the prescribed common space.
Clearing a local inverse by the squared determinant modulus is subject to those bounds and the fixed dimension hypothesis for the cleared profiles.
A bound on inverse norms alone would not ensure both conditions.
Only the domain is asserted to be common across levels.

### The blocks and the second assertion

On each \(I_k\), extension at zero for annihilators gives membership in the span of every successful \(B_k\).
Extending its coordinate functionals then gives the coefficient bound \(2rL\).
The set \(I_k\) depends on the list and ordinary rows and is independent of \(B_k,L\).

Condition on all \(s\) draws landing in \(I_k\).
For any fixed positions of a possible basis, first reveal just those draws.
If their unit coefficient set misses over \(\epsilon_1 M/2\) rows there, each remaining draw avoids the missed set with probability at most \(1-\epsilon_1/2\).
A maximum-volume basis covers every draw by the same replacement identity.
The union over positions thus gives the stated sum even for repeated draws or deficient rank.
Adding the loss outside \(I_k\) still leaves fewer than \(\epsilon_1 M\) exceptions.
Independent blocks give each label success probability at least \(p=(1-r\epsilon_0)^s/2>0\) per trial.
For first success indices \(T_k\), the maximum exceeds \(m\) with probability at most \(n(1-p)^m\), and the sum has expectation at most \(n/p\).
Taking \(m=O(\log(2n))\) and a sum cutoff \(4n/p\) gives simultaneous positive probability without independence across labels.

Write \(A=B_k^0\) with \(j\) independent rows, where \(1\le j\le r\) since the sampled rows have unit first entry.
On the represented sites every witness of (4) has residual at most \(j\), so division by \(r\) gives exactly the preceding estimates with allowance \(\epsilon_1 M\).
In the kernel case the first column of \(A\) lies in the span of its other columns, which therefore have rank \(j\).
A nonsingular minor gives the prescribed \((1,z)\).
The product \(|Y_i z|^2-1\) vanishes on the represented sites, hence at every \(i_0\in I_*\).
For the resulting unit \(-Y_{i_0}z\) the residual for any other witness equals \(Y_{i_0}(z'-c'z)\), controlled by extension from the represented sites.

Otherwise the first coordinate factors through \(A\).
For a minor right inverse, its first row acts on the unit polydisc with norm the sum of its entry moduli.
A largest entry thus realizes at least \(1/r\) of the supremum, also after rescaling.
In the bounded case one may take \(\widehat q_{i_0 k}=1\).
In the large case \(c\ne0\), and the sign choice yields \(|1+\bar y|\ge1\).
The formula has modulus one and differs from \(x\) by \(\sigma(1-|y|^2)/(1+\bar y)\), of order \(1/|c|\) by the radial bound.

Arbitrary multiples of kernel vectors satisfy (4), forcing the completed row into the span of \(A\).
Testing preimages of coordinate vectors bounds its coefficients there by a dimensional constant.
Substitution of the \(j\) bounds in \(2rL H(B_k)\) proves (2) for the same completion for every admissible cover and scale.
Reciprocal unit rescaling preserves coefficient moduli.
Each selected minor and phase formula has bounded degree on its indicated domain in the entries and conjugates.
The common blocks have at most \(n^{O(\log(2n))}\) choices, and the positive index lists of sum \(O(n)\) have at most exponentially many choices by compositions.
The bounded number of further choices per label preserves that count for fixed \(i_0\).
This description concerns (2) separately from the changed-site bound in (1).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0787_v1.md#statement) | Both assertions with their domain, quantifiers, loss bounds, reciprocal convention and description cost. |
| [Finding](#finding) | [Product estimates](../../claims/Yin_C_F0787_v1.md#argument) | Both estimates, common subsequence, retained units and all thresholds. |
| [Finding](#finding) | [Fitted profile](../../claims/Yin_C_F0787_v1.md#fit) | Both conjugation conventions and the conditional common domain across levels. |
| [Finding](#finding) | [Common blocks](../../claims/Yin_C_F0787_v1.md#blocks) | Cover extension, sampling and simultaneous index bounds. |
| [Finding](#finding) | [Rational formulas](../../claims/Yin_C_F0787_v1.md#code) | Both kernel alternatives, admissible denominators, coefficient transfer, degree and counting. |
| [Finding](#finding) | [Profile extension](../../claims/Yin_C_F0757_v1.md#profiles) | Deterministic extension proof including zero threshold and applicability to both spaces. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Scope of the motivating operator problem only. |
