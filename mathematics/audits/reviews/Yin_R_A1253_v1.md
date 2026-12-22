---
author: Yin
---

# Independent review of conditional spectral cuts and cancellation of affiliated sums

## Finding

At 2026-12-22T19:43 UTC I independently reviewed for Yin the entire [C1302 v1 candidate](../../claims/Yin_C_A1302_v1.md#decision-initial) of 2026-12-22T19:40 UTC.
I worked in a separate agent context and took no part in developing the proof.
I received the fixed input and scope without proposer discussion, defenses or prior findings on C1302.
I checked the statement and argument against the selected mathematics and source passages, then compared the relevant steps of C581 with [its earlier review](Yin_R_A0526_v1.md#the-two-spectral-cutoffs).

The proof establishes (1)–(5) and the matrix and subgroup applications as stated.
I found no unresolved mathematical premise.
The conclusion concerns cancellation over the common subalgebra and gives no determinant bound or completion assessment for A0006.

### The common multiplier

For bounded \(A\), the map in (6) preserves order in each argument by the two inversions and positivity of \(E\).
Writing \(c=1+(1-\epsilon)\|A\|/\epsilon\), the scalar identity \(\epsilon+(1-\epsilon)(c+\|A\|)=c\) verifies the upper barrier.
The iterates increase from \(1\), and the operators inverted at the second step are bounded below by \((c+\|A\|)^{-1}\).
This justifies passage to the strong limit by the inverse identity and normality, as well as comparison of the limits for ordered inputs.
Bimodularity gives the displayed resolvent expectation because \(E((D+A)^{-1})=(1-\epsilon)(D-\epsilon)^{-1}\).
Subtracting from the identity yields (1), including \(b=1\) when \(A=0\).

On \(p=\mathbf1_{(L,\infty)}(D)\), the right side of (1) is at least \(\epsilon/2\) by scalar calculus.
In the resolvent difference the factor \(A-A_0\) has support \(\mathbf1_{(R,\infty)}(A)\).
Left and right supports have equal trace, so multiplication on either side cannot increase that trace.
Consequently the positive contractive difference contributes at most this support trace even after compression by \(p\).
The truncated term contributes at most \((R/L)\tau(p)\), leaving \((\epsilon/4)\tau(p)\) for \(R=\epsilon L/4\).

For \(A_m=\min(A,m)\), the decreasing \(D_m^{-1}\) and continuous square root give a single strong limit \(b\) in the trace representation.
For every \(L>2\), approximation from below on \([0,L^{-1/2})\) bounds the limiting mass there by the lower limit of the masses for \(b_m\).
The bound uses the tail of \(A\) uniformly in \(m\), since each \(b_m\) has zero kernel.
As \(L\) increases, the sets decrease to \(\{0\}\) and the upper bound tends to zero.
Faithfulness gives an affiliated inverse, and (2) holds simultaneously at all the stated thresholds.

For the product estimate, let \(p,q\) be the low spectral projections of \(|X|,|Z|\) at \(s,t>0\).
Inside \(q\), deleting the right support of \((1-p)Zq\) costs at most \(\tau(1-p)\) by polar decomposition.
The remaining space has product norm at most \(st\) and thus zero intersection with the singular space of \(XZ\) above \(st\).
The join inequality bounds the latter trace by \(\tau(1-p)+\tau(1-q)\).
Together with the intersection estimate for sums this justifies the product and resolvent limits in measure, since \(A_m\) have uniformly small tails and the resolvents are contractions.
The uniform norm bound converts convergence of the images under \(f\) to \(L^2\) convergence by splitting their difference at any positive threshold.
Thus projection by \(E\) passes to the limit, the denominator in (1) stays at least \(1-\epsilon\), and the cut bound follows from \(\mathbf1_{(1,\infty)}\le 2f\).

### Conditional overlap and recovery

For \(A=\sum_i a_i^*a_i\) the same \(b\) works for every \(i\).
The factorization of \(1+D\) in the proof is legitimate in the affiliated algebra, where the middle inverse is a positive contraction.
Hence \(f(|a_i b|^2)\le f(bAb)\), and \(t\ge1\) gives \(E(P_i)\le2\epsilon\).
By (3), compressing this inequality by \(E(P_j)^{1/2}\) and tracing gives \(\tau(P_iP_j)\le2\epsilon\tau(P_j)\) for \(i\ne j\).

I checked the adaptation of (9)–(10) of C581 directly.
Since \(S_iJ_i=S_i\) and \(\tau(J_i)\le\tau(S_i)\), the trace of \((S_i-J_i)^2\) is bounded by the ordered cross terms, at most \(2r\epsilon T(t)\).
Compressing \(J_i\le 2S_i+(S_i-J_i)^2\) by \(P_i\) costs another \(4\epsilon T(t)\) for the first term, and the extra join costs at most \(H(t)\).
This uses no finite intersection hypothesis.
On \(1-Q_i\) the other \(r-1\) summands and \(Yb\) each have norm at most \(t\).
The bounded partial inverse on \(R_i\) therefore gives \(R_i(1-Q_i)R_i\le R_i/4\).
It follows that \(3\tau(R_i)/4\le\tau(P_iQ_i)\), including when \(r=1\) and the other join is zero.

Write \(I(L)=\int_1^L tT(t)\,dt\) and \(d=2r\).
The integrated estimate gives
\[
  I(L)-I(d)\le I(dL)-I(d)
  \le \tfrac12 I(L)+d^3\int_1^\infty tH(t)\,dt .
\]
The rightmost integral is finite by \(Yb\in L^2\), so absorption on finite intervals proves square integrability of each \(x_i=a_i b\) by the spectral integral formula.
Now (3) extends by density and implies \(x_j-E(x_j)\perp L^2(\mathcal M_i)\) for \(j\ne i\).
Right multiplication by \(b\) is bounded on \(L^2\), and right bimodularity gives
\[
 a_i-E_i(Y)=-\Big(\sum_{j\ne i}E(x_j)\Big)b^{-1}\in L^0(\mathcal N).
\]
The division takes place in \(L^0\) after projection, so no expectation of an unweighted \(a_i\) is required.
Taking \(Y=0\) gives (4), and bounded inputs to \(E_i\) have bounded images.
For \(n\times n\) matrices the trace inner product is \(1/n\) times the sum of the entrywise inner products, proving (3) with the entrywise expectation.
For subgroups the trace vectors of the translations form the Fourier basis, and restriction to \(H_i\) gives the projection onto its closed span.
Thus only the coordinates on \(K\) contribute to (3), also for infinite \(K\).

### Source coverage

I verified the cited inputs in the [undated Anantharaman–Popa draft](../literature/AP18/readme.md#yin-edition).
I accept the statements for the given faithful normal tracial state and unital inclusions, without a new audit of the foundational proofs.
The [bounded spectral calculus](../../literature/pdf/AP18.pdf#page=37) and [§7.2](../../literature/pdf/AP18.pdf#page=108) provide polar supports, the projection join inequality and the affiliated algebra operations in Propositions 7.2.1 and 7.2.3, Lemma 7.2.7 and Theorem 7.2.8.
I also checked [Theorem 7.3.2 and Remark 7.3.5](../../literature/pdf/AP18.pdf#page=112) for the \(L^2\) identification and spectral norm integral.
[Definition 9.1.1, Theorem 9.1.2 and Remark 9.1.3](../../literature/pdf/AP18.pdf#page=145) supply positivity, bimodularity, normality and the projection formula.
The subgroup embedding agrees with [C373 v3](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) since each right coset carries the subgroup regular action.
I found no missing source input at these uses and made no assessment of priority.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1302 v1 statement](../../claims/Yin_C_A1302_v1.md#statement) | Both parts, (1)–(5), all stated thresholds, matrices and subgroups. |
| [Finding](#finding) | [C1302 v1 argument](../../claims/Yin_C_A1302_v1.md#argument) | Whole proof from (6) through recovery and applications. |
| [Finding](#finding) | [C581 v1 joins](../../claims/Yin_C_A0581_v1.md#traces-of-intersections-of-large-spectral-subspaces) | Projection argument of (9) with the new conditional overlap bound. |
| [Finding](#finding) | [C581 v1 restriction](../../claims/Yin_C_A0581_v1.md#two-bounds-on-one-singular-subspace) | Bounded partial inverse method of (10). |
| [Finding](#finding) | [AP18 spectral operations](../literature/AP18/readme.md#central-spectral-variables) | Sections 2.2 and 7.2 for spectral and affiliated operations and projection traces. |
| [Finding](#finding) | [AP18 conditional expectation](../literature/AP18/readme.md#expectation-as-orthogonal-projection) | Theorem 9.1.2 and Remark 9.1.3 for all indicated subalgebras. |
