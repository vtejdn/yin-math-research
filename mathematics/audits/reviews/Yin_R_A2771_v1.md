---
author: Yin
---

# Review of the inverse column and interval estimates in C2785 v1

## Finding

At 2026-12-31T17:56 UTC an isolated agent independent of proof development checked the full statement and argument of C2785 v1 for Yin.
The initial inputs were the mathematical text and the passages bound below, without earlier findings, development discussion or author defenses.
I find the two estimates and the stated consequences valid on the supplied inputs.
I checked the uses of C2782 and C1311 at their stated scopes, taking their results as inputs without reviewing their proofs.
C2517 supplies the interval convention only.
The comparison with the A0006 v2 contract gives no decision on determinant class or uniform lower bounds.

### Column estimates

The blocks of \(AM\) retain the subgroup order, the number of occupied pairs is at most the product of the two term counts, and \(B^2\) is admissible in C2782.
This fixes a single \(A_0\) and list of tests for both estimates.
If there are no variables, the trial is zero and zero tests suffice.
Since \(M(1-q_{AM})\) has range in \(\ker A\), the identity \(q_AM=q_AMq_{AM}\) holds even for singular \(A\).
Thus only the projected input of C2782 is needed in the decomposition of \(x=q_Ax\).
For a bounded left factor the shift in logarithmic height costs at most the output row count times \(\log B\).
For a sum, splitting the threshold in half costs at most the output row count times \(\log 2\) on the initial interval.
These bounds follow by restricting to the low spectral spaces and using the sum trace for codimensions.
Applying them also to \(AMZ=Ax-A(x-MZ)\) gives (1) with no factor of \(q\).

At fixed width, convergence in measure implies convergence of upper counts at continuity points by the two tail comparisons with the difference.
Integrating these counts on a finite height interval gives continuity of \(J_T\).
For \(D_s\) the corresponding formula is \(\int_0^1 2r N_V(rs)\,dr\).
The output row count bounds the tails under both integrals, giving bounds of \(T\) times that count for \(J_T\) and the count itself for \(D_s\).
Consequently one can take the closure before estimating the actual error, and take \(T\) to infinity at each fixed trial before infimizing.
No commutation of an infimum with a limit is needed.

Under the extra index assumption one can also see the absorption directly by applying C2782 (3) with the sole block \(A_0\) over \(K\) and trial \(A_0^\dagger\).
The projected trial is unchanged and the output is a projection, giving \(J_T(A_0^\dagger)\le C\log B\) by the size and coefficient bounds.
For \(x=A^\dagger\) or \(A^\dagger e_k\), \(Ax\) is a contraction.
The lower estimate for the infimum in (2) is uniform in the allowed overgroups and data, with each multiplier charged its own \(\log B\).
The reverse estimate uses \(M=0\).
One parent suffices for two subgroups, and a common last subgroup containing all pairwise intersections gives index one in the intersection condition.
At either normalized smallest failure, C1311 (6) gives \(J_T(A^\dagger)\le C(1+J_T(x))\) for any one column, uniformly for the fixed pattern in the sequence case.
Right multiplication by \(e_k\) cannot increase that cost, by adjunction and equality of the nonzero singular laws.
The coefficient charge of \(A\) is bounded in these setups, and adjunction preserves the complexity pair and turns left multipliers into right multipliers.

### Interval estimates

The range bound and nesting give a nonnegative nonincreasing deficit.
Taking \(E=2A^\dagger\mathbf1_{[2/u,\infty)}(|A^*|)\) at width \(m\) gives norm at most \(u\) and output twice the selected projection.
The point \(2\) belongs to \((1,u]\) even at \(u=2\).
The resulting deficit is bounded by \(b_A(2/u)\), whose integral equals \(J_T(A^\dagger)\) after substitution since atoms affect only a null set of heights.

For any trial of deficit \(a\), the part of the output discarded above \(u\) has rank at most \(a\).
Subtracting \(AE\) from the retained part leaves a matrix of norm at most \((1+\|A\|)u\le Bu\) differing from \(AY\) by that discarded part.
In the formula for \(D_{Bu/t}(AY)\), the count is at most \(m\) for \(r<t\) and at most \(a\) for \(r\ge t\), by restriction to the kernel of the difference.
This gives \(mt^2+(1-t^2)a\) for arbitrary width.
With \(s=Bu/t\) the scale in C2782 (2) acquires the exponent \(2l+2\) of \(1/t\).
The factor \(q_AM\) costs at most another factor \(B\) in scale.
Passing first with \(D_s(AY)\) on the right avoids any continuity assumption on the interval count.
The norm bound on \(q_AE\) then permits increasing the tail threshold by \(u\), absorbed by increasing the exponent of \(B\).

For \(F=q_A(Y+E)\) and \(p=\mathbf1_{[0,w]}(|F|)\), the operator \(\mathbf1_{(1/w,\infty)}(|A|)Fp\) has rank at most \(N_A(1/w)\).
On its kernel inside \(p\), \(AF=A(Y+E)\) has norm at most one.
The resulting codimension estimate leaves precisely \(\operatorname{rk} A-N_A(1/w)=b_A(1/w)\), with the kernel of \(A\) excluded.
The constants and tests are independent of every trial, so the infimum can be taken separately at each \(u\), keeping the subgroup and multiplier data fixed.

With \(h=C\log B+\log 2\) and \(k=2l+3\), the integrated left count controls \(J_T(A^\dagger)\) because
\[
 J_T(A^\dagger)\le nh+k\int_0^T b_A(e^{-h-kv})\,dv .
\]
This also covers \(T<h\).
The error \(me^{-2v}\) has integral at most \(m/2\), the last subgroup contributes exactly \(J_T(A_0^\dagger)\), and the list contributes at most \(C\log B\).
Monotone convergence gives the infinite endpoint of (4), with no choice of measurable minimizers required.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2785 v1 statement](../../claims/Yin_C_A2785_v1.md#statement) | All hypotheses, uniformities, conclusions and endpoint conventions. |
| [Finding](#finding) | [C2785 v1 argument](../../claims/Yin_C_A2785_v1.md#argument) | Entire proof of (1) through (5), including closure, kernel projections, varying trials and adjoints. |
| [Finding](#finding) | [C2782 v1 statement](../../claims/Yin_C_A2782_v1.md#statement) | Ordered blocks, fixed tests, both transfer estimates and the extra index hypothesis. |
| [Finding](#finding) | [C1311 v1 statement](../../claims/Yin_C_A1311_v1.md#statement) | Two minimality setups, normalization and uniformity. |
| [Finding](#finding) | [C1311 v1 (6)](../../claims/Yin_C_A1311_v1.md#deleting-a-row) | Application to the total inverse and any selected column. |
| [Finding](#finding) | [C2517 v2 statement](../../claims/Yin_C_A2517_v2.md#statement) | Comparison of the interval and error conventions only. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Omitted-zero normalization and scope of the two questions only. |
