---
author: Yin
---

# Independent review of the logarithmic limit for products of free pivots

## Finding

At 2026-12-27T04:37 UTC I found the full statement and argument of [C2021 v1](../../claims/Yin_C_A2021_v1.md#decision-initial) correct, including the two doubling inequalities, the restricted maximum radius and the equivalence at fixed lengths.
I reviewed this version in a separate agent context for Yin and took no part in developing the proof.
I used the fixed argument, the relevant [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) and the mathematics of the six direct inputs.
I formed my findings before checking the selected decisions and review coverage of those inputs, without access to the development discussion, an author defense or a prior verdict on C2021.
This review covers the applications of the cited results and the new deductions here.
It leaves the two torsion-free lower bounds open.

### The three limits

The normalized spectral law is unchanged on passing to \(N\) copies, and the support in summed trace becomes \(Nr=Mp\).
For \(j<\lfloor Mp\rfloor\) the eliminated trace is strictly below \(p\) and the surviving interval has full mass \(1/M\).
Thus C1693–C1695 give the bounded leading inverses, freeness and full scalar support even when the last retained interval ends at \(p\).
Minimizing over the eliminated variables bounds each pivot above by the corresponding diagonal contraction.
For rational group-ring input and dyadic size the leading matrices are again over the rational group ring, so the asserted inverses suffice.
When the list is empty all three measurements are one, which also settles \(H=0\).

For \(H\ne0\), differentiating the regularized dimension in \(\log x\) gives \(-\tau_m(R(1-R))\), strictly negative at every positive \(x\).
Its absolute value is at most \(u(1-u)\) by the variance inequality.
This gives the sign of \(f'\), while \(f(0)=-\log\tau_m(H)\ge0\).
Inverting the series for a nonzero positive pivot under the faithful trace gives
\[
   x_B(u)^{-1}=u/m_1+m_2u^2/m_1^3+O(u^3).
\]
Substituting in \((1-u)/(ux_B(u))\) gives the coefficient \(m_2/m_1^2-1\) in its logarithm.
The change of parameter \((j+v)/M\) then yields both equations in (2), including \(j=0\).
For a positive spectral value \(t\), the probability that \(\log t\) plus the logistic variable exceeds \(\log x\) is \(t/(t+x)\).
The resulting measure has mass \(p\), and the integrable noise has mean zero.
Its positive part bounds the positive part of the sum since \(t\le1\), so the rearranged integral is \(-L/m\) even at infinite loss.
Integrating \(\log((1-u)/u)\) gives \(h(p)\), including \(p=1\).

Successive trace factorization gives (4), using cyclicity for the squared norm to isolate a squared pivot from the algebra of the remaining pivots.
The strictly positive trace of the product bounds both norms below.
The negative logarithm of that trace divided by \(N\) is \(m\) times the left sum of mesh \(1/M\) over the complete intervals.
Doubling cannot decrease this sum since the midpoint value dominates the left value and any extra term is nonnegative.
Every compact prefix gives its integral in the limit, and monotone convergence gives the full lower bound on the limit inferior.

In the doubled size the traces of the eliminated block and the next pair are \(j/M\) and \(1/M\).
C1694 gives the same transform and support as for the old pivot, hence the same law by equality of the inverse regularized dimensions.
With diagonal entries \(A_0,D_0\) and upper right entry \(B_0\), the paired second moment is
\[
       \tfrac12\big(\tau A_0^2+\tau D_0^2+2\tau B_0^*B_0\big).
\]
The next elimination is legitimate since \(2j+1<2Mp\).
The new second pivot \(X\) satisfies \(0\le X\le D_0\), and \(\tau(D_0^2-X^2)=\tau((D_0-X)(D_0+X))\ge0\).
The arithmetic mean bound on \(\|A_0\|_2\|X\|_2\) now gives the claimed comparison with the old second moment.
There is at most one extra contraction in the doubled product.

For (5), on the complement of the words starting in factor \(i\), the centered part of \(a_i\) adds a first letter in that factor, orthogonally to the scalar part.
The tensor norm therefore gives the multiplier \(\|a_i\|_2\), and applying this to \(a_i^*\) bounds \((1-E_i)a_i\).
In the summand with output \(E_i a_i\), the possible first indices just before applying \(a_k\) for \(k<i\) lie in \(\{k+1,\ldots,i\}\).
Thus the left multipliers contribute exactly their trace square norms on that range.
The factors on the right contribute at most their trace square norms, and \(\|E_i a_i\|\le\|a_i\|\).
The term with no retained projection is bounded by the product of all trace square norms, giving (5) by addition.
The faithful trace representation computes the operator norm.
On the prefix of length \(d=\lfloor Mv\rfloor\), the logarithmic correction from (2) is at most \(d\sup_{[0,v]}f'/(2M)\), and each ratio of operator norm to trace square norm is at most \(e^{f(v)}\).
Both errors in (6) divided by \(N\) vanish for fixed \(v<p\).
The tail is contractive, so taking \(v\uparrow p\) proves (1) by the trace bound, also for divergence and along dyadic \(N\).
For a family the limit inferior of its suprema dominates the limit for each member, while every supremum is bounded by the supremum of the corrected losses.

### Integral inputs and the radius

In summed trace each nonzero singular value contributes \(2\log D-2\log t\) to \(L\) per unit mass, and the identity padding contributes zero.
Both \(2r_0\log D\) and \(mh(p)\) are bounded at fixed size and \(D\).
Thus (1) gives both directions of the exponential tests with the stated dependence of the constant.
The restriction to injectives uses the class-wide transfer in C2014, which allows the size and coefficient bound to change in a controlled way.

For the radius test at dyadic \(N\) the repeated padded Gram matrix has norm at most one and denominator dividing \(D^2\).
Since \(MW\) is integral, \((MD)^2\) clears the changed matrix, and the common factor cancels from each block equation.
This verifies the scaling directly even if the total coefficient sum of the repeated input exceeds \(D\).
The elimination in C2014 makes the coefficient norms comparable to \(\|Y^n x\|_2\) with constants independent of the series degree \(n\) for this fixed block.
Here \(x\) is the nonzero first coordinate in \(R_\Gamma\cap L^2(M_\Gamma)\).
C2018 bounds these norms below by a positive multiple of \(b^n\), with \(b=\prod_j\|s_{N,j}\|_2=\|P_N\|_2\), and \(x=I\) attains this rate.
The root test gives maximum radius \(1/b\).
The free product with \(\mathbb F_2\) has infinite nonidentity conjugacy classes, including when \(G\) is trivial.
In an uncountable group each finite regular expression and the input labels lie over a countable subgroup.
The coset decomposition preserves the trace, support inverses and coefficient norms there, so the same bound applies to each allowed \(x\).

### The rank threshold

For convergent markings the repeated padded Gram matrix evaluated at the limit has summed rank \(r'=M-N\dim\ker A\).
The injective approximants have rank \(M\) throughout.
Moments converge also after the fixed free change of basis since reduction in the free product uses finitely many word tests for each moment.
If \(r'>M-1\), choose a positive continuity threshold with normalized mass above it greater than \((M-1)/M\) by a strict margin.
Weak convergence retains half this margin eventually, so C1694 (4) gives one positive lower bound for all nonempty proper leading blocks at the limit and eventually along the sequence.
Polynomial approximation of their inverses gives convergence of the pivot second moments.
The final support has trace \(r'-(M-1)>0\), hence their product stays positive in the limit.

If \(0<r'\le M-1\), elimination through the leading square of size \(\lceil r'\rceil\) gives rank \(r'\) even at equality with an integer.
The corresponding columns of \(J^{1/2}\) thus have closed span equal to the full closed image by inclusion and faithfulness of the finite trace.
For \(r'=0\) this equality also holds.
Writing \(c_j\) for the columns of \(J^{1/2}\), the trial value in (8) is \(\|c_M\delta_e+\sum_{j<M}c_j z_j\delta_e\|^2\).
Finite support approximation gives arbitrarily small trial values, each involving only finitely many words and hence converging along the markings.
Minimization on the approximants bounds the last pivot trace by every such trial, so its second moment tends to zero by contractivity.
This proves (7) at the threshold as well, including \(M=1\).

At fixed size and coefficient bound the finite templates and compactness argument apply to any sequence tending to zero in the proposed norm test.
Torsion-freeness passes to the limit by testing each implication \(w^n=e\Rightarrow w=e\) for \(n>0\).
Rank continuity would give zero limiting nullity, contradicting (7).
Conversely C449 transfers a complex jump to a fixed integral template on products still in the torsion-free class.
Weak convergence makes the rank lower semicontinuous, so a subsequence has limiting rank \(r_1\) strictly above the evaluation rank \(r_0\).
For \(s(r_1-r_0)>2\), \(j=\lceil sr_0+1\rceil\) satisfies \(sr_0+1\le j<sr_1\).
The dyadic zero padding leaves the ranks unchanged, and the fixed free compression to \(j\) coordinates is eventually invertible by the strict inequality.
Its limit has rank at most \(sr_0\).
Clearing one fixed denominator yields square integral inputs with bounded coefficient sum on convergent torsion-free markings.
The new nullity is at least one, so (7) contradicts the bound already at \(N=1\).
This argument supplies no common exponential rate as \(N\) varies.

The selected decisions for the six inputs are proved and the independent bindings in [R1653](Yin_R_A1653_v1.md#review-bindings), [R1654](Yin_R_A1654_v1.md#review-bindings), [R1655](Yin_R_A1655_v1.md#review-bindings), [R1981](Yin_R_A1981_v1.md#review-bindings), [R1985](Yin_R_A1985_v1.md#review-bindings) and [R391](Yin_R_A0391_v1.md#review-bindings) cover the versions and uses below.
I relied on that coverage for the underlying results without auditing their transitive dependencies anew.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2021 v1 statement](../../claims/Yin_C_A2021_v1.md#statement) | All measurements, rank correction, refinement, suprema and limits, integral tests, restricted maximum radius and fixed-length equivalences. |
| [Finding](#finding) | [C2021 v1 argument](../../claims/Yin_C_A2021_v1.md#argument) | Entire proof through (8), including the operator bound, scaling, both rank regimes and amplification of a jump. |
| [Finding](#finding) | [C1693 v1](../../claims/Yin_C_A1693_v1.md#decision-reviewed-free-basis) | Normalized freeness from coordinate projections, scalar freeness and denominators of the fixed dyadic basis. |
| [Finding](#finding) | [C1694 v1](../../claims/Yin_C_A1694_v1.md#decision-reviewed-schur-interval) | Real transform, equality of laws for matching intervals, two-coordinate Schur complement and uniform lower bound (4). |
| [Finding](#finding) | [C1695 v1](../../claims/Yin_C_A1695_v1.md#decision-reviewed-logarithmic-pivots) | Scalar pivot laws and supports, leading inverses, freeness, rationality and logistic rearrangement with infinite loss allowed. |
| [Finding](#finding) | [C2014 v1](../../claims/Yin_C_A2014_v1.md#decision-reviewed-repeated-blocks) | Integral equations (3)–(5), elimination and coefficient bounds at the repeated scaling, and transfer from injectives across the torsion-free class. |
| [Finding](#finding) | [C2018 v1](../../claims/Yin_C_A2018_v1.md#decision-reviewed-orbit-growth) | Lower growth bound (1) and attainment for the first coordinate in the square-integrable part of the regular closure. |
| [Finding](#finding) | [C449 v1](../../claims/Yin_C_A0449_v1.md#decision-reviewed-products-with-the-limit) | Transfer of a complex nullity jump to an integral matrix on separately marked products in (1). |
| [Finding](#finding) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) | Summed omitted-zero logarithm and the individual and uniform torsion-free quantifiers used for the equivalences only. |
