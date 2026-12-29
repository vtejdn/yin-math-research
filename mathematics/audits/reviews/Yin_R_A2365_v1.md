---
author: Yin
---

# Independent review of C2395 v1: explicit pointwise Bloch-probe formulas for quadratic lower envelopes and products

## Finding

On 2026-12-29T17:29 UTC an isolated independent whole-claim mathematical review inspected [C2395 v1](../../claims/Yin_C_A2395_v1.md) (`#statement` and `#argument`, inspected at pre-adoption Git blob `10656ce9f4d2e138e0321c0e887866821e51f7ae` prepared on base commit `d308d30e2af162b3de41e730c73f12fc8cd1b281` and placed byte-identically at `Yin_C_A2395_v1.md` upon fast-forwarding to `origin/main`), together with its declared Claim dependencies and literature support records.
The review establishes that the statement and proof are mathematically complete, exact, and non-circular across all hypotheses, quantifiers, locally convex topological arguments, and degenerate cases, and that all internal Claim interfaces and external literature citations are complete and verified.

### Arrangement and inputs

The reviewer operated strictly in an isolated context outside substantive proof development, reading only the governing ACME proof-audit rules (`framework/rules/proof-audits.md`) and the five scoped mathematical and source inputs declared by [C2395 v1](../../claims/Yin_C_A2395_v1.md):
- Target Claim under review: [Statement](../../claims/Yin_C_A2395_v1.md#statement) and [Argument](../../claims/Yin_C_A2395_v1.md#argument);
- Proved Claim dependencies: [C1281 v2](../../claims/Yin_C_A1281_v2.md#decision-reviewed-bloch-ball-noncommutative-gelfand) and [C2373 v1](../../claims/Yin_C_A2373_v1.md#decision-reviewed-automatic-algebraicity), reusing their unchanged prior independent reviews at their recorded scopes while verifying every invoked definition, identity, and interface directly;
- Inspected literature records: [Mun00](../literature/Mun00/readme.md#yin) and [Con90](../literature/Con90/readme.md#yin).

Conversation transcripts, working drafts, strategy records, profile files, manuscript files, and unrequested repository files were excluded from the review context, while reusing the main agent's startup metadata check (`framework/version.json` at `0.15.3`, `mathematics/erratum.md` absent, and no `mathematics/maintenance.md` entry affecting the declared inputs).

### Mathematical validity

1. *Well-posedness and Clause 1 (unitary conjugation, pointwise representations, norm supremum, and covariance).*
   Whenever \(\{\gamma_x\mid x\in K\}\subseteq\mathcal G\subseteq\operatorname{Aff}(B^3,K)\), each fiber \(\mathcal G_x=\{\gamma\in\mathcal G\mid\gamma(e_1 e_1^*)=x\}\) contains \(\gamma_x\) (hence is non-empty), and the explicit \(2\times 2\) Hermitian diagonalization of \(M=\bigl(\begin{smallmatrix}a&b\\\bar b&d\end{smallmatrix}\bigr)\in M_2(\mathbb C)_{\mathrm{sa}}\) (verified in both cases \(b=0\) and \(b\ne 0\)) proves \(\|M\|=\max_{\|u\|_2=1}|u^*Mu|\), yielding \(\|f\|_\infty\le\|f\|_{\mathcal G}\le 2\|f\|_\infty<\infty\) without assuming `(G1)`.
   Thus \(F_{\mathcal G}(f)(x)\in[|f(x)|^2,\|f\|_{\mathcal G}^2]\) and \((f\star_{\mathcal G}g)(x)\in\mathbb C\) in (1)–(2) are finite and well-defined everywhere on \(K\).
   For \(U\in U(2)\), trace cyclicity gives \(\theta_U(\rho)=U\rho U^*\in B^3\), \(\gamma_U=\gamma\circ\theta_U\in\operatorname{Aff}(B^3,K)\), and \(\gamma_U^\#(f)=U^*\gamma^\#(f)U\) by uniqueness in Lemma 1, Clause 1 of [C1281 v2](../../claims/Yin_C_A1281_v2.md#decision-reviewed-bloch-ball-noncommutative-gelfand).
   Using \(e_1 e_1^*=\rho_3^+\), \(\gamma^\#(f)e_1=\binom{f(x)}{e_2^*\gamma^\#(f)e_1}\) gives the first equality in (3), formula (6) of [C1281 v2](../../claims/Yin_C_A1281_v2.md#decision-reviewed-bloch-ball-noncommutative-gelfand) gives \(e_2^*\gamma^\#(f)e_1=c_1+\mathrm i c_2=\frac{1}{2}(f(\gamma(\rho_1^+))-f(\gamma(\rho_1^-)))+\frac{\mathrm i}{2}(f(\gamma(\rho_2^+))-f(\gamma(\rho_2^-)))\) for the second equality in (3), and unitary transport \(U=\bigl(\begin{smallmatrix}u_1&-\bar u_2\\u_2&\bar u_1\end{smallmatrix}\bigr)\in U(2)\) (\(Ue_1=u\)) proves the third equality in (3).
   For \(h\in\operatorname{Aff}_{\mathbb R}(K)\), \(c_1(\gamma),c_2(\gamma)\in\mathbb R\), and rotating by \(U=\operatorname{diag}(1,\omega)\in U(2)\) (handling \(s=0\) explicitly via \(\omega=1\)) preserves \(\rho_3^+\) while rotating \((c_1(\gamma),c_2(\gamma))\) to \((s,0)\), proving (4).
   Partitioning \(\{(\gamma,u)\in\mathcal G\times\mathbb C^2\mid\|u\|_2=1\}\) over \(x=\gamma(uu^*)\in K\) gives \(\sup_{x\in K}F_{\mathcal G}(f)(x)=\|f\|_{\mathcal G}^2\), direct expansion of \(\gamma^\#(g+\lambda 1)e_1=\binom{g(x)+\lambda}{e_2^*\gamma^\#(g)e_1}\) proves scaling and unit-shift covariance in (5) and the polarization identities in (6), homogeneous testing on unit vectors \(u\in\mathbb C^2\) proves (7), and \(2\times 2\) spectral decomposition \(\rho=\mu_+ u_+ u_+^*+\mu_- u_- u_-^*\) proves the trace-pairing supremum equality whenever \(F_{\mathcal G}(f)\) is concave (in particular whenever \(F_{\mathcal G}(f)\in\operatorname{Aff}_{\mathbb R}(K)\)).

2. *Clause 2 (attainment, concavity, lower-envelope duality, and equivalence with `(G2)` under `(G1)`).*
   Under `(G1)`, \(\mathcal C_{(U)}(\gamma)=\gamma_U\in\mathcal G\) makes \(\mathcal G\) unitarily invariant, and compactness of \(\mathcal G\) in \(K^{B^3}\) (Proposition 2, Clause 1 of [C1281 v2](../../claims/Yin_C_A1281_v2.md#decision-reviewed-bloch-ball-noncommutative-gelfand)) makes each closed non-empty fiber \(\mathcal G_x\) compact, so all suprema in (1), (3), and (4) are attained.
   For \(x=tx_1+(1-t)x_2\) with \(t\in(0,1)\) (after handling \(t\in\{0,1\}\) separately) and maximizers \(\gamma_j\in\mathcal G_{x_j}\) with \(\gamma_j^\#(f)e_1=\binom{f(x_j)}{z_j}\), the upper-triangular pair \(W_1=\bigl(\begin{smallmatrix}\sqrt t&\sqrt{1-t}\,\alpha\\0&b_1\end{smallmatrix}\bigr)\) and \(W_2=\bigl(\begin{smallmatrix}\sqrt{1-t}&-\sqrt t\,\alpha\\0&b_2\end{smallmatrix}\bigr)\) (with \((\alpha,b_1,b_2)^{\mathsf T}=\|w\|_2^{-1}w\) when \(\|w\|_2>0\) and \((1,0,0)^{\mathsf T}\) when \(\|w\|_2=0\)) satisfies \(W_1^*W_1+W_2^*W_2=I_2\), \(W_1 e_1=\sqrt t\,e_1\), and \(W_2 e_1=\sqrt{1-t}\,e_1\), placing \(\gamma=\mathcal C_{(W_1,W_2)}(\gamma_1,\gamma_2)\in\mathcal G_x\) and yielding \(\|\gamma^\#(f)e_1\|_2^2=|tf(x_1)+(1-t)f(x_2)|^2+\|w\|_2^2=tF_{\mathcal G}(f)(x_1)+(1-t)F_{\mathcal G}(f)(x_2)\); this proves concavity of \(F_{\mathcal G}(f)\) and (8).
   Net extraction in compact \(\mathcal G\) establishes upper semicontinuity of \(F_{\mathcal G}(f)\) and closedness of the truncated hypograph \(H_0=\{(x,s)\in K\times[-1,M_0]\mid s\le F_{\mathcal G}(f)(x)\}\) (including when \(M_0=0\)) in the Tychonoff-compact product \(K\times[-1,M_0]\), without assuming completeness or metrizability of \(E\).
   Because concavity of \(F_{\mathcal G}(f)\) makes \(H_0\) directly convex, strict Hahn–Banach separation on \(E\times\mathbb R\) between \(H_0\) and \(\{(x_0,F_{\mathcal G}(f)(x_0)+\varepsilon)\}\) yields \(c>0\) and \(h_\varepsilon\in\mathcal U_{\mathcal G}(f)\) with \(h_\varepsilon(x_0)<F_{\mathcal G}(f)(x_0)+\varepsilon\), proving (9) and the equivalence of `(G2)` with \(F_{\mathcal G}(f)\in\operatorname{Aff}_{\mathbb R}(K)\) (and with convexity and lower semicontinuity of \(F_{\mathcal G}(f)\)) in Clause 2(c).

3. *Clause 3 (single-probe product formula at arbitrary points and explicit realization on \(C^*\)-state spaces).*
   Under `(G1) + (G2) + (G3a)`, any maximizer \(\gamma\in\mathcal G_x\) for \(g\) at \(x\in K\) (\(\Phi=\gamma^\#\)) satisfies \(e_1^*(\Phi(g^*\star g)-\Phi(g)^*\Phi(g))e_1=0\), so expanding \(e_1^*(\Phi((g+tc)^*\star(g+tc))-\Phi(g+tc)^*\Phi(g+tc))e_1\ge 0\) in \(t\in\mathbb C\) forces \(e_1^*\Phi(g^*\star c)e_1=e_1^*\Phi(g)^*\Phi(c)e_1\) and hence (10) at \(c=f^*\) (covering \(\Phi(g)e_1=0\) without division).
   Under `(G1) + (G2) + (2-Pos)`, Theorem 1, Clause 2 of [C2373 v1](../../claims/Yin_C_A2373_v1.md#decision-reviewed-automatic-algebraicity) supplies `(G3a)` automatically, and testing \(M_\gamma(g+v_1 1,tc+v_2 1)\in M_4(\mathbb C)_+\) (where \(-\Phi(g)e_1=v_1 e_1+v_2 e_2\)) on \(\binom{e_1}{e_2}\in\mathbb C^4\) uses \(e_1^*e_2=0\) to cancel the \(t=0\) term and isolate \(e_1^*\Phi(g^*\star c)e_2=(\Phi(g)e_1)^*\Phi(c)e_2\), yielding \(\Phi(f\star g)e_1=\Phi(f)\Phi(g)e_1\).
   On \((S(\mathcal A),\mathcal G(\mathcal A))\), the constant probe \(\gamma_\varphi\) when \(\beta=(\varphi(a^*a)-|\varphi(a)|^2)^{1/2}=0\) and the two-dimensional Gram–Schmidt compression \(\Phi(b)=(\varphi(x_i^*bx_j))_{i,j=1}^2\in S_2(\mathcal A)\) when \(\beta>0\) satisfy \(\gamma(e_1 e_1^*)=\varphi\) and \(e_2^*\gamma^\#(\Gamma(a))e_1=\beta\), attaining \(\mathcal Q_{\mathcal G(\mathcal A)}(\Gamma(a))(\varphi)=\varphi(a^*a)\).
   Finally, if \(\mathcal Q_{\mathcal G(\mathcal A)}(f)(\psi)=|f(\psi)|^2\) on \(\partial_{\mathrm e}S(\mathcal A)\), four-term polarization gives \((f\star g)(\psi)=f(\psi)g(\psi)=(g\star f)(\psi)\) on \(\partial_{\mathrm e}S(\mathcal A)\), Krein–Milman density \(S(\mathcal A)=\overline{\operatorname{co}}(\partial_{\mathrm e}S(\mathcal A))\) forces \(f\star g=g\star f\) on \(S(\mathcal A)\), and Theorem 1, Clause 2 of [C1281 v2](../../claims/Yin_C_A1281_v2.md#decision-reviewed-bloch-ball-noncommutative-gelfand) completes both directions of the commutativity equivalence.

### Source completeness

All external textbook citations in [C2395 v1](../../claims/Yin_C_A2395_v1.md) match the inspected editions, theorem numbers, printed pages, and hypotheses recorded in the repository's literature audit records:
- [Mun00](../literature/Mun00/readme.md#yin) (Munkres, *Topology*, 2nd ed., 2000): Theorem 26.2 (printed p. 165, compactness of closed subsets of compact spaces), Theorem 27.4 (printed p. 174, attainment of extrema of continuous real-valued functions on non-empty compact spaces), and Theorem 37.3 (printed p. 234, Tychonoff product compactness);
- [Con90](../literature/Con90/readme.md#yin) (Conway, *A Course in Functional Analysis*, 2nd ed., 1990): Theorem IV.3.9 (printed p. 111, strict Hahn–Banach separation of disjoint non-empty closed convex and compact convex sets in a locally convex space), Theorem V.7.4 (printed p. 142, Krein–Milman theorem), and Theorem VIII.3.8 (printed p. 242, positivity characterization \(\langle Av,v\rangle\ge 0\) on \(\mathbb C^2\)).

All internal Claim dependencies are resolved, independently reviewed proved decisions ([C1281 v2](../../claims/Yin_C_A1281_v2.md#decision-reviewed-bloch-ball-noncommutative-gelfand) and [C2373 v1](../../claims/Yin_C_A2373_v1.md#decision-reviewed-automatic-algebraicity)), with an acyclic dependency graph.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2395_v1.md#statement) | Setup, unitary invariance, explicit functional \(F_{\mathcal G}(f)\) and polarized operation \(\star_{\mathcal G}\) in (1)–(2), and Theorem 1 (Clauses 1–3), including all hypotheses, quantifiers, and boundary cases. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2395_v1.md#argument) | Complete proofs of Theorem 1, Clauses 1–3, including pointwise equivalences (3)–(4), norm supremum and covariance (5)–(7), \(M_2\)-convex concavity and hypograph Hahn–Banach duality (8)–(9), single-probe product and vector identities (10), and explicit state-space attainment and extreme-boundary commutativity criterion. |
| [Finding](#finding) | [C1281 v2](../../claims/Yin_C_A1281_v2.md#decision-reviewed-bloch-ball-noncommutative-gelfand) | Interface verification for Lemma 1 (Clauses 1–2), Definition 1, Proposition 2 (Clauses 1–2), and Theorem 1 (Clauses 1–2), reusing unchanged independent coverage at its recorded scope. |
| [Finding](#finding) | [C2373 v1](../../claims/Yin_C_A2373_v1.md#decision-reviewed-automatic-algebraicity) | Interface verification for forward \(2\)-positivity `(2-Pos)` and Theorem 1, Clause 2 (automatic `(G3a)` under `(G1) + (G2) + (2-Pos)`), reusing unchanged independent coverage at its recorded scope. |
| [Finding](#finding) | [Mun00](../literature/Mun00/readme.md#yin) | Source-completeness and hypothesis verification for Theorems 26.2 (p. 165), 27.4 (p. 174), and 37.3 (p. 234). |
| [Finding](#finding) | [Con90](../literature/Con90/readme.md#yin) | Source-completeness and hypothesis verification for Theorems IV.3.9 (p. 111), V.7.4 (p. 142), and VIII.3.8 (p. 242). |
