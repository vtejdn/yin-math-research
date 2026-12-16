---
author: Yin
---

# Independent review of the diagonal contribution to the exposed determinant

## Finding

At 2026-12-16T03:05 UTC I independently checked the full [candidate of 2026-12-16T03:02 UTC](../../claims/Yin_C_F0518_v1.md#decision-diagonal-candidate) for Yin.
I worked in an isolated Codex context outside proof development, using the candidate, applicable rules, Task contracts and necessary mathematical inputs.
I formed my findings before consulting the reviews of those inputs and received no development discussion, strategy notes or proposer defenses.
The argument proves (3) and (4) simultaneously as stated, and proves eventual invertibility and (5) for the stated strict pencils with their respective scale assumptions.

### Uniform estimates and the initial dimension

For each witness column only the chosen color in \(\mathcal J\) must supply the lower variance bound.
Removing unavailable rows and the input support costs at most \(2/n\) per removed row in that column.
The available exterior edges are independent conditional on the diagonals.
All other colors can remain in the symmetrized sum since their conditional signs add variance and the fourth moment bound applies to the whole sum.
The two-sample count already allows all \(2g|F|\) real variables, including arbitrary coefficients on the other colors.
The clipped tests in each triangle hold over all scalar inputs before multiplying by the bounded channel coefficients.
The small-\(p_l\) Frobenius bound also precedes that multiplication.
Thus the summable exceptional probabilities apply simultaneously to the compact family, including the adjoints, under any coupling across sizes.

The Gaussian squared norm at each of the first \(l\) sites has second moment at most twice the square of its mean.
For \(u_l>0\) this gives a fixed positive chance of reaching \(u_l^2/4\), hence a fixed chance of a positive fraction of successes by the bound \(l\) on their count.
The mean residual square plus tail mass is at most \(f(h)\), so the additional upper test costs arbitrarily little probability by enlarging its constant.
The two stacked maps in (1) have uniform positive minimum singular values by compactness.
Their margins affect the output threshold, while the fraction surviving the coordinate choice depends only on \(q,g\).
Consequently \(K\) can make \(n e^{-c_* d_n}\le1\) using just \(q,g,\eta\).
The leakage and residual alternatives give lower factors \(p_l^{64}\) and \(p_l\), respectively, both sufficient for (6).
At \(u_l=0\) the bound is automatic.

For \(d<2q\), \(p_1\ge1/n\) makes \(u_1^2\le Cn^{65}f(1)\), even when the support consists of one site.
For \(d\ge2q\) the starting index lies between \(d/(4q)\) and \(m\) and accounts for at most half the squared mass.
In each doubling, \(f(l)-f(h)\le l u_l^2\) and \(p_l\ge l/n\).
This gives a total logarithmic cost \(O(\log^2(eqn/d))\).
Zero extension gives \(f(m)=d\sigma^2\) exactly, so division by \(d\) and taking the square root give (3).
Applying this to \(M^*\) controls \(R_T^*\).
All choices of the singular subspaces and sites follow the common tests.
Both ranks imply \(B_T>0\) by the deterministic kernel identity, also for singular \(H\), and \(T=\varnothing\) gives \(B_T=1\).

### Volumes and diagonal terms

The normalized sum of the negative logs on either side is bounded by \(C\int_0^{t/n}\log^2(eq/x)\,dx\), which vanishes for \(t=o(n)\).
The zero-diagonal inputs meet the sample power estimate at exponent \(1/2\) by (L-off).
Bounded tensor coefficients, the drift and the fixed sum preserve a uniform normalized power bound.
Thus the largest \(t\) terms of \(\log(1+s_i)\) sum to \(o(n)\) by truncation, including after any row or column restriction.
In the lower bound of (9) we have \(\log(c_T/\prod_i\max(1,s_i(C_T)^2))=-2\sum_i\log^-s_i(C_T)\).
The remaining extra log factors are bounded by twice the corresponding sums for \(U,V\).
Together with the row upper bound this gives \(2\log B_T=\log r_T+o(n)=2J(R_T)+o(n)\), without bounding positive column logs.

Padding by zero preserves the regularized logarithm at one.
The reversible rank-one estimate applied successively to the singular decomposition of the removed matrix bounds the change even for a singular padded matrix.
The total error in switching between \(f\) and \(J\) on the two rectangles is \(O(t)\).
After removing the full restricted zero-diagonal part and the drift, the remaining blocks are precisely the \(A_i\) on \(T\).
For each fixed threshold \(\delta>0\) the expected number of sites above it in any color is \(o(n)\) by (D-trunc), and independent bounded concentration gives the same bound almost surely.
A countable sequence of thresholds tending to zero suffices.
Outside \(T\), all blocks are uniformly bounded and small enough diagonals make \(J\) vanish, giving (4) even for sample-dependent sites.

### Field ranks and the scalar offset

Over the field, (1) means rank \(q\) for both the vertical and horizontal concatenations of the selected coefficients.
The second test uses the transpose over the field and is equivalent to the adjoint kernel condition at complex evaluations.
Nonzero minors preserve these ranks on every sheet off finitely many base values.
Strict expansion gives both tests for the full active set by duality, with activity alone sufficient for \(q=1\).
The ordinary choice of \(T\) is independent of the level, contains the large diagonals and has size \(o(n)\) almost surely.
One regular compact disk with both ranks gives the required field ranks for the exposed rectangles.
The rank equivalence for the full matrix uses the direction tests in any active color, independently of the witness choice, with no growth bound on \(a_n\).
The comparison with \(B_T\) uses \(a_n=o(n/\log n)\) and the normalization \(1/n\), giving \(q l\).

Each nonzero element of the product span vanishes at only finitely many regular points by the field norm.
Successively reducing the common evaluation kernel therefore yields a finite separating set.
The exterior norm maximized over orders is the product of the singular values above one, including the empty product when needed.
The corresponding vector of minors is nonzero and lies in a fixed finite-dimensional space.
With a common denominator and degree bound the coefficient norm and the evaluation norm on that space differ by fixed multiplicative factors.
The exponential area estimate therefore bounds the local \(L^v\) error per site uniformly in the diagonal values, with the maximum over sheets.
The triangle inequality costs \(O_{D,v}(|T|)\) on each disk \(D\), while the omitted evaluation terms are \(o(n)\) by the same threshold argument.

On a countable compact exhaustion, (4) now gives convergence of \((\log B_T-\sum_i\Phi((W_{j,ii})_j))/n\) to zero in area measure.
The vector defining \(B_T\) uses minors of order at most \(2t\) in fixed generators and is nonzero over the field eventually.
The same area bound gives local \(L^v\) errors \(O_{D,v}((1+t)/n)\) about a single scalar, uniformly in the number of minors.
Comparison in measure on one disk of positive area forces this scalar to differ from the normalized sum of \(\Phi\) by \(o(1)\), even if either sequence is unbounded.
This proves the replacement on every disk in every stated norm.
For numerical data the single evaluation gives the offset directly from (4).

### Sources and limits

I checked the uses of the earlier results against the findings on [column estimates](Yin_R_F0403_v2.md#finding), [duality](Yin_R_F0428_v1.md#finding), [ordinary sites](Yin_R_F0506_v1.md#finding), [direction tests](Yin_R_F0519_v1.md#finding) and [exposed minors](Yin_R_F0520_v1.md#finding).
I also checked the relevant coverage of [positive logarithms](Yin_R_F0513_v1.md#finding), [rank-one variation](Yin_R_F0512_v1.md#finding) and [algebraic norms](Yin_R_F0510_v1.md#finding), including the recorded use of Meckes, Theorem 2.1, p. 7 for complex rectangular singular bases.
I found no unresolved source issue in the new reasoning.
I accepted these established inputs at the indicated scopes without repeating their entire proof chains or the external source audits.
The proof does not imply vanishing of the offset, and the full determinant application retains both the column and directional hypotheses.
This finding does not certify completion of either Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Rectangular estimates](../../claims/Yin_C_F0518_v1.md#statement) | All hypotheses, uniformity over tuples and sets, (3), positivity and (4). |
| [Finding](#finding) | [Full determinant](../../claims/Yin_C_F0518_v1.md#strict) | Strict numerical and algebraic cases, activity, scales, separating set and all modes in (5). |
| [Finding](#finding) | [Propagation](../../claims/Yin_C_F0518_v1.md#propagation) | Complete proof starting with simultaneous tests, (6), both initial dimensions and both orientations. |
| [Finding](#finding) | [Volumes](../../claims/Yin_C_F0518_v1.md#diagonal) | Cancellation, positive tails, regularized variation and diagonal truncation. |
| [Finding](#finding) | [Finite evaluations](../../claims/Yin_C_F0518_v1.md#sheets) | Field ranks, norm equivalence, summation, scalar identification and all finite local powers. |
| [Finding](#finding) | [Array model](../../tasks/Yin_T_F0013_v2.md#input-model) | Normalization, independence, Lindeberg and diagonal assumptions and arbitrary coupling. |
| [Finding](#finding) | [Numerical application](../../tasks/Yin_T_F0013_v2.md#strengthened-conclusions) | Normalized numerical log determinant in this restricted class. |
| [Finding](#finding) | [Potential application](../../tasks/Yin_T_F0012_v4.md#axis-c-modes) | Almost-sure finite local powers for the strict block after scalar subtraction. |
| [Finding](#finding) | [Column hypothesis](../../claims/Yin_C_F0399_v2.md#statement) | No exceptional columns and witnesses in the selected colors only. |
| [Finding](#finding) | [Row test](../../claims/Yin_C_F0399_v2.md#proof) | Conditional signs, unrestricted additional colors, count and scale down to one. |
| [Finding](#finding) | [Leakage and propagation](../../claims/Yin_C_F0399_v2.md#propagate) | Simultaneous triangle and Frobenius events, Gaussian selection and iteration. |
| [Finding](#finding) | [Triangle estimates](../../claims/Yin_C_F0398_v1.md#spread) | Uniform scalar input tests before multiplying by channel coefficients. |
| [Finding](#finding) | [Exposed determinant](../../claims/Yin_C_F0516_v1.md#statement) | Definition (1), rank equivalence, scale and normalization of (4). |
| [Finding](#finding) | [Kernel calculation](../../claims/Yin_C_F0516_v1.md#exposed) | Deterministic rank criterion without strict expansion. |
| [Finding](#finding) | [Volume bounds](../../claims/Yin_C_F0516_v1.md#volumes) | Two sides of (9) without any diagonal log control. |
| [Finding](#finding) | [Strict tuples and sites](../../claims/Yin_C_F0502_v1.md#statement) | Fixed tuple, regular points, size and information used to choose the sites. |
| [Finding](#finding) | [Joint kernels](../../claims/Yin_C_F0424_v1.md#pairs) | Duality and the single-channel case. |
| [Finding](#finding) | [Direction tests](../../claims/Yin_C_F0515_v1.md#statement) | Active color, normalized entry, mixture and growth scales. |
| [Finding](#finding) | [Positive tails](../../claims/Yin_C_F0509_v1.md#ordinary-limit) | Compact bounds for zero-diagonal inputs and bounded drift. |
| [Finding](#finding) | [Sample powers](../../claims/Yin_C_F0393_v1.md#paths) | Power one half before restriction. |
| [Finding](#finding) | [Variation](../../claims/Yin_C_F0508_v1.md#variation) | Reversible rank-one bound at unit regularization without prescriptions. |
| [Finding](#finding) | [Common denominator](../../claims/Yin_C_F0506_v1.md#product) | Coefficient norm with fixed degree on the product span. |
| [Finding](#finding) | [Area estimate](../../claims/Yin_C_F0506_v1.md#statement) | Uniform bound (1) for the two vectors of minors with different degree bounds. |
