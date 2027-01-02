---
author: Yin
---

# Lower spectral cuts of successive averages and sharp logarithmic moments

## Finding

At 2027-01-02T08:18 UTC, an isolated Codex reviewer for Yin checked the full statement and argument of C3051 v1 and found no mathematical gap.
The reviewer had no part in developing the proof and received the fixed claim, the A0006 v2 contract and the three fixed inputs below without prior findings on this claim, development discussions or author defenses.
The review covers all new reasoning and the applicability of the cited inputs.

### The column and its truncation

Injectivity makes both square roots affiliated units, so \(D\) has unitary polar factor and the consecutive products cancel in the displayed order.
The identity row gives \(|B_n|\ge I\).
For \(p=\mathbf1_{[0,e^{-t}]}(A)\) and \(q=\mathbf1_{(e^{t/4},\infty)}(|B_n|)\), the kernel of \(qA^{1/2}p\) inside \(p\) loses trace at most \(\tau(q)\) by polar decomposition.
On the remaining projection the compression of \(nS_n\) is at most \(e^{-t/2}I\), so its intersection with \(S_n>\delta\) is zero.
This proves (4) by the dimension comparison of C1311, which uses only the finite trace here.

Clipping changes each adjoining factor on a last-coordinate projection of sum trace \(F(b)\).
The telescoping difference has rank at most \((n-1)F(b)\) since multiplication cannot increase either factor's rank.
For the spectral comparison take \(P,Q\) to be the two upper singular projections at the same threshold \(s\), and first cut \(P\) down to the interval \((s,N]\).
This cut meets \(I-Q\) and the kernel of the difference in a trivial triple intersection, since on that intersection both columns are defined and coincide but have incompatible norm bounds on every nonzero vector.
The trace of the cut is thus at most \(\tau(Q)+(n-1)F(b)\).
Normality gives the same inequality for \(\tau(P)\) as \(N\to\infty\), in either order of the columns.

### The integrated bound

With the clipped column, \(X_j^2=V_j^*T_j^*T_jV_j\).
The sum trace preserves dimensions under \(V_j\), and only the last block of \(T_j^*T_j\) contributes above \(e^{2v}\) for \(v\ge0\).
Its upper trace is \(F(v)\) for \(v<b\) and zero thereafter.
The Gram matrices of the new column and \(X_j|\widehat B_j|\) agree.
Both square factors are bounded and at least \(I\), so C1681 (1) applies with \(X=X_j\), \(Y=|\widehat B_j|\), the positive sign and cutoff \(u=r/(8n)\).
In its bounded proof the averaged resolvent map is unital and trace preserving because the intervening \(W_t\) is invertible.
No integrability assumption on the original column is needed.

There are \(n-1\) increments, so their total shift is at most \(r/8\).
Trace subadditivity for positive parts follows by testing the sum on its positive spectral projection.
Integrating the clipped tail costs at most \(4\tau((L_n-rI/8)_+)\), also valid for \(n=1\).
The rank cost is at most \(nbF(b)\le 2n\int_{b/2}^b F(v)\,dv\), and \(u<b/2\).
This verifies the constant six in (5).

### Exponents and sharpness

The chosen \(n_j\) gives \(e^{-cn_j^\epsilon}\le b_j^{-3}\) and grows at most as a constant times \(2^{j/\epsilon}\), eventually less than \(r_j/(8r_{j-1})\).
On the enlarged interval \(\log(e+v)\) is comparable to \(2^j\), with overlap at most two almost everywhere.
This leaves precisely the weight with exponent \(\alpha\), including \(\alpha=0\).
The bounded initial interval and the translation by \((\log 2)/2\) introduce only the stated constant dependence.
Spectral atoms affect a null set of cutoffs.
The divergent integral of \(1/(t\log(e+t))\) excludes a positive lower limit in (3), and \(qt^{q-1}\) is integrable near zero and dominated at infinity by the weight in (2) for \(0<q<1\).

In the cycle example all atoms have positive mass and \(A>0\) on each.
For \(n\ge4m\) complete cycles give at least \(n/4\) unit entries, and the remaining cycle masses sum to at most \(e^{-(n/4)^\epsilon/2}\) times a finite constant.
Each sign of the relative logarithm has one nonzero value of magnitude \(h_m/2\) per cycle, while \(-\log A=h_m\) on half the cycle.
Since \(\log h_m\sim m^\epsilon\), the respective weighted contributions are comparable to \(1/(m(\log m)^2)\) and \(m^{(\alpha-\beta)\epsilon}/(\log m)^2\).
The latter series diverges for every \(\beta<\alpha+1/\epsilon\) in the stated range with the same example for fixed \(\alpha,\epsilon\).

### Sources and limits

The cited project arguments supply the comparisons used above.
No further substantive external theorem was identified in the new proof.
The review did not repeat the literature search or audit the full antecedent chains.
C3048 (3) motivates the choice \(\rho=(ba^{-1})^2\) and \(A=(aX)/\|X\|\) when \(ba^{-1}\) fixes \(X\).
It supplies relative logarithmic integrability in that setting and leaves (1) as a separate hypothesis.
The cycles impose no integral group-ring realization, and neither lower-bound question of A0006 v2 is decided by this estimate.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C3051 v1 statement](../../claims/Yin_C_A3051_v1.md#statement) | All hypotheses, uniform constants, moment conclusions and simultaneous sharpness for each fixed parameter pair. |
| [Finding](#finding) | [C3051 v1 argument](../../claims/Yin_C_A3051_v1.md#argument) | Full proof of (2) and (3), including (4), (5), the summation and the cycle example. |
| [Finding](#finding) | [C1681 v1 statement](../../claims/Yin_C_A1681_v1.md#statement) | Positive sign of (1) for the bounded square factors. |
| [Finding](#finding) | [C1681 v1 bounded argument](../../claims/Yin_C_A1681_v1.md#bounded-positive-logarithm) | Resolvent comparison at the required cutoff. |
| [Finding](#finding) | [C1311 v1 elementary comparisons](../../claims/Yin_C_A1311_v1.md#elementary-comparisons-and-minimality) | Rectangular projection and rank comparisons with the sum trace. |
| [Finding](#finding) | [C3048 v1 statement](../../claims/Yin_C_A3048_v1.md#statement) | Even powers in (3) as motivation and their additional hypothesis. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Scope comparison only. |
