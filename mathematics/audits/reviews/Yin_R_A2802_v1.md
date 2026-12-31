---
author: Yin
---

# Independent review of division within the blocks of a transfer

## Finding

At 2026-12-31T20:48 UTC an isolated agent who had no part in developing the proof checked the full statement and argument of C2813 v1.
The agent received the fixed mathematical text, the specified inputs below and the Task contract, with no development discussion, author defenses or prior findings.
The identity generation and support bound in (3) hold, and (4) follows with the arithmetic conventions and stage restriction of C2811.
I found no mathematical gap in this deduction from the supplied inputs.

Each label of \(Y_i\) is \(g x_i^{-1}\), and the quotient of two such labels is \(g g'^{-1}\), so the choice of occupied representative leaves \(L\) unchanged.
Since \(L\le C\), equality of two \(x_i^{-1}L\) would identify the corresponding \(C x_i\).
In the component on \(L\), the matching terms therefore give \(X B_0=dI\) in that order.
For \(c z^m c^{-1}=z^l\) the identity
\[
 d^{-1}c(1-z^m)=\frac{1-z^l}{1-z}c
\]
is finite over \(L\) even for negative \(l\).
Thus the right multiplier preserves each \(u_b L\) in the finite product from C2804, and cancelling it in the affiliated algebra proves finiteness of each \(A_b d^{-1}X\) separately.
Substituting \(X B_0=dI\) gives the idempotent and all three stabilizations in (5), and the two-sided inverse from C2804 gives the last identity there.

The core \(N\) has index at most \(f!\).
Its nontrivial derived group is normal in \(L\), while in the abelian case the finite intersection of conjugates of \(Z\cap N\) still has finite index in \(Z\) by commensurability.
Either choice gives \(Z_q\subseteq N\) with abelian quotient.
Restricting to the kernel of the sign action in \(N\) costs a factor of at most two.
In \(K\), a lift of a torsion element has a central power and all its commutators are central, so their corresponding powers are trivial.
Torsion-freeness makes the lift central.
The torsion subgroup is finite by finite generation, so its preimage is torsion-free abelian with a cyclic subgroup of finite index and hence infinite cyclic.
This justifies \(t^m=z^q\) without a bound on \(m\).

On the left basis \(u\) the right action of \(1-z^q\) at an inverting representative has coefficient \(1-z^{-q}=-z^{-q}d'\).
The right action of \(1-z^{-q}\) there has the reciprocal correction \(-z^q\).
The product \(w\) in the proof is central in \(\mathbb QL\), so
\[
 wP'=\widehat B_q(1-z^{-q})\Delta^{-1}X'.
\]
Only the central scalar \(1-z^{-q}\) in \(\mathbb QK\) needs cancellation here.
This gives \(B'X'=d'P'\), with \(\Delta^{-1}\) on the output of \(\widehat B_q\), as also required for \(X'B'=d'I\).

I checked [BJ23, arXiv v1, Theorem 3.5 and the acyclicity calculation for complex (†), pp. 13–14](../../literature/pdf/BJ23--arxiv-v1.pdf#page=13).
The attribution matches the local exactness argument.
For the left regular module \(M=\mathbb QK\), the endomorphism ring is \((\mathbb QK)^{\mathrm{op}}\).
Evaluation at the unit identifies the source's right module \(\operatorname{Hom}(M,V)\) over this ring with the left \(\mathbb QK\)-module \(V\).
Both terms are projective and \(d'\) is central and injective on them by infinite order and the direct summand description.
Applying the next differential to a lift with image \(d'w\) and cancelling \(d'\) gives exactness modulo \(d'\).
No dual exactness or full faithfulness is needed or certified.

Field extension and projection to a fixed character preserve exactness.
At each subsequent specialization the variable minus its nonzero value is injective on every remaining summand of a free Laurent module.
Thus if a lifted cycle has differential \(u w\), then \(w\) is a cycle, and subtracting \(u\) times a preimage of \(w\) produces an actual cycle.
Exactness at the full module gives a rank sum of \(a\) at every point, including the generic point.
These are the matrix ranks because \(X'P'=X'\) puts the first image in the summand and \(P'B'=B'\) gives the second map the same image on the summand as on the ambient module.
Vanishing minors preclude either rank increasing from its generic value, which proves constancy separately for each character over all the required fields, including the case \(b=0\).

Every nonzero integral row costs at least one unit of the summed norm, and (1) excludes zero rows.
Consequently \(a\le 2Bf!\), and rewriting \(ug=cu'\) distributes the at most \(B\) terms per entry without duplication.
The bound of C2812 is increasing in \(a\) for \(B\ge1\).
For \(e\mid m\), the kernel of reduction is \((1-t^m)\subseteq(1-t^e)\) in \(\mathbb QK\), so the shorter-period congruence indeed lifts, including \(e=m\).
Centrality of \(t\) allows \(S_e(t)(1-t^e)=d'\) with every lifted coefficient kept on the left.
Using (7) and cancelling \(d'\) gives the claimed expression for \(v\).
Only \(\widetilde T\) enters the support count, since the basis change bijects coordinate-label pairs and \(E\) multiplies the output on the right.
Each \(t^e\) is nontrivial, and the left factors \(u_b\) in (5) preserve generation.

With \(s=s(B,f)\), the identity-generation bound of C2811 gives
\[
 \frac{P|J|}{M}\le \frac{2C_Bs}{\log 2}
 \bigl(\log(2+sC(1+D)^2)+s\log(2+s)\bigr).
\]
This is \(O_{B,f}(\log(2+D))\), including \(D=0\), and is bounded for \(D\le2\).
This uses C2811's estimate with \(|J|\) in place of \(|J|-r_s\) without inferring that the obstruction rank \(r_s\) vanishes.
I took the stated project inputs as given and did not re-audit their proofs.
The supplied C2811 statement refers out for its division tests and gate conventions, so I did not independently verify the identification of (3) with C2810 (1) or the gate word-length bound \(D\le2\) from the underlying definitions.
The [Task contract](../../tasks/Yin_T_A0006_v2.md#contract) concerns general determinant bounds, and this review establishes no Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2813 statement](../../claims/Yin_C_A2813_v1.md#statement) | All hypotheses, uniform support allowance, generation and arithmetic consequence at the stated input scope. |
| [Finding](#finding) | [C2813 argument](../../claims/Yin_C_A2813_v1.md#argument) | Whole proof from the specified inputs, including the sign action, exactness, specialization and lifting. |
| [Finding](#finding) | [C2804 factor](../../claims/Yin_C_A2804_v1.md#a-matrix-factor-and-the-commensurator) | Matching torsion-free factorization and cosets. |
| [Finding](#finding) | [C2804 blocks](../../claims/Yin_C_A2804_v1.md#separating-the-blocks-on-the-right) | Two-sided inverse and finite rational blocks as inputs. |
| [Finding](#finding) | [C2809 finite rows](../../claims/Yin_C_A2809_v1.md#finite-rows-on-the-two-sides) | Applicability of the component argument to \(L\). |
| [Finding](#finding) | [C2812 statement](../../claims/Yin_C_A2812_v1.md#statement) | Rank hypothesis, generators and numerical bound in (1). |
| [Finding](#finding) | [C2811 statement](../../claims/Yin_C_A2811_v1.md#statement) | Identity-generation estimate and equal-weight substitution, with the convention limits above. |
