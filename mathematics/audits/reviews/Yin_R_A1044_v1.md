---
author: Yin
---

# Graph limits from approximate generation of exact solutions

## Finding

At 2026-12-21T12:46 UTC I found that the [argument of C1086 v1](../../claims/Yin_C_A1086_v1.md#argument) establishes its full [statement](../../claims/Yin_C_A1086_v1.md#statement).
I inspected the working file with Git blob ID `de7334da97f27cd7cdc378ada46f4463f5c9bd2d` for Yin in a separate agent context.
I had no role in developing or repairing the proof.
I received the fixed input, scope, human requirements and rules without development dialogue or author defenses.
I formed my initial findings from the mathematics and declared inputs before consulting assessment decisions and earlier reviews.
This finding concerns C1086 alone.

### Exact equations and the rank loss

Modulo \(K_a^2\) right multiplication of a residual entry by a lifted coefficient factors through \(D_a\).
The simultaneous row test therefore kills the whole residual.
With \(q\) lifted columns a row of rank \(1-\gamma\) costs at most \(q\gamma\) by dimension addition, so choosing the tolerance after \(q\) is known suffices.
Conversely the test column has nullity one, and reducing exact solutions of a lifted matrix gives solutions over \(D_a\).
The inner inverse in C1080 gives the full kernel through \(1-YT\).
When \(K_a=0\) this works directly over \(B_a\), and when \(K_a=K_a^2\) the row test is vacuous.

In the factorization \(VZ\) of an error in \(K_a^j\), the evaluation of \(Z\) vanishes on the entire current input space.
Thus solving modulo \(K_a^2\) raises the precision by one with arbitrarily small loss at each of finitely many steps.
The normalized \(u\) generates the same central ideal as the difference in C1080, and the image of \(I^N\) modulo \(u\) is \(K_a^N\).
The three reductions therefore permit (8) without cancelling \(u\).
At evaluation the extra columns have zero first block and second block \(\bar W_j\).
The first coordinate of the other columns loses at most \(e_j\) from the image of \(\ker\bar W_j\) under \(\bar L_j\).
This image has dimension \(R_j-r(\bar W_j)\) by the affiliated column calculation in C1076.
Adding the vertical dimension gives (9), including for any individual sequence of lifts.

### A single pair and the full limit

The inverse defects have vanishing rank even after division by \(\theta^k\).
For the inexact identity the estimate on \(I\) in C1080 uses undistortion alone and gives a remainder of order \(d\) in measure after division.
For exact identities no such estimate is needed.
The ratio \(u_t/\theta\) tends to one from either side.

For fixed \(\lambda,\eta>0\), C1083 gives strong convergence of the graph block \(J_t\).
The bound \(1/(2\sqrt\eta)\) follows by maximizing \(x/(\eta+x^2)\).
It controls the product with the graph defect in measure, and contractivity then gives strong convergence of that product to zero on the fixed basis.
Taking \(\eta\) down to zero afterwards forces every weak cluster point to act as the identity on the pair range and hence on the closed span of all such ranges.
The sum of its diagonal states at each group site is \(n\).
The positive excess over the forced projection consequently has diagonal sum equal to the missing dimension at every site.
This proves (7) for one pair and uniqueness for a join of trace \(n\), without assuming that a cluster point belongs to \(M_a\).

Removing the vertical subspace leaves a closed graph with dense domain in the closure of the first coordinate image.
The second coordinate dilation preserves the vertical space and divides the graph operator by \(\lambda\).
The top block thus decreases to the horizontal projection, whose trace is \(R-r(\bar W)\) by dimension addition on the second coordinate map.
The resolvent bound off \([0,\delta d^k]\) costs at most \(n(\lambda/\delta)^2\), giving both bounds in (5).
Either strict inequality in the one-sided test yields a gap \(p-y>0\), including the stated nonzero single column when \(y=0\).
For fixed \(\delta\) the lower bound on \(b_X(s)/s^{1/k}\) is eventually \((p-y)/(4\pi\delta^{1/k})\).
Letting \(\delta\) decrease proves divergence, contradicting a finite lower limit at exponent \(\alpha\) also when \(k\alpha=1\).

### Consecutive orders and the group criteria

The total loss in (9) can be arbitrarily small at each fixed order, so the join has trace \(n\).
Finite joins are supports over the regular closure, and the rank distance to their supremum is the trace difference.
The matrix regularity and relative inverse estimate in C417 use only the positive definite involution, regularity and finite tracial rank here.
The supports, the kernel of \(1_m-(\Pi_k)_{22}\) and the product \(D'C^\dagger\) therefore lie over \(E_a\), including when the graph operator is unbounded.

At common precision \(N\ge k+2\), lowering the order puts each next input range in the horizontal part of \(\Pi_k\).
The second coordinate rank of the current pair is bounded by the dimension of that coordinate image of \(\Pi_k\).
In (8) the new first coordinate therefore recovers at least the horizontal dimension less the accumulated losses through step \(k\).
Faithfulness gives equality in the limit of vanishing losses.
The same reasoning starts at the ordinary graph for \(k=0\), and the signed exchange of complementary graphs applies to \(X^*\) since \(\theta\) is real.

The upper left graph block vanishes on the missing input space, which contributes the atom at infinity under the inverse resolvent transform.
The two spectral cuts at continuity points converge strongly by C1083, and their successive bounds tend to the same projection by (3).
In the undistorted case the first order graph in C1083 identifies \(\mathrm t_a(P_2)\) with \(z_a\).
The intermediate cuts give both inequalities of C1080 (4).
When \(\mathrm t_a(P_{k+1})>f(a)\), the nearby nullity stays uniformly below the limiting mass on a punctured neighborhood.
The one-sided alternative supplies the same gap on an arc up to a null set.
Consequently the power condition forces \(f(a)=\mathrm t_a(P_{k+1})\) when \(k\alpha_X\ge1\).
The empty interior argument then uses ranks over \(E_a\), preserving the denominator and division ring conclusions with their all-matrix hypotheses.
For the second criterion the central witness of C1080 still supplies both nullities on sets of positive measure.
An endpoint of a complementary arc of the support of the level-one measure has \(f(a)\ge1\) and adjacent almost everywhere nullity zero.
This gives the stated obstruction for individual columns and rules out the witness under the all-order and power hypotheses.

### Amenable quotients

On \(F^-\) each required input coordinate lies in \(F\), even with the phases of the twisted translations.
The boundary equations cost at most \(m|F^+\setminus F^-|\).
The finite solutions are actual algebraic columns by separation at \(\delta_1\), and their span is fixed by the compressed range projection.
Together the two trace bounds give (1).

The finite graph is contained in the full graph, so the excess after compression is positive.
The full graph projection compressed to \(F\) in both coordinates has trace \(n|F|\), equal to the trace of the finite graph projection.
Adding the remaining output sites increases the former trace by at most \(m(|F^+|-|F|)\), giving (10) uniformly in \(t,s\).
At zero this traps the punctured nullities in \([c_F,c_F+\beta_F]\) near each \(a\) for each fixed \(F\).
Outside the countable exceptional union the same bounds hold simultaneously, giving the group nullity by integration.
The maximal minor bounds the product of the positive singular values from below, and the uniform norm bound controls all but the smallest.
Its order of vanishing may depend on \(F,a\), since one takes \(k>l\) for fixed \(F\) before shrinking the boundary ratio.
The identically zero restriction requires no estimate.
This proves convergence of the decreasing traces to \(c\).
The intermediate spectral cuts contain the kernels, so each \(P_{k+1}\) dominates every weak limit of kernel projections.
Equality of the diagonal sums at all sites forces each such limit to equal the meet.
Weak convergence to a projection gives strong convergence.

### Evidence and limits

I compared the invoked arguments with [R1033](Yin_R_A1033_v1.md#finding), [R1037](Yin_R_A1037_v1.md#finding) and [R1040](Yin_R_A1040_v1.md#finding).
Restoring each initial selector and omitting its later decision reproduced the corresponding reviewed blob ID.
C417 and [R359](Yin_R_A0359_v1.md#rank-filtrations) match their files at commit `4adaff63`.
I checked the matrix argument against the [regularity conventions](../literature/JZ19/Yin_U001.md#regular-closure-definitions).

I checked the [undated 338-page Anantharaman–Popa draft](../literature/AP18/readme.md#yin-edition), printed pp. 31–34 and 102–106, including Propositions 2.2.1, 7.2.1 and 7.2.3 and Theorem 7.2.8.
The fibers and square amplifications have faithful normal tracial states, with rectangular operators obtained as corners and ranks measured by the sum trace.
The graph construction uses [unitaries in the commutant](../literature/AP18/Yin_U003.md#polar-commutation) to test affiliation.
I accept these source inputs at statement and applicability depth without a full review of the foundational proofs.
I found no unresolved mathematical or source dependency within this scope.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1086_v1.md#statement) | All three solution hypotheses, limits and group consequences, amenable quotients and individual systems. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1086_v1.md#argument) | Whole proof, including precision, rank loss, graph limits, adjacent orders, integration and finite restrictions. |
| [Finding](#finding) | [C1076](../../claims/Yin_C_A1076_v1.md#decision-reviewed-two-errors) | Affiliated column dimensions, triangular ranks and coordinate images of kernels. |
| [Finding](#finding) | [C1080](../../claims/Yin_C_A1080_v1.md#decision-reviewed-central-scales) | Fibers, section, localization, ideal estimates, integration, both group criteria and the two-level witness. |
| [Finding](#finding) | [C1083](../../claims/Yin_C_A1083_v1.md#decision-reviewed-critical-graphs) | Graphs, first order identification, approximation in measure, strong convergence and spectral cuts. |
| [Finding](#finding) | [C417](../../claims/Yin_C_A0417_v1.md#decision-reviewed-rank-filtrations) | Matrix supports, relative inverse continuity and arbitrary joins in the rank closure. |
| [Finding](#finding) | [AP18](../literature/Miy26/Yin_U004.md#miy26-u004) | Spectral and polar calculus, affiliation, closed algebra operations and finite amplifications. |
