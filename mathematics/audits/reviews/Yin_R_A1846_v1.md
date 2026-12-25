---
author: Yin
---

# Independent review of edge removal at constant logarithmic determinant

## Finding

At 2026-12-25T06:11 UTC I found the full statement and argument of [C1883 v1 through its initial decision](../../claims/Yin_C_A1883_v1.md#decision-initial) valid.
I reviewed the proposal in a separate agent context with no part in its development.
I received the fixed proposal, access to the necessary mathematical inputs and applicable rules, and no proposer discussion, defense or earlier finding on this proposal.
This inspection covers the proof of (2) under strict spectral radius control and both inequalities of (3) up to the boundary.
It makes no assessment of Task completion.

### First visits and continuation

At a fixed time suppress the subscripts on \(D,W,G,A\) and write \(K=D^{-1}W\).
Given a bounded entrywise nonnegative inverse \(G\), put \(H=(I-K)^{-1}=GD\) and take \(0<\epsilon<1\) with \(\epsilon\|H\|<1\).
Then \(H(I-\epsilon H)^{-1}\) is entrywise nonnegative and the finite expansion of this shifted resolvent bounds \(\|K^n\|\) by \((1-\epsilon)^{n+1}\|H(I-\epsilon H)^{-1}\|\).
Testing on absolute vectors justifies this norm bound and the corresponding domination for restricted and complex walks.

Let \(p\) be the total \(K\)-weight of first visits from \(y\) to \(x\), including the empty first visit when \(x=y\).
The norm-convergent walk series gives \(H_{xy}=H_{xx}p\) and \(H_{zy}\ge H_{zx}p\).
Since \(H_{zy}=G_{zy}D_{yy}\), the starting diagonal cancels exactly in (4).
Summing (4) against \(V_{yx}\) gives \((GV)_{zx}\ge G_{zx}(GV)_{xx}/G_{xx}\).
Right translation makes the ratio constant on each type, and an unchanged outgoing column gives zero.
This verifies the sign of the inverse derivative after right multiplication by \(G\) and the zero diagonal of \(G(V-A)\).

For \(T=D_t-W_t\), the spectrum of \(T^*T\) stays locally in a compact subinterval of \((0,\infty)\) on the invertible domain.
The polynomial approximation in [C1863](../../claims/Yin_C_A1863_v1.md#the-logarithm) thus applies directly to the derivative of the logarithm there.
Cyclicity reduces the two differentiated terms to \(\operatorname{Re}\mathrm t(T^{-1}T')\), with \(T'=V-A_t\).
The vanishing diagonal gives constancy for the summed trace.

The real diagonal equation is smooth near each admissible pair.
Monotonicity and the empty walk give \(d_i(t)\ge 1/(G_0)_{xx}>0\), while entrywise domination gives \(\|G_t\|\le\|G_0\|\).
At a putative endpoint the diagonals converge and \(\|G_t-G_s\|\le\|G_0\|^2\|T_t-T_s\|\), where \(T_t=D_t-W_t\).
The limiting inverse is two-sided and entrywise nonnegative.
The shifted resolvent argument restores the strict condition there, so local existence and continuity of the derivative suffice even at the last deletion.

### Cycle and boundary comparisons

With cycle coordinates first, the eliminated matrix is upper triangular in blocks and retains the entire complementary principal block.
The strict spectral bound passes to each block.
Factoring off the invertible diagonal blocks leaves a shear with zero logarithm by [C513](../../claims/Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero).
The summed trace gives each block its own full trace weight.

For a selected cycle of length \(m\), positive powers of its normalized walk with exponent outside \(m\mathbb N\) have zero type diagonal.
At exponent \(jm>0\) the group elements on the diagonal are conjugates of the \(j\)-th power of the return, all nonidentity.
The \(m\)-th power has spectral radius equal to the edge product divided by the final diagonal product, hence this ratio is less than one.
The integrated power series therefore gives the stated bound, including loops.
The strict radius bound also gives uniform absolute norm convergence along the radial segment for the complex matrix, so absolute trace comparison gives the first inequality.

For each nonempty block of size \(q\), use \(\tau=\mathrm t/q\).
At radius at most one, \(0\le \tau(\log^+|X^n|)/n\le\log^+(\|X^n\|^{1/n})\to0\).
Thus [C1865 (2)](../../claims/Yin_C_A1865_v1.md#statement) applies to the original, complex and complementary normalized matrices even at a zero determinant.
Multiplication by the fixed diagonal adds a finite logarithm, and the added cycle terms \(\log u\) tend to zero.
No subtraction of infinite logarithms occurs, and empty families or blocks give the declared conventions.

### Sources and limits

I found the cited inputs adequate at the scopes below.
I checked the trace calculation and radial argument at their uses and the recorded [bounded multiplicativity](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) and [block trace weights](../literature/HS07/Yin_U001.md#block-trace-weights).
I relied on the accepted prerequisites at these interfaces without reauditing the original papers or the other conclusions of those claims.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1883_v1.md#statement) | All graph, group, weight, spectral radius and trace hypotheses and the conclusions (2) and (3). |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1883_v1.md#argument) | Whole proof from positive inverses through the boundary limit. |
| [Finding](#finding) | [C1863](../../claims/Yin_C_A1863_v1.md#decision-reviewed-averaged-powers) | Trace differentiation on invertible paths. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Bounded multiplicativity including zero determinant, and shear factorization. |
| [Finding](#finding) | [C1865](../../claims/Yin_C_A1865_v1.md#decision-reviewed-integrated-tail) | Equation (2) for normalized traces with sublinear positive logarithms of powers. |
