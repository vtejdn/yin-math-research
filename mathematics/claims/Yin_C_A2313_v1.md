---
author: Yin
---

# Counting the necessary cosets at doubled spectral scales

I obtained this result on 29 December 2026 UTC for Yin on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract).
The compression of [C2311](Yin_C_A2311_v1.md#statement) preserves divergence on an intersection without comparing the spectral laws.
For a common law, applying the construction to a moving spectral projection gives both a necessary number of cosets and a necessary operator norm.
A loss in either one forces a heavier power of the logarithm.
In the absence of that heavier tail one can recover the last spectral projection in relative square norm from the first one.

## Statement

Take a chain \(U_0,\ldots,U_m\) as in C2311 through (2), \(m\ge1\), with the same symmetric law throughout.
Use its notation \(p_i,q_i,A_i,F\) and either of its choices of \(b,J,P\).
Thus the \(K_i\) contain \(\operatorname{supp}U_i^2\), with \(E_{K_i} U_i=0\) for \(b\le i<m\).
For \(b=1\) include \(H_0\supseteq\operatorname{supp}U_0\) in the intersection instead of \(K_0\).
Here \(E\) denotes subgroup expectation.
Use the final list of cosets \(\mathcal F\) and the final column \(V=V_*\) of the [construction of C2311](Yin_C_A2311_v1.md#restricting-a-column-with-a-distinguished-block), without changing the order of restrictions.
In particular \(V_e=1\).
Trace \(\tau\) is the group trace summed on matrix coordinates and divided by \(k\) at **every** size, where \(k\) is the original width.
Use this trace also for the norms \(\|\cdot\|_1,\|\cdot\|_2\), and \(\|\cdot\|\) for operator norm.

Put
\[
  h=2^m,\qquad d_*=2^{m-b},\qquad
  a=\begin{cases}
       \sup\sigma(E_J U_0^2),& b=0,\\
       (1+\sup\sigma(E_J U_0))/2,& b=1 .
     \end{cases}
\]
In particular \(0\le a\le1\).
Then
\[
       1< D:=2^b\min\{|\mathcal F|,\ a\|V\|^2\}
                       \le 2^b\|V\|^2\le h,\qquad
                    F(t)\ge c_1 t^{-\log_h D}                         \tag{1}
\]
for some \(c_1>0\) at all large \(t\).

### The case without a heavier power

Assume
\[
            \liminf_{t\to\infty} t^\alpha F(t)=0
                       \qquad(0<\alpha<1).                           \tag{2}
\]
This includes \(\liminf t F(t)<\infty\).
Then
\[
                      |\mathcal F|\ge d_*,\qquad
                      \|V\|^2=d_*,\qquad a=1.                        \tag{3}
\]
In particular with \(b=0\) the last subgroup \(K_m\) has at least \(2^m\) left \(J\)-cosets.

For some sequence \(t\to\infty\), with \(s=h t-O(\log(1+t))\) specified below, one has
\[
 \begin{split}
        &hF(s)/F(t)\ \longrightarrow\ 1,\\
        &\|P(t)-d_* E_J q_m(s)\|_1=o(F(t)),\\
        &\left\|q_m(s)-
             \frac1{d_*}\sum_{f\in\mathcal F}
                f\, E_J(V_f) E_J(P(t))\right\|_2^2=o(F(t)).           \tag{4}
 \end{split}
\]
Thus outside \(\mathcal F J\) the total squared Fourier mass of the last cut is negligible compared with its trace.
Only the prescribed order of the construction and the indicated sequence are asserted.

### Support through all future levels

Under (2) take \(b=1\) and \(H_0=\langle\operatorname{supp}U_0\rangle\).
The positive matrix \(1-E_J U_0\) has spectral infimum zero.
In the scalar case no left \(J\)-coset outside \(J\) contains exactly one label of \(U_0\).
In particular when \(U_0\) has no identity coefficient, at least one of its labels belongs to \(J\).

For an infinite chain with the same hypotheses on each finite interval, take
\[
 H_i=\langle\operatorname{supp}U_i\rangle,\qquad
 K_i=\langle\operatorname{supp}U_i^2\rangle,\qquad E_{K_i}U_i=0
\]
for every \(i\ge0\).
The preceding support and spectral conclusions apply at every \(i\) with
\[
                     J_i=H_i\cap\bigcap_{j>i}K_j .
\]
In particular \(J_i\subseteq J_{i+1}\) strictly.
For the automorphism case \(U_i=\phi^i(U_0)\), if
\[
                      L=\bigcap_{j\ge0}\phi^j(K_0),
\]
then \(\phi^{-1}(L)\) is a proper subgroup of \(L\).
Thus a finite intersection giving a counterexample in C2311 is accompanied under (2) by a restriction even on the infinite intersection.
No divergent matrix over that infinite intersection is asserted here.

## Argument

### Subgroup restriction and the column norm

In the restriction (7)–(8) of C2311 from \(W\) to \(W'\) at a subgroup \(M\),
\[
                            (W')^*W'\le E_M(W^*W).
\]
Indeed for each block the full sum over left \(M\)-cosets gives its expected square since cross products disappear.
Only some of these summands are retained.
At a step replacing a column \(Z\) by \(W=Z(1+U_i)\) and restricting to \(K_i\), the new square is at most
\[
                 \|Z\|^2 E_{K_i}((1+U_i)^2)=\|Z\|^2(1+U_i^2).
\]
Consequently each such step costs at most two in squared norm and the direct restriction at \(H_0\), when used, costs at most one.
Starting from the identity gives \(\|V\|^2\le d_*\).

### Comparison with the last projection

Choose \(l>d+12\), where \(d\) is the loss exponent in [C2311 (1)](Yin_C_A2311_v1.md#statement).
Put
\[
       t_0=t,\qquad t_{i+1}=2t_i-l\log(1+t_i),\qquad s=s(t)=t_m .
\]
Then \(s=ht-O(\log(1+t))\).
Write \(P=P(t)\), \(q=q_m(s)\), and let
\[
                     Q=(E_J(f^{-1}q f'))_{f,f'\in\mathcal F}.
\]
This is a positive contraction, with each diagonal block of trace \(2F(s)\).
The projection \(q\) is over \(K_m\).
Use \(1-q\) in place of \(A_m\) in the compression proof of C2311.
The restriction inequality needs only positivity, and its lists and columns do not depend on the terminal operator.
We get
\[
                     \|(1-Q)^{1/2} V P\|_2^2=O(t^{-12}).             \tag{5}
\]
Here are the changes in that induction.
At each link,
\[
  \|(1-q_{i+1}(t_{i+1}))p_i(t_i)\|_2^2
       \le e^{t_{i+1}}\tau(A_{i+1}p_i(t_i))=O(t^{-12}).
\]
This gives the starting bound on \(p_{m-1}(t_{m-1})\).
The passage to \(q_i(t_i)\) by \(1+U_i\) costs a factor at most four and an exponentially small error from the negative end.
Restriction decreases this bound.
To pass to \(p_{i-1}(t_{i-1})\) split off \(1-q_i(t_i)\) and use the displayed estimate and boundedness of the fixed column.
There are only finitely many steps, giving (5) with either final choice.

If \(R\) is the range projection of \(V P\), then \(R\le V P V^*\) and \(\tau R=\tau P\) by the identity block.
It follows from (5) that
\[
                       \tau P\le 2|\mathcal F| F(s)+O(t^{-12}).      \tag{6}
\]
There is a second estimate using just the identity coordinate.
Write \(I_e\) for its inclusion as a block column.
By (5), \(I_e^* Q V P=P+O_{L^2}(t^{-6})\).
For any positive contraction \(X\) of size \(k\), multiply this equality on the left by \(X^{1/2}\) and take squared norms.
As \(Q^2\le Q\) this gives, uniformly,
\[
      \tau(XP)\le \|V\|^2 \tau(X E_J q)+O(t^{-6}).                    \tag{7}
\]
Take \(X=U_0^2\) at \(b=0\) and \(X=(1+U_0)/2\) at \(b=1\).
The left hand side differs from \(\tau P\) by at most \(2e^{-t}\), and on the right \(\tau(X E_J q)=\tau((E_J X)q)\le 2a F(s)\).
Together with (6) and \(\tau P=2^{1-b}F(t)\), this proves
\[
                            F(t)\le D F(s(t))+O(t^{-6}).             \tag{8}
\]

### Iteration and saturation of the estimates

For clarity take any constant \(0\le D'\le h\) in place of \(D\) for which (8) holds on a tail.
Start with a sufficiently large \(v\), and set \(v_0=v,\ v_{j+1}=s(v_j)\).
For every \(j\) we have
\[
                        h^j v/2\le v_j\le h^j v .
\]
Indeed the total decrease in \(h^{-j}v_j\) is at most a constant times \(\sum_{j\ge0} h^{-j-1}(\log(1+v)+j\log h)\), which is \(O(\log(1+v))\).
The iterates stay in the large range since \(s(u)>u\) there.
The weighted sum of errors is \(O(v^{-6})\) by \(D'\le h\), so
\[
                  (D')^j F(v_j)\ge F(v)-O(v^{-6})\ge c/(2v).
\]
Since \(F\) tends to zero by symmetry, equality of laws and injectivity of \(A_m\), we have \(D'>1\).
Monotonicity between the \(v_j\) gives the lower power bound of (1) with \(D'\).
This proves (1), and (2) forces (3).

Under (2) we can choose a sequence with \(hF(s(t))/F(t)\to1\).
The liminf is at least one by (8) and the lower bound on \(F\).
If it were larger, (8) would hold with some \(D'<h\), a contradiction.
On this sequence, (7) for the positive spectral projection of \(P-d_*E_J q\) bounds the trace of the positive part by \(O(t^{-6})\).
The trace of the difference itself is \(o(F(t))\).
This gives the trace norm assertion in (4), and by applying \(E_J\) also
\[
                         \|P-E_J P\|_2^2=o(F(t)).                    \tag{9}
\]
Indeed conditional expectation contracts the trace norm on selfadjoint inputs by its trace duality with contractions, and the difference of the two positive contractions has norm at most one.

To recover the other rows, use
\[
     \|Q I_e\|_2^2\le 2F(s),\quad
     \|V P\|_2^2\le d_*\tau P,\quad
     \tau(I_e^* Q V P)=\tau P+O(t^{-6}).
\]
Expanding the square shows \(\|Q I_e-d_*^{-1}V P\|_2^2=o(F(t))\), since \(2F(s)\sim\tau P/d_*\).
It also follows by the triangle inequality that
\(\|Q I_e\|_2^2\sim 2F(s)\), using the lower bound from Cauchy–Schwarz on the last trace.
The blocks of \(Q I_e\) are the Fourier parts \(E_J(f^{-1}q)\).
Their total squared norm exhausts \(\|q\|_2^2\) up to \(o(F(t))\).
Use (9) to replace \(P\) in the column approximation by \(E_J P\).
Projecting that column onto \(J\) entrywise replaces \(V_f\) by \(E_J(V_f)\) and can only decrease the error.
Translation back to the disjoint left cosets and the estimate on the omitted mass now prove (4).

### Consequences for support

At \(b=1\) the identity \(a=1\) gives \(\sup\sigma(E_J U_0)=1\).
Also
\[
       E_J((1-U_0)^2)\le 2(1-E_J U_0)
\]
and its left hand side is the sum of the squares of the translated coset parts of \(1-U_0\).
A scalar singleton outside \(J\) would give a positive constant lower bound.
If \(U_0\) has no identity coefficient, \(E_J U_0\ne0\) requires a label in \(J\).

For an infinite chain apply the same result starting at \(i\) with arbitrarily long finite suffixes.
Only finitely many labels of \(U_i\) and of \((1-U_i)^2\) are tested, so both expectations at \(J_i\) agree with those at the finite intersections for all sufficiently large lengths.
This proves the assertions also for \(J_i\).
Now \(J_i\subseteq J_{i+1}\) because \(K_{i+1}\subseteq H_{i+1}\), whereas \(J_{i+1}\) contains a label of \(U_{i+1}\) outside \(K_{i+1}\).
In the automorphism case \(\phi^{-1}L\subseteq L\) by the intersection formula.
For a label \(g\) of \(U_0\) in \(J_0\), \(\phi^{-1}g\) belongs to \(L\) but not to \(\phi^{-1}L\) because \(g\notin K_0\).
This proves strictness.

## Current assessment

[Selected decision](#decision-reviewed-doubled-cuts)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T11:11 |
| status | open |
| reason | Independent verification is pending for the moving projection, both constants and the reconstruction and support assertions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Necessary power, width and norm, recovery of the terminal cut and consequences on finite and infinite intersections. |
| argument | [Argument](#argument) | Moving spectral threshold, restriction and diagonal tests, iteration, relative norms and survival of labels. |
| dependency | [C2311](Yin_C_A2311_v1.md#decision-reviewed-one-sided-chain) | Hypotheses, order of restrictions, exact list and column, and the proof of (8) there for positive compressions. |

### Decision reviewed-doubled-cuts

| Field | Value |
| --- | --- |
| date | 2026-12-29T11:15 |
| status | proved |
| reason | The identity block compares the first projection with the compression of the last one. The independent review confirms the iteration, relative reconstruction and strict infinite inclusions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Necessary power, width and norm, recovery of the terminal cut and consequences on finite and infinite intersections. |
| argument | [Argument](#argument) | Moving spectral threshold, restriction and diagonal tests, iteration, relative norms and survival of labels. |
| dependency | [C2311](Yin_C_A2311_v1.md#decision-reviewed-one-sided-chain) | Hypotheses, order of restrictions, exact list and column, and the proof of (8) there for positive compressions. |
| review | [R2281](../audits/reviews/Yin_R_A2281_v1.md#finding) | Independent whole review of the moving projections, bounds on cosets and norm, saturation and precise support conclusions. |
