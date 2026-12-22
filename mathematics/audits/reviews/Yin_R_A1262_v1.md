---
author: Yin
---

# Independent review of quantitative cancellation over a common tracial subalgebra

## Finding

At 2026-12-22T20:48 UTC I reviewed for Yin the entire [C1310 v1 candidate](../../claims/Yin_C_A1310_v1.md#decision-initial) registered at 2026-12-22T20:44 UTC.
I worked in a separate agent context and took no part in proof development.
I received the statement, argument, dependency scope and review instructions without proposer discussion, defenses or prior findings on C1310.
I formed my initial findings from the candidate and the mathematical inputs before consulting [R1253](Yin_R_A1253_v1.md#finding) for the unchanged C1302 dependency.
I used [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) only to distinguish this estimate from the determinant questions.

The proof establishes (2) and (3), including the use of the same corrections for every stated threshold or truncation height, with the indicated finite trace, matrix and subgroup applications.
The positive logarithmic moment consequence holds, and the argument for uniform bounds and uniform integrability of its powers works for tracial states and families of uniformly bounded total trace.
I cannot endorse an unrestricted reading of “all estimates” that extends the uniform moment assertion to arbitrary families with the matrix sum trace.
This matters even for amplifications of two fixed finite dimensional algebras.

### Obstruction for varying total trace

Take rank-one projections \(P,Q\) in \(M_{16}\) onto the first coordinate vector and the unit vector with all coordinates \(1/4\).
For normalized trace \(\tau\), one has \(\tau(PQ)=1/256=\tau(P)\tau(Q)\).
Since each generated unital algebra is spanned by the identity and its projection, (1) holds over the scalars.
With
\[
 x_1=I/2-(8/5)P,\qquad x_2=I/2-(8/5)Q,
\]
the sum is a contraction, since \(P+Q\) has eigenvalues \(1\pm1/4\) on their joint span and zero on its complement.
Thus every positive logarithmic power of the sum vanishes.

Amplify by \(M_n\) with trace \(\tau\otimes\operatorname{Tr}_n\), keeping the full common algebra \(I\otimes M_n\).
For any zero-sum corrections \(I\otimes B,-I\otimes B\), the two remainders restrict on the respective reducing blocks of \(P,Q\) to \(D_\pm=-(11/10)I_n\pm B\).
The spectral subspaces of \(|D_\pm|\) for \([0,21/20]\) have zero intersection, since \(D_++D_-=-(11/5)I_n\) and \(2(21/20)<11/5\).
Hence the ranks above \(21/20\) sum to at least \(n\), forcing
\[
 \sum_i(\tau\otimes\operatorname{Tr}_n)((\log^+|z_i|)^a)
 \ \ge\ (n/16)(\log(21/20))^a .
\]
This disproves unrestricted uniform bounds for every \(a>0\).
It also precludes uniform integrability when that definition includes bounded first moments of the powers.
This example alone does not disprove a condition requiring only decay of upper tails.

### Near minima and removal of the weight

The infimum in (4) is finite for bounded inputs by the identity weight and zero translations.
Removing the right polar unitary and cutting the positive weight at one preserve admissibility and cannot increase the functional, by moving \(b^2\) between the two \(T^{1/2}\) factors in the trace logarithm.
The resolvent derivative in (5) has an integrable majorant locally at every bounded positive invertible input.
Its derivative along a segment is decreasing by the displayed square, so the tangent inequality has the required direction.
The perturbation \(be^{sH}\) stays in the original invertible class even where the contraction constraint would fail.
Cyclicity gives derivative \(2\tau H\) for the logarithmic penalty factor, and the other exponential errors cost \(O(s^2)\) because \(b^2,f(A)\le1\) and \(\tau(1)=1\).
Testing the negative sign in the common algebra gives (6) without an inverse norm in the error.

In (7), pairing the error in (6) with \(E(P_j)\) costs at most its trace norm, and \(2\epsilon\tau(P_j)\le4\epsilon D\).
The ordered cross terms in \(\tau(S^2-S)\) control \(\tau((S-J)^2)\) because \(SJ=S\) and \(\tau(J)\le\tau(S)\).
Compressing \(J\le2S+(S-J)^2\) by \(P_i\) and adding the trace of the extra join suffices without commuting the cuts.
Indeed \(Yb^2Y^*\le YY^*\) gives the tail comparison by spectral subspace dimension and polar decomposition.
The bounded partial inverse on \(R_i\) gives \(R_i(1-K)R_i\le R_i/4\), yielding (8) even with an empty other join.

On the good right cut, \(|Yb|^2\) up to one is bounded by \(2f(|Yb|^2)\), and on the discarded cut the uniform norm bound for \(U\) suffices.
The ranges \(L^2(\mathcal M_i)\ominus L^2(\mathcal N)\) are pairwise orthogonal by (1) and density.
Each centered remainder in (9) has common component \(E(U)/r\), so the total contribution of these components is \(\|E(U)\|_2^2/r\).
The changes \(C_i b^{-1}\) sum to zero and act on the correct side.
The tangent comparison subtracts exactly \(\tau(A(1+A)^{-1})=D\).
The discarded products in (10) are contractions by spectral commutation with their own squares and have support trace at most \(\tau(R_i)\) by polar decomposition.
Thus the coefficient of \(\epsilon D\) depends only on \(r\), and (6) controls \(\tau(1-b^2)\) after absorption.
Completing the square leaves the nonnegative term \(\|(1+T)^{1/2}(H-(1+T)^{-1})\|_2^2\).
For the chosen \(H\), the first cost is \(\tau(A(1+A)^{-2})\le D\), and \((1-b)^2\le1-b^2\) and \(f(A)^2\le f(A)\) give (11).

### Affiliated inputs and simultaneous thresholds

A perturbation vanishing on a right cut of codimension \(\rho\) changes each strict singular tail by at most \(\rho\).
Intersect the cut with the low space of the first operator and reverse the roles for the other inequality.
Integration against the increasing scalar transform of total variation one gives the same bound on \(d\).
The truncation error for the sum costs at most the sum of support traces independently of the translations, so passage through the infimum is justified.
Faithfulness gives \(d(Y)>0\) for \(Y\ne0\).
For \(Y=0\), C1302 (4) uses exactly (1) and arbitrary affiliated summands.
Its injective common multiplier permits the square norm argument before division in \(L^0(\mathcal N)\), avoiding any initial moment assumption.

The scalar inequality \(d_{\lambda u}(Y)\ge\lambda^{-2}d_u(Y)\) for \(\lambda\ge1\) gives the asserted geometric growth, and strict decrease follows from nonzero spectral mass off zero.
Intersecting consecutive low cuts costs at most the sum of the two tail traces.
Taking the join over the summands preserves the common location of \(q_k\), and the geometric trace sum bounds \(Q_k\).
All finite tails starting at \(k\) vanish on \(1-Q_k\), which gives the measure Cauchy property and passes to the limit by continuity of right multiplication.
The same cuts preserve the zero sum at each step.
For earlier indices the omitted terms cost at most \(2\sum_{j<k}u_{j+1}\) in norm, bounded by a fixed multiple of \(u_k\).
This gives the indicated tail bound between scales using \(d_t(Y)\ge d_k/2\), while \(Q_0\) controls the change at the initial scale.

### Logarithmic integration and trace conventions

The tail integral for the output counts \(\min(2\log^+(s/C),R)\) at each spectral value.
The remaining constant above \(C\) is controlled by \(f(C^2)>0\), and the low ratio stays bounded down to zero.
Both the input integral and \(f(s^2)\) are bounded by the truncated logarithm for \(R\ge1\), proving (3).
Monotone convergence gives the moment conclusion.
For \(V=\log^+|Y|\), the input term in the upper tail bound integrated against \(a w^{a-1}\) above \(W\) contributes at most \(C_r4^a\tau((V^a-(W/4)^a)_+)\).
The exponential term tends to zero uniformly for states, and twice the excess controls the weighted tail above twice the starting power.
This works for every \(a>0\).
For general finite traces the cut at \(\sqrt t\) gives \(F_Y(\sqrt t)+\tau(1)/t\), and the bounded initial interval also costs a multiple of \(\tau(1)\).
These terms explain the restriction on the uniform assertion.
The homogeneous inequalities (2) and (3) scale exactly.
Entrywise trace inner products give (1) after amplification, and subgroup Fourier vectors off the common intersection are orthogonal.

### Source coverage

I checked the cited bounded calculus, affiliated operations, projection joins and conditional expectation in the [undated AP18 draft](../literature/AP18/readme.md#yin-edition), §§2.2, 7.2 and 9.1, including Lemma 7.2.7, Theorems 7.2.8 and 9.1.2 and Remark 9.1.3.
The unital inclusions and faithful normal tracial state meet their hypotheses.
I reused the recorded FK86 inspection of §§1.2 and 1.4–1.5 for completeness and continuity in the finite common algebra.
I accepted these established inputs without a new audit of the foundational proofs.
The cited C468 differentiation and C1302 projection method are justified locally in the candidate, including the trace norm error replacing the earlier operator bound.
I found no missing source premise at these uses.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1310 v1 statement](../../claims/Yin_C_A1310_v1.md#statement) | All conclusions, including the obstruction to unrestricted uniformity for varying total trace. |
| [Finding](#finding) | [C1310 v1 argument](../../claims/Yin_C_A1310_v1.md#argument) | Whole argument from (4) through the simultaneous corrections, moment estimates and applications. |
| [Finding](#finding) | [C1302 v1 statement](../../claims/Yin_C_A1302_v1.md#statement) | Equation (4) for the zero sum under exactly the common orthogonality hypothesis. |
| [Finding](#finding) | [C1302 v1 joins](../../claims/Yin_C_A1302_v1.md#making-all-summands-square-integrable) | Conditional overlap, join and partial inverse at the scales used here. |
| [Finding](#finding) | [C468 v1](../../claims/Yin_C_A0468_v1.md#a-local-logarithmic-comparison) | Resolvent differentiation of a regularized bounded trace logarithm. |
| [Finding](#finding) | [AP18 spectral operations](../literature/AP18/readme.md#central-spectral-variables) | Spectral calculus, polar data, projection dimension and affiliated operations. |
| [Finding](#finding) | [AP18 projection](../literature/AP18/readme.md#expectation-as-orthogonal-projection) | Positivity, bimodularity and trace square projection onto the common algebra. |
| [Finding](#finding) | [FK86](../literature/FK86/Yin_U001.md#measure-topology-interface) | Measure convergence of the series and continuity of the operations used on its limit. |
