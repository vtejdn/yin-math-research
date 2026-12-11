---
author: Yin
---

# Independent proof review of the simplified affine semicircular determinant proofs and structural-obstruction ledger

- Date and human attribution: 2026-12-11T09:52 UTC; responsible human record author: Yin.
- Review arrangement: isolated independent mathematical proof review performed by a separately invoked reviewing agent outside substantive proof development, with no inherited proof-development dialogue, author explanations outside the fixed materials, or prior verdicts about the four newly authored materials.
- Inputs and sequence: the reviewer first read the four newly authored fixed materials [Yin_C_F0126_v2](../../claims/Yin_C_F0126_v2.md), [Yin_C_F0127_v2](../../claims/Yin_C_F0127_v2.md), [Yin_C_F0124_v2](../../claims/Yin_C_F0124_v2.md) and [Yin_L_F0079_v1](../../ledger/Yin_L_F0079_v1.md) directly from scratch and enumerated their mathematical obligations, then read the direct mathematical dependencies [Yin_C_F0119_v1](../../claims/Yin_C_F0119_v1.md), [Yin_C_F0120_v1](../../claims/Yin_C_F0120_v1.md), [Yin_C_F0121_v1](../../claims/Yin_C_F0121_v1.md), [Yin_C_F0095_v1](../../claims/Yin_C_F0095_v1.md), [NS06-U004](../literature/NS06/Yin_U004.md#ns06-u004), [MS17-U001](../literature/MS17/Yin_U001.md#ms17-u001) and [Yin_L_F0039_v1](../../ledger/Yin_L_F0039_v1.md) together with the preserved comparison versions [Yin_C_F0126_v1](../../claims/Yin_C_F0126_v1.md), [Yin_C_F0127_v1](../../claims/Yin_C_F0127_v1.md) and [Yin_C_F0124_v1](../../claims/Yin_C_F0124_v1.md), and inspected the existing isolated review [Yin_R_F0178_v1](Yin_R_F0178_v1.md#affine-infimum-whole-proof) specifically to verify the retained `v1` coverage and assembly boundary of `Yin_C_F0124_v2`.
- Verification and limits: all new mathematical derivations, identities, signs, constants, derivatives, spectral projections, norm bounds, GNS isomorphism, spectral permanence, norm convergence, inner-product interchanges, Loewner-order steps, assembly interfaces and edge cases were checked directly from scratch, supplemented by read-only finite-dimensional NumPy sanity checks on representative random matrices and the three explicit counterexamples; accepted external source units and unchanged `v1` sections covered by [Yin_R_F0178_v1](Yin_R_F0178_v1.md#affine-infimum-whole-proof) were checked at their interfaces rather than re-auditing original external books or duplicating a full re-audit of unchanged `v1` sections.
- Targets and scope: complete whole-proof review of [Yin_C_F0126_v2](../../claims/Yin_C_F0126_v2.md) and [Yin_C_F0127_v2](../../claims/Yin_C_F0127_v2.md), complete review of the replacement lemma and `v1` assembly interface of [Yin_C_F0124_v2](../../claims/Yin_C_F0124_v2.md), and complete verification of the transition summary and all three structural-obstruction proofs in [Yin_L_F0079_v1](../../ledger/Yin_L_F0079_v1.md).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Yin_C_F0126_v2 finding](#c-f0126-v2-finding) | independently reviewed |
| [Yin_C_F0127_v2 finding](#c-f0127-v2-finding) | independently reviewed |
| [Yin_C_F0124_v2 finding](#c-f0124-v2-finding) | independently reviewed |
| [Yin_L_F0079_v1 finding](#l-f0079-v1-finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Yin_C_F0126_v2 finding](#c-f0126-v2-finding) | [Yin_C_F0126_v2 statement](../../claims/Yin_C_F0126_v2.md#statement) | Exact statement, quantifiers, normalizations, extended-real zero-determinant convention, MS24 recovery and bounded-inverse attainment, verified to match Yin_C_F0126_v1. |
| [Yin_C_F0126_v2 finding](#c-f0126-v2-finding) | [Yin_C_F0126_v2 argument](../../claims/Yin_C_F0126_v2.md#argument) | Complete revised proof: strict concavity of inner quadratic form, coercivity, chiral real Dyson action on S, decoupled Schur identity, critical-point Dyson equation, four-line positive-part trace proof of P positive definite, one-line minimum evaluation, rescaling, zero-mean MS24 recovery and bounded-inverse attainment. |
| [Yin_C_F0126_v2 finding](#c-f0126-v2-finding) | [Yin_C_F0119 resolvent existence and uniqueness](../../claims/Yin_C_F0119_v1.md#resolvent-existence-and-pointwise-uniqueness) | Direct dependency interface checked for existence and pointwise uniqueness of the hermitized Dyson solution with negative imaginary part, including empty noise. |
| [Yin_C_F0126_v2 finding](#c-f0126-v2-finding) | [Yin_C_F0119 logarithmic primitive](../../claims/Yin_C_F0119_v1.md#a-finite-dimensional-primitive-of-the-cauchy-transform) | Direct dependency interface checked for the exact regularized logarithmic determinant identity and normalization factor 2m. |
| [Yin_C_F0126_v2 finding](#c-f0126-v2-finding) | [Yin_C_F0126_v1 statement](../../claims/Yin_C_F0126_v1.md#statement) | Preserved v1 comparison checking unchanged statement, hypotheses and scope. |
| [Yin_C_F0127_v2 finding](#c-f0127-v2-finding) | [Yin_C_F0127_v2 statement](../../claims/Yin_C_F0127_v2.md#statement) | Exact attainment/critical-point/bounded-inverse equivalence, uniqueness formulas and reused affiliated-L2 restatement, verified to match Yin_C_F0127_v1. |
| [Yin_C_F0127_v2 finding](#c-f0127-v2-finding) | [Yin_C_F0127_v2 argument](../../claims/Yin_C_F0127_v2.md#argument) | Complete revised proof: two-step positive-part trace proof that K, W and P vanish, elementary spectral-radius bound for Psi, full Fock GNS isomorphism, two-weight factorization and norm-convergent inversions, spectral permanence, direct vacuum expectations, attainment equivalence, spectrum tests and positive-pencil relation. |
| [Yin_C_F0127_v2 finding](#c-f0127-v2-finding) | [Yin_C_F0126_v2 argument](../../claims/Yin_C_F0126_v2.md#argument) | Direct dependency interface checked for smoothness and strict concavity of the inner solve at epsilon equal to 1 and for the implication from bounded invertibility to attainment. |
| [Yin_C_F0127_v2 finding](#c-f0127-v2-finding) | [NS06-U004 semicircular moments](../literature/NS06/Yin_U004.md#ns06-u004) | Accepted external source unit checked for the color-preserving noncrossing-pairing joint moment formula of freely independent standard semicircular elements. |
| [Yin_C_F0127_v2 finding](#c-f0127-v2-finding) | [MS17-U001 semicircular interface](../literature/MS17/Yin_U001.md#ms17-u001) | Parenthetical alternative source unit checked for anchor scope and semicircular pairing convention boundary. |
| [Yin_C_F0127_v2 finding](#c-f0127-v2-finding) | [Yin_C_F0095 matrix rational L2 criterion](../../claims/Yin_C_F0095_v1.md#yin_c_f0095) | Direct dependency interface checked for the reused affiliated-L2 invertibility restatement and canonical-sequence divergence test on arbitrary complex matrix pencils. |
| [Yin_C_F0127_v2 finding](#c-f0127-v2-finding) | [Yin_C_F0121 positive-pencil relation](../../claims/Yin_C_F0121_v1.md#yin_c_f0121) | Direct comparison interface checked for the concluding relation between E(S^{-1}) and E(S^{-2}) in the strictly positive selfadjoint regime. |
| [Yin_C_F0127_v2 finding](#c-f0127-v2-finding) | [Yin_C_F0127_v1 statement](../../claims/Yin_C_F0127_v1.md#statement) | Preserved v1 comparison checking unchanged statement, hypotheses and scope. |
| [Yin_C_F0124_v2 finding](#c-f0124-v2-finding) | [Yin_C_F0124_v2 statement](../../claims/Yin_C_F0124_v2.md#statement) | Exact selfadjoint strict Hilbert-Schmidt infimum, centered MS24 recovery and arbitrary complex-coefficient hermitization statement, verified to match Yin_C_F0124_v1. |
| [Yin_C_F0124_v2 finding](#c-f0124-v2-finding) | [Yin_C_F0124_v2 argument](../../claims/Yin_C_F0124_v2.md#argument) | Complete proof of the spectral-calculus inverse-comparison lemma and exact assembly interface with the unchanged Yin_C_F0124_v1 proof sections. |
| [Yin_C_F0124_v2 finding](#c-f0124-v2-finding) | [Yin_C_F0124_v1 statement](../../claims/Yin_C_F0124_v1.md#statement) | Preserved v1 comparison checking unchanged statement, attribution boundary and strict domain. |
| [Yin_C_F0124_v2 finding](#c-f0124-v2-finding) | [Yin_C_F0124_v1 support-corner elimination](../../claims/Yin_C_F0124_v1.md#eliminate-the-support-corner) | Downstream consumer interface checked to verify all hypotheses supplied to the replacement lemma and all four properties consumed from L. |
| [Yin_C_F0124_v2 finding](#c-f0124-v2-finding) | [Yin_C_F0124_v1 effective minimum](../../claims/Yin_C_F0124_v1.md#apply-the-established-positive-cone-minimum) | Downstream consumer interface checked to verify norm and complete-positivity consumption of L in uniform trace error bounds. |
| [Yin_C_F0124_v2 finding](#c-f0124-v2-finding) | [Yin_C_F0124_v1 global comparison](../../claims/Yin_C_F0124_v1.md#affine-hs-variation-tests) | Unchanged global comparison module checked for exact replacement boundaries and absence of remaining citations to the removed Woodbury identity. |
| [Yin_C_F0124_v2 finding](#c-f0124-v2-finding) | [Yin_C_F0119 affine Dyson primitive](../../claims/Yin_C_F0119_v1.md#yin_c_f0119) | Retained direct dependency interface of the assembled proof verified unchanged. |
| [Yin_C_F0124_v2 finding](#c-f0124-v2-finding) | [Yin_C_F0120 finite positive-cone minimum](../../claims/Yin_C_F0120_v1.md#existence-strict-convexity-along-positive-cone-paths-and-uniqueness) | Retained direct dependency interface of the assembled proof verified unchanged. |
| [Yin_C_F0124_v2 finding](#c-f0124-v2-finding) | [Yin_L_F0039 elementary capacity identities](../../ledger/Yin_L_F0039_v1.md#conventions-and-elementary-capacity-identities) | Retained direct dependency interface of the assembled proof verified unchanged. |
| [Yin_C_F0124_v2 finding](#c-f0124-v2-finding) | [Yin_R_F0178 isolated v1 whole-proof finding](Yin_R_F0178_v1.md#affine-infimum-whole-proof) | Prior isolated independent review verified to cover every unchanged Yin_C_F0124_v1 proof section and dependency at its stated scope. |
| [Yin_L_F0079_v1 finding](#l-f0079-v1-finding) | [Yin_L_F0079_v1 proof-simplification ledger](../../ledger/Yin_L_F0079_v1.md) | Complete audit of the proof-version transition summary and all three structural-obstruction counterexamples and proofs. |
| [Yin_L_F0079_v1 finding](#l-f0079-v1-finding) | [Yin_C_F0126_v2 argument](../../claims/Yin_C_F0126_v2.md#argument) | Cross-checked against the transition table and Obstructions 1 and 2. |
| [Yin_L_F0079_v1 finding](#l-f0079-v1-finding) | [Yin_C_F0127_v2 argument](../../claims/Yin_C_F0127_v2.md#argument) | Cross-checked against the transition table and Obstruction 3. |
| [Yin_L_F0079_v1 finding](#l-f0079-v1-finding) | [Yin_C_F0124_v2 argument](../../claims/Yin_C_F0124_v2.md#argument) | Cross-checked against the transition table and Obstruction 2. |

<a id="c-f0126-v2-finding"></a>
## Finding for Yin_C_F0126_v2: unrestricted positive-matrix infimum

Verdict: **PASS (complete revised proof verified with no mathematical gaps, sign errors, or unstated assumptions)**.

### Statement and dependency check for Yin_C_F0126_v2

The statement in [Yin_C_F0126_v2](../../claims/Yin_C_F0126_v2.md#statement) matches [Yin_C_F0126_v1](../../claims/Yin_C_F0126_v1.md#statement) in hypotheses, quantifiers, normalizations, extended-real zero-determinant convention, centered MS24 recovery (C), and bounded-inverse attainment at \(R_*=E[(S^*S)^{-1}]\).
The sole external project dependency [Yin_C_F0119](../../claims/Yin_C_F0119_v1.md#yin_c_f0119) establishes, for arbitrary complex coefficients \(a,a_1,\ldots,a_n\in M_m(\mathbb C)\) including \(n=0\), existence and pointwise uniqueness of \(G_\varepsilon=E[(i\varepsilon I_{2m}-H_S)^{-1}]\) solving \(G_\varepsilon^{-1}=i\varepsilon I_{2m}-H_a-\Theta(G_\varepsilon)\) with \(\operatorname{Im}G_\varepsilon<0\), together with the exact regularized logarithmic primitive \(2m\log\Delta_\varepsilon(S)=-\log|\det G_\varepsilon|+\frac12\operatorname{Re}\operatorname{Tr}_{2m}(\Theta(G_\varepsilon)G_\varepsilon)\), where \(\log\Delta_\varepsilon(S)=\frac12\varphi\log(S^*S+\varepsilon^2I_m)=\frac12\varphi\log(SS^*+\varepsilon^2I_m)\).
All cited anchors in `Yin_C_F0119_v1` match, and no cycle or unverified external theorem is introduced.
The proof is independent of `Yin_C_F0120`, `Yin_C_F0124`, `Yin_C_F0127`, polar decomposition, the completely positive map norm identity, and the centered MS24 determinant theorem.

### Step-by-step mathematical verification of Yin_C_F0126_v2

1. **Inner quadratic form and coercivity (equations (1)--(6)).**
   For fixed \(\varepsilon>0\) and any \(Q>0\), \(C_Q=\varepsilon^2I+\eta(Q)\ge\varepsilon^2I>0\).
   With \(W_j:=Q^{-1/2}Y^*a_jQ^{1/2}\), cyclicity gives \(\operatorname{Tr}(W_j^2)=\operatorname{Tr}(Y^*a_jY^*a_j)\) and \(\operatorname{Tr}(W_j^*W_j)=\operatorname{Tr}(Y^*a_jQa_j^*YQ^{-1})\), so Hilbert--Schmidt Cauchy--Schwarz yields \(|\operatorname{Tr}(Y^*a_jY^*a_j)|\le\operatorname{Tr}(Y^*a_jQa_j^*YQ^{-1})\) for each \(j\), and summing proves \(B_Q(Y)\ge\varepsilon^2\operatorname{Tr}(Y^*YQ^{-1})>0\) for \(Y\ne 0\), including when \(n=0\) (\(\eta=\rho=0\)).
   Both summands of \(\mathcal L_Q(Y)=C_QYQ^{-1}+\rho(Y^*)\) are \(\mathbb R\)-linear and symmetric with respect to \(\langle X,Y\rangle_{\mathbb R}=\operatorname{Re}\operatorname{Tr}(X^*Y)\), so \(\mathcal L_Q\) is invertible as a real-linear operator on \(M_m(\mathbb C)\), \(Y_Q=\mathcal L_Q^{-1}(a)\) depends smoothly on \(Q>0\), and completing the square shows \(Y_Q\) uniquely maximizes \(Y\mapsto 2\operatorname{Re}\operatorname{Tr}(a^*Y)-B_Q(Y)\) with nonnegative maximum \(\operatorname{Re}\operatorname{Tr}(a^*Y_Q)\).
   Because \(C_Q\ge\varepsilon^2I\) and \(\operatorname{Re}\operatorname{Tr}(a^*Y_Q)\ge 0\), inequality (6) holds and the eigenvalue coercivity of \(\lambda-\log\lambda\) forces every sublevel set of \(F_\varepsilon\) into a compact subset of \(\{Q>0\}\), guaranteeing existence of a global minimizer on the open cone \(\{Q>0\}\).

2. **Chiral real Dyson action and Schur decoupling (equations (7)--(10)).**
   Expanding \(J_{2m}\mathcal R^*J_{2m}=-\mathcal R\) in \(m\times m\) blocks shows that \(\mathcal S\) consists precisely of \(\mathcal R_\varepsilon(P,Y,Q)\) with \(P=P^*\), \(Q=Q^*\) and \(Y\in M_m(\mathbb C)\), and taking adjoints confirms that \(X\in\mathcal S\Rightarrow X^*\in\mathcal S\).
   On the open subset \(\mathcal U_\varepsilon=\{Q>0,\,M:=P+YQ^{-1}Y^*>0\}\subset\mathcal S\), \(\Phi_\varepsilon(M,Y,Q)=\mathcal R_\varepsilon(M-YQ^{-1}Y^*,Y,Q)\) is a smooth diffeomorphism onto \(\mathcal U_\varepsilon\), and the Schur complement of \(iQ/\varepsilon\) is \(i\varepsilon P-Y(-i\varepsilon Q^{-1})Y^*=i\varepsilon M\), giving \(\det\mathcal R=(i/\varepsilon)^m(i\varepsilon)^m\det Q\det M=(-1)^m\det M\det Q\ne 0\) and \(-\log|\det\mathcal R|=-\log\det M-\log\det Q\).
   Direct block multiplication confirms \(\operatorname{Re}\operatorname{Tr}_{2m}((H_a-i\varepsilon I_{2m})\mathcal R)=2\operatorname{Re}\operatorname{Tr}(a^*Y)+\varepsilon^2\operatorname{Tr}P+\operatorname{Tr}Q\) and \(\frac12\operatorname{Re}\operatorname{Tr}_{2m}(\Theta(\mathcal R)\mathcal R)=-\operatorname{Tr}(P\eta(Q))+\operatorname{Re}\operatorname{Tr}(Y^*\rho(Y^*))\) (in fact \(\operatorname{Tr}_{2m}(\Theta(\mathcal R)\mathcal R)\) is already real).
   Combining the \(P\)-terms into \(\operatorname{Tr}(PC_Q)\) and substituting \(P=M-YQ^{-1}Y^*\) yields the exact decoupled formula (9).
   Minimizing over \(M>0\) via \(X=C_Q^{1/2}MC_Q^{1/2}\) gives the unique minimizer \(M=C_Q^{-1}\) with value \(\log\det C_Q\), while maximizing over \(Y\) independently gives \(Y=Y_Q\), proving \(F_\varepsilon(Q)=\min_{M>0}\max_Y\widetilde\Psi_\varepsilon(M,Y,Q)=\widetilde\Psi_\varepsilon(C_Q^{-1},Y_Q,Q)\).

3. **Full Dyson equation at every critical point (equations (11)--(13)).**
   At any critical point \(Q>0\) of \(F_\varepsilon\), stationarity of \(M=C_Q^{-1}\) and \(Y=Y_Q\) together with the chain rule on \(F_\varepsilon(Q)=\widetilde\Psi_\varepsilon(C_Q^{-1},Y_Q,Q)\) gives \(D\widetilde\Psi_\varepsilon(C_Q^{-1},Y_Q,Q)=0\).
   Because \(\Phi_\varepsilon\) is a diffeomorphism onto the open set \(\mathcal U_\varepsilon\subset\mathcal S\), \(D\Psi_\varepsilon(\mathcal R)[\delta\mathcal R]=0\) for every \(\delta\mathcal R\in\mathcal S\).
   Differentiating (8) via \(\left.\frac{d}{dt}\right|_{t=0}\log|\det(\mathcal R+t\,\delta\mathcal R)|=\operatorname{Re}\operatorname{Tr}_{2m}(\mathcal R^{-1}\delta\mathcal R)\) and the bilinear trace symmetry \(\operatorname{Tr}_{2m}(\Theta(X)Z)=\operatorname{Tr}_{2m}(X\Theta(Z))\) yields \(D\Psi_\varepsilon(\mathcal R)[\delta\mathcal R]=\operatorname{Re}\operatorname{Tr}_{2m}(\mathcal G\,\delta\mathcal R)\) with \(\mathcal G=-\mathcal R^{-1}-\Theta(\mathcal R)+H_a-i\varepsilon I_{2m}\).
   Checking all four summands under \(X\mapsto J_{2m}X^*J_{2m}\) (with three minus signs in \(J_{2m}\Theta(\mathcal R)^*J_{2m}=\sum_j(-B_j)(-\mathcal R)(-B_j)=-\Theta(\mathcal R)\)) proves \(\mathcal G\in\mathcal S\) and hence \(\mathcal G^*\in\mathcal S\).
   Setting \(\delta\mathcal R=\mathcal G^*\) forces \(\|\mathcal G\|_{\mathrm{HS}}^2=0\), proving equation (13).

4. **Four-line positive-part trace proof of \(P>0\) and physical uniqueness (equations (14)--(19)).**
   Differentiating (9) in Hermitian directions \(\delta Q\) at fixed \((C^{-1},Y_Q)\) gives \(Q^{-1}=I+\eta^*(P)+Q^{-1}Y^*CYQ^{-1}\), and conjugating by \(Q^{1/2}\) gives \(U^*U-I=-Q+\Phi^*(UU^*-I)\) with \(U=C^{1/2}YQ^{-1/2}\) and positive map \(\Phi(X)=C^{-1/2}\eta(Q^{1/2}XQ^{1/2})C^{-1/2}\) satisfying \(\Phi(I)=I-\varepsilon^2C^{-1}\le I\).
   Taking \(e:=\mathbf{1}_{[0,\infty)}(U^*U-I)\) for the closed half-line ensures both \(e(U^*U-I)=(U^*U-I)_+\) and strict exclusion of eigenvalue \(0\) once \(e=0\).
   Positivity of \(\Phi\) yields \(0\le\Phi(e)\le\Phi(I)\le I\), so the trace chain (17) is exact without requiring invertibility of \(U\) or any CP norm identity: \(\operatorname{Tr}((U^*U-I)_+)=-\operatorname{Tr}(eQ)+\operatorname{Tr}(\Phi(e)(UU^*-I))\le-\operatorname{Tr}(eQ)+\operatorname{Tr}(\Phi(e)(UU^*-I)_+)\le-\operatorname{Tr}(eQ)+\operatorname{Tr}((UU^*-I)_+)\).
   Since \(U\) is square, \(U^*U\) and \(UU^*\) are isospectral with multiplicities, so cancelling the finite nonnegative trace gives \(\operatorname{Tr}(Q^{1/2}eQ^{1/2})=\operatorname{Tr}(eQ)\le 0\), forcing \(e=0\), hence \(U^*U<I\), \(UU^*<I\), and \(P=C^{-1/2}(I-UU^*)C^{-1/2}>0\).
   Thus \(G:=-\mathcal R\) solves the `Yin_C_F0119` Dyson equation with \(\operatorname{Im}G=-\operatorname{diag}(\varepsilon P,Q/\varepsilon)<0\), forcing \(G=G_\varepsilon\) and \(\mathcal R=E[(H_S-i\varepsilon I_{2m})^{-1}]\).
   Direct block inversion of \(H_S-i\varepsilon I_{2m}\) confirms lower-right block \(i\varepsilon E[(S^*S+\varepsilon^2I_m)^{-1}]\), giving \(Q=Q_0=\varepsilon^2E[(S^*S+\varepsilon^2I_m)^{-1}]\), and upper-right block \(Y_{Q_0}=E[(SS^*+\varepsilon^2I_m)^{-1}S]\).
   This holds uniformly across \(n=0\), \(m=1\), \(a=0\), and singular \(U\).

5. **Minimum evaluation, rescaling, MS24 recovery and attainment (equations (20)--(22) and (A)--(C)).**
   Multiplying (13) on the right by \(\mathcal R\) and taking the real trace yields \(\operatorname{Re}\operatorname{Tr}_{2m}((H_a-i\varepsilon I_{2m})\mathcal R)-2m=\operatorname{Re}\operatorname{Tr}_{2m}(\Theta(\mathcal R)\mathcal R)\).
   Substituting into (8) and using \(|\det(-G_\varepsilon)|=|\det G_\varepsilon|\) and \(\Theta(-G_\varepsilon)(-G_\varepsilon)=\Theta(G_\varepsilon)G_\varepsilon\) directly gives \(\min_{Q>0}F_\varepsilon(Q)=\Psi_\varepsilon(\mathcal R)=2m\log\Delta_\varepsilon(S)\).
   The bijection \(Q=\varepsilon^2R\) cancels \(\varepsilon^{2m}\) in \(\det C_Q/\det Q\), makes \(\mathcal L_Q=\mathcal T_R\) independent of \(\varepsilon\), and gives \(2m\log\Delta_\varepsilon(S)=\min_{R>0}(\mathcal V(R)+\varepsilon^2\operatorname{Tr}R)\).
   The upper/lower limit sandwich proves \(\lim_{\varepsilon\downarrow 0}\min_{R>0}(\mathcal V(R)+\varepsilon^2\operatorname{Tr}R)=\inf_{R>0}\mathcal V(R)\), including \(-\infty\), and monotone convergence in scalar spectral calculus gives \(\log\Delta_\varepsilon(S)\downarrow\log\Delta_\varphi(S)\), proving (A) and (B).
   At \(a=0\), invertibility of \(\mathcal T_R\) gives \(Z_R=0\); Loewner determinant monotonicity and the scaling \(R=tB\) (\(t\to\infty\)) prove (C), including singular \(\eta(B)\), zero capacity, and \(n=0\).
   When \(S\) is boundedly invertible, norm convergence \((S^*S+\varepsilon^2I_m)^{-1}\to(S^*S)^{-1}\) gives \(R_\varepsilon\to R_*=E[(S^*S)^{-1}]\ge\|S\|^{-2}I_m>0\), \(\varepsilon^2\operatorname{Tr}R_\varepsilon\to 0\), \(\mathcal V(R_*)=2m\log\Delta_\varphi(S)\) by continuity of \(\mathcal V\), and \(Z_{R_*}=\lim_{\varepsilon\downarrow 0}Z_{R_\varepsilon}=\lim_{\varepsilon\downarrow 0}E[(SS^*+\varepsilon^2I_m)^{-1}S]=E[(S^*)^{-1}]\).

<a id="c-f0127-v2-finding"></a>
## Finding for Yin_C_F0127_v2: attainment, uniqueness and full-spectrum criterion

Verdict: **PASS (complete revised proof verified with no mathematical gaps, sign errors, or unstated assumptions; two minor non-blocking clarifications recorded below)**.

### Statement and dependency check for Yin_C_F0127_v2

The statement in [Yin_C_F0127_v2](../../claims/Yin_C_F0127_v2.md#statement) matches [Yin_C_F0127_v1](../../claims/Yin_C_F0127_v1.md#statement) exactly, covering arbitrary complex coefficients \(a,a_1,\ldots,a_n\in M_m(\mathbb C)\) including \(n=0\), the equivalence of (1) attainment of \(\inf_{R>0}\mathcal V_a\), (2) existence of a critical point in \(\{R>0\}\), and (3) bounded everywhere-defined invertibility of \(S\) in \(M_m(M)\), uniqueness of \(R_*=E((S^*S)^{-1})\) and \(Y_{R_*}=E((S^*)^{-1})\), and the reused affiliated-\(L^2\) restatement from [Yin_C_F0095](../../claims/Yin_C_F0095_v1.md#yin_c_f0095).
There is no circularity with [Yin_C_F0126_v2](../../claims/Yin_C_F0126_v2.md#argument), which is used only for smoothness/strict concavity of the inner problem at \(\varepsilon=1\) and for \((3)\Rightarrow(1)\).
[NS06-U004](../literature/NS06/Yin_U004.md#ns06-u004) directly supplies the noncrossing-pairing formula for joint semicircular moments (taking \(B=\mathbb C\) in equation (14.5)).
[Yin_C_F0095](../../claims/Yin_C_F0095_v1.md#yin_c_f0095) applies directly to \(S\in M_m(\mathcal N)\) with \(\mathcal N=W^*(s_1,\ldots,s_n)\) and \(e=I_m\), because polar decomposition places any affiliated inverse \(S^{-1}\) in \(L^0(M_m(\mathcal N))\) with the same \(L^2\)-norm as in \(L^2(M_m(M),\varphi)\).

### Step-by-step mathematical verification of Yin_C_F0127_v2

1. **Two-step positive-part trace proof of \(K=W=P=0\) (equations (3)--(6)).**
   Envelope differentiation of \(\mathcal V_a\) at a critical point \(R>0\) in Hermitian directions \(\delta R\) yields \(R^{-1}=\eta^*(P)+R^{-1}Y^*H_RYR^{-1}\) with \(P=H_R^{-1}-YR^{-1}Y^*\).
   With \(U=H_R^{1/2}YR^{-1/2}\), \(K=I_m-U^*U\), \(W=I_m-UU^*\), and \(\Phi(X)=H_R^{-1/2}\eta(R^{1/2}XR^{1/2})H_R^{-1/2}\), conjugating (3) by \(R^{1/2}\) gives \(K=\Phi^*(W)\) and \(U^*U-I_m=\Phi^*(UU^*-I_m)\), while \(H_R=I_m+\eta(R)\ge I_m\) gives \(\delta=\|H_R\|^{-1}\in(0,1]\) and \(\Phi(I_m)=I_m-H_R^{-1}\le(1-\delta)I_m\) (valid even when \(\eta(R)=0\), where \(\delta=1\)).
   Testing \(U^*U-I_m=\Phi^*(UU^*-I_m)\) against \(e_+=\mathbf{1}_{(0,\infty)}(U^*U-I_m)\) gives \(\operatorname{Tr}((U^*U-I_m)_+)\le(1-\delta)\operatorname{Tr}((UU^*-I_m)_+)=(1-\delta)\operatorname{Tr}((U^*U-I_m)_+)\); since \(\delta>0\), \((U^*U-I_m)_+=0\), proving \(K\ge 0\) and hence \(W\ge 0\).
   Tracing \(K=\Phi^*(W)\) directly then yields \(\operatorname{Tr}(K)=\operatorname{Tr}(\Phi(I_m)W)\le(1-\delta)\operatorname{Tr}(W)=(1-\delta)\operatorname{Tr}(K)\), forcing \(\operatorname{Tr}(K)=0\), hence \(K=0\), \(U\) unitary, \(W=P=0\), \(Y=H_R^{-1/2}UR^{1/2}\) invertible, and the simplified stationary identities \(R=Y^*(I_m+\eta(R))Y\) and \(a=Y^{-*}+\rho(Y^*)\).

2. **Elementary spectral-radius bound and the second weight \(P_2\) (equations (7)--(10)).**
   For \(x_j=a_jY^*\) and \(\Psi(X)=\sum_{j=1}^n x_jXx_j^*\), multiplying \(a=Y^{-*}+\rho(Y^*)\) on the right by \(Y^*\) gives \(aY^*=I_m+\sum_{j=1}^n x_j^2\), and \(Y^*H_RY=R\) gives \(\Psi(H_R)=\eta(R)=H_R-I_m\).
   For the positive similar map \(\widetilde\Psi(X)=H_R^{-1/2}\Psi(H_R^{1/2}XH_R^{1/2})H_R^{-1/2}\), \(\widetilde\Psi(I_m)=I_m-H_R^{-1}\le(1-\delta)I_m\) implies \(\|\widetilde\Psi(H)\|\le(1-\delta)\|H\|\) for all Hermitian \(H\); iterating and splitting any \(X\in M_m(\mathbb C)\) into Hermitian real and imaginary parts gives \(\|\widetilde\Psi^k(X)\|\le 2(1-\delta)^k\|X\|\), hence \(r(\Psi)=r(\widetilde\Psi)\le 1-\delta<1\) without invoking the completely positive map norm identity.
   Norm convergence of \(\sum_{q=0}^\infty\Psi^q\) yields \(H_R=(I-\Psi)^{-1}(I_m)=\sum_{q=0}^\infty\Psi^q(I_m)\), and norm convergence of the adjoint series gives \(P_2:=\sum_{p=0}^\infty(\Psi^*)^p(I_m)\ge I_m>0\) satisfying \(\Psi^*(P_2)=P_2-I_m\).

3. **Full Fock GNS isomorphism and edge cases (\(n=0\), all \(a_j=0\)).**
   For \(n=0\), \(H_R=I_m\), \(a=Y^{-*}\), \(R=Y^*Y\), so \(S=Y^{-*}\otimes 1\) is immediately invertible with \(E((S^*)^{-1})=Y\) and \(E((S^*S)^{-1})=R\).
   For \(n\ge 1\), the right-to-left stack cancellation in \(s_{i_1}^{\mathcal F}\cdots s_{i_r}^{\mathcal F}\Omega\) bijectively counts color-preserving noncrossing pair partitions of \(\{1,\ldots,r\}\), matching the joint moments \(\tau(s_{i_1}\cdots s_{i_r})\) of [NS06-U004](../literature/NS06/Yin_U004.md#ns06-u004) (including \(r=0\) and odd \(r\)).
   Because \(\tau|_{\mathcal N}\) is faithful and normal, \(\mathbb C\langle s_1,\ldots,s_n\rangle\hat 1\) is dense in \(L^2(\mathcal N,\tau)\), the map \(p(s)\hat 1\mapsto p(s^{\mathcal F})\Omega\) is well-defined and isometric, and the induction \(e_{j_1}\otimes\cdots\otimes e_{j_k}=s_{j_1}^{\mathcal F}(e_{j_2}\otimes\cdots\otimes e_{j_k})-\delta_{j_1j_2}(e_{j_3}\otimes\cdots\otimes e_{j_k})\) shows its range is dense in \(\mathcal F(\mathbb C^n)\), yielding a unitary \(V:L^2(\mathcal N,\tau)\to\mathcal F(\mathbb C^n)\) with \(V\hat 1=\Omega\) and a faithful normal \(*\)-isomorphism \(\pi(x)=V\lambda(x)V^*\) from \(\mathcal N\) onto \(\mathcal N_{\mathcal F}=W^*(s_1^{\mathcal F},\ldots,s_n^{\mathcal F})\) satisfying \(\tau(x)=\langle\Omega,\pi(x)\Omega\rangle\).
   The case \(n\ge 1\) with all \(a_j=0\) also runs cleanly with \(H_R=P_2=I_m\), \(B=C=0\), and \(F_1=F_2=I_m\otimes 1_{\mathcal F}\).

4. **Two-weight factorization, norm-convergent inversions and spectral permanence (equations (11)--(14)).**
   Using \(\ell_j^*\ell_k=\delta_{jk}1_{\mathcal F}\) and (7), direct expansion verifies \(F_1F_2=(I_m+\sum_j x_j^2)\otimes 1_{\mathcal F}+\sum_j x_j\otimes s_j^{\mathcal F}=\pi_m(S)(Y^*\otimes 1_{\mathcal F})\).
   For \(B=(H_R^{-1/2}\otimes 1_{\mathcal F})A_{\mathrm{ann}}(H_R^{1/2}\otimes 1_{\mathcal F})\), computing \(BB^*=(H_R^{-1/2}\Psi(H_R)H_R^{-1/2})\otimes 1_{\mathcal F}=(I_m-H_R^{-1})\otimes 1_{\mathcal F}\) gives \(\|B\|^2=\|BB^*\|=1-\|H_R\|^{-1}<1\), so \(F_1=(H_R^{1/2}\otimes 1_{\mathcal F})(I+B)(H_R^{-1/2}\otimes 1_{\mathcal F})\) is invertible with absolutely norm-convergent series \(F_1^{-1}=\sum_{q=0}^\infty(-1)^qA_{\mathrm{ann}}^q\).
   For \(C=(P_2^{1/2}\otimes 1_{\mathcal F})A_{\mathrm{cr}}(P_2^{-1/2}\otimes 1_{\mathcal F})\), computing \(C^*C=(P_2^{-1/2}\Psi^*(P_2)P_2^{-1/2})\otimes 1_{\mathcal F}=(I_m-P_2^{-1})\otimes 1_{\mathcal F}\) gives \(\|C\|^2=\|C^*C\|=1-\|P_2\|^{-1}<1\), so \(F_2=(P_2^{-1/2}\otimes 1_{\mathcal F})(I+C)(P_2^{1/2}\otimes 1_{\mathcal F})\) is invertible with absolutely norm-convergent series \(F_2^{-1}=\sum_{p=0}^\infty(-1)^pA_{\mathrm{cr}}^p\).
   Therefore \(\pi_m(S)^{-1}=(Y^*\otimes 1_{\mathcal F})F_2^{-1}F_1^{-1}\in B(\mathbb C^m\otimes\mathcal F(\mathbb C^n))\).
   Spectral permanence for the unital \(C^*\)-subalgebra \(M_m(\mathcal N_{\mathcal F})\subseteq B(\mathbb C^m\otimes\mathcal F(\mathbb C^n))\) (proved inline via \((T^*T)^{-1}\in C^*(I,T^*T)\subseteq M_m(\mathcal N_{\mathcal F})\) and \(T^{-1}=(T^*T)^{-1}T^*\)) pulls \(\pi_m(S)^{-1}\) into \(M_m(\mathcal N_{\mathcal F})\), and applying \(\pi_m^{-1}\) gives \(S^{-1}\in M_m(\mathcal N)\subseteq M_m(M)\), proving \((2)\Rightarrow(3)\).

5. **Vacuum expectations, inner-product interchange, uniqueness and consequences (equations (15)--(16)).**
   Using linearity in the second slot of the inner product (matching \(\tau(x)=\langle\Omega,\pi(x)\Omega\rangle\)), \(\langle u,E(T)v\rangle=\langle u\otimes\Omega,\pi_m(T)(v\otimes\Omega)\rangle\) for all \(T\in M_m(\mathcal N)\).
   Norm convergence of (12)--(13), \(\ell_j^*\Omega=0\), and orthogonality of \(\mathbb C^m\otimes(\mathbb C^n)^{\otimes p}\) (\(p\ge 1\)) to \(\mathbb C^m\otimes\Omega\) give \(F_1^{-1}(v\otimes\Omega)=v\otimes\Omega\) and \(\langle u,E(S^{-1})v\rangle=\langle u,Y^*v\rangle\), hence \(E(S^{-1})=Y^*\) and \(Y=E((S^*)^{-1})\).
   Taking adjoints in (14) yields \(\pi_m((S^*)^{-1})=(F_1^{-1})^*(F_2^{-1})^*(Y\otimes 1_{\mathcal F})\), where \((F_2^{-1})^*(Yv\otimes\Omega)=Yv\otimes\Omega\) and the norm-convergent series \((F_1^{-1})^*=\sum_{q=0}^\infty(-1)^q(\sum_j x_j^*\otimes\ell_j)^q\) produces the orthogonal Fock-level expansion \(\sum_{q=0}^\infty(-1)^q\sum_{j_1,\ldots,j_q}(x_{j_1}^*\cdots x_{j_q}^*Yv)\otimes(e_{j_1}\otimes\cdots\otimes e_{j_q})\).
   Since \((S^*S)^{-1}=S^{-1}(S^*)^{-1}=((S^*)^{-1})^*(S^*)^{-1}\) and \(\pi_m\) is a \(*\)-homomorphism, norm convergence and orthonormality of the simple tensors justify interchanging the inner product with the sum, and the reversed adjoint order \((x_{j_1}^*\cdots x_{j_q}^*Y)^*=Y^*x_{j_q}\cdots x_{j_1}\) matches \(\Psi^q(I_m)=\sum_{j_1,\ldots,j_q}x_{j_q}\cdots x_{j_1}x_{j_1}^*\cdots x_{j_q}^*\) term by term; summing via (9) and (6) yields \(\langle u,E((S^*S)^{-1})v\rangle=\langle u,Y^*H_RYv\rangle=\langle u,Rv\rangle\), proving \(R=E((S^*S)^{-1})\) and uniqueness.
   Combined with smoothness of \(\mathcal V_a\) on the open cone \(\{R>0\}\) for \((1)\Rightarrow(2)\) and `Yin_C_F0126_v2` for \((3)\Rightarrow(1)\), this establishes \((1)\Leftrightarrow(2)\Leftrightarrow(3)\) and (2).
   The spectrum test (15), monotone-convergence canonical-sequence test (16) (using \(\frac1m\|R_\varepsilon(z)\|\le\operatorname{tr}_m R_\varepsilon(z)\le\|R_\varepsilon(z)\|\), tracial equality of the distributions of \(((T-z)^*(T-z))^{-1}\) and \(((T-z)(T-z)^*)^{-1}\), and the uniform lower bound \(R_\varepsilon(z)\ge(\|T-z\|^2+1)^{-1}I_m\) for \(0<\varepsilon\le 1\)), and the positive-pencil comparison \(R_*=q^2+q\eta(R_*)q\) with [Yin_C_F0121](../../claims/Yin_C_F0121_v1.md#yin_c_f0121) are all exact.

### Minor non-blocking clarifications

- In the dependency list of `Yin_C_F0127_v2`, [NS06-U004](../literature/NS06/Yin_U004.md#ns06-u004) directly states the noncrossing-pairing semicircular moment formula at `#ns06-u004` and is the unit cited in the argument; the parenthetical alternative [MS17-U001](../literature/MS17/Yin_U001.md#ms17-u001) records the semicircular pairing convention further down in `MS17/Yin_U001.md` under `## Semicircular source passages and the offline affine input` rather than inside the `## MS17-U001` table.
- In the bound \(\|\widetilde\Psi^k(X)\|\le 2(1-\delta)^k\|X\|\) for all \(k\ge 0\), the case \(k=0\) with \(\delta=1\) (which occurs when all \(a_j=0\)) uses the standard convention \(0^0=1\), while \(k\ge 1\) alone determines \(r(\widetilde\Psi)\le 1-\delta<1\).

<a id="c-f0124-v2-finding"></a>
## Finding for Yin_C_F0124_v2: spectral-calculus inverse comparison and v1 assembly

Verdict: **PASS (replacement lemma and complete assembly interface with `Yin_C_F0124_v1` verified with no gaps, errors, or unstated assumptions)**.

### Verification of the replacement lemma

Let \(\mathcal H\) be a finite-dimensional Hilbert space, \(A=A^*\in B(\mathcal H)\) with \(\|A\|\le\rho<1\), and \(J=J^*=J^{-1}\in B(\mathcal H)\).
1. **Invertibility, selfadjointness, norm bound and complete positivity (equation (5)).**
   Because \(J\) is a selfadjoint unitary (\(\|J\|\le 1\)), \(\|JA\|\le\rho<1\), so \(I-JA\) is invertible with norm-convergent Neumann series \(\sum_{k=0}^\infty(JA)^k\) and \(\|(I-JA)^{-1}\|\le(1-\rho)^{-1}\).
   Factoring \(J-A=J(I-JA)\) gives invertibility of \(J-A\), \(L=(J-A)^{-1}=(I-JA)^{-1}J=\sum_{k=0}^\infty(JA)^kJ\), selfadjointness \(L=L^*\) from \((J-A)^*=J-A\), and \(\|L\|\le(1-\rho)^{-1}\).
   When \(\mathcal H=M_d(\mathbb C)\) with the Hilbert--Schmidt inner product, \(A\) is completely positive and \(J(X)=UXU\) with \(U=U^*=U^{-1}\), each \((JA)^kJ\) is a composition of completely positive maps, and norm-closedness of the finite-dimensional completely positive cone makes \(L\) completely positive.
2. **Spectral-calculus proof of \(L\le(I-A)^{-1}\) (equation (4)).**
   Setting \(D_0:=I-A\), \(P:=(I-J)/2\) and \(T:=D_0^{-1/2}PD_0^{-1/2}\), the norm bound \(\|A\|\le\rho<1\) gives \((1-\rho)I\le D_0\le(1+\rho)I\), hence \(D_0>0\) and \(D_0^{-1}\ge(1+\rho)^{-1}I>\frac12I\).
   From \(J=J^*\) and \(J^2=I\), \(P\) is an orthogonal projection (\(P^*=P=P^2\)) with \(J=I-2P\), so \(J-A=D_0-2P=D_0^{1/2}(I-2T)D_0^{1/2}\).
   Since \(T=(PD_0^{-1/2})^*(PD_0^{-1/2})\ge 0\) shares all nonzero eigenvalues with \((PD_0^{-1/2})(PD_0^{-1/2})^*=PD_0^{-1}P\), and \(PD_0^{-1}P\) vanishes on \(\ker P\) while satisfying \(\langle v,PD_0^{-1}Pv\rangle=\langle v,D_0^{-1}v\rangle\ge(1+\rho)^{-1}\|v\|^2>\frac12\|v\|^2\) for all nonzero \(v\in\operatorname{ran}P\), every nonzero eigenvalue of \(T\) lies in \([(1+\rho)^{-1},\infty)\subset(\frac12,\infty)\).
   Therefore \(\operatorname{spec}(T)\subseteq\{0\}\cup(\frac12,\infty)\).
   On this set, \(1-2t\ne 0\) and \((1-2t)^{-1}\le 1\) (equals \(1\) at \(t=0\) and is strictly negative for \(t>\frac12\)), so finite-dimensional spectral calculus yields invertibility of \(I-2T\) and \((I-2T)^{-1}\le I\).
   Congruence by \(D_0^{-1/2}>0\) preserves the Loewner order and gives \((J-A)^{-1}=D_0^{-1/2}(I-2T)^{-1}D_0^{-1/2}\le D_0^{-1}=(I-A)^{-1}\).
   Edge cases \(P=0\) (\(T=0\), \(\operatorname{spec}(T)=\{0\}\)), \(P=I\) (\(T=D_0^{-1}\), \(\operatorname{spec}(T)\subset(\frac12,\infty)\)), and \(\rho=0\) (\(A=0\), \(T=P\)) all work identically without any case split.

### Assembly interface with Yin_C_F0124_v1 and retained review scope

The statement of [Yin_C_F0124_v2](../../claims/Yin_C_F0124_v2.md#statement) matches [Yin_C_F0124_v1](../../claims/Yin_C_F0124_v1.md#statement) verbatim in mathematical content, hypotheses, strict domain \(\mathcal B_\eta\), normalization, complex-coefficient hermitization and MS24 recovery.
Every anchor cited in the assembly section of `Yin_C_F0124_v2` resolves in `Yin_C_F0124_v1`.
Inspecting [Yin_C_F0124_v1](../../claims/Yin_C_F0124_v1.md#affine-hs-variation-tests) confirms that the replaced section [A finite-dimensional inverse comparison](../../claims/Yin_C_F0124_v1.md#a-finite-dimensional-inverse-comparison) is invoked only in [Eliminate the support corner](../../claims/Yin_C_F0124_v1.md#eliminate-the-support-corner) (with \(e\ne 0\), \(\mathcal H=M_e\) under the unnormalized Hilbert--Schmidt inner product, \(A=\Psi_{ee}=A^*\) completely positive with \(\|A\|\le\rho<1\), and \(J(X)=UXU\) for \(U=\operatorname{sign}(H_e)=U^*=U^{-1}\), which satisfies \(J=J^*=J^{-1}\)) and downstream in [Apply the established positive-cone minimum](../../claims/Yin_C_F0124_v1.md#apply-the-established-positive-cone-minimum).
The only properties consumed are invertibility of \(J-A\), selfadjointness \(L=L^*\), complete positivity of \(L\), the norm bound \(\|L\|\le(1-\rho)^{-1}\), and the order inequality \(L\le(I-A)^{-1}\); no downstream section references the removed Woodbury identity.
All remaining proof sections of `Yin_C_F0124_v1` are unchanged and are independently covered at their stated scope by [Yin_R_F0178_v1](Yin_R_F0178_v1.md#affine-infimum-whole-proof).
As a minor non-blocking scope note, line 117 of `Yin_C_F0124_v2` names the three main mathematical theorem dependencies (`Yin_C_F0119`, `Yin_C_F0120`, `Yin_L_F0039`), while the foundational determinant/hermitization conventions (`MS24-U001`/`Yin_L_F0036`) and Section 5--7 comparison references (`Yin_C_F0121`, `Yin_C_F0122`, `Yin_C_F0123`) remain explicitly carried by the cited unchanged `v1` sections and `Yin_R_F0178_v1`.

<a id="l-f0079-v1-finding"></a>
## Finding for Yin_L_F0079_v1: transition summary and structural obstructions

Verdict: **PASS (transition table and all three structural-obstruction proofs verified completely; one clarifying remark noted for Obstruction 3)**.

### Verification of the proof-version transitions and all three obstructions

1. **Proof-version transitions table.**
   Each row accurately records the mathematical replacements and removed machinery in `Yin_C_F0126_v2`, `Yin_C_F0127_v2` and `Yin_C_F0124_v2`, preserves `v1` untouched, and does not assert new Claim assessments or reopen `Yin_T_F0008`.

2. **Obstruction 1 (failure of Euclidean and geodesic convexity of \(\mathcal V\) and \(F_\varepsilon\)).**
   For \(m=n=1\), \(a\in\mathbb R\), \(a_1=1\), \(\mathcal T_R(Y)=(1+R)R^{-1}Y+\overline Y=a\) solves uniquely to \(Z_R=aR/(1+2R)\), yielding \(\mathcal V(R)=\log(1+R)-\log R-1+a^2R/(1+2R)\).
   Direct differentiation verifies \(\mathcal V'(R)=(1+R)^{-1}-R^{-1}+a^2(1+2R)^{-2}\) and \(\mathcal V''(R)=-(1+R)^{-2}+R^{-2}-4a^2(1+2R)^{-3}\); at \(R=1\), \(\mathcal V''(1)=\frac34-\frac{4a^2}{27}<0\) for \(|a|>\frac94\), and \(F_\varepsilon(Q)=\mathcal V(Q/\varepsilon^2)+Q\) gives \(F_\varepsilon''(\varepsilon^2)=\varepsilon^{-4}\mathcal V''(1)<0\) for all \(\varepsilon>0\).
   Along the geodesic \(R(t)=e^t\), \(g(t)=\mathcal V(e^t)\) satisfies \(g'(t)=-(1+e^t)^{-1}+a^2e^t(1+2e^t)^{-2}\) and \(g''(t)=e^t(1+e^t)^{-2}+a^2e^t(1-2e^t)(1+2e^t)^{-3}\); at \(t=0\), \(g''(0)=\frac14-\frac{a^2}{27}<0\) whenever \(|a|>\frac{3\sqrt3}{2}\), and along \(Q(t)=\varepsilon^2e^t\) the second derivative of \(F_\varepsilon(Q(t))=g(t)+\varepsilon^2e^t\) at \(t=0\) is \(\frac14+\varepsilon^2-\frac{a^2}{27}<0\) whenever \(|a|>\sqrt{27(\frac14+\varepsilon^2)}\).
   Every formula, threshold and consequence is exact.

3. **Obstruction 2 (infeasibility of matching block-diagonal slices in \(\mathcal B_\Theta\)).**
   For \(b=\operatorname{diag}(b_1,b_2)\) with \(b_1,b_2>0\), the \((1,2)\)-block of \((\mathcal C_b+\Theta)\left(\begin{smallmatrix}0&Y\\Y^*&0\end{smallmatrix}\right)=H_a\) is \(b_1Yb_2+\rho(Y^*)=a\).
   Requiring \(b_1Yb_2=H_RYR^{-1}\) for all \(Y\in M_m(\mathbb C)\) implies \((H_R^{-1}b_1)Y=Y(R^{-1}b_2^{-1})\) for all \(Y\), hence \(H_R^{-1}b_1=R^{-1}b_2^{-1}=\lambda I_m\) (testing \(Y=I_m\) and centralizing \(M_m(\mathbb C)\)), with \(\lambda>0\) since \(b_1,H_R>0\).
   The determinant \(\log\det b(\lambda)=\log\det H_R-\log\det R\) matches, and strict off-diagonal positivity of \(\mathcal C_{b(\lambda)}-\Theta\) holds on the full complex off-diagonal block subspace (reducing via Hermitian-preservation to Hermitian off-diagonal blocks and the Cauchy--Schwarz inequality of `Yin_C_F0126_v2`).
   For \(m=n=2\), \(a_1=E_{12}\), \(a_2=E_{22}\) and \(R=3I_2\), direct calculation verifies \(\eta(Y)=y_{22}I_2\), \(\eta^*(X)=(\operatorname{Tr}X)E_{22}\), \(H_R=4I_2\), \(b(\lambda)=\operatorname{diag}(4\lambda I_2,\frac13\lambda^{-1}I_2)\), and for \(X=\operatorname{diag}(\lambda^{-1}I_2,18\lambda E_{22})\), \(\mathcal C_{b(\lambda)}(X)=\operatorname{diag}(16\lambda I_2,2\lambda^{-1}E_{22})\) and \(\Theta(X)=\operatorname{diag}(18\lambda I_2,2\lambda^{-1}E_{22})\), yielding \(\langle X,(\mathcal C_{b(\lambda)}-\Theta)(X)\rangle_{\mathrm{HS}}=68-72=-4<0\) for every \(\lambda>0\).

4. **Obstruction 3 (failure of a single-weight simultaneous Fock contraction for arbitrary non-diagonal \(Q>0\)).**
   Conjugating both \(A_{\mathrm{ann}}\) and \(A_{\mathrm{cr}}\) by a single similarity \((Q^{-1/2}\otimes 1_{\mathcal F})(\cdot)(Q^{1/2}\otimes 1_{\mathcal F})\) (equivalently contracting both in the single \(Q^{-1}\)-weighted inner product on \(\mathbb C^m\)) requires \(\Psi(Q)<Q\) and \(\Psi^*(Q^{-1})<Q^{-1}\) simultaneously.
   For \(m=3\), \(n=4\), \(\alpha=\sqrt{3/5}\), \(a=I_3\) and \(a_1=\alpha E_{13}\), \(a_2=\alpha E_{23}\), \(a_3=\alpha E_{31}\), \(a_4=\alpha E_{32}\), one has \(a_j^2=0\), \(\rho(I_3)=0\), and \(\eta(X)=\Psi(X)=\Psi^*(X)=\alpha^2\operatorname{diag}(x_{33},x_{33},x_{11}+x_{22})\).
   Since \(\Psi(\operatorname{diag}(1,1,\sqrt2))=\sqrt2\alpha^2\operatorname{diag}(1,1,\sqrt2)\) on a strictly positive matrix, \(r(\Psi)=\sqrt2\alpha^2=3\sqrt2/5<1\).
   Solving \((I-\Psi)(R_*)=I_3\) gives \(R_*=\operatorname{diag}(40/7,40/7,55/7)>0\) with \(H_{R_*}=R_*\), \(Y_*=I_3\) (solving \(\mathcal T_{R_*}(I_3)=I_3\)), and \(P=H_{R_*}^{-1}-Y_*R_*^{-1}Y_*^*=0\), so \((R_*,Y_*)\) is verified to be an actual unregularized critical point of \(\mathcal V_{I_3}\) for a boundedly invertible pencil \(S\).
   For any \(Q=(q_{ij})>0\) (not assumed diagonal) with \(P:=Q^{-1}=(p_{ij})>0\) satisfying \(\Psi(Q)<Q\) and \(\Psi^*(P)<P\), strict positivity of \(q_{11},q_{22},q_{33}\) implies \(0<\Psi(Q)<Q\).
   Strict Loewner-order reversal of matrix inversion on positive definite matrices (since \(0<Q^{-1/2}\Psi(Q)Q^{-1/2}<I\) implies \(Q^{1/2}\Psi(Q)^{-1}Q^{1/2}>I\)) gives \(P<\Psi(Q)^{-1}\), whose \((3,3)\) entry is \(p_{33}<\alpha^{-2}(q_{11}+q_{22})^{-1}\).
   Combining with the \((3,3)\) entry \(p_{33}>\alpha^2(p_{11}+p_{22})\) of \(P>\Psi^*(P)\) yields \(\alpha^4(p_{11}+p_{22})(q_{11}+q_{22})<1\).
   Cauchy--Schwarz on \(\mathbb C^3\) gives \(1=\langle Q^{1/2}e_i,Q^{-1/2}e_i\rangle^2\le q_{ii}p_{ii}\) for \(i=1,2\), and Cauchy--Schwarz on \(\mathbb R^2\) gives \((p_{11}+p_{22})(q_{11}+q_{22})\ge(\sqrt{p_{11}q_{11}}+\sqrt{p_{22}q_{22}})^2\ge 4\), yielding \(4\alpha^4<1\), contradicting \(4\alpha^4=36/25>1\).
   As a clarifying remark, because \(\Psi=\Psi^*\) in this counterexample, the two weights in `Yin_C_F0127_v2` satisfy \(H_{R_*}=P_2=R_*\), yet the two Fock factors still require two inverse-related distinct similarities \(R_*^{-1/2}(\cdot)R_*^{1/2}\) (weight \(R_*^{-1}\)) and \(R_*^{1/2}(\cdot)R_*^{-1/2}\) (weight \(R_*\)) rather than a single simultaneous similarity \(Q^{-1/2}(\cdot)Q^{1/2}\), so the obstruction genuinely proves the necessity of decoupling the two factor similarities.

## Outcome and remaining limits

All four newly authored fixed materials pass isolated independent mathematical review with no mathematical gaps, sign slips, missing hypotheses, or broken interfaces.
This review file records independent proof evidence only; adopting new assessments on `Yin_C_F0126_v2`, `Yin_C_F0127_v2` or `Yin_C_F0124_v2`, or updating navigation indexes, belongs to the responsible follow-up decisions outside this review.
Formal machine-checked verification and fresh re-audits of original published monographs were not performed, and the unchanged sections of `Yin_C_F0124_v1` rely on their retained independent whole-proof audit in [Yin_R_F0178_v1](Yin_R_F0178_v1.md#affine-infimum-whole-proof).
