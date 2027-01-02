---
author: Yin
---

# Independent review of the comparison of restrictions in C2994 v1

## Finding

At 2027-01-02T01:09 UTC a separate agent for Yin, uninvolved in developing the proof, independently checked the full statement and argument of [C2994 v1](../../claims/Yin_C_A2994_v1.md#statement).
The initial review used the fixed claim, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) and the mathematical inputs below, without development discussions, assessments or prior review conclusions.
The proof establishes the stated conditional spectral estimates, including uniformity under the specified transfer hypothesis.
It gives no general verification of that hypothesis for integral word matrices and leaves the individual and uniform determinant questions of A0006 v2 open at this scope.

### Projections and the subgroup induction

All projections tested against the forms are in \(M_k(\mathcal N(G))\), so \(0<p\le1\).
In (1) taking \(t\ge1\) with \(ct^\epsilon\ge\log(2C/p)\) costs at most a polynomial in \(u\).
The low spectral projection then accounts for at most \(p/2\) of the trace of \(Q\), even without commutation, by compressing that projection with \(Q\) and using traciality.
Conversely a nonzero low cut used as \(Q\) gives \(t\le A(u)\le C' u^D\) for suitable \(C'>0,D\ge1\).
Both bounds are uniform and invariant under the trace-preserving action, which permutes the test projections.

Intersecting finite-index subgroups proves transitivity of \(\preceq\), and a finite coset cover gives \(K_W\subseteq K_H\) for \(H\preceq W\).
Thus commensurable groups give equal restrictions.
For finite-index \(H\), the retained diagonal is \(g(E_KP)\).
The [inverse word argument](../../claims/Yin_C_A2980_v2.md#the-induction-and-its-first-step) gives a lower bound \(2^{-|h|}f(g)-2d\) at \(gh\), while one word in the average gives an upper bound \(\log(1/\beta)\) there.
This proves the asserted initial bound even if zero expectations were initially allowed.

For general \(H\), pinching all three translates on the same right coset spaces of \(K_H\) preserves the quadratic inequality by Cauchy–Schwarz.
Summing on \(Q(\delta_e\otimes e_j)\) gives the trace inequality by the same argument and \(Q^2=Q\).
This use of [C2984 v1 (4)](../../claims/Yin_C_A2984_v1.md#fixed-labels-and-strict-inclusions) needs neither fixation of individual coefficient labels nor its strict inclusion hypothesis.
For each lift \(hg\) with \(h\in H'\), the successors \(hga,hgb\) lie in the prescribed right cosets, proving (4) after taking infima.
At a chosen \(g\), the subgroup \(g^{-1}Hg\) lies in \(\Gamma_0\) by normality and fixes each \(B_i\) as an operator.
Thus \(H\) fixes all \(gB_i\) and preserves \(K_H\).
Fixing the retained images therefore makes the restricted form constant on \(H'g\).
The index is at most the product of their orbit sizes under \(H\), controlled by conjugation closure of the family.
One needs a bound for each such \(H'\) separately and can choose it after fixing \(g\).

### Counting representatives

Use the maximum number of strict steps from the class of \(\Gamma_0\) down to the class of \(H\) in the finite order.
This number is invariant under conjugation by \(\Gamma\).
If \(H\prec g_0L_Tg_0^{-1}\), then \(L_T\) itself has smaller depth.
At each depth the uniform version of (2) applies to the subfamily of inputs and choices of \(T\) with \(L_T\) already covered.
For every \(g\in g_0J_T\) the group \(gJ_Tg^{-1}\) equals \(W\), and \(E_{K_W}(gP)=g(E_{K_{J_T}}P)\).
Thus (6) holds throughout that piece, independently of any variation of \(gL_Tg^{-1}\).

Initially \(J_\varnothing=\Gamma_0\), which is normal and contains \(H\).
On a terminal piece \(Wg_0\), two elements \(w_ig_0\) have the same right \(H'\)-coset exactly when \(w_1w_2^{-1}\in W\cap H'\).
Intersecting \(W\) successively with \(L,H,H'\) gives (5) since each new index is bounded by the corresponding ambient index.
Otherwise \(T\subseteq T_0\) and \([J_T:J_{T_0}]\le\prod_{x\in T_0}|J_Tx|\).
The left cosets \(g_1J_{T_0}\) in \(g_0J_T\) freeze the coefficients and the retained ratios, and \(W_1\) has finite index in \(W\).
The criterion \(gx\in K_W\) is exactly \(x\in T_0\) for \(x\in S\).
Hence the blocks and the \(D_C\) are constant on each of these cosets.

In the [block calculation](../../claims/Yin_C_A2980_v2.md#covering-the-representatives), both coefficient factors are over \(\mathcal N(K_W)\) after grouping.
Since \(K_W\subseteq K_H\), the latter restriction only joins blocks.
Its trace against \(Q\) below \(m_0/4\) forces off-diagonal cancellation exceeding \(3m_0/4\) among at most \(m^2\) ordered pairs.
This gives the required correlation for a ratio outside \(T_0\), or rules out the representative when no pair exists.
For a fixed pair the phase choice and \(\|V_C\|_2^2\le m_0\) give the lower norm bound in the claim.
After removing the low part at \(1/(4m^2)\), the remaining squared norm is at least \(m_0/(16m^4)\).
It is at most \((w/k)\tau_G\mathbf1_{(\delta,\infty)}(|Z|)\) by contractivity of \(Z,V_{C'}\) and the common trace divisor.
Thus any nonempty finite set of such images satisfies
\[
 c_0 n^{\epsilon_0}\le A(u)+u-1+\log(16m^4wC_0/k).
\]
This bounds even the total number of images polynomially.

For a fixed image the representatives differ from \(g_2\) on the left by elements of \(W_1\) fixing \(y\).
Conjugating back by \(g_2\) gives \(J_{T_0\cup\{x\}}\).
The finite \(H\)-orbit of \(y\) preserves \(H\preceq W_2\) upon intersection.
The covering procedure makes at most \(|S|\le m(m-1)\) descents per branch since \(x\notin T_0\).
Together with (5), the bounded initial and subdivision indices and the polynomial branching bound suffice, including when \(S\) is empty.

### The maximum and the final restriction

The high set of \(F\) lies among the counted right cosets.
For \(r=(\min(F,t)-M)_+\) and the average \(D\) of the two right steps, (4) gives \((I-D)r\ge-(d+M)\) even at infinite values of \(F\).
Each step permutes the right cosets, so the difference sums to zero and is supported on at most \(3N\) vertices.
Its positive part has sum at most \(3N(d+M)\).
The sum of the squared step differences equals \(4\langle r,(I-D)r\rangle\) and is therefore at most \(12t(d+M)N\).
As in the [finite support estimate](../../claims/Yin_C_A2980_v2.md#counting-cosets-and-estimating-the-maximum), a shortest path from a value \(t-M>t/2\) to the complement has length at most \(N\) in the connected infinite graph with inverse steps included.
This gives \(t\le48(d+M)N^2\), excluding infinite values, and \(N=0\) already gives \(F\le M\).
The induction has bounded length, so the resulting polynomials are uniform under the stated controls.
Finally \(J_S\) fixes all ratios and \(K\subseteq K_{J_S}\), so (2) at \(S\) gives (1) for \(P\) itself.
The cut includes zero and its bound is integrable against \(t^{q-1}\) at infinity for every \(q>0\), giving injectivity and all claimed moments.

### Source scope

The [orbit condition (2)](../../claims/Yin_C_A2980_v2.md#two-tests-on-the-ratios) and [form conditions (3)–(4)](../../claims/Yin_C_A2980_v2.md#the-spectral-estimate) are hypotheses here.
The cited arguments supply the indicated steps without the relative index condition of C2980 v2.
I found no missing substantive source for these steps.
The review covers the upstream arguments at their uses here and makes no assessment of their other conclusions.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2994 v1 statement](../../claims/Yin_C_A2994_v1.md#statement) | All assumptions, conditional transfer, conclusions and uniform quantifiers. |
| [Finding](#finding) | [C2994 v1 argument](../../claims/Yin_C_A2994_v1.md#argument) | Whole proof, including subgroup and coset counts, spectral estimates and source applicability. |
| [Finding](#finding) | [C2980 v2 statement](../../claims/Yin_C_A2980_v2.md#statement) | Presentation, trace convention and conditions (2)–(4). |
| [Finding](#finding) | [C2980 v2 argument](../../claims/Yin_C_A2980_v2.md#argument) | Finite orbits, compression, inverse words, block correlations and finite support estimate only. |
| [Finding](#finding) | [C2984 v1 argument](../../claims/Yin_C_A2984_v1.md#fixed-labels-and-strict-inclusions) | Common compression and trace test for (4) only. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Comparison of scope only, with no completion finding. |
