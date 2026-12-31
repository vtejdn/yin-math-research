---
author: Yin
---

# Independent review of the finite inverse along expanding abelian quotients

## Finding

On 2026-12-31T14:40 UTC I independently checked the full statement and argument of [C2757 v1](../../claims/Yin_C_A2757_v1.md#statement) for Yin.
I worked in an isolated agent context outside proof development, with the fixed mathematical text, the dependency passages below and the original Task contract.
I consulted no earlier findings, development discussion or author response.

**The proof fails at (12).**
The proposed map on tails is well defined by propagation, and its values lie in the stated target since \(Y(Xu)\) has no positive part.
The kernel assertion requires a tail of a solution for \(X\) to be a tail of a solution for \(YX\) in the first place.
Multiplication by \(Y\) can move the output of \(X\) across zero, and changing the discarded part of the input need not remedy this.

This occurs even in the alternating product of (1).
Take \(G=\langle t\rangle\cong\mathbb Z\), \(\alpha(t)=t^2\), representatives \(1,t\), \(d=q=2\), \(k=1\), \(r=0\) and \(A=t^{-1}\).
Then \(Q_2(A)=1\), and (1) holds with \(D=1\), \(R=I_2\) and
\[
 L=\Phi(A)=\begin{pmatrix}0&1\\t^{-1}&0\end{pmatrix}.
\]
This is a permitted diagonal matrix times a permutation.
The characters \(\chi_i(t)=2^{-i}\) satisfy (2) with \(w_i(A)=c_i=u_i=2^{-i}\), giving \(M=8\).
At \(\chi=\chi_0\) take \(X=A\), \(Y=A^*\) and \(s=0\).
Here \(V=\mathbb C[t,t^{-1}]\) and \(XV=V\), so \(m_\chi(X)=0\).
The positive tails for \(X\) are exactly \(\mathbb C t\), while \(YX=1\) allows only the zero positive tail.
Thus (12) asserts
\[
  0=f_\chi(YX,0)\ \ge\ f_\chi(X,0)+f_\chi(Y,1)=1.
\]
The example refutes the auxiliary inequality.
It satisfies (4) and gives zero on both sides of (13) at \(s=0\).
The deduction of (13) therefore needs a new justification before the tail iteration can establish the claimed support.

### Checks independent of the failed inclusion

The nullity comparison in C2756 gives \(d\nu(A)=\nu(A)\) because the alternating product has the kernel of \(A\).
The polar isometry of an injective square in the finite algebra is unitary, so the adjoint is injective too.
Over \(U_K\) the common bounded right multiplier separates the height slots by their Fourier supports.
The relative inverses in C398 identify the algebraic image and kernel of every finite matrix with projection modules.
Consequently finite sums, intersections and quotients by finite submodules obey the trace dimension formulas, with the common weight \(a\).
In (6) intersecting a finite test in \(E'\cap XV\) with \(E\) loses at most \(\dim E'-\dim E\).
This yields cofinality of intervals, the interior-slot estimate (7) and additivity on direct sums by increasing common intervals.
For (8) the finite quotient image of \(P\) modulo \(YF_0\) lifts inside \(E\cap YV\) with \(E\cap YF_0\) adjoined.
The kernel pulls back into \(F_0\cap XV\) by injectivity of \(Y\).
The two bounds give the stated inequality after taking suprema.

In (9) the index in the height quotient is \(a_\chi/a_\eta\).
Inside each original slot C399 v4 multiplies the summed trace by \(p_0\), giving the weighted factor \(p_0a_\chi/a_\eta=d\).
Finite families after restriction lie in restrictions of their finite original spans, so this factor persists for suprema and the intersections in (10).
Adding the two adjoint inequalities counts each factor \(q\) times.
Since \(q\ge d\) and (3) forces \(w_i(A)\to0\), (7) gives \(m_i=0\).
The bound on (11) follows from the \(2w_\chi(X)/a\) available output slots.
In (12) let \(W\) be the span of the lifted target generators, \(W_0\) the chosen finite submodule of \(W\cap XV\), and \(\pi\) the truncation beyond \(s+w_\chi(X)\).
The image estimate survives since \(\dim\pi W-\dim\pi W_0\le\dim W-\dim W_0\) by the kernel formula.
This estimate alone does not give the asserted kernel contribution.

In (14) the discarded parts of \(v,z\) contribute only through height \(s+2c_i\) after applying \(R\).
The common right translation preserves dimension by trace-preserving conjugation.
In (15) the original height differs from the restricted one by \(\eta(g_j)\).
Translating by an element \(h\) of height \(-u_{i+1}\) puts the output at heights at most zero and retains every required input above \(s\).
The translated right action uses \(h^{-1}\alpha(K_\chi)h\), still of index \(p_0\) in \(K_\eta\).
These checks apply equally to the adjoint.
Given (13), the shifts in (16) sum to (3), and iteration with \(f_i(M_i)\le4k w_i(A)\) and reversed characters gives the two support bounds.
They would make \(E\cap AV\) the image of a finite projection module, so its full dimension would imply equality with the zero-height slot by faithfulness.
Solving there gives the actual inverse columns, and C1931 (2) applies entrywise with common subgroup \(H\) and index one.
The expanding quotient gives summable rational character rows by the inverse Jordan block estimate, including negative expanding multipliers in dimension one.

### Compression and scope

Injectivity of \(AJ\) on the \(H\)-coordinates gives positivity and injectivity of the integral compression \(B\).
Given (4), collecting the finitely many coset coefficients gives (17).
The row acting on full \(G\)-coordinates has norm \(\sqrt{|F|}\), and \(C\) is a compression of \(A^*\) with the same norm bound after subgroup inclusion.
Pulling back the strict low spectral space of \(B^{-1}\) gives the inclusive upper-tail comparison at \(1/s\), hence the first inequality of (5).
For the second, every vector \(\xi\) in the spectral subspace of \(B\) through \(s\) satisfies \(\|AJ\xi\|^2\le s\|\xi\|^2\).
Thus the squared norm of the component of \(J\xi\) above \(\sqrt{2s}\) for \(|A|\) is at most \(\|\xi\|^2/2\).
The compressed low projection has summed trace \(|F|b_A(\sqrt{2s})\).
This proves the second bound independently of (4).
Integrating with \(ds/s\) near zero gives the stated equivalence conditional on both bounds.

The cited mathematical interfaces match their stated uses.
I did not re-audit their underlying literature or unrelated conclusions.
The [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) fixes the summed trace and omitted-zero convention.
This finding concerns only the proposed reduction under (1)–(3) and supplies no Task completion evidence.
A substantive repair requires independent rechecking of the product estimate and its consequences.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2757 v1 statement](../../claims/Yin_C_A2757_v1.md#statement) | All hypotheses, support, compression, logarithms and expanding quotients. |
| [Finding](#finding) | [C2757 v1 argument](../../claims/Yin_C_A2757_v1.md#argument) | Whole argument checked. Equation (12) fails and the deduction of (13) is unsupported. |
| [Finding](#finding) | [C2756 v1 restriction identity](../../claims/Yin_C_A2756_v1.md#the-restriction-identity) | Allowed factors, sizes, cosets and alternating powers. |
| [Finding](#finding) | [C2756 v1 dimension](../../claims/Yin_C_A2756_v1.md#dimension-and-dilation) | Trace scaling and injectivity only. |
| [Finding](#finding) | [C398 v1 affiliated columns](../../claims/Yin_C_A0398_v1.md#factoring-a-matrix-across-a-cut) | Relative inverses, algebraic images and kernels. |
| [Finding](#finding) | [C399 v4 coset matrices](../../claims/Yin_C_A0399_v4.md#coset-matrices-and-finite-index) | Finite index expansion and trace multiplier. |
| [Finding](#finding) | [C1931 v1 common support](../../claims/Yin_C_A1931_v1.md#commensurate-directions) | Applicability of (2) to coset lists with the same intersection subgroup. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Normalization and limits of this reduction only. |
