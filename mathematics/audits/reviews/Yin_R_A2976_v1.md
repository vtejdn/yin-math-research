---
author: Yin
---

# Independent review of the inverse word and the spectral cuts in C2983 v1

## Finding

At 2027-01-01T23:45 UTC I independently checked the full statement and argument of C2983 v1 for Yin.
I worked as an isolated agent outside proof development, with the fixed mathematics, the Task contract and the cited passages, without prior assessments, reviews or development discussion.
I found no gap in the claim or its use of the cited mathematics.
The result compares losses under (1) and (2) and gives sufficient conditions for (2).
The lower bounds for arbitrary integral matrices in A0006 v2 remain outside this finding.

### The common kernel and the two tails

The regular matrix entry from \(y\) to \(x\) uses the coefficient at \(xy^{-1}\).
For a subgroup \(L\), the condition \(xy^{-1}\in L\) is equivalent to \(x\in Ly\).
Thus restriction preserves positive contractions and the regular trace, and pairing with an operator over \(L\) sees only those blocks.
Invariance of \(D\) gives the translated restrictions, so summing (1) on the blocks and applying Cauchy–Schwarz gives (1) for \(Y\).
In particular \(\|P^{1/2}R_Y\|_2^2=\tau(R_Y Y)=0\), proving \(R_Y\le R_P\).

For each prefix \(h\) and next letter \(s^{-1}\), translate (1) by \(hs^{-1}\).
One factor on the right is the form of \(hP\) and the other is at most one on unit vectors.
This recovers the inverse step of C2980 v2 directly, without its presentation or ratio hypotheses.
The exponent after \(l\) steps is \(2^{-l}\) and the additive cost in the exponent is \(2d(1-2^{-l})\), also for the empty word.
One fixed \(w\) works for every vector and every cut.
Each \(H\)-block reduces \(Q_t\), so summing the component estimates with (2) bounds the Rayleigh quotient of \(wY\) on \(\operatorname{ran}Q_t\) by \(\exp(2d-2^{-l}t)\).
If \(F\) is the closed lower cut of \(wY\) at this threshold, every nonzero vector in \(F^\perp\) has strictly larger Rayleigh quotient.
Hence \(FQ_t\) has right support \(Q_t\) and left support at most \(F\).
Equality of the support traces, trace invariance and normality as \(t\to\infty\) give the reverse kernel trace inequality.
Faithfulness and the inclusion give equal projections, justifying subtraction even for \(P=0\).

For the reverse bound the nonzero cut \(Q\) of \(Y\) annihilates this kernel.
Compressing by \(Q\) in the trace puts at most \(\tau(Q)/2\) above \(2e^{-t}\), including when that interval is empty.
The complementary nonzero cut of \(P\) therefore has trace at least \(\tau(Q)/2\), without a commutation assumption.
Changing variables in the two integrals gives initial contributions \(2^l 2d\,p_Y(0)\) and \((\log 2)p_Y(0)\) respectively.
For every \(q>0\), the weight \(qt^{q-1}\) is locally integrable at zero and the shifted variables are comparable to \(t\) at infinity.
Integrating the indicators counts \(-\log x\) only for \(x>0\), giving \(kL(P)=-\mathcal P_G(P)\) for an integral positive contraction.

### The time bound and the exceptional set

The three equally weighted permutations give exactly the variance factor \(1/9\) for either walk.
The simple path uses each undirected edge at most once, so the two generator differences control its squared differences in either orientation.
The endpoint has mass at most \(b_0^{-1}\) by averaging in the finite case and zero by finite support in the infinite case.
This justifies the adaptation of C909 even without directed connectivity.
The neighboring sums cost at most \(4c_j\), giving \(36c_j(c_j-c_{j+1})\ge c_j^2u_j^2\).
Since \(c_j\ge u_j\), the reciprocal square increases by at least \(1/18\) while both terms are positive.
Zero persists, covering a singleton orbit as well.
Centering both halves on a finite orbit leaves squared norms bounded by \((1+j/18)^{-1/2}\) and restores exactly \(b_0^{-1}\) in the pairing.
On an infinite orbit the uncentered pairing gives the same estimate with zero constant term.

The same random product acts by left multiplication on all \(\Gamma/J_i\).
For \(N>0\), the extra one in \(1+j/18\) makes the union bound strictly below one at the stated ceiling.
Removing holding steps leaves at most \(2j\) inverse letters, with the empty word sufficient for \(N=0\).
Avoidance gives \(w(\operatorname{supp}P\setminus D)\cap H=\varnothing\), while \(wD=D\).
In (7) the subgroup conditions and invariance of \(C\) force every exceptional move to send some point of \(F\) into \(F\).
Each nonempty transporter is a left coset of the source stabilizer.
With at most \(n^2\) cosets, the two bounds \(\theta=0\) and \(\theta\le1/2\) give \(36n^4\) and \(144n^4\) respectively, including \(n=0\).

### Source scope

[LS08, p. 341, Theorem 1.1](../../literature/pdf/LS08.pdf#page=1) records Neumann's assertion for arbitrary groups, supporting the comparison for infinite indices.
For [MP05, arXiv v2, pp. 1 and 3, Theorem 2](../../literature/pdf/MP05--arxiv-v2.pdf#page=3), the infinite irreducible case has stationary counting measure and holding parameter \(1/3\).
An outgoing move gives \(\Phi(s)\ge1/(3s)\) for \(s\ge1\), so the sufficient time in (10) is at most \(1+1152(\epsilon^{-2}-1)\) for \(0<\epsilon\le1\).
This confirms the order comparison only under the indicated irreducibility hypothesis.
Both references serve as comparisons and I checked their statements and applicability without reviewing the source proofs.
The upstream Claims were checked only for the mechanisms used here.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2983 v1 statement](../../claims/Yin_C_A2983_v1.md#statement) | All hypotheses and conclusions, including both orbit regimes. |
| [Finding](#finding) | [C2983 v1 argument](../../claims/Yin_C_A2983_v1.md#argument) | Full proof, kernel and moment conventions, word selection, constants and source comparisons. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Omitted-zero normalization and scope of the comparison. |
| [Finding](#finding) | [C2980 v2](../../claims/Yin_C_A2980_v2.md#the-induction-and-its-first-step) | Translation by inverse letters and restriction to invariant subgroups. |
| [Finding](#finding) | [C909 v1](../../claims/Yin_C_A0909_v1.md#decay-on-an-infinite-conjugacy-class) | Simple path estimate and its extension to the two walks. |
