---
author: Yin
---

# Independent review of the orbit sums and integral minor in C2807

## Finding

At 2026-12-31T20:21 UTC an isolated agent outside proof development reviewed the entire [statement](../../claims/Yin_C_A2807_v1.md#statement) and [argument](../../claims/Yin_C_A2807_v1.md#argument) of C2807 v1 for Yin.
The only mathematical inputs were those sections with their introduction and the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) for scope.
The reviewer saw no earlier findings, development discussion or author defense.
The argument establishes (2) for every allowed choice of discarded coordinates, including for nonnormal \(H\).

**Orbit sums and products.**
The kernel of the initial stack is exactly \(\mathcal K\) since the difference kills precisely orbitwise constants, finite support forces each infinite-orbit constant to vanish, and a sum on a finite orbit detects its constant over \(\mathbb C\).
In a single \(Zy_i\) the Laurent polynomial for the difference is \((1-t)v_i(t)\), so its derivative at one is \(-v_i(1)\).
The infinite order of \(z\) makes the exponent unique and prevents a nonzero finitely supported \(v_i\) from disappearing.
For \(a\in w_dH\) and an incident pair, \(y_i aH=y_iw_dH\) lies in \(O\).
The label \(y_i a\) lies in one right coset \(Zs\), and every product \(z^{m_{il}}y_i a\) stays in this coset.
Conversely a product there forces \(a=y_i^{-1}z^us\) for a unique \(u\), so (1) with the occupied \(y_i\) bounds the number of offsets per incidence in each instance by \(T_d\).
This accounts for each input coefficient once per group of terms even when distinct powers project to the same point of \(G/H\).
It uses only the left action on cosets.

**Simultaneous replacements.**
For each fixed \(r,O\), each tree path in a nonempty instance uses at most \(N-1\) edges.
Each edge contributes a difference of two shared exponents, so closing a path gives the stated coefficient bound, including loops.
The original exponents solve all these equations at once since shifting each component's offsets by a constant preserves every equality.
With at most \(B\) shared variables, the pivot determinant and its single-column replacements have modulus at most \(F\) by determinant expansion.
Multiplying the pivot equations by the adjugate gives the integer solutions with independent free parts, including the coordinate basis when the rank is zero.
Thus their images under \(L_{rO}\) span the required row.
The sum of absolute coefficients in the original row of \(Y\) bounds each resulting entry by \(BF\).
For a fixed input coefficient the offset multiplies \(\sum_l p_{il}=0\).
The remaining weights give the negative of (3) applied to \(\bar W_j\), and all products at any one group label have the same weight of modulus at most \((2N+1)F\).
This proves (4) with collection before taking absolute values, regardless of the number of instances.

**Private columns.**
Write \(P\) for all private sites and \(I\) for the discarded sites.
The \(q\)-dimensional space \(\operatorname{pr}_P\mathcal K\) has \(q\) independent coordinate functionals by row rank.
For any such \(I\), a kernel vector of the augmented stack lies in \(\mathcal K\) and vanishes on \(I\), hence on \(P\).
Every column relation therefore has all private coefficients zero, even after adding replacements.
All private columns can be kept when extending to a basis.
The difference between \(\bar W_j\) and its representative on those basis sites is in this kernel.
Consequently the simultaneous substitutions add only combinations of unchanged nonprivate columns, and restriction to the chosen rows and scaling preserve that identity.
The original orbit sums can be omitted from row selection because the replacements span them.
If \(q=|J|\) the sum is empty, while a group-ring left inverse acts on \(\mathbb C[G/H]\) and gives \(q=0\).

**Total loss.**
Each site has at most \(B\) incidences by integrality and the column bound on \(Y\).
There are at most \(B\) selected replacements per orbit and each scaled entry has modulus at most one.
Ordinary columns thus have absolute sum at most \(K_B=B+1+B^2\).
For a retained \(j\) the discarded coordinate rows vanish, and the sets of output labels in (4) are disjoint across the pairs \(r,O\).
This bounds the substituted column sum by \((B+1)\varepsilon_j\).
The unscaled minor has nonzero integer determinant, so after scaling and substitution its modulus is at least (5), excluding zero residuals.
Expanding the determinant and bounding the absolute permutation sum by the product of column sums gives the claimed upper bound, with only \(\varepsilon_j<1\) substituted.
In particular the total loss is bounded by
\[
 M\log K_B+B\sum_{r,O}\log U_{rO}.
\]
For \(N\ge1\), \(U_{rO}\le (B+2)2^B B!(2+N)^{B+1}\).
The product of \(2+T_d\) over an incident list dominates \(2+N\) with repetitions counted, and each \(d\) occurs at most \(B\) times in all lists together.
Since \(\sum_d\log(2+T_d)\ge M\log 3\), one may take
\[
 C_B=\frac{\log K_B}{\log 3}
 +B^2\left(B+1+\frac{\log((B+2)2^B B!)}{\log 3}\right).
\]

**Dependencies and limits.**
The elementary determinant estimates were checked directly above.
The orbit and tree calculations are supplied locally, so the contextual references to C2804 and C2805 supply no necessary premise.
Their separate claims and attribution were outside this inspection.
The result controls the finite family subject to (1) after the stated discard and leaves the determinant questions in A0006 v2 open at this scope.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2807_v1.md#statement) | All hypotheses, allowed discards, total logarithmic bound and left inverse case. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2807_v1.md#argument) | Entire proof including the orbit partition, simultaneous equations, kernel projection, integral minor and summed loss. |
| [Finding](#finding) | [Contract](../../tasks/Yin_T_A0006_v2.md#contract) | Comparison of scope only, with no Task completion review. |
