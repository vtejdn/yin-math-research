---
author: Yin
---

# Independent review of the separation of coset parts on small subspaces

## Finding

At 2026-12-29T10:56 UTC an isolated Codex reviewer for Yin found the full statement and argument of [C2310 v1](../../claims/Yin_C_A2310_v1.md#decision-initial) valid through the initial decision, Git blob `1d348484e21d48f9e9761e7289f81bf875e3772a`.
The reviewer had no role in proof development and checked the proposal first, then the cited inputs at their uses and the determinant convention in the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract).
No development discussion, author defense or prior review finding entered this inspection.

### The two comparisons

The range projection of \(g_iX_i q\) is the conjugate by \(g_i\) of the range projection of \(X_iq\) over \(L\).
Rectangular polar decomposition with the summed traces bounds its dimension by \(u=\mathrm t(q)\), without any lower bound on \(X_i\).
Positivity bounds the norm of every Fourier coefficient of \(R_i\) by that of the identity coefficient, hence by \(u\).
Restriction from \(L_i\) to \(L_j\) keeps precisely \(N=L_i\cap L_j\), so pairing the resulting matrix with \(R_j\) gives at most \(|N|u^2\).
Thus \(\mathrm t(B^*B)\) is bounded by the sum of these estimates over ordered pairs.
The exceptional projection costs at most four times this sum, even when the map into it from \(p\) has nonclosed range.

On the kernel of that map in \(p\), the tuple formed with \(qv\) lies in \(R-P\), where addition has lower bound \(1/\sqrt2\).
With \(M=\max_i\|X_i\|\), the bound \(\|(1-q)v\|\le e^{s-t}\) on unit vectors permits \(e^{c_0}=\sqrt2(1+mM)+\sqrt m M+1\).
The strict upper spectral projection in the dimension comparison leaves equality at the threshold in the count.
The reverse bound follows from Cauchy–Schwarz with factor \(m\) before taking the square root.
For \(m=1\) there is no exceptional projection.
Taking \(s=t/2\) gives the claimed integrability equivalence by change of variables, as finite shifts cost bounded integrals and a kernel of \(Y\) would give a constant positive lower bound on \(n_Y\).

For distinct left cosets \(g_i^{-1}g_j\notin L\), so bimodularity of \(E_L\) removes every cross term.
In C2156 (5)–(6) the factors are \(R_i,R_j\) over \(L_i,L_j\), with colors on right \(N\)-cosets.
Each compressed square has norm at most \(|N|u\).
Injectivity makes \(u\to0\), so the finite sum of off-diagonal norms becomes smaller than \(1/2\).
The estimate then holds for all vectors with one fixed \(s\), using \(\|(1-q)v\|\le e^s\|Yv\|\), which gives (3).

### The one-sided test

C2215 (1) uses the normalized trace \(\tau=\mathrm t/k\).
For the first test in C2173 the weight bounds the integral on the upper cut by \(e^{-2t}\), and for the second one may discard the factor \(F(t)\le1\).
Equal symmetric laws and injectivity remove both endpoint atoms.
Faithfulness therefore gives injectivity of \(A\), and pairing any kernel projection of a subgroup expectation with the original positive operator preserves this conclusion for \(E_H A\) and \(1-E_LU\).
Since \(A\) is over \(K\), \(E_H A=E_J A\) and its square root is over \(L\).
Grouping left cosets separately in the two Gram sums gives (9) by \(A^2\le A\).
The identity coset supplies the injective block \(1-E_LU\) itself, so \(Z\) is injective and \(n_{1-E_LU}\ge n_Z\ge n_{W_0}\).

For any projection \(e\) and \(x>0\), the trace of \(e\) against the cut \(A>x\) is at most \(\tau(Ae)/x\).
This needs no commutation.
For \(e=q\) and \(x=2e^{-2s}\) at most half the mass is lost, and the two tails of \(T\) cost another factor two, giving (10) after multiplying by \(k\).
For \(e=p(v)\) and \(x=e^{-3v/2}\) the error is eventually at most \(F(3v/2)/4\) by (4).
Iteration up to the first scale reaching \(t\) costs at most \((3t/(2r))^2\).
Since \(2r-\log 2\ge r\) eventually, \(n_Y(r)=O(kF(t)^{3/4})\).
Testing \(W^*W\) against \(p(t)\) uses \(p(t)\) over \(H\) and loses \(O((1+t)^d e^{-2r})=o(F(t)^{3/2})\) for fixed \(k\).
Here \(r\gtrsim t^{7/8}\) and \(r=o(t)\), so (2) applies at \(t-r\) with \(s=r\), and \(t/2\le t-3r\le t-2r-c_0\) eventually.
This proves (6) and gives a nonintegrable lower bound even at \(t/2\).

Injectivity makes the logarithms agree with the omitted-zero convention.
Passing from \(|Z|\) to \(Z^*Z\) doubles its logarithmic integral, and clearing positive denominators adds finite constants.
Each block \(V\) satisfies \(n_V\ge n_Z\) by the Gram inequality, ruling out injective blocks of determinant class, including nonzero scalar multiples of group translations.
For a translated nonzero scalar part, C513 gives both a division ring on the locally indicable subgroup and an inverse with integrable positive logarithm.
Unitary translation and passage to the ambient regular representation preserve singular laws.
Finally \(E_H A\le C''(1-U)^2\) gives (7) with \(D'=D(1+C'')\), and C2075 applies because the positive form has finite support.

The four fixed project inputs cover the cited uses.
The review accepts the underlying results at those scopes and does not re-audit their external sources.
The application is conditional on the test pair and establishes no existence or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2310_v1.md#statement) | Both columns, order comparisons, one-sided mass, logarithms, exclusions and subgroup containment. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2310_v1.md#argument) | Whole proof including range dimensions, norm and trace estimates, thresholds, Gram sums and all scale losses. |
| [Finding](#finding) | [C2156](../../claims/Yin_C_A2156_v1.md#decision-reviewed-coset-comparison) | Equations (5)–(6) for the products of range projections under the pairwise coloring hypothesis. |
| [Finding](#finding) | [C2215](../../claims/Yin_C_A2215_v1.md#decision-reviewed-signed-cycles) | Equation (1) and the passage from either test of C2173 to (4) with normalized trace. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Affiliated invertibility and logarithmic integrability for nonzero scalar parts after translation. |
| [Finding](#finding) | [C2075](../../claims/Yin_C_A2075_v1.md#decision-reviewed-subgroup-descent) | Least admissible subgroup for the finite positive form in (7). |
