---
author: Yin
---

# Independent review of the two row selections in C2991

## Finding

At 2027-01-02T00:34 UTC an isolated agent who had no part in developing the proof reviewed the entire [statement](../../claims/Yin_C_A2991_v1.md#statement) and [argument](../../claims/Yin_C_A2991_v1.md#argument) of C2991 v1 for Yin.
The initial inputs were the fixed claim, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract), the [A0004 v1 rank question](../../tasks/Yin_T_A0004_v1.md#original-question) and the pertinent mathematical passages of the cited inputs.
No prior findings, assessments, development discussion or author defenses were used.
The argument establishes both selections and both equivalences within the stated torsion-free classes.
I found no mathematical gap in the new deductions.

### Encoding and logarithms

For either sign the two columns allocated to one occurrence contribute \(p-q=\pm g(t-1)\) to \(-U_1S^{-1}V_1\) at the specified position, since \(S^{-1}(0,1)^{\mathsf T}=(-1,1)^{\mathsf T}\) on that block.
The lower left block after the right shear is \(vV_1-vSS^{-1}V_1=0\).
The three displayed factors therefore give the transformed matrix in the indicated order, without dividing by \(v=t-1\).
Repetitions have separate auxiliary coordinates.
For \(g=e\) exactly one of the two assigned entries of \(U_1\) vanishes, and the occurrence still contributes \(\pm v\).
The \(2+1+3\) possible nonzero differences per occurrence cost at most \(12c\) in size \(n+2c\).

Right cosets preserve the regular spectral distributions and injectivity under subgroup inclusion.
The [circle calculation](../../claims/Yin_C_A2988_v1.md#the-last-assertions) applies because \(t\) has infinite order, so \(v\) is injective with logarithm zero, even though its inverse is unbounded.
All diagonal factors are injective, and the two shears are boundedly invertible with zero logarithm by [sign conjugation](../../claims/Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero).
For the [product rule used in C2988](../../claims/Yin_C_A2988_v1.md#removing-a-row-and-a-column), scale each square factor to a contraction and split the cutoff equally among the factors in [C1327 (3)](../../claims/Yin_C_A1327_v1.md#two-products-with-given-marginal-laws).
Both bounds tend to the sum of the negative logarithmic integrals by monotone convergence.
Injectivity excludes a kernel contribution, and rescaling adds only finite constants.
Returning to summed traces, the logarithms of \(vI_n\), \(vI_{2c}\) and \(S\) all vanish, leaving precisely \(\mathcal P_B(T)\), including the value \(-\infty\).

### Returns, cosets and ranks

The product with the infinite cyclic group and the free product with the indicated finite-rank free group preserve torsion-freeness by the reduced word argument and preserve finite generation or finite presentation when available.
The group and the scalar are fixed before the labels are chosen.
On the \(4r\) vertices there are \(12r\) half-edges, also when \(r=1\) and matching and cycle edges have common endpoints.
The two label multipliers on a matched pair cancel because the first factor is fixed pointwise.
The powers \(\alpha^3,\beta^2\) fix every generator, and the permutations of the \(y\)'s force the exact orders.
Forward rotations and cycle swaps alone give directed paths between all half-edges, so shortest such paths use at most \(12r-1\) moves.
With the rightmost move first, \(q_{v'}\beta p_v\) crosses precisely its prescribed matching edge on the path from \(o\), returns to \(o\) and leaves the left multiplier \(z'_{ji}\) unchanged.
Thus each list uses inverse words of length at most \(24r-1\) extending the empty word, as allowed by [C2988](../../claims/Yin_C_A2988_v1.md#generating-the-stabilizer-by-short-returns).
The words associated to different matching edges have different paths, even when the two prescribed arrays coincide.

The last \(r\) returns act on individual root letters by \(u_{oi}\mapsto t u_{oi}\) while fixing the others.
Their powers give infinitely many distinct images of each nonidentity ratio \(g_i g_j^{-1}\), including the ratios involving \(e\), by cancellation and the infinite order of \(t\).
This separates the right \(K\)-cosets.
Only the coefficient \(2r y_o\) moves, with orbit of size \(12r\), so its stabilizer has the required index and contains every return.
For \(x_{i+1}=u_{oi}\), right multiplication by \(x_{i+1}^{-1}\) and subtraction of the identity row give exactly \(z'_{ji}-1\).
The [row and column elimination](../../claims/Yin_C_A2988_v1.md#removing-a-row-and-a-column) gives rank \(r+1\) for each full stack and preserves its logarithm.
A prefix of \(s\) rows can gain at most \(r+1-s\) more rank, so its rank is \(s\).
This verifies the strict increases without a rank integrality hypothesis.
Taking traces over the label subgroup or over \(B\times\langle t\rangle\) gives the same two logarithms.

### Scalar input and scope of the comparison

The free letters give coefficient sum \(3r\).
The norm bounds on \(A_r^*\xi\) are \(r\|\xi\|\) and \(3r\|\xi\|\), so both translates of \(X\) dominate \(r^2 I\), proving [C2987 (1)](../../claims/Yin_C_A2987_v1.md#original-forms-and-the-comparison) with \(e^d=9\).
The [coset expectation](../../claims/Yin_C_A2987_v1.md#filling-the-common-kernel) retains only the diagonal sum \(4r^2+r\).
These uses require neither additional ratio tests nor normality of the tuple stabilizer.
For \(V=(2r)^{-1}\sum_i y_o^{-1}u_{oi}^{-1}\) we have \(\|V\|\le1/2\), and every term of \(V^n\) has degree \(n\), so \(\tau_G(V^n)=0\) for \(n\ge1\).
The spectrum of \(F_s^*F_s\) stays in \([1/4,9/4]\), permitting the [trace differentiation in C1192](../../claims/Yin_C_A1192_v1.md#expansion-in-a-positive-direction).
Cyclicity reduces the derivative to twice the real part of \(\tau_G(F_s^{-1}V)\), zero by the uniformly convergent inverse series.
The initial trace logarithm vanishes, giving \(\mathcal P(A_r)=\log(2r)\).
The gap permits direct passage to zero in the [loss of C2989](../../claims/Yin_C_A2989_v1.md#a-single-matrix-of-differences), giving \(\log(1+1/(4r))\).
For instance, encoding \(T=[N]\) with \(N\ge2\) gives logarithms \(\log N\) and zero while this loss tends to zero as \(N\) increases.
The final sentence concerns the scope of the construction.
It claims no impossibility of [an exact identity with unrestricted rectangular factors](../../claims/Yin_C_A2980_v2.md#an-exact-identity-and-the-widths-of-its-factors).

### Individual and uniform quantifiers

Arbitrary first arrays cost at most \(2r^2\) over \(B\times\langle t\rangle\), which remains finitely presented when \(B\) is.
Conversely the encoding covers every injective integral square on the chosen class, hence its injective positive Gram tests on two-generator groups.
[C1397 part 1](../../claims/Yin_C_A1397_v1.md#statement) with trivial normal subgroup then covers singular squares, separately for all torsion-free groups and for the finitely presented subclass.

Bounds at every size with \(B=U\) cover all injective squares on \(U\) by the same encoding.
Failure of the A0004 v1 assertion would give nonintegral rank by subtracting kernel dimension from the number of columns.
[C1396 at \(k=1\)](../../claims/Yin_C_A1396_v1.md#statement) would then give a divergent injective integral Gram matrix on a finitely presented torsion-free group, contradicting the bounds by [inclusion into \(U\)](../../claims/Yin_C_A0413_v1.md#two-elements-of-a-finitely-presented-group).
The [argument for C1397 part 3](../../claims/Yin_C_A1397_v1.md#no-size-loss-for-the-torsion-free-uniform-question) needs only rank integrality on \(U\) for its submatrix selection, which the v1 assertion supplies.
Its [finite word tests and upper semicontinuity](../../claims/Yin_C_A0561_v1.md#the-two-universal-groups) transfer the infimum without enlarging either budget.
For every injective square on \(U\) of size \(h\le n\) and coefficient sum \(c'\le c\), the encoding uses \(h+2c'\le n+2c\).
This gives (3) without assuming monotonicity of \(F\), and the zero matrix has omitted logarithm zero.
An explicit bound transfers explicitly, while mere finiteness of the bounds makes no effectiveness assertion.
The individual test over all torsion-free groups still quantifies over \(B\).
Both selections share the action for each \(Z\), and the second always has logarithm zero, so the reduction imposes no such requirement on a single favorable choice.

The cited project inputs cover the uses above.
I found no missing source for the new deductions and used the upstream results at their stated scopes without reauditing their original external sources or full proof chains.
This finding concerns C2991 v1 alone and gives no decision of either Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2991 v1 statement](../../claims/Yin_C_A2991_v1.md#statement) | Both arrays, scalar estimates, exact encoding, individual and uniform equivalences and explicit transfer. |
| [Finding](#finding) | [C2991 v1 argument](../../claims/Yin_C_A2991_v1.md#argument) | Entire proof, including the cited input hypotheses, normalization, limiting cases and group quantifiers. |
