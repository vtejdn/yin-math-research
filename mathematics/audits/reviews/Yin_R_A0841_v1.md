---
author: Yin
---

# Independent review of the power estimate for small nonzero singular values

## Finding

At 2026-12-20T06:52 UTC I completed the initial independent review for Yin of the [candidate registered at 2026-12-20T06:49 UTC](../../claims/Yin_C_A0884_v1.md#decision-initial).
I was a separate agent with no role in developing the proof.
I read the statement, argument, applicable rules, mathematical inputs and [Task contract](../../tasks/Yin_T_A0009_v1.md#contract) before consulting the reviews of the supporting claims.
I received no previous finding on this candidate, proposer discussion or author defense.

The entire statement follows for every nonzero list of rectangular scalar coefficients under the stated bounded dual hypothesis.
In particular the bound controls the remainder after subtracting the exact zero atom, even for a singular pencil.
For square pencils this quantifies the limits in (A4) on this class.
The constants depend on the indicated bounds and on the coefficient list through \(\kappa\).
This finding makes no completion judgment on the Task.

### Kernel and exponent

With coefficient algebra \(\mathbb C\), the rank of the row in C883 is ordinary complex rank and the trace of the input identity is \(n\).
In its dual argument, pairing a trace-class cycle with \(V_0D_jW_0\) for \(V_0,W_0\in\mathcal N'\) gives the matrix element between \(V_0\Omega\) and \(W_0^*\Omega\), with the latter as test vector.
Cyclicity applies since every product has a trace-class factor, and right multiplication makes both sets dense.
Thus C883 (2) holds without any generation hypothesis.
For \(K=\pi_{\ker T}\), the two losses in C883 (3) vanish at \(q=s(E(K))\).
Indeed \(qK=K\), and the vacuum compression there makes the output cokernel of \(Tq\) annihilate all \(A_iq\), including \(A_0q\) by subtraction.
This proves the stated value of the atom.
Equivalently, the restriction to any \(p\) gives the lower bound on nullity by factoring \(Tp\) through the coefficient row, and the argument below bounds \(\mathrm t(P)-\beta\) without presupposing equality.

The choices \(p=0,I\) give \(\beta\ge\max(0,n-m)\), and equality \(\beta=n\) would require all coefficients to vanish.
The defining pairs for \(\kappa\) form a compact set containing \((I_n,I_m)\), since ranks are traces on projections.
A simultaneous zero would force the row rank to be at most \(m-\operatorname{rank}r\), contradicting the maximum.

When \(s>0\), the mean eigenvalue of \(E(P)\) is at least \(u\).
The threshold \(b^2 u w_j^2\) is strictly below \(u\), so capping at \(u\) preserves the strict lower bound before the first gap.
In \(w_j\ge u(bu)^{e_j}\) the recurrence is \(e_1=0\), \(e_{j+1}=2+2e_j\).
This gives \(e_k=2^k-2\), hence
\[
 \delta/4\ge (a/(4b))(bu)^{2^{k-1}}
          =2\sqrt n\,B(bu)^{2^{k-1}}\ge(bu)^{2^{n-1}} .
\]
The chosen gap is strict between \(\lambda_k\) and \(\lambda_{k+1}\) since \(b^2u w_k^2<w_k\).

### Restriction and dimension

The discarded trace is at most \(16B^2 n\lambda_{k+1}/\delta^2\le w/4\).
On \(P'H^n\) the norm loss through \(I-p\) is at most \(\delta/(4B)\), giving (5), and positivity bounds the norm of the compressed expectation of the discarded projection by the same trace loss, giving (6).
The lower bound \(\sqrt{1-(\delta/(4B))^2}>1/2\) for \(p\) there makes \(pP'H^n\) closed with projection \(F\) of trace \(\mathrm t(P')\).

Put \(h=1_{(\delta,\infty)}(|Tp|)\le p\).
The bound \(\|Tp\xi\|\le\delta\|\xi\|\) on \(FH^n\) implies \(F\wedge h=0\), since every nonzero vector in \(hH^n\) satisfies the strict reverse inequality.
Thus \((p-h)F\) has initial support \(F\) and final support dominated by \(p-h\).
Polar decomposition gives \(\mathrm t(h)\le k-\mathrm t(P')\) even if \(Tp\) has a kernel.
The matching output projection above \(\delta\) is \(I_m-Q\), of trace \(\mathrm t(h)\).
Consequently \(\operatorname{rank}r\ge m-k+\beta+s/2-w/4>m-k+\beta\), since \(w\le s\).
Integrality gives exactly the constraint for \(\kappa\).

### Coefficient bounds

The commutator is in the order \([x_j,D_i]\).
For \(i>0\) the tested operator is \((QJ_m)A_i(P'J_n p)^*\).
The two Gram matrices are \(Z\) and \(pE(P')p\).
The partial isometries preserve the norm of the middle product of their square roots with \(A_i\), since the respective supports already contain its final and initial spaces.
The commutator estimate is at most \(D(\delta+\delta/2)\le2D\delta\).
Inverting the second square root on \(p\) incurs at most \(2/\sqrt{3w}\), giving \(4D\delta/\sqrt{3w}\le3D\delta/\sqrt w\).

Right multiplication by \(x_i\) has norm at most \(\|x_i\|\) by traciality, agrees with left multiplication on \(\Omega\), and commutes with the entries of \(Q\).
Thus the bound for \(\|QJ_m A_0p\|\) is
\[
  \delta+3D\delta\sum_{i=1}^d\|x_i\|/\sqrt w\le 3DR\delta/\sqrt w .
\]
This covers a purely constant pencil as well.
Since \(Z\ge (s/(2m))r\), every tested coefficient has norm after compression by \(r,p\) at most
\(3DRa\sqrt{2m/n}=(3/16)\sqrt{2/n}\min(1,\kappa)<\kappa\).
The contradiction proves \(\epsilon>\delta/4\), hence \(u<b^{-1}\epsilon^{2^{1-n}}\).
Together with \(u\le1\) and the trivial case \(s=0\) this gives (1), including \(n=1\).

### Integrals and partial traces

The negative log integral is bounded by the sum of \(n\log(b^{-1})/\gamma\) up to the crossing point and \(n/\gamma\) thereafter.
The positive part is at most \(n\log B\).
The zero atom contributes exactly \(\beta\log\epsilon\).
At \(t>0\) the remaining excess is \(\tfrac12\log(1+\epsilon^2/t^2)\), the integral of \(\epsilon^2/(s(s^2+\epsilon^2))\) from \(t\) to infinity.
Tonelli applies by positivity.
After factoring out \(n/b\), the integrals below and above \(\epsilon\) are bounded by \(\epsilon^\gamma/\gamma\) and \(\epsilon^\gamma/(2-\gamma)\), finite for \(0<\gamma\le1\).

For (3), cycling the finite-rank factors in the squared Hilbert–Schmidt norm gives \(\operatorname{Tr}_n(A_i^*J_m^*WJ_m A_i J_n^*VJ_n)\).
The two terms after expanding the commutator each have norm at most \(D/\epsilon\) since \(t/\sqrt{t^2+\epsilon^2}\le1\).
The vacuum factorization bounds the rank of their difference by \(\operatorname{rank}A_i\), yielding (3) also for \(A_i=0\).

### Source scope

I checked the scalar rank argument against [R840](Yin_R_A0840_v1.md#finding), the [support calculation](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns) and its [relative inverse convention](../literature/JZ19/Yin_U001.md#regular-closure-definitions).
The [MSY23 dual pairing](../literature/MSY23/Yin_U005.md#definition-61-and-proposition-62-the-dual-system-route) extends here from finite rank to trace class by the cyclicity check above, with the [AMTS26 convention](../literature/AMTS26/Yin_U001.md#meromorphic-evaluation) for the cycle condition.
The fourth term in C637 (7) is half the sum of the expressions on the left of (3) in the square setting, consistently with [R587](Yin_R_A0587_v1.md#finding).
This is motivation only and supplies no dual hypothesis along the interpolation.
I found no missing source input at these uses.
I used the recorded source inspections without re-auditing original external proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0884_v1.md#statement) | All hypotheses, kernel dimension, positivity of the minimum and bounds (1)–(3) for every positive regularization parameter. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0884_v1.md#argument) | Whole argument including (4)–(6), restriction and polar decompositions, coefficient tests, integration and the finite-rank norm estimate. |
| [Finding](#finding) | [C883](../../claims/Yin_C_A0883_v1.md#decision-reviewed-largest-tensor-rank) | Scalar coefficient specialization, bounded dual implication and attainment at the support of the expected kernel. |
| [Finding](#finding) | [C637](../../claims/Yin_C_A0637_v1.md#decision-reviewed-linearization-and-free-ito-drift) | Normalization and order of factors in the fourth term of (7) as motivation only. |
